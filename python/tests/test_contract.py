"""Every API operation, called through the SDK against a recorded response.

The fixtures come from the OpenAPI spec's own request and response examples (see
``tools/generate.py``), so this checks that each generated method hits the right verb and path,
serialises its arguments the way the spec describes, and returns what the API returned along with
the credit headers. No network, no real keys.
"""

from __future__ import annotations

import json
from typing import Any, Dict

import httpx
import pytest

from .conftest import FIXTURES, OPERATIONS, make_async_client, make_client

REMAINING = 4242


def expected_query(params: Dict[str, Any]) -> Dict[str, str]:
    return {k: (str(v).lower() if isinstance(v, bool) else str(v)) for k, v in params.items()}


def build(op: Dict[str, Any]) -> Any:
    body = json.loads((FIXTURES / op["response_fixture"]).read_text())
    seen: Dict[str, httpx.Request] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["request"] = request
        return httpx.Response(
            op["status"],
            json=body,
            headers={
                "x-credits-charged": str(op["credits"]),
                "x-credits-remaining": str(REMAINING),
                "x-request-id": "req_contract",
            },
        )

    return body, seen, handler


def check(op: Dict[str, Any], body: Any, seen: Dict[str, httpx.Request], res: Any) -> None:
    request = seen["request"]
    assert request.method == op["http_method"]
    assert request.url.path == op["path"]
    assert request.headers["x-api-key"] == "sk_test_key"
    if op["expect_body"] is not None:
        assert json.loads(request.content) == op["expect_body"]
        assert request.headers["content-type"] == "application/json"
    else:
        assert request.content == b""
        assert dict(request.url.params) == expected_query(op["expect_query"] or {})
    if op["auto_idempotency"]:
        assert request.headers["idempotency-key"]
    assert res.data == body
    assert res.status_code == op["status"]
    assert res.credits_charged == op["credits"]
    assert res.credits_remaining == REMAINING
    assert res.request_id == "req_contract"
    assert res.attempts == 1


@pytest.mark.parametrize("op", OPERATIONS, ids=lambda o: o["operation_id"])
def test_sync_operation(op: Dict[str, Any]) -> None:
    body, seen, handler = build(op)
    client = make_client(handler)
    method = getattr(getattr(client, op["resource"]), op["python_method"])
    res = method(*op["call"]["path"], **op["call"]["params"])
    check(op, body, seen, res)


@pytest.mark.parametrize("op", OPERATIONS, ids=lambda o: o["operation_id"])
async def test_async_operation(op: Dict[str, Any]) -> None:
    body, seen, handler = build(op)
    client = make_async_client(handler)
    method = getattr(getattr(client, op["resource"]), op["python_method"])
    res = await method(*op["call"]["path"], **op["call"]["params"])
    check(op, body, seen, res)


def test_every_spec_operation_is_covered() -> None:
    spec = json.loads((FIXTURES.parent / "spec" / "openapi.json").read_text())
    spec_ids = {
        o["operationId"]
        for item in spec["paths"].values()
        for verb, o in item.items()
        if verb in ("get", "post", "put", "patch", "delete")
    }
    assert {o["operation_id"] for o in OPERATIONS} == spec_ids
