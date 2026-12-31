"""Typed exceptions.

Every failure raised by the SDK derives from :class:`ScraperCompanyError`. HTTP error responses
become :class:`APIStatusError` subclasses (one per documented status); failures before a
response arrives become :class:`APIConnectionError` / :class:`APITimeoutError`.
Failed API calls are free, so catching and retrying them costs no credits.
"""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional


def _rebuild(cls: Any, message: str, state: Dict[str, Any]) -> Any:
    """Unpickle helper: these exceptions have required keyword-only arguments, so the default
    ``Exception`` pickling (which replays ``self.args`` positionally) cannot rebuild them."""
    err = cls.__new__(cls)
    Exception.__init__(err, message)
    err.__dict__.update(state)
    return err


class ScraperCompanyError(Exception):
    """Base class for everything this SDK raises."""


class MissingAPIKeyError(ScraperCompanyError):
    """No API key was passed and ``SCRAPERCOMPANY_API_KEY`` is not set."""


class CreditLimitExceededError(ScraperCompanyError):
    """A call exceeded the configured ``max_credits`` client or per-call guardrail."""

    def __init__(
        self,
        message: str,
        *,
        credits_charged: Optional[int] = None,
        total_credits_charged: int = 0,
        max_credits: int = 0,
        path: str = "",
        response: Any = None,
    ) -> None:
        super().__init__(message)
        self.credits_charged = credits_charged
        self.total_credits_charged = total_credits_charged
        self.max_credits = max_credits
        self.path = path
        self.response = response

    def __reduce__(self) -> Any:
        state = {k: v for k, v in self.__dict__.items() if k != "response"}
        state["response"] = None
        return (_rebuild, (type(self), str(self), state))


class InvalidResponseError(ScraperCompanyError):
    """The API answered 2xx but the body was not valid JSON."""

    def __init__(self, message: str, *, status_code: int, request_id: Optional[str], body: str) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.request_id = request_id
        self.body = body

    def __reduce__(self) -> Any:
        return (_rebuild, (type(self), str(self), dict(self.__dict__)))


class APIConnectionError(ScraperCompanyError):
    """The request never produced an HTTP response (DNS, TLS, connection reset...)."""

    def __init__(self, message: str = "Connection error.") -> None:
        super().__init__(message)


class APITimeoutError(APIConnectionError):
    """The request timed out. Read timeouts are not retried: the call may have completed server-side."""

    def __init__(self, message: str = "Request timed out.") -> None:
        super().__init__(message)


class APIStatusError(ScraperCompanyError):
    """The API returned a non-2xx status.

    Attributes:
        status_code: HTTP status.
        detail: The ``detail`` field of the JSON body (a string, or a list of problems for 422).
        body: The parsed JSON body (or the raw text when it was not JSON).
        request_id: The ``x-request-id`` header (``req_...``); quote it when contacting support.
        headers: Response headers.
    """

    status_code: int

    def __init__(
        self,
        message: str,
        *,
        status_code: int,
        detail: Any = None,
        body: Any = None,
        request_id: Optional[str] = None,
        headers: Optional[Mapping[str, str]] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.detail = detail
        self.body = body
        self.request_id = request_id
        self.headers: Mapping[str, str] = headers or {}

    def __reduce__(self) -> Any:
        state = {**self.__dict__, "headers": dict(self.headers)}
        return (_rebuild, (type(self), self.message, state))

    @property
    def errors(self) -> List[Dict[str, Any]]:
        """Validation problems (``loc``, ``msg``, ``type``) when ``detail`` is a list, else ``[]``."""
        if isinstance(self.detail, list):
            return [e for e in self.detail if isinstance(e, dict)]
        return []


class BadRequestError(APIStatusError):
    """400: well-formed but unusable parameters."""


class AuthenticationError(APIStatusError):
    """401: missing or invalid API key."""


class InsufficientCreditsError(APIStatusError):
    """402: not enough credits (only once credit enforcement is on)."""


class NotFoundError(APIStatusError):
    """404: unknown property, stay window, job or request."""


class ConflictError(APIStatusError):
    """409: an Idempotency-Key was reused with a different body."""


class ValidationError(APIStatusError):
    """422: request validation failed. See :attr:`APIStatusError.errors` for the problem list."""


class RateLimitError(APIStatusError):
    """429: per-minute rate limit or plan concurrency limit reached. Retried automatically."""


class UpstreamError(APIStatusError):
    """502: the upstream source failed, blocked the request or returned something unusable."""


class ServiceUnavailableError(APIStatusError):
    """503: a dependency is temporarily unavailable."""


class InternalServerError(APIStatusError):
    """Any other 5xx."""


_BY_STATUS = {
    400: BadRequestError,
    401: AuthenticationError,
    402: InsufficientCreditsError,
    404: NotFoundError,
    409: ConflictError,
    422: ValidationError,
    429: RateLimitError,
    502: UpstreamError,
    503: ServiceUnavailableError,
}


def _describe(detail: Any, fallback: str) -> str:
    if isinstance(detail, str) and detail:
        return detail
    if isinstance(detail, list) and detail:
        parts = []
        for item in detail:
            if isinstance(item, dict):
                loc = ".".join(str(x) for x in (item.get("loc") or []))
                msg = item.get("msg") or item.get("type") or "invalid"
                parts.append(f"{loc}: {msg}" if loc else str(msg))
            else:
                parts.append(str(item))
        return "; ".join(parts)
    return fallback


def make_status_error(
    status_code: int,
    body: Any,
    *,
    request_id: Optional[str],
    headers: Mapping[str, str],
    reason: str = "",
) -> APIStatusError:
    detail = body.get("detail") if isinstance(body, dict) else None
    text = _describe(detail, reason or (body if isinstance(body, str) and body else f"HTTP {status_code}"))
    message = f"{status_code} {text}" + (f" (request {request_id})" if request_id else "")
    cls = _BY_STATUS.get(status_code)
    if cls is None:
        cls = InternalServerError if status_code >= 500 else APIStatusError
    return cls(
        message, status_code=status_code, detail=detail, body=body, request_id=request_id, headers=headers
    )
