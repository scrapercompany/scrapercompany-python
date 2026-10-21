# scrapercompany: Python client for the ScraperCompany hotel and travel data API

`scrapercompany` is the official Python client for the [ScraperCompany API](https://scrapercompany.com). One API key returns live hotel rates from [Google Hotels](https://scrapercompany.com/google-hotels-api), [Booking.com](https://scrapercompany.com/booking-com-api), [Expedia](https://scrapercompany.com/expedia-api), [Hotels.com](https://scrapercompany.com/hotels-com-api), [Agoda](https://scrapercompany.com/agoda-api), [Tripadvisor](https://scrapercompany.com/tripadvisor-api), [Airbnb](https://scrapercompany.com/airbnb-api) and [Vrbo](https://scrapercompany.com/vrbo-api), [Google Flights](https://scrapercompany.com/google-flights-api) itineraries, [guest reviews](https://scrapercompany.com/hotel-reviews-api) and hotels' own [direct booking-engine rates](https://scrapercompany.com/hotel-direct-rates-api), as JSON. The same key also reaches Google Search, Maps and Trends, jobs, e-commerce, YouTube and app-store data.

- **Sync and async** clients with the same methods (`ScraperCompany`, `AsyncScraperCompany`).
- **Typed**: every method has keyword-only, documented parameters, and responses are `TypedDict` models generated from the [OpenAPI spec](https://scrapercompany.com/openapi.json). Ships `py.typed`.
- **Credits on every response**: `res.credits_charged` and `res.credits_remaining`.
- **Typed errors** per HTTP status, with the API's `detail` and the `x-request-id` to quote to support.
- **Automatic retries** with exponential backoff on 429, 5xx (500, 502, 503, 504) and connection failures. Failed API calls (4xx and 5xx) are free, so retrying one costs no credits.
- One runtime dependency: [`httpx`](https://www.python-httpx.org/).

## Install

```bash
pip install scrapercompany
```

Python 3.9 or newer. Create an API key as described in the [authentication docs](https://scrapercompany.com/docs/authentication) (sign up at [scrapercompany.com](https://scrapercompany.com)) and export it:

```bash
export SCRAPERCOMPANY_API_KEY="sk_your_key"
```

## Quickstart

<!-- example:quickstart -->
```python
from scrapercompany import ScraperCompany

client = ScraperCompany()  # reads SCRAPERCOMPANY_API_KEY

match = client.google_hotels.find_property(name="Hilton Chicago", city="Chicago")
token = match.data["matches"][0]["token"]

calendar = client.google_hotels.calendar(token=token, days=90)
for night in calendar.data["rates"][:3]:
    print(night["stay_date"], night["rate"], night["currency"])
print(f"charged {calendar.credits_charged}, {calendar.credits_remaining} credits left")
```

`find_property` turns a hotel name into a Google property token; `calendar` prices up to 330 nights in one call (credit costs per method are in the tables below and on the [pricing page](https://scrapercompany.com/pricing)). Every method returns an `ApiResponse`: `.data` is the parsed JSON, next to `.credits_charged`, `.credits_remaining`, `.request_id`, `.status_code`, `.headers` and `.attempts`.

## More examples

**Rates from one OTA, then every room and rate plan** ([Booking.com API](https://scrapercompany.com/booking-com-api))

```python
found = client.booking.search(name="Moxy Boston Downtown", city="Boston")
rooms = client.booking.rooms(pagename="moxy-boston-downtown", check_in="2027-02-06", nights=1, country="us")
```

**Google Flights** ([Google Flights API](https://scrapercompany.com/google-flights-api))

```python
flights = client.google_flights.search(
    departure="JFK", arrival="LAX", departure_date="2027-01-05", return_date="2027-01-10"
)
print(flights.data["cheapest_price"], flights.data["itinerary_count"])
```

**Guest reviews** ([Hotel Reviews API](https://scrapercompany.com/hotel-reviews-api)): one method per source, same shape.

```python
reviews = client.google_hotels.reviews(property_token=token, pages=1)
```

**Price many hotels at once** with a batch job (up to 50 properties; poll with `calendar_jobs.get` or pass a `callback_url`). The SDK generates the required `Idempotency-Key` for you and reuses it across retries.

```python
job = client.calendar_jobs.submit(items=[{"token": token, "days": 90}])
```

**Async**

```python
import asyncio
from scrapercompany import AsyncScraperCompany


async def main() -> None:
    async with AsyncScraperCompany() as client:
        res = await client.google_hotels.calendar(token="ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ", days=30)
        print(res.credits_remaining)


asyncio.run(main())
```

## Methods

Every endpoint of the [API reference](https://scrapercompany.com/docs/reference) is a method, grouped by source: `client.<source>.<method>(...)`. The Page column links to the scrapercompany.com page for that API; each method's docstring links to its reference page.

<!-- BEGIN:methods -->
<!-- AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand. -->

Credits are per successful call; failed calls (4xx/5xx) and empty result pages are free. `+` means the cost grows with options (see the reference page).

#### Hotels, rentals and flights

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.google_hotels.find_property()` | `POST /v1/search` | 2 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.calendar()` | `POST /v1/calendar` | 8+ | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.stay()` | `POST /v1/stay` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.offers()` | `POST /v1/offers` | 10 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.rooms()` | `POST /v1/rooms` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.search()` | `POST /v1/hotels/search` | 4 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.serp_search()` | `POST /v1/serp/google_hotels` | 4 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.property_details()` | `POST /v1/hotels/property` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.resolve()` | `POST /v1/hotels/resolve` | 12 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.reviews()` | `POST /v1/hotels/reviews` | 2+ | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.google_hotels.serp_property()` | `POST /v1/serp/google_hotels_property` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.serp_calendar()` | `POST /v1/serp/google_hotels_calendar` | 8 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_flights.search()` | `POST /v1/serp/google_flights` | 4 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.return_flights()` | `POST /v1/serp/google_flights_return` | 4 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.booking_options()` | `POST /v1/serp/google_flights_booking` | 5 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.locations()` | `POST /v1/serp/google_flights_location_search` | 2 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.calendar()` | `POST /v1/serp/google_flights_calendar` | 6 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.booking.search()` | `POST /v1/ota/booking/search` | 4 | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.booking.calendar()` | `POST /v1/ota/booking` | 12 | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.booking.reviews()` | `POST /v1/ota/booking/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.booking.rooms()` | `POST /v1/ota/booking/rooms` | 12 | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.expedia.search()` | `POST /v1/ota/expedia/search` | 2 | [/expedia-api](https://scrapercompany.com/expedia-api) |
| `client.expedia.rates()` | `POST /v1/ota/expedia` | 12 | [/expedia-api](https://scrapercompany.com/expedia-api) |
| `client.expedia.reviews()` | `POST /v1/ota/expedia/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.hotels_com.search()` | `POST /v1/ota/hotels/search` | 2 | [/hotels-com-api](https://scrapercompany.com/hotels-com-api) |
| `client.hotels_com.price()` | `POST /v1/ota/hotels` | 12 | [/hotels-com-api](https://scrapercompany.com/hotels-com-api) |
| `client.hotels_com.reviews()` | `POST /v1/ota/hotels/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.hotels_com.rooms()` | `POST /v1/ota/hotels/rooms` | 12 | [/hotels-com-api](https://scrapercompany.com/hotels-com-api) |
| `client.agoda.search()` | `POST /v1/ota/agoda/search` | 2 | [/agoda-api](https://scrapercompany.com/agoda-api) |
| `client.agoda.rooms()` | `POST /v1/ota/agoda` | 12 | [/agoda-api](https://scrapercompany.com/agoda-api) |
| `client.tripadvisor.search()` | `POST /v1/ota/tripadvisor/search` | 2 | [/tripadvisor-api](https://scrapercompany.com/tripadvisor-api) |
| `client.tripadvisor.prices()` | `POST /v1/ota/tripadvisor` | 12 | [/tripadvisor-api](https://scrapercompany.com/tripadvisor-api) |
| `client.tripadvisor.reviews()` | `POST /v1/ota/tripadvisor/reviews` | 1 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.tripadvisor.details()` | `POST /v1/ota/tripadvisor/details` | 2 | [/tripadvisor-api](https://scrapercompany.com/tripadvisor-api) |
| `client.hostelworld.rooms()` | `POST /v1/ota/hostelworld` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.airbnb.search()` | `POST /v1/serp/airbnb` | 12 | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.airbnb.search_get()` | `GET /api/v1/search` | 12 | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.airbnb.calendar()` | `POST /v1/airbnb/calendar` | 12+ | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.airbnb.availability_calendar()` | `POST /v1/serp/airbnb_property_availability_calendar` | 12+ | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.vrbo.search()` | `POST /v1/ota/vrbo/search` | 2 | [/vrbo-api](https://scrapercompany.com/vrbo-api) |
| `client.vrbo.quote()` | `POST /v1/ota/vrbo` | 12 | [/vrbo-api](https://scrapercompany.com/vrbo-api) |
| `client.vrbo.calendar()` | `POST /v1/ota/vrbo/calendar` | 3 | [/vrbo-api](https://scrapercompany.com/vrbo-api) |
| `client.official.engines()` | `GET /v1/official/engines` | free | [/hotel-direct-rates-api](https://scrapercompany.com/hotel-direct-rates-api) |
| `client.official.rates()` | `POST /v1/official` | 4 | [/hotel-direct-rates-api](https://scrapercompany.com/hotel-direct-rates-api) |
| `client.ota.sources()` | `GET /v1/ota/sources` | free | [/use-cases/rate-parity-monitoring](https://scrapercompany.com/use-cases/rate-parity-monitoring) |
| `client.ota.compare()` | `POST /v1/ota/compare` | 30 | [/use-cases/rate-parity-monitoring](https://scrapercompany.com/use-cases/rate-parity-monitoring) |
| `client.calendar_jobs.submit()` | `POST /v1/jobs` | 8+ | [/use-cases/competitor-rate-shopping](https://scrapercompany.com/use-cases/competitor-rate-shopping) |
| `client.calendar_jobs.get()` | `GET /v1/jobs/{job_id}` | free | [/use-cases/competitor-rate-shopping](https://scrapercompany.com/use-cases/competitor-rate-shopping) |

#### Search, maps and trends

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.google_search.news()` | `POST /v1/news` | 2 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.search()` | `POST /v1/google/search` | 4 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.autocomplete()` | `POST /v1/google/autocomplete` | 2 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.images()` | `POST /v1/google/images` | 3 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.videos()` | `POST /v1/google/videos` | 3 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.bing.search()` | `POST /v1/bing/search` | 2 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.google_maps.search()` | `POST /v1/maps/search` | 3 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_maps.detail()` | `POST /v1/maps/detail` | 3 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_trends.interest()` | `POST /v1/trends/interest` | 2 | [/google-trends-api](https://scrapercompany.com/google-trends-api) |
| `client.google_trends.related()` | `POST /v1/trends/related` | 2 | [/google-trends-api](https://scrapercompany.com/google-trends-api) |
| `client.google_shopping.search()` | `POST /v1/shopping/search` | 3 | [/serp-api](https://scrapercompany.com/serp-api) |

#### Jobs

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.google_jobs.search()` | `POST /v1/jobs/search` | 3 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.linkedin.jobs()` | `POST /v1/linkedin/jobs` | 2 | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.linkedin.job()` | `POST /v1/linkedin/job` | 2 | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.indeed.jobs()` | `POST /v1/indeed/jobs` | 2 | [/indeed-api](https://scrapercompany.com/indeed-api) |
| `client.careers.jobs()` | `POST /v1/careers/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.careers.detect()` | `POST /v1/careers/detect` | 1 | [/apis](https://scrapercompany.com/apis) |

#### Retail, apps and video

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.amazon.search()` | `POST /v1/amazon/search` | 2 | [/amazon-api](https://scrapercompany.com/amazon-api) |
| `client.amazon.reviews()` | `POST /v1/amazon/reviews` | 2 | [/amazon-api](https://scrapercompany.com/amazon-api) |
| `client.walmart.search()` | `POST /v1/walmart/search` | 2 | [/walmart-api](https://scrapercompany.com/walmart-api) |
| `client.walmart.reviews()` | `POST /v1/walmart/reviews` | 2 | [/walmart-api](https://scrapercompany.com/walmart-api) |
| `client.google_play.app()` | `POST /v1/google_play/app` | 2 | [/google-play-api](https://scrapercompany.com/google-play-api) |
| `client.google_play.reviews()` | `POST /v1/google_play/reviews` | 2 | [/google-play-api](https://scrapercompany.com/google-play-api) |
| `client.google_play.search()` | `POST /v1/google_play/search` | 2 | [/google-play-api](https://scrapercompany.com/google-play-api) |
| `client.app_store.app()` | `POST /v1/app_store/app` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.app_store.reviews()` | `POST /v1/app_store/reviews` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.app_store.search()` | `POST /v1/app_store/search` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.youtube.search()` | `POST /v1/youtube/search` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.video()` | `POST /v1/youtube/video` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.transcript()` | `POST /v1/youtube/transcript` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.comments()` | `POST /v1/youtube/comments` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.channel()` | `POST /v1/youtube/channel` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.trustpilot.reviews()` | `POST /v1/trustpilot/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.g2.reviews()` | `POST /v1/g2/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.rightmove.search()` | `POST /v1/rightmove/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.domain_au.search()` | `POST /v1/domain/search` | 3 | [/apis](https://scrapercompany.com/apis) |

#### Account and reference data

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.markets.list()` | `GET /v1/markets` | free | [/docs/reference/markets](https://scrapercompany.com/docs/reference/markets) |
| `client.account.usage()` | `GET /v1/usage` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.list_requests()` | `GET /v1/requests` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.get_request()` | `GET /v1/requests/{request_id}` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.billing()` | `GET /v1/billing` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.billing_ledger()` | `GET /v1/billing/ledger` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.billing_plans()` | `GET /v1/billing/plans` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.stored_rates.list()` | `GET /v1/rates/stored` | free | [/docs/reference/stored-rates](https://scrapercompany.com/docs/reference/stored-rates) |
| `client.stored_rates.status()` | `GET /v1/storage/status` | free | [/docs/reference/stored-rates](https://scrapercompany.com/docs/reference/stored-rates) |
<!-- END:methods -->

For an endpoint the SDK does not wrap yet, use the escape hatch, which keeps auth, retries, errors and credit reporting: `client.request("POST", "/v1/some/endpoint", json={...})`.

## Errors

```python
import scrapercompany as sc

try:
    client.google_hotels.calendar(token=token, days=500)
except sc.ValidationError as err:  # 422
    print(err.errors)  # [{"loc": ["body", "days"], "msg": ..., "type": ...}]
except sc.RateLimitError as err:  # 429, after retries were exhausted
    print(err.request_id)
except sc.APIStatusError as err:  # any other HTTP error
    print(err.status_code, err.detail, err.request_id)
except sc.APIConnectionError:  # no response at all (APITimeoutError is a subclass)
    ...
```

| Exception | When |
|---|---|
| `BadRequestError` | 400: well-formed but unusable parameters |
| `AuthenticationError` | 401: missing or invalid key |
| `InsufficientCreditsError` | 402: not enough credits (only once credit enforcement is on) |
| `NotFoundError` | 404: unknown property, stay window, job or request |
| `ConflictError` | 409: `Idempotency-Key` reused with a different body |
| `ValidationError` | 422: validation failed; see `.errors` |
| `RateLimitError` | 429: rate or concurrency limit |
| `UpstreamError` | 502: the source failed or blocked the request |
| `ServiceUnavailableError` | 503: a dependency is temporarily unavailable |
| `InternalServerError` | any other 5xx |
| `APIConnectionError` / `APITimeoutError` | no HTTP response (DNS, TLS, reset) / timed out |

All derive from `ScraperCompanyError`. Failed calls (4xx and 5xx) cost 0 credits.

## Retries, timeouts and configuration

```python
import httpx
from scrapercompany import ScraperCompany

client = ScraperCompany(
    api_key="sk_...",  # default: $SCRAPERCOMPANY_API_KEY
    timeout=60,  # seconds per attempt, default 120 (or an httpx.Timeout)
    max_retries=4,  # default 2; 0 turns retries off
    http_client=httpx.Client(headers={"User-Agent": "my-app/1.0"}),  # bring your own httpx client
)
client.with_options(max_retries=0, timeout=10).google_hotels.calendar(token=token)  # per-call overrides
```

- **Retried**: 429, 500, 502, 503, 504, connect failures and dropped connections, with exponential backoff (0.5 s doubling to a 30 s cap, with jitter). A `Retry-After` header is honoured if one is present.
- **Not retried**: other 4xx (fix the request); read timeouts; and any failure after the response started (for example a body cut off mid-download), because the call may have completed and been charged on the server. A `Retry-After` longer than 60 s also stops retrying and raises the error. Redirects are never followed.
- `res.attempts` tells you how many tries a call took. Retries are logged at DEBUG on the `scrapercompany` logger.
- Environment: `SCRAPERCOMPANY_API_KEY`, and `SCRAPERCOMPANY_BASE_URL` to point at another origin.

## Types

Responses are plain `dict`s typed as `TypedDict`s from `scrapercompany.types`, so editors and type checkers know the fields without the SDK validating anything at runtime: new API fields never break your code. Enum-valued request parameters (`market`, `currency`, ...) autocomplete the documented values but accept any string, so a newly supported market works before the SDK is upgraded. A few endpoints' response shapes are not described by the spec and are typed as `Dict[str, Any]`.

```python
from scrapercompany.types import CalendarResponse


def cheapest(cal: CalendarResponse) -> float:
    return min(r["rate"] for r in cal["rates"])
```

## Good to know

- ScraperCompany is an independent company. It is not affiliated with Google, Booking.com, Expedia, Hotels.com, Agoda, Tripadvisor, Airbnb, Vrbo or the other sites it collects public data from, and its APIs are not their official APIs.
- See the [status page](https://status.scrapercompany.com) and the [changelog](https://scrapercompany.com/docs/resources/changelog) for current behaviour and limits.
- Keep your key on the server. This client is meant for back-end code, not browsers.
- This package is generated from the [OpenAPI spec](https://scrapercompany.com/openapi.json) and covers all of it. If you spot a mismatch with the live API, [tell support](https://scrapercompany.com/contact).

## Links

[Website](https://scrapercompany.com) · [Docs](https://scrapercompany.com/docs) · [API reference](https://scrapercompany.com/docs/reference) · [Pricing and credits](https://scrapercompany.com/pricing) · [OpenAPI spec](https://scrapercompany.com/openapi.json) · [Status](https://status.scrapercompany.com) · [Support](https://scrapercompany.com/contact) · [TypeScript client](https://www.npmjs.com/package/scrapercompany)

MIT licensed.
