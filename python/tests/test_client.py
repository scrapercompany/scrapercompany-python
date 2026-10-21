from __future__ import annotations

import httpx
import pytest

import scrapercompany as sc
from scrapercompany import __version__

from .conftest import Recorder, make_async_client, make_client, ok


def test_sends_key_and_identifies_itself() -> None:
    rec = Recorder(ok())
    make_client(rec, api_key="sk_abc").markets.list()
    req = rec.requests[0]
    assert req.headers["x-api-key"] == "sk_abc"
    assert req.headers["user-agent"].startswith(f"scrapercompany-python/{__version__} ")
    assert req.headers["accept"] == "application/json"
    assert str(req.url) == "https://api.scrapercompany.com/v1/markets"


def test_reads_key_and_base_url_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCRAPERCOMPANY_API_KEY", "sk_env")
    monkeypatch.setenv("SCRAPERCOMPANY_BASE_URL", "https://staging.example.test/")
    rec = Recorder(ok())
    client = sc.ScraperCompany(http_client=httpx.Client(transport=httpx.MockTransport(rec)))
    client.markets.list()
    assert rec.requests[0].headers["x-api-key"] == "sk_env"
    assert str(rec.requests[0].url) == "https://staging.example.test/v1/markets"


def test_explicit_arguments_beat_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCRAPERCOMPANY_API_KEY", "sk_env")
    client = sc.ScraperCompany(
        "sk_arg", http_client=httpx.Client(transport=httpx.MockTransport(Recorder(ok())))
    )
    assert client.api_key == "sk_arg"


def test_missing_key_is_a_clear_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SCRAPERCOMPANY_API_KEY", raising=False)
    with pytest.raises(sc.MissingAPIKeyError, match="SCRAPERCOMPANY_API_KEY"):
        sc.ScraperCompany()
    with pytest.raises(sc.MissingAPIKeyError):
        sc.AsyncScraperCompany()


def test_repr_never_contains_the_key() -> None:
    client = make_client(Recorder(ok()), api_key="sk_super_secret")
    assert "sk_super_secret" not in repr(client)


def test_default_headers_and_per_call_headers() -> None:
    rec = Recorder(ok())
    client = make_client(rec, default_headers={"X-Team": "revenue"})
    client.request("GET", "/v1/markets", headers={"X-Trace": "t1"})
    h = rec.requests[0].headers
    assert h["x-team"] == "revenue"
    assert h["x-trace"] == "t1"


def test_none_arguments_are_omitted_from_the_body() -> None:
    rec = Recorder(ok())
    make_client(rec).google_hotels.calendar(token="ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ", days=30, market=None)
    import json

    assert json.loads(rec.requests[0].content) == {"token": "ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ", "days": 30}


def test_path_parameters_are_percent_encoded() -> None:
    rec = Recorder(ok())
    make_client(rec).account.get_request("req_a/b c")
    assert rec.requests[0].url.raw_path == b"/v1/requests/req_a%2Fb%20c"


def test_raw_request_escape_hatch() -> None:
    rec = Recorder(ok({"hello": "world"}, headers={"x-credits-charged": "0", "x-credits-remaining": "10"}))
    res = make_client(rec).request("POST", "/v1/new-endpoint", json={"a": 1})
    assert res.data == {"hello": "world"}
    assert (res.credits_charged, res.credits_remaining) == (0, 10)


def test_credit_headers_absent_are_none() -> None:
    res = make_client(Recorder(ok())).markets.list()
    assert res.credits_charged is None
    assert res.credits_remaining is None


def test_owned_http_client_is_closed_but_borrowed_one_is_not() -> None:
    borrowed = httpx.Client(transport=httpx.MockTransport(Recorder(ok())))
    with sc.ScraperCompany("sk_x", http_client=borrowed):
        pass
    assert not borrowed.is_closed

    with sc.ScraperCompany("sk_x") as own:
        http = own._http
    assert http.is_closed


def test_with_options_shares_the_connection_pool() -> None:
    client = make_client(Recorder(ok()))
    child = client.with_options(timeout=5, default_headers={"X-A": "1"})
    assert child._http is client._http
    assert child.timeout == 5
    assert child.max_retries == client.max_retries
    child.close()  # must not close the parent's pool
    assert not client._http.is_closed


async def test_async_context_manager() -> None:
    rec = Recorder(ok())
    async with make_async_client(rec) as client:
        res = await client.markets.list()
    assert res.data == {"ok": True}  # type: ignore[comparison-overlap]


def test_response_is_immutable() -> None:
    res = make_client(Recorder(ok())).markets.list()
    with pytest.raises(AttributeError):
        res.data = {}  # type: ignore[misc,typeddict-item]


def test_absurd_credit_header_values_do_not_crash() -> None:
    headers = {"x-credits-charged": "inf", "x-credits-remaining": "nan"}
    res = make_client(Recorder(ok(headers=headers))).markets.list()
    assert res.credits_charged is None
    assert res.credits_remaining is None
