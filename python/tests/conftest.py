"""Shared fixtures: the spec-derived manifest and a client wired to an in-memory transport."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

import httpx
import pytest

from scrapercompany import AsyncScraperCompany, ScraperCompany

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"

Handler = Callable[[httpx.Request], httpx.Response]


def load_manifest() -> Dict[str, Any]:
    manifest: Dict[str, Any] = json.loads((FIXTURES / "manifest.json").read_text())
    return manifest


def load_response(op: Dict[str, Any]) -> Any:
    return json.loads((FIXTURES / op["response_fixture"]).read_text())


def load_errors() -> Dict[str, Any]:
    responses: Dict[str, Any] = json.loads((FIXTURES / "errors.json").read_text())["responses"]
    return responses


OPERATIONS: List[Dict[str, Any]] = load_manifest()["operations"]


def make_client(handler: Handler, **kwargs: Any) -> ScraperCompany:
    kwargs.setdefault("api_key", "sk_test_key")
    return ScraperCompany(http_client=httpx.Client(transport=httpx.MockTransport(handler)), **kwargs)


def make_async_client(handler: Handler, **kwargs: Any) -> AsyncScraperCompany:
    kwargs.setdefault("api_key", "sk_test_key")
    return AsyncScraperCompany(
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler)), **kwargs
    )


class Recorder:
    """Scripted responses: each call to the handler pops the next item (a Response or an exception)."""

    def __init__(self, *script: Any) -> None:
        self.script = list(script)
        self.requests: List[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        item = self.script.pop(0) if len(self.script) > 1 else self.script[0]
        if isinstance(item, Exception):
            raise item
        assert isinstance(item, httpx.Response)
        return item


@pytest.fixture
def sleeps(monkeypatch: pytest.MonkeyPatch) -> List[float]:
    """Replace the retry sleeps so tests run instantly, recording what would have been slept."""
    recorded: List[float] = []

    def fake(seconds: float) -> None:
        recorded.append(seconds)

    async def afake(seconds: float) -> None:
        recorded.append(seconds)

    monkeypatch.setattr("scrapercompany._client._sleep", fake)
    monkeypatch.setattr("scrapercompany._client._asleep", afake)
    return recorded


def ok(body: Any = None, status: int = 200, headers: Optional[Dict[str, str]] = None) -> httpx.Response:
    return httpx.Response(status, json={"ok": True} if body is None else body, headers=headers or {})
