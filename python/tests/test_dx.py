"""Tests for DX superpowers: credit guardrails, job polling, CSV/JSONL exports, and shims."""

from __future__ import annotations

import json
from typing import List

import httpx
import pytest

import scrapercompany as sc
from scrapercompany import ChargeInfo, CreditLimitExceededError, to_csv, to_jsonl, wait_for_job
from scrapercompany.compat.firecrawl import AsyncFirecrawlApp, FirecrawlApp
from scrapercompany.compat.serpapi import GoogleSearch, get_json

from .conftest import Recorder, make_async_client, make_client, ok

# --------------------------------------------------------------------------------------
# Credit guardrails: on_charge + max_credits
# --------------------------------------------------------------------------------------


def test_on_charge_callback_and_credits_spent() -> None:
    events: List[ChargeInfo] = []
    rec = Recorder(
        ok(
            {"ok": True},
            headers={"x-credits-charged": "5", "x-credits-remaining": "95", "x-request-id": "req_1"},
        ),
        ok({"ok": True}, headers={"x-credits-charged": "0", "x-credits-remaining": "95"}),
        ok(
            {"ok": True},
            headers={"x-credits-charged": "3", "x-credits-remaining": "92", "x-request-id": "req_3"},
        ),
    )
    client = make_client(rec, on_charge=events.append)
    client.google_hotels.calendar(token="tok")
    client.markets.list()
    client.web_scraping.scrape(url="https://example.com")

    assert client.credits_spent == 8
    assert len(events) == 2
    assert events[0].credits_charged == 5
    assert events[0].credits_remaining == 95
    assert events[0].path == "/v1/calendar"
    assert events[0]["creditsCharged"] == 5
    assert events[0]["creditsRemaining"] == 95
    assert events[0]["path"] == "/v1/calendar"
    assert events[1].credits_charged == 3
    assert events[1].total_credits_charged == 8
    assert events[1].path == "/v1/scrape"


async def test_async_on_charge_supports_async_callback() -> None:
    seen: List[int] = []

    async def on_charge(info: ChargeInfo) -> None:
        seen.append(info.credits_charged)

    rec = Recorder(ok({"ok": True}, headers={"x-credits-charged": "7", "x-credits-remaining": "93"}))
    async with make_async_client(rec, on_charge=on_charge) as client:
        await client.google_search.search(q="test")
        assert client.credits_spent == 7
    assert seen == [7]


def test_client_max_credits_blocks_preflight_and_postflight() -> None:
    rec = Recorder(
        ok({"ok": 1}, headers={"x-credits-charged": "6", "x-credits-remaining": "94"}),
        ok({"ok": 2}, headers={"x-credits-charged": "4", "x-credits-remaining": "90"}),
        ok({"ok": 3}, headers={"x-credits-charged": "1", "x-credits-remaining": "89"}),
    )
    client = make_client(rec, max_credits=10)
    client.request("POST", "/v1/scrape", json={"url": "https://a.test"})
    client.request("POST", "/v1/scrape", json={"url": "https://b.test"})
    assert client.credits_spent == 10
    assert len(rec.requests) == 2

    # Pre-flight block: must NOT hit network once budget is spent.
    with pytest.raises(CreditLimitExceededError) as exc_info:
        client.request("POST", "/v1/scrape", json={"url": "https://c.test"})
    assert len(rec.requests) == 2
    assert exc_info.value.total_credits_charged == 10
    assert exc_info.value.max_credits == 10


def test_per_call_max_credits_raises_when_exceeded() -> None:
    rec = Recorder(ok({"data": 1}, headers={"x-credits-charged": "12", "x-credits-remaining": "88"}))
    client = make_client(rec)
    with pytest.raises(CreditLimitExceededError) as exc_info:
        client.request("POST", "/v1/scrape", json={"url": "https://a.test"}, max_credits=5)
    assert exc_info.value.credits_charged == 12
    assert exc_info.value.max_credits == 5
    assert exc_info.value.response is not None
    assert exc_info.value.response.data == {"data": 1}


def test_with_options_inherits_guardrails() -> None:
    events: List[ChargeInfo] = []
    rec = Recorder(ok({}, headers={"x-credits-charged": "2", "x-credits-remaining": "98"}))
    parent = make_client(rec, on_charge=events.append, max_credits=20)
    child = parent.with_options(timeout=5)
    assert child.max_credits == 20
    assert child.on_charge is parent.on_charge
    child.request("POST", "/v1/scrape", json={"url": "https://example.com"})
    assert len(events) == 1


# --------------------------------------------------------------------------------------
# Async job polling helper: wait_for_job
# --------------------------------------------------------------------------------------


def test_wait_for_job_polls_with_backoff_until_terminal(monkeypatch: pytest.MonkeyPatch) -> None:
    delays: List[float] = []
    monkeypatch.setattr("scrapercompany._jobs._sleep", delays.append)

    rec = Recorder(
        ok({"job_id": "asyncjob_1", "status": "queued"}),
        ok({"job_id": "asyncjob_1", "status": "running"}),
        ok({"job_id": "asyncjob_1", "status": "succeeded", "items": [{"ok": True}]}),
    )
    client = make_client(rec)
    polls: List[str] = []
    res = client.wait_for_job(
        {"job_id": "asyncjob_1", "poll_url": "/v1/async/jobs/asyncjob_1"},
        interval=0.5,
        backoff_factor=2.0,
        max_interval=1.5,
        on_poll=lambda r, _n: polls.append(r.data["status"]),
    )
    assert res.data["status"] == "succeeded"
    assert polls == ["queued", "running", "succeeded"]
    assert delays == [0.5, 1.0]
    assert all(r.url.path == "/v1/async/jobs/asyncjob_1" for r in rec.requests)


