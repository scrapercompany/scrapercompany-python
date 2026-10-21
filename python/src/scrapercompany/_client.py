"""The sync and async clients: auth, retries, error mapping and credit reporting."""

from __future__ import annotations

import asyncio
import logging
import os
import platform
import time
from typing import Any, Dict, Mapping, Optional, Union

import httpx

from ._errors import (
    APIConnectionError,
    APITimeoutError,
    InvalidResponseError,
    MissingAPIKeyError,
    make_status_error,
)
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

    def __init__(
        self,
        api_key: Optional[str],
        *,
        base_url: Optional[str],
        timeout: Timeout,
        max_retries: int,
        default_headers: Optional[Mapping[str, str]],
    ) -> None:
        key = api_key if api_key is not None else os.environ.get(API_KEY_ENV)
        if not key:
            raise MissingAPIKeyError(
                f"No API key. Pass api_key=... or set the {API_KEY_ENV} environment variable "
                "(keys start with 'sk_')."
            )
        if max_retries < 0:
            raise ValueError("max_retries must be >= 0")
        self.api_key = key
        self.base_url = (base_url or os.environ.get(BASE_URL_ENV) or DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self._default_headers: Dict[str, str] = dict(default_headers or {})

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
        http_client: Your own ``httpx.Client`` (custom transport, event hooks...). It is not closed by
            this client.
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
    ) -> None:
        _BaseClient.__init__(
            self,
            api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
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
    ) -> ApiResponse[Any]:
        """Send a request with auth, retries and error mapping.

        The generated methods call this; use it directly for an endpoint the SDK does not wrap yet:

        >>> client.request("POST", "/v1/calendar", json={"token": "...", "days": 30}).data
        """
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
            return self._process(response, attempts)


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
    ) -> None:
        _BaseClient.__init__(
            self,
            api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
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
    ) -> "AsyncScraperCompany":
        """A copy of this client with some options changed, sharing the same connection pool."""
        return type(self)(
            self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if timeout is _UNSET else timeout,
            max_retries=self.max_retries if max_retries is _UNSET else max_retries,
            default_headers={**self._default_headers, **(default_headers or {})},
            http_client=self._http,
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
    ) -> ApiResponse[Any]:
        """Send a request with auth, retries and error mapping (see :meth:`ScraperCompany.request`)."""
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
            return self._process(response, attempts)


__all__ = ["DEFAULT_BASE_URL", "AsyncScraperCompany", "ScraperCompany"]
