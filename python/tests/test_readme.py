"""The README's code blocks run against the recorded fixtures, and only call methods that exist."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List

import httpx
import pytest

from .conftest import FIXTURES, OPERATIONS

README = Path(__file__).resolve().parents[1] / "README.md"
BLOCKS: List[str] = re.findall(r"```python\n(.*?)```", README.read_text(), flags=re.S)
BY_ROUTE = {(o["http_method"], o["path"]): o for o in OPERATIONS}


def test_readme_has_python_blocks() -> None:
    assert len(BLOCKS) >= 6


def test_readme_quickstart_is_short_enough_to_be_a_quickstart() -> None:
    quickstart = BLOCKS[0]
    code_lines = [ln for ln in quickstart.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    assert len(code_lines) <= 10


def test_readme_examples_run(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCRAPERCOMPANY_API_KEY", "sk_readme_test")
    real_client, real_async = httpx.Client, httpx.AsyncClient

    def handler(request: httpx.Request) -> httpx.Response:
        op = BY_ROUTE.get((request.method, request.url.path))
        body: Any = json.loads((FIXTURES / op["response_fixture"]).read_text()) if op else {}
        return httpx.Response(
            200,
            json=body,
            headers={"x-credits-charged": str(op["credits"] if op else 0), "x-credits-remaining": "999"},
        )

    def client_factory(*_args: Any, **kwargs: Any) -> httpx.Client:
        return real_client(transport=httpx.MockTransport(handler))

    def async_factory(*_args: Any, **kwargs: Any) -> httpx.AsyncClient:
        return real_async(transport=httpx.MockTransport(handler))

    monkeypatch.setattr(httpx, "Client", client_factory)
    monkeypatch.setattr(httpx, "AsyncClient", async_factory)
    namespace: Dict[str, Any] = {}
    for block in BLOCKS:
        exec(compile(block, "README.md", "exec"), namespace)
    assert namespace["token"]


def test_readme_only_references_real_methods() -> None:
    known = {(o["resource"], o["python_method"]) for o in OPERATIONS}
    text = README.read_text()
    for res, method in re.findall(r"client\.([a-z_]+)\.([a-z_]+)\(", text):
        assert (res, method) in known or res in {"with_options"}, f"README mentions client.{res}.{method}()"
