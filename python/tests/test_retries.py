from __future__ import annotations

from typing import AsyncIterator, Iterator, List

import httpx
import pytest

import scrapercompany as sc
from scrapercompany._retry import MAX_DELAY, backoff_delay, parse_retry_after, retry_delay
from scrapercompany.types import CalendarJobItem

from .conftest import Recorder, make_async_client, make_client, ok


def test_retries_429_then_succeeds(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(429, json={"detail": "rate limit 60/min exceeded"}), ok())
    res = make_client(rec).markets.list()
    assert res.data == {"ok": True}  # type: ignore[comparison-overlap]
    assert res.attempts == 2
    assert len(rec.requests) == 2
    assert len(sleeps) == 1
    assert 0.37 <= sleeps[0] <= 0.5


def test_retries_502_and_503_up_to_max_retries(sleeps: List[float]) -> None:
    rec = Recorder(
        httpx.Response(502, json={"detail": "blocked"}), httpx.Response(503, json={"detail": "down"}), ok()
    )
    res = make_client(rec).markets.list()
    assert res.attempts == 3
    assert len(sleeps) == 2
    assert sleeps[1] > sleeps[0] * 0.9  # exponential, modulo jitter


@pytest.mark.parametrize("status", [500, 504])
def test_gateway_5xx_are_retried_too(status: int, sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(status, json={"detail": "oops"}), ok())
    assert make_client(rec).markets.list().attempts == 2


def test_gives_up_after_max_retries_and_raises_last_error(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(503, json={"detail": "down"}))
    with pytest.raises(sc.ServiceUnavailableError):
        make_client(rec, max_retries=2).markets.list()
    assert len(rec.requests) == 3


def test_max_retries_zero_means_one_attempt(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(429, json={"detail": "slow down"}))
    with pytest.raises(sc.RateLimitError):
        make_client(rec, max_retries=0).markets.list()
    assert len(rec.requests) == 1
    assert sleeps == []


@pytest.mark.parametrize("status", [400, 401, 402, 404, 409, 422])
def test_client_errors_are_not_retried(status: int, sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(status, json={"detail": "nope"}))
    with pytest.raises(sc.APIStatusError):
        make_client(rec).markets.list()
    assert len(rec.requests) == 1
    assert sleeps == []


def test_retry_after_header_is_honoured(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(429, json={"detail": "slow"}, headers={"retry-after": "3"}), ok())
    make_client(rec).markets.list()
    assert sleeps == [3.0]


def test_connect_errors_are_retried(sleeps: List[float]) -> None:
    rec = Recorder(httpx.ConnectError("refused"), ok())
    res = make_client(rec).markets.list()
    assert res.attempts == 2
    assert len(sleeps) == 1


def test_connection_failure_raises_after_retries(sleeps: List[float]) -> None:
    rec = Recorder(httpx.ConnectError("refused"))
    with pytest.raises(sc.APIConnectionError) as info:
        make_client(rec, max_retries=1).markets.list()
    assert not isinstance(info.value, sc.APITimeoutError)
    assert len(rec.requests) == 2


def test_read_timeout_is_not_retried(sleeps: List[float]) -> None:
    """The request may have completed (and been charged) server-side, so do not send it again."""
    rec = Recorder(httpx.ReadTimeout("slow"))
    with pytest.raises(sc.APITimeoutError):
        make_client(rec).markets.list()
    assert len(rec.requests) == 1
    assert sleeps == []


def test_connect_timeout_is_retried(sleeps: List[float]) -> None:
    rec = Recorder(httpx.ConnectTimeout("slow"), ok())
    assert make_client(rec).markets.list().attempts == 2


def test_idempotency_key_is_reused_across_retries(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(503, json={"detail": "down"}), ok({"id": "job_1"}, 202))
    items: List[CalendarJobItem] = [{"token": "ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ"}]
    make_client(rec).calendar_jobs.submit(items=items)
    keys = {r.headers["idempotency-key"] for r in rec.requests}
    assert len(rec.requests) == 2
    assert len(keys) == 1
    assert next(iter(keys))


