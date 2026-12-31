"""Async & calendar job polling helpers with exponential backoff."""

from __future__ import annotations

import asyncio
import inspect
import time
from typing import TYPE_CHECKING, Any, Callable, Mapping, Optional, Union

from ._errors import APITimeoutError
from ._response import ApiResponse
from ._utils import _quote

if TYPE_CHECKING:
    from ._client import AsyncScraperCompany, ScraperCompany

TERMINAL_JOB_STATUSES = frozenset(
    {"succeeded", "partial", "failed", "cancelled", "canceled", "completed", "error"}
)

JobInput = Union[str, Mapping[str, Any], ApiResponse[Any]]


def _sleep(seconds: float) -> None:
    time.sleep(seconds)


async def _asleep(seconds: float) -> None:
    await asyncio.sleep(seconds)


def _resolve_poll_path(job: JobInput, kind: Optional[str]) -> str:
    if isinstance(job, ApiResponse):
        job_data = job.data
    elif isinstance(job, Mapping):
        job_data = job
    else:
        job_data = None

    if isinstance(job_data, Mapping):
        poll_url = job_data.get("poll_url") or job_data.get("status_url")
        if isinstance(poll_url, str) and poll_url:
            return poll_url
        job_id = job_data.get("job_id") or job_data.get("id")
        if not isinstance(job_id, str) or not job_id:
            raise ValueError("Job object must contain 'poll_url', 'job_id', or 'id'.")
    elif isinstance(job, str) and job:
        job_id = job
    else:
        raise ValueError("job must be a job_id string, a job dict, or an ApiResponse.")

    resolved_kind = kind
    if resolved_kind is None:
        resolved_kind = "calendar" if job_id.startswith("refreshjob_") else "async"
    if resolved_kind == "calendar":
        return f"/v1/jobs/{_quote(job_id)}"
    if resolved_kind == "async":
        return f"/v1/async/jobs/{_quote(job_id)}"
    raise ValueError(f"Unknown job kind {resolved_kind!r}; expected 'async' or 'calendar'.")


def _is_terminal(data: Any) -> bool:
    if not isinstance(data, Mapping):
        return False
    status = data.get("status")
    return isinstance(status, str) and status.lower() in TERMINAL_JOB_STATUSES


def wait_for_job(
    client: ScraperCompany,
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
    """Poll a calendar or async job with exponential backoff until it reaches a terminal state.

    Accepts a ``job_id`` string, a job dict, or the :class:`ApiResponse` returned by
    ``client.async_jobs.submit(...)`` / ``client.calendar_jobs.submit(...)``.

    Raises :class:`APITimeoutError` if ``timeout`` seconds elapse before completion.
    """
    if interval <= 0:
        raise ValueError("interval must be > 0")
    if max_interval < interval:
        max_interval = interval
    if backoff_factor < 1.0:
        raise ValueError("backoff_factor must be >= 1.0")
    if timeout <= 0:
        raise ValueError("timeout must be > 0")

    path = _resolve_poll_path(job, kind)
    params = {"include_results": include_results} if include_results is not None else None
    deadline = time.monotonic() + timeout
    delay = interval
    attempt = 0

    while True:
        attempt += 1
        res = client.request("GET", path, params=params)
        if on_poll is not None:
            on_poll(res, attempt)
        if _is_terminal(res.data):
            return res
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            status = res.data.get("status") if isinstance(res.data, Mapping) else "unknown"
            raise APITimeoutError(
                f"Job polling timed out after {timeout:.1f}s (path={path}, last status={status!r})."
            )
        _sleep(min(delay, remaining))
        delay = min(max_interval, delay * backoff_factor)


async def async_wait_for_job(
    client: AsyncScraperCompany,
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
    """Async counterpart to :func:`wait_for_job`."""
    if interval <= 0:
        raise ValueError("interval must be > 0")
    if max_interval < interval:
        max_interval = interval
    if backoff_factor < 1.0:
        raise ValueError("backoff_factor must be >= 1.0")
    if timeout <= 0:
        raise ValueError("timeout must be > 0")

    path = _resolve_poll_path(job, kind)
    params = {"include_results": include_results} if include_results is not None else None
    deadline = time.monotonic() + timeout
    delay = interval
    attempt = 0

    while True:
        attempt += 1
        res = await client.request("GET", path, params=params)
        if on_poll is not None:
            maybe = on_poll(res, attempt)
            if inspect.isawaitable(maybe):
                await maybe
        if _is_terminal(res.data):
            return res
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            status = res.data.get("status") if isinstance(res.data, Mapping) else "unknown"
            raise APITimeoutError(
                f"Job polling timed out after {timeout:.1f}s (path={path}, last status={status!r})."
            )
        await _asleep(min(delay, remaining))
        delay = min(max_interval, delay * backoff_factor)


__all__ = ["TERMINAL_JOB_STATUSES", "async_wait_for_job", "wait_for_job"]
