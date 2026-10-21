from __future__ import annotations

from typing import Any, Dict, Type

import httpx
import pytest

import scrapercompany as sc

from .conftest import Recorder, load_errors, make_async_client, make_client

# status -> (exception class, fixture name in fixtures/errors.json). The bodies are the spec's examples.
CASES = [
    (400, sc.BadRequestError, "BadRequest"),
    (401, sc.AuthenticationError, "Unauthorized"),
    (402, sc.InsufficientCreditsError, "InsufficientCredits"),
    (404, sc.NotFoundError, "NotFound"),
    (409, sc.ConflictError, "Conflict"),
    (422, sc.ValidationError, "ValidationError"),
    (429, sc.RateLimitError, "RateLimited"),
    (502, sc.UpstreamError, "UpstreamError"),
    (503, sc.ServiceUnavailableError, "ServiceUnavailable"),
]


@pytest.mark.parametrize(("status", "cls", "fixture"), CASES)
def test_status_maps_to_typed_error(status: int, cls: Type[sc.APIStatusError], fixture: str) -> None:
    body = load_errors()[fixture]["body"]
    rec = Recorder(httpx.Response(status, json=body, headers={"x-request-id": "req_abc"}))
    client = make_client(rec, max_retries=0)
    with pytest.raises(cls) as info:
        client.markets.list()
    err = info.value
    assert isinstance(err, sc.APIStatusError)
    assert isinstance(err, sc.ScraperCompanyError)
    assert err.status_code == status
    assert err.body == body
    assert err.detail == body["detail"]
    assert err.request_id == "req_abc"
    assert "req_abc" in str(err)
    assert str(status) in str(err)


@pytest.mark.parametrize(("status", "cls", "fixture"), CASES)
async def test_status_maps_to_typed_error_async(
    status: int, cls: Type[sc.APIStatusError], fixture: str
) -> None:
    body = load_errors()[fixture]["body"]
    client = make_async_client(Recorder(httpx.Response(status, json=body)), max_retries=0)
    with pytest.raises(cls):
        await client.markets.list()


def test_validation_error_exposes_problem_list() -> None:
    body: Dict[str, Any] = load_errors()["ValidationError"]["body"]
    client = make_client(Recorder(httpx.Response(422, json=body)), max_retries=0)
    with pytest.raises(sc.ValidationError) as info:
        client.google_hotels.calendar(token="x")
    err = info.value
    assert err.errors == body["detail"]
    assert "body.token: Field required" in str(err)


def test_string_detail_on_422_has_no_problem_list() -> None:
    client = make_client(Recorder(httpx.Response(422, json={"detail": "unsupported engine"})), max_retries=0)
    with pytest.raises(sc.ValidationError) as info:
        client.markets.list()
    assert info.value.errors == []
    assert "unsupported engine" in str(info.value)


def test_unlisted_statuses_still_raise_typed_errors() -> None:
    client = make_client(Recorder(httpx.Response(500, text="boom")), max_retries=0)
    with pytest.raises(sc.InternalServerError) as info:
        client.markets.list()
    assert info.value.body == "boom"
    assert info.value.status_code == 500

    client = make_client(Recorder(httpx.Response(418, json={"detail": "teapot"})), max_retries=0)
    with pytest.raises(sc.APIStatusError) as info2:
        client.markets.list()
    assert type(info2.value) is sc.APIStatusError


def test_non_json_success_body_is_an_error() -> None:
    client = make_client(Recorder(httpx.Response(200, text="<html>gateway page</html>")), max_retries=0)
    with pytest.raises(sc.InvalidResponseError) as info:
        client.markets.list()
    assert "gateway page" in info.value.body


def test_hierarchy() -> None:
    assert issubclass(sc.APITimeoutError, sc.APIConnectionError)
    assert issubclass(sc.APIConnectionError, sc.ScraperCompanyError)
    assert issubclass(sc.RateLimitError, sc.APIStatusError)
    assert not issubclass(sc.APIConnectionError, sc.APIStatusError)


def test_errors_survive_pickling() -> None:
    """Needed for worker pools (multiprocessing, Celery) that ship exceptions between processes."""
    import pickle

    body = {"detail": [{"loc": ["body", "token"], "msg": "Field required", "type": "missing"}]}
    rec = Recorder(httpx.Response(422, json=body, headers={"x-request-id": "req_p"}))
    with pytest.raises(sc.ValidationError) as info:
        make_client(rec, max_retries=0).markets.list()
    clone = pickle.loads(pickle.dumps(info.value))
    assert type(clone) is sc.ValidationError
    assert (clone.status_code, clone.request_id, clone.detail) == (422, "req_p", body["detail"])
    assert clone.errors == body["detail"]
    assert str(clone) == str(info.value)

    invalid = sc.InvalidResponseError("bad json", status_code=200, request_id="req_q", body="<html>")
    assert pickle.loads(pickle.dumps(invalid)).body == "<html>"


def test_null_loc_in_a_validation_item_does_not_mask_the_error() -> None:
    body = {"detail": [{"loc": None, "msg": "bad", "type": "x"}]}
    client = make_client(Recorder(httpx.Response(422, json=body)), max_retries=0)
    with pytest.raises(sc.ValidationError, match="bad"):
        client.markets.list()
