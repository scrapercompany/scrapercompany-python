"""The sync and async clients: auth, retries, error mapping, credit reporting and guardrails."""

from __future__ import annotations

import asyncio
import inspect
import logging
import os
import platform
import time
from dataclasses import dataclass
from typing import Any, Callable, Dict, Mapping, Optional, Union

import httpx

from ._errors import (
    APIConnectionError,
    APITimeoutError,
    CreditLimitExceededError,
    InvalidResponseError,
    MissingAPIKeyError,
    make_status_error,
)
from ._jobs import JobInput, async_wait_for_job, wait_for_job
from ._resources import AsyncResources, SyncResources
from ._response import ApiResponse
from ._retry import RETRY_STATUSES, backoff_delay, parse_retry_after, retry_delay
from ._version import __version__

logger = logging.getLogger("scrapercompany")

DEFAULT_BASE_URL = "https://api.scrapercompany.com"
DEFAULT_TIMEOUT = 120.0
DEFAULT_MAX_RETRIES = 2
API_KEY_ENV = "SCRAPERCOMPANY_API_KEY"
BASE_URL_ENV = "SCRAPERCOMPANY_BASE_URL"

Timeout = Union[float, httpx.Timeout, None]


@dataclass(frozen=True)
class ChargeInfo:
    """Credit charge event emitted to ``on_charge`` callbacks after a billable response.

    Supports both attribute access (``info.credits_charged``) and dict-style indexing
    (``info["credits_charged"]`` or ``info["creditsCharged"]``).
    """

    credits_charged: int
    credits_remaining: Optional[int]
    path: str
    method: str = ""
    request_id: Optional[str] = None
    total_credits_charged: int = 0

    def __getitem__(self, key: str) -> Any:
        aliases = {
            "creditsCharged": "credits_charged",
            "creditsRemaining": "credits_remaining",
            "requestId": "request_id",
            "totalCreditsCharged": "total_credits_charged",
        }
        attr = aliases.get(key, key)
        if hasattr(self, attr):
            return getattr(self, attr)
        raise KeyError(key)


OnChargeCallback = Callable[[ChargeInfo], Any]


def _sleep(seconds: float) -> None:
    time.sleep(seconds)


async def _asleep(seconds: float) -> None:
    await asyncio.sleep(seconds)


class _Unset:
    def __repr__(self) -> str:  # pragma: no cover - cosmetic
        return "UNSET"


_UNSET: Any = _Unset()

# Transport failures that are retried, but only while no response has started: once the status line
# and headers have arrived (the credit headers with them) the call may have completed and been
# charged, so a failure while reading the body is never retried. A read timeout is deliberately
# absent for the same reason. ReadError/RemoteProtocolError before any response are mostly stale
# pooled connections closed under us.
_RETRYABLE_TRANSPORT = (
    httpx.ConnectError,
    httpx.ConnectTimeout,
    httpx.PoolTimeout,
    httpx.WriteTimeout,
    httpx.WriteError,
    httpx.ReadError,
    httpx.RemoteProtocolError,
)


def _header_int(headers: Mapping[str, str], name: str) -> Optional[int]:
    raw = headers.get(name)
    if raw is None:
        return None
    try:
        return int(float(raw))
    except (ValueError, OverflowError):
        return None


