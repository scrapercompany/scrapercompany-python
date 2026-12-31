"""Official Python client for the ScraperCompany API (https://scrapercompany.com).

598+ structured data endpoints: web scraping, Google Search/Maps/Trends/Hotels/Flights,
OTAs (Booking.com, Expedia, Hotels.com, Agoda, Tripadvisor, Airbnb, Vrbo), e-commerce
(Amazon, Walmart, Shopify), real estate (Zillow, Redfin), social media, jobs, finance,
company registries, datasets and async jobs, as typed JSON.

>>> from scrapercompany import ScraperCompany
>>> client = ScraperCompany()  # reads SCRAPERCOMPANY_API_KEY
>>> res = client.google_hotels.calendar(token="ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ", days=30)
>>> res.data["rates"][0]["rate"], res.credits_charged

ScraperCompany is an independent company and is not affiliated with Google, Booking.com, Expedia
or the other sites whose public data its API returns.
"""

from . import types
from ._client import DEFAULT_BASE_URL, AsyncScraperCompany, ChargeInfo, ScraperCompany
from ._errors import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    ConflictError,
    CreditLimitExceededError,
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
from ._export import to_csv, to_jsonl
from ._jobs import TERMINAL_JOB_STATUSES, async_wait_for_job, wait_for_job
from ._response import ApiResponse
from ._version import __version__

__all__ = [
    "DEFAULT_BASE_URL",
    "TERMINAL_JOB_STATUSES",
    "APIConnectionError",
    "APIStatusError",
    "APITimeoutError",
    "ApiResponse",
    "AsyncScraperCompany",
    "AuthenticationError",
    "BadRequestError",
    "ChargeInfo",
    "ConflictError",
    "CreditLimitExceededError",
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
    "async_wait_for_job",
    "to_csv",
    "to_jsonl",
    "types",
    "wait_for_job",
]