def test_wait_for_job_infers_calendar_path() -> None:
    rec = Recorder(ok({"job_id": "refreshjob_abc", "status": "succeeded"}))
    client = make_client(rec)
    res = wait_for_job(client, "refreshjob_abc")
    assert res.data["status"] == "succeeded"
    assert rec.requests[0].url.path == "/v1/jobs/refreshjob_abc"


async def test_async_wait_for_job_times_out(monkeypatch: pytest.MonkeyPatch) -> None:
    now = [0.0]

    async def fake_sleep(s: float) -> None:
        now[0] += s

    monkeypatch.setattr("scrapercompany._jobs._asleep", fake_sleep)
    monkeypatch.setattr("scrapercompany._jobs.time.monotonic", lambda: now[0])

    rec = Recorder(ok({"job_id": "asyncjob_slow", "status": "running"}))
    async with make_async_client(rec) as client:
        with pytest.raises(sc.APITimeoutError, match="timed out"):
            await client.wait_for_job("asyncjob_slow", interval=1.0, timeout=2.5)


# --------------------------------------------------------------------------------------
# Data export helpers: to_csv & to_jsonl
# --------------------------------------------------------------------------------------


def test_to_csv_and_to_jsonl() -> None:
    rows: list[dict[str, object]] = [
        {"title": 'Hello, "World"', "price": 12.5, "tags": ["a", "b"]},
        {"title": "Second", "price": None, "extra": True},
    ]
    csv_out = to_csv(rows)
    lines = csv_out.splitlines()
    assert lines[0] == "title,price,tags,extra"
    assert lines[1] == '"Hello, ""World""",12.5,"[""a"",""b""]",'
    assert lines[2] == "Second,,,true"

    assert to_csv([]) == ""
    assert to_csv(rows, columns=["title", "price"]).splitlines()[0] == "title,price"

    jsonl_out = to_jsonl(rows)
    parsed = [json.loads(line) for line in jsonl_out.strip().splitlines()]
    assert parsed == rows
    assert to_jsonl([]) == ""


# --------------------------------------------------------------------------------------
# Drop-in shims: SerpApi & Firecrawl
# --------------------------------------------------------------------------------------


def test_serpapi_shim_google_and_engine_routing() -> None:
    rec = Recorder(
        ok({"organic_results": [{"title": "Example", "link": "https://example.com"}]}),
        ok({"news_results": [{"title": "Headline"}]}),
    )
    client = make_client(rec)
    search = GoogleSearch(
        {"q": "coffee", "gl": "us", "start": 20, "num": 10, "api_key": "sk_ignored_when_client_passed"},
        client=client,
    )
    out = search.get_dict()
    assert out["organic_results"][0]["title"] == "Example"
    assert rec.requests[0].url.path == "/v1/google/search"
    body = json.loads(rec.requests[0].content)
    assert body == {"q": "coffee", "gl": "us", "num": 10, "page": 3}
    assert "api_key" not in body and "engine" not in body

    news = get_json({"engine": "google_news", "q": "ai", "topic_token": "tech"}, client=client)
    assert news["news_results"][0]["title"] == "Headline"
    assert rec.requests[1].url.path == "/v1/news"
    assert json.loads(rec.requests[1].content) == {"q": "ai", "topic": "tech"}


def test_serpapi_shim_rejects_unknown_engine() -> None:
    client = make_client(Recorder(ok()))
    with pytest.raises(ValueError, match="Unsupported SerpApi engine"):
        GoogleSearch({"engine": "nonexistent_engine", "q": "x"}, client=client).get_dict()


def test_firecrawl_shim_markdown_and_html() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        fmt = body["format"]
        content = "# Hello" if fmt == "markdown" else "<h1>Hello</h1>"
        return ok(
            {
                "url": body["url"],
                "final_url": body["url"],
                "status_code": 200,
                "content_type": "text/html",
                "format": fmt,
                "content": content,
                "meta": {"elapsed_s": 0.2},
            }
        )

    rec = Recorder()

    def wrapped(req: httpx.Request) -> httpx.Response:
        rec.requests.append(req)
        return handler(req)

    app = FirecrawlApp(client=make_client(wrapped))
    doc = app.scrape_url("https://example.com", params={"formats": ["markdown", "html"], "waitFor": 500})
    assert doc["success"] is True
    assert doc["markdown"] == "# Hello"
    assert doc["html"] == "<h1>Hello</h1>"
    assert doc["metadata"]["statusCode"] == 200
    assert doc["metadata"]["sourceURL"] == "https://example.com"
    assert len(rec.requests) == 2
    first_body = json.loads(rec.requests[0].content)
    assert first_body["format"] == "markdown"
    assert first_body["wait_ms"] == 500
    assert first_body["render"] is True


async def test_async_firecrawl_shim() -> None:
    rec = Recorder(
        ok(
            {
                "url": "https://example.com",
                "final_url": "https://example.com",
                "status_code": 200,
                "content_type": "text/html",
                "format": "markdown",
                "content": "# Async",
                "meta": {},
            }
        )
    )
    app = AsyncFirecrawlApp(client=make_async_client(rec))
    doc = await app.scrape_url("https://example.com")
    assert doc["success"] is True
    assert doc["markdown"] == "# Async"
    assert rec.requests[0].url.path == "/v1/scrape"
