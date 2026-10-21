"""Official Python client for the ScraperCompany API (https://scrapercompany.com).

Hotel rates (Google Hotels, Booking.com, Expedia, Hotels.com, Agoda, Tripadvisor, Airbnb, Vrbo,
hotels' own booking engines), Google Flights and more, as typed JSON.

>>> from scrapercompany import ScraperCompany
>>> client = ScraperCompany()  # reads SCRAPERCOMPANY_API_KEY
>>> res = client.google_hotels.calendar(token="ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ", days=30)
>>> res.data["rates"][0]["rate"], res.credits_charged

ScraperCompany is an independent company and is not affiliated with Google, Booking.com, Expedia
or the other sites whose public data its API returns.
"""

from . import types
from ._client import DEFAULT_BASE_URL, AsyncScraperCompany, ScraperCompany
from ._errors import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    ConflictError,
    InsufficientCreditsError,
    InternalServerError,
    InvalidResponseError,
    MissingAPIKeyError,
    NotFoundError,
    RateLimitError,
    ScraperCompanyError,
    ServiceUnavailableError,
    UpstreamError,
    ValidationError,
)
from ._response import ApiResponse
from ._version import __version__

__all__ = [
    "DEFAULT_BASE_URL",
    "APIConnectionError",
    "APIStatusError",
    "APITimeoutError",
    "ApiResponse",
    "AsyncScraperCompany",
    "AuthenticationError",
    "BadRequestError",
    "ConflictError",
    "InsufficientCreditsError",
    "InternalServerError",
    "InvalidResponseError",
    "MissingAPIKeyError",
    "NotFoundError",
    "RateLimitError",
    "ScraperCompany",
    "ScraperCompanyError",
    "ServiceUnavailableError",
    "UpstreamError",
    "ValidationError",
    "__version__",
    "types",
]