class _BaseClient:
    api_key: str
    base_url: str
    timeout: Timeout
    max_retries: int
    max_credits: Optional[int]
    on_charge: Optional[OnChargeCallback]

    def __init__(
        self,
        api_key: Optional[str],
        *,
        base_url: Optional[str],
        timeout: Timeout,
        max_retries: int,
        default_headers: Optional[Mapping[str, str]],
        on_charge: Optional[OnChargeCallback] = None,
        max_credits: Optional[int] = None,
    ) -> None:
        key = api_key if api_key is not None else os.environ.get(API_KEY_ENV)
        if not key:
            raise MissingAPIKeyError(
                f"No API key. Pass api_key=... or set the {API_KEY_ENV} environment variable "
                "(keys start with 'sk_')."
            )
        if max_retries < 0:
            raise ValueError("max_retries must be >= 0")
        if max_credits is not None and max_credits < 0:
            raise ValueError("max_credits must be >= 0")
        self.api_key = key
        self.base_url = (base_url or os.environ.get(BASE_URL_ENV) or DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.on_charge = on_charge
        self.max_credits = max_credits
        self._credits_spent: int = 0
        self._default_headers: Dict[str, str] = dict(default_headers or {})

    @property
    def credits_spent(self) -> int:
        """Cumulative credits charged across calls made by this client instance."""
        return self._credits_spent

    def __repr__(self) -> str:
        return f"<{type(self).__name__} base_url={self.base_url!r} max_retries={self.max_retries}>"

    # -- request building ---------------------------------------------------------------
    @property
    def user_agent(self) -> str:
        py, http = platform.python_version(), httpx.__version__
        return f"scrapercompany-python/{__version__} (python/{py}; httpx/{http})"

    def _headers(self, extra: Optional[Mapping[str, str]], idempotency_key: Optional[str]) -> Dict[str, str]:
        headers = {
            "accept": "application/json",
            "user-agent": self.user_agent,
            **{k.lower(): v for k, v in self._default_headers.items()},
            "x-api-key": self.api_key,
        }
        if extra:
            headers.update({k.lower(): v for k, v in extra.items()})
        if idempotency_key:
            headers["idempotency-key"] = idempotency_key
        return headers

    def _url(self, path: str) -> str:
        return self.base_url + (path if path.startswith("/") else "/" + path)

    def _check_preflight_credits(self, path: str, call_max_credits: Optional[int]) -> None:
        if call_max_credits is not None and call_max_credits < 0:
            raise ValueError("max_credits must be >= 0")
        if self.max_credits is not None and self.max_credits > 0 and self._credits_spent >= self.max_credits:
            raise CreditLimitExceededError(
                f"Client credit budget exhausted ({self._credits_spent}/{self.max_credits} credits spent) "
                f"before calling {path}.",
                credits_charged=0,
                total_credits_charged=self._credits_spent,
                max_credits=self.max_credits,
                path=path,
            )

    def _record_charge(
        self,
        res: ApiResponse[Any],
        method: str,
        path: str,
        call_max_credits: Optional[int],
    ) -> Optional[ChargeInfo]:
        charged = res.credits_charged
        info: Optional[ChargeInfo] = None
        if charged is not None and charged > 0:
            self._credits_spent += charged
            info = ChargeInfo(
                credits_charged=charged,
                credits_remaining=res.credits_remaining,
                path=path,
                method=method,
                request_id=res.request_id,
                total_credits_charged=self._credits_spent,
            )
        return info

    def _check_post_credits(
        self,
        res: ApiResponse[Any],
        path: str,
        call_max_credits: Optional[int],
    ) -> None:
        charged = res.credits_charged or 0
        if call_max_credits is not None and charged > call_max_credits:
            raise CreditLimitExceededError(
                f"Call to {path} charged {charged} credits, exceeding per-call "
                f"max_credits={call_max_credits}.",
                credits_charged=charged,
                total_credits_charged=self._credits_spent,
                max_credits=call_max_credits,
                path=path,
                response=res,
            )
        if self.max_credits is not None and self._credits_spent > self.max_credits:
            raise CreditLimitExceededError(
                f"Call to {path} brought total spent to {self._credits_spent} credits, "
                f"exceeding client max_credits={self.max_credits}.",
                credits_charged=charged,
                total_credits_charged=self._credits_spent,
                max_credits=self.max_credits,
                path=path,
                response=res,
            )

    # -- response handling --------------------------------------------------------------
    def _process(self, response: httpx.Response, attempts: int) -> ApiResponse[Any]:
        request_id = response.headers.get("x-request-id")
        if response.is_success:
            if not response.content:
                data: Any = None
            else:
                try:
                    data = response.json()
                except ValueError as exc:
                    raise InvalidResponseError(
                        f"{response.status_code} response was not valid JSON"
                        + (f" (request {request_id})" if request_id else ""),
                        status_code=response.status_code,
                        request_id=request_id,
                        body=response.text,
                    ) from exc
            return ApiResponse(
                data=data,
                status_code=response.status_code,
                headers=response.headers,
                request_id=request_id,
                credits_charged=_header_int(response.headers, "x-credits-charged"),
                credits_remaining=_header_int(response.headers, "x-credits-remaining"),
                attempts=attempts,
            )
        body: Any
        try:
            body = response.json()
        except ValueError:
            body = response.text
        raise make_status_error(
            response.status_code,
            body,
            request_id=request_id,
            headers=response.headers,
            reason=response.reason_phrase,
        )

    def _transport_error(self, exc: httpx.HTTPError) -> APIConnectionError:
        if isinstance(exc, httpx.TimeoutException):
            return APITimeoutError(f"Request timed out ({type(exc).__name__}).")
        return APIConnectionError(f"Connection error: {exc or type(exc).__name__}")

    def _log_retry(self, why: str, attempts: int, delay: float) -> None:
        logger.debug(
            "retrying after %s (attempt %d of %d) in %.2fs", why, attempts, self.max_retries + 1, delay
        )


# --------------------------------------------------------------------------------------
# sync
# --------------------------------------------------------------------------------------


class ScraperCompany(SyncResources, _BaseClient):
    """Synchronous client for the ScraperCompany API.

    >>> from scrapercompany import ScraperCompany
    >>> client = ScraperCompany()  # reads SCRAPERCOMPANY_API_KEY
    >>> res = client.google_hotels.calendar(token="ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ", days=30)
    >>> res.data["rates"][0]["rate"], res.credits_charged, res.credits_remaining

    Args:
        api_key: Your ``sk_...`` key. Defaults to the ``SCRAPERCOMPANY_API_KEY`` environment variable.
        base_url: Override the API origin (default ``https://api.scrapercompany.com``;
            also read from ``SCRAPERCOMPANY_BASE_URL``).
        timeout: Seconds (or an ``httpx.Timeout``) per attempt. Default 120.
        max_retries: Extra attempts after a 429, 5xx or a connection failure. Default 2.
        default_headers: Headers sent with every request.
        http_client: Your own ``httpx.Client`` (proxies, custom transport...). It is not closed by
            this client.
        on_charge: Optional callback invoked with :class:`ChargeInfo` after each billable call.
        max_credits: Optional cumulative credit budget guardrail for this client instance.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: Timeout = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
        on_charge: Optional[OnChargeCallback] = None,
        max_credits: Optional[int] = None,
    ) -> None:
        _BaseClient.__init__(
            self,
            api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
            on_charge=on_charge,
            max_credits=max_credits,
        )
        self._owns_http = http_client is None
        self._http: httpx.Client = http_client if http_client is not None else httpx.Client()
        self._init_resources(self)

    # -- lifecycle -------------------------------------------------------------------
    def close(self) -> None:
        """Close the underlying HTTP client (a no-op for a client you passed in)."""
        if self._owns_http:
            self._http.close()

    def __enter__(self) -> "ScraperCompany":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def with_options(
        self,
        *,
        base_url: Optional[str] = None,
        timeout: Timeout = _UNSET,
        max_retries: int = _UNSET,
        default_headers: Optional[Mapping[str, str]] = None,
        on_charge: Optional[OnChargeCallback] = _UNSET,
        max_credits: Optional[int] = _UNSET,
    ) -> "ScraperCompany":
        """A copy of this client with some options changed, sharing the same connection pool.

        >>> client.with_options(max_retries=0, timeout=10).google_hotels.calendar(token=...)
        """
        return type(self)(
            self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if timeout is _UNSET else timeout,
            max_retries=self.max_retries if max_retries is _UNSET else max_retries,
            default_headers={**self._default_headers, **(default_headers or {})},
            http_client=self._http,
            on_charge=self.on_charge if on_charge is _UNSET else on_charge,
            max_credits=self.max_credits if max_credits is _UNSET else max_credits,
        )

    def wait_for_job(
        self,
        job: JobInput,
        *,
        kind: Optional[str] = None,
        interval: float = 1.0,
        max_interval: float = 10.0,
        backoff_factor: float = 1.5,
        timeout: float = 300.0,
        include_results: Optional[bool] = None,
        on_poll: Optional[Callable[[ApiResponse[Any], int], Any]] = None,
    ) -> ApiResponse[Any]:
        """Poll an async or calendar job with exponential backoff until terminal status."""
        return wait_for_job(
            self,
            job,
            kind=kind,
            interval=interval,
            max_interval=max_interval,
            backoff_factor=backoff_factor,
            timeout=timeout,
            include_results=include_results,
            on_poll=on_poll,
        )

    # -- transport -------------------------------------------------------------------
    def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        idempotency_key: Optional[str] = None,
        max_credits: Optional[int] = None,
    ) -> ApiResponse[Any]:
        """Send a request with auth, retries, credit guardrails and error mapping.

        The generated methods call this; use it directly for an endpoint the SDK does not wrap yet:

        >>> client.request("POST", "/v1/calendar", json={"token": "...", "days": 30}).data
        """
        self._check_preflight_credits(path, max_credits)
        request = self._http.build_request(
            method,
            self._url(path),
            json=json,
            params=params,
            headers=self._headers(headers, idempotency_key),
            timeout=self.timeout,
        )
        attempts = 0
        while True:
            attempts += 1
            last = attempts > self.max_retries
            try:
                response = self._http.send(request, stream=True)
            except httpx.HTTPError as exc:  # no response head yet
                if isinstance(exc, _RETRYABLE_TRANSPORT) and not last:
                    delay = backoff_delay(attempts)
                    self._log_retry(type(exc).__name__, attempts, delay)
                    _sleep(delay)
                    continue
                raise self._transport_error(exc) from exc
            if response.status_code in RETRY_STATUSES and not last:
                wait = retry_delay(attempts, parse_retry_after(response.headers))
                if wait is not None:
                    self._log_retry(f"HTTP {response.status_code}", attempts, wait)
                    response.close()
                    _sleep(wait)
                    continue
            try:
                response.read()
            except httpx.HTTPError as exc:  # the response started: never retry
                response.close()
                raise self._transport_error(exc) from exc
            res = self._process(response, attempts)
            info = self._record_charge(res, method, path, max_credits)
            if info is not None and self.on_charge is not None:
                self.on_charge(info)
            self._check_post_credits(res, path, max_credits)
            return res


# --------------------------------------------------------------------------------------
# async
# --------------------------------------------------------------------------------------


class AsyncScraperCompany(AsyncResources, _BaseClient):
    """Asynchronous client for the ScraperCompany API (same surface as :class:`ScraperCompany`).

    >>> import asyncio
    >>> from scrapercompany import AsyncScraperCompany
    >>> async def main():
    ...     async with AsyncScraperCompany() as client:
    ...         res = await client.google_hotels.calendar(token="ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ")
    ...         print(res.credits_remaining)
    >>> asyncio.run(main())
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: Timeout = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
        on_charge: Optional[OnChargeCallback] = None,
        max_credits: Optional[int] = None,
    ) -> None:
        _BaseClient.__init__(
            self,
            api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
            on_charge=on_charge,
            max_credits=max_credits,
        )
        self._owns_http = http_client is None
        self._http: httpx.AsyncClient = http_client if http_client is not None else httpx.AsyncClient()
        self._init_resources(self)

    async def aclose(self) -> None:
        """Close the underlying HTTP client (a no-op for a client you passed in)."""
        if self._owns_http:
            await self._http.aclose()

    async def __aenter__(self) -> "AsyncScraperCompany":
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        await self.aclose()

    def with_options(
        self,
        *,
        base_url: Optional[str] = None,
        timeout: Timeout = _UNSET,
        max_retries: int = _UNSET,
        default_headers: Optional[Mapping[str, str]] = None,
        on_charge: Optional[OnChargeCallback] = _UNSET,
        max_credits: Optional[int] = _UNSET,
    ) -> "AsyncScraperCompany":
        """A copy of this client with some options changed, sharing the same connection pool."""
        return type(self)(
            self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if timeout is _UNSET else timeout,
            max_retries=self.max_retries if max_retries is _UNSET else max_retries,
            default_headers={**self._default_headers, **(default_headers or {})},
            http_client=self._http,
            on_charge=self.on_charge if on_charge is _UNSET else on_charge,
            max_credits=self.max_credits if max_credits is _UNSET else max_credits,
        )

    async def wait_for_job(
        self,
        job: JobInput,
        *,
        kind: Optional[str] = None,
        interval: float = 1.0,
        max_interval: float = 10.0,
        backoff_factor: float = 1.5,
        timeout: float = 300.0,
        include_results: Optional[bool] = None,
        on_poll: Optional[Callable[[ApiResponse[Any], int], Any]] = None,
    ) -> ApiResponse[Any]:
        """Poll an async or calendar job with exponential backoff until terminal status."""
        return await async_wait_for_job(
            self,
            job,
            kind=kind,
            interval=interval,
            max_interval=max_interval,
            backoff_factor=backoff_factor,
            timeout=timeout,
            include_results=include_results,
            on_poll=on_poll,
        )

    async def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        idempotency_key: Optional[str] = None,
        max_credits: Optional[int] = None,
    ) -> ApiResponse[Any]:
        """Send a request with auth, retries, credit guardrails and error mapping."""
        self._check_preflight_credits(path, max_credits)
        request = self._http.build_request(
            method,
            self._url(path),
            json=json,
            params=params,
            headers=self._headers(headers, idempotency_key),
            timeout=self.timeout,
        )
        attempts = 0
        while True:
            attempts += 1
            last = attempts > self.max_retries
            try:
                response = await self._http.send(request, stream=True)
            except httpx.HTTPError as exc:  # no response head yet
                if isinstance(exc, _RETRYABLE_TRANSPORT) and not last:
                    delay = backoff_delay(attempts)
                    self._log_retry(type(exc).__name__, attempts, delay)
                    await _asleep(delay)
                    continue
                raise self._transport_error(exc) from exc
            if response.status_code in RETRY_STATUSES and not last:
                wait = retry_delay(attempts, parse_retry_after(response.headers))
                if wait is not None:
                    self._log_retry(f"HTTP {response.status_code}", attempts, wait)
                    await response.aclose()
                    await _asleep(wait)
                    continue
            try:
                await response.aread()
            except httpx.HTTPError as exc:  # the response started: never retry
                await response.aclose()
                raise self._transport_error(exc) from exc
            res = self._process(response, attempts)
            info = self._record_charge(res, method, path, max_credits)
            if info is not None and self.on_charge is not None:
                maybe = self.on_charge(info)
                if inspect.isawaitable(maybe):
                    await maybe
            self._check_post_credits(res, path, max_credits)
            return res


__all__ = ["DEFAULT_BASE_URL", "AsyncScraperCompany", "ChargeInfo", "ScraperCompany"]
