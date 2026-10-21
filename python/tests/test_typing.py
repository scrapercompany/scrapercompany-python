"""Static typing checks: mypy (strict, with warn_unused_ignores) is the test; nothing here runs.

If an ``# type: ignore`` below becomes unused the API surface got looser than intended; if a valid
call stops type-checking, it got stricter.
"""

from __future__ import annotations

from typing import List, Optional

from scrapercompany import ApiResponse, ScraperCompany
from scrapercompany.types import CalendarJobItem, CalendarResponse


def _typing_examples(client: ScraperCompany) -> None:
    client.google_hotels.calendar(days=30)  # type: ignore[call-arg]  # token is required
    client.google_hotels.calendar("x")  # type: ignore[call-arg]  # parameters are keyword-only
    client.google_hotels.calendar(token="x", nights=3)  # type: ignore[call-arg]  # unknown parameter
    client.google_hotels.calendar(token="x", days="90")  # type: ignore[arg-type]  # days is an int

    # Enum parameters document their values but accept any string, so new markets work before an upgrade.
    client.google_hotels.calendar(token="x", market="IN", currency="USD", basis="cheapest")

    res: ApiResponse[CalendarResponse] = client.google_hotels.calendar(token="x")
    first: float = res.data["rates"][0]["rate"]
    charged: Optional[int] = res.credits_charged
    request_id: Optional[str] = res.request_id
    items: List[CalendarJobItem] = [{"token": "x", "days": 30}]
    client.calendar_jobs.submit(items=items)
    client.account.get_request("req_1")
    client.account.list_requests(limit=5)
    del first, charged, request_id
