"""Retry policy shared by the sync and async clients."""

from __future__ import annotations

import math
import random
from email.utils import parsedate_to_datetime
from typing import Mapping, Optional

# Statuses worth retrying. 429 = rate/concurrency limit; 502/503 = upstream or dependency trouble (the two
# 5xx the API documents); 500/504 = what a gateway in front of it can return. Failed calls are free, so a
# retry costs nothing. Other 4xx are problems with the request and would fail the same way again.
RETRY_STATUSES = frozenset({429, 500, 502, 503, 504})

INITIAL_DELAY = 0.5
MAX_DELAY = 30.0
MAX_RETRY_AFTER = 60.0


def parse_retry_after(headers: Mapping[str, str]) -> Optional[float]:
    """Seconds from a ``Retry-After`` header (the API does not send one today, but a gateway might)."""
    raw = headers.get("retry-after")
    if not raw:
        return None
    try:
        seconds = float(raw)
        return max(0.0, seconds) if math.isfinite(seconds) else None
    except ValueError:
        pass
    try:
        from datetime import datetime, timezone

        when = parsedate_to_datetime(raw)
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())
    except (TypeError, ValueError):
        return None


def backoff_delay(attempts_made: int) -> float:
    """Seconds to wait before the next attempt, given how many attempts have been made so far."""
    base = min(INITIAL_DELAY * (2.0 ** (attempts_made - 1)), MAX_DELAY)
    return base * (1 - 0.25 * random.random())  # 75-100%: spreads out clients that failed together


def retry_delay(attempts_made: int, retry_after: Optional[float] = None) -> Optional[float]:
    """How long to wait before retrying, or ``None`` to stop retrying.

    A server-provided ``Retry-After`` wins. If it asks for longer than we are willing to wait
    (``MAX_RETRY_AFTER``), retrying after a short backoff would just burn the remaining attempts
    against a server that said "not yet", so we give up and surface the error instead.
    """
    if retry_after is not None:
        return retry_after if retry_after <= MAX_RETRY_AFTER else None
    return backoff_delay(attempts_made)
