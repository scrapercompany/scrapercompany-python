"""The value every client method returns."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Mapping, Optional, TypeVar

T_co = TypeVar("T_co", covariant=True)


@dataclass(frozen=True)
class ApiResponse(Generic[T_co]):
    """A successful API response: the parsed JSON plus what the API said about the call.

    ``data`` is the JSON body (a ``dict``; see :mod:`scrapercompany.types` for its shape).
    ``credits_charged`` and ``credits_remaining`` come from the ``x-credits-charged`` and
    ``x-credits-remaining`` response headers and are ``None`` when the API did not send them
    (for example when the key is not linked to a billing account).
    """

    data: T_co
    status_code: int
    headers: Mapping[str, str]
    request_id: Optional[str]
    credits_charged: Optional[int]
    credits_remaining: Optional[int]
    attempts: int = 1
    """How many HTTP attempts this call took (1 = no retries)."""