def test_caller_supplied_idempotency_key_wins() -> None:
    rec = Recorder(ok({"id": "job_1"}, 202))
    items: List[CalendarJobItem] = [{"token": "ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ"}]
    make_client(rec).calendar_jobs.submit(items=items, idempotency_key="mine-1")
    assert rec.requests[0].headers["idempotency-key"] == "mine-1"


def test_with_options_overrides_retries(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(429, json={"detail": "slow"}), ok())
    client = make_client(rec)
    with pytest.raises(sc.RateLimitError):
        client.with_options(max_retries=0).markets.list()
    assert client.max_retries == 2  # original untouched


async def test_async_retries(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(502, json={"detail": "blocked"}), httpx.ConnectError("x"), ok())
    res = await make_async_client(rec).markets.list()
    assert res.attempts == 3
    assert len(sleeps) == 2


async def test_async_read_timeout_not_retried(sleeps: List[float]) -> None:
    rec = Recorder(httpx.ReadTimeout("slow"))
    with pytest.raises(sc.APITimeoutError):
        await make_async_client(rec).markets.list()
    assert len(rec.requests) == 1


def test_backoff_grows_and_is_capped() -> None:
    delays = [backoff_delay(n) for n in range(1, 12)]
    assert all(d <= MAX_DELAY for d in delays)
    assert delays[0] <= 0.5
    assert max(backoff_delay(10) for _ in range(20)) > 20  # reaches the cap region


def test_retry_after_parsing() -> None:
    assert parse_retry_after({"retry-after": "7"}) == 7.0
    assert parse_retry_after({}) is None
    assert parse_retry_after({"retry-after": "soon"}) is None
    assert parse_retry_after({"retry-after": "nan"}) is None
    assert parse_retry_after({"retry-after": "inf"}) is None


def test_retry_delay_gives_up_when_the_server_asks_for_a_very_long_wait() -> None:
    assert retry_delay(1, 3.0) == 3.0
    assert retry_delay(1, 1000.0) is None  # do not hammer a server that said "not for a while"
    delay = retry_delay(1)
    assert delay is not None and delay <= 0.5


def test_very_long_retry_after_surfaces_the_error_without_retrying(sleeps: List[float]) -> None:
    rec = Recorder(httpx.Response(429, json={"detail": "slow down"}, headers={"retry-after": "3600"}), ok())
    with pytest.raises(sc.RateLimitError):
        make_client(rec).markets.list()
    assert len(rec.requests) == 1
    assert sleeps == []


class _BrokenBody(httpx.SyncByteStream, httpx.AsyncByteStream):
    """A response whose headers arrive and whose body then fails mid-read."""

    def __iter__(self) -> Iterator[bytes]:
        yield b'{"partial'
        raise httpx.ReadError("connection reset while reading the body")

    async def __aiter__(self) -> AsyncIterator[bytes]:
        yield b'{"partial'
        raise httpx.ReadError("connection reset while reading the body")


def _broken_response() -> httpx.Response:
    return httpx.Response(200, headers={"x-credits-charged": "5"}, stream=_BrokenBody())


def test_failure_while_reading_the_body_is_not_retried(sleeps: List[float]) -> None:
    """Headers (and the credit charge) already arrived, so retrying could be charged twice."""
    rec = Recorder(_broken_response(), ok())
    with pytest.raises(sc.APIConnectionError):
        make_client(rec).markets.list()
    assert len(rec.requests) == 1
    assert sleeps == []


async def test_async_failure_while_reading_the_body_is_not_retried(sleeps: List[float]) -> None:
    rec = Recorder(_broken_response(), ok())
    with pytest.raises(sc.APIConnectionError):
        await make_async_client(rec).markets.list()
    assert len(rec.requests) == 1
