"""Small helpers shared by the generated resource classes."""

from __future__ import annotations

import uuid
from typing import Any, Dict, Mapping
from urllib.parse import quote


def _drop_none(values: Mapping[str, Any]) -> Dict[str, Any]:
    """Omit parameters the caller did not set so the API applies its own defaults."""
    return {k: v for k, v in values.items() if v is not None}


def _quote(value: Any) -> str:
    """Percent-encode one path segment."""
    return quote(str(value), safe="")


def _new_idempotency_key() -> str:
    return uuid.uuid4().hex
