"""The narrow interface the generated resource classes need from a client."""

from __future__ import annotations

from typing import Any, Mapping, Optional, Protocol

from ._response import ApiResponse


class SyncTransport(Protocol):
    def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        idempotency_key: Optional[str] = None,
    ) -> ApiResponse[Any]: ...


class AsyncTransport(Protocol):
    async def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        idempotency_key: Optional[str] = None,
    ) -> ApiResponse[Any]: ...
