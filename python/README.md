# scrapercompany: Python client for the ScraperCompany hotel and travel data API

`scrapercompany` is the official Python client for the [ScraperCompany API](https://scrapercompany.com). One API key returns live hotel rates from [Google Hotels](https://scrapercompany.com/google-hotels-api), [Booking.com](https://scrapercompany.com/booking-com-api), [Expedia](https://scrapercompany.com/expedia-api), [Hotels.com](https://scrapercompany.com/hotels-com-api), [Agoda](https://scrapercompany.com/agoda-api), [Tripadvisor](https://scrapercompany.com/tripadvisor-api), [Airbnb](https://scrapercompany.com/airbnb-api) and [Vrbo](https://scrapercompany.com/vrbo-api), [Google Flights](https://scrapercompany.com/google-flights-api) itineraries, [guest reviews](https://scrapercompany.com/hotel-reviews-api) and hotels' own [direct booking-engine rates](https://scrapercompany.com/hotel-direct-rates-api), as JSON. The same key also reaches Google Search, Maps and Trends, jobs, e-commerce, YouTube and app-store data.

- **Full 639-operation coverage** across 253 modular, lazily instantiated resources.
- **Sync and async** clients with the same methods (`ScraperCompany`, `AsyncScraperCompany`).
- **Typed**: every method has keyword-only, documented parameters, and responses are `TypedDict` models generated from the [OpenAPI spec](https://scrapercompany.com/openapi.json). Ships `py.typed`.
- **Credits & guardrails**: `res.credits_charged` / `res.credits_remaining`, `on_charge` callback, and `max_credits` budget caps.
- **Ergonomic helpers**: `wait_for_job` polling with exponential backoff, zero-dep `to_csv` / `to_jsonl` exports, and drop-in **SerpApi** & **Firecrawl** migration shims.
- **Typed errors** per HTTP status, with the API's `detail` and the `x-request-id` to quote to support.
- **Automatic retries** with exponential backoff on 429, 5xx (500, 502, 503, 504) and connection failures. Failed API calls (4xx and 5xx) are free, so retrying one costs no credits.
- One runtime dependency: [`httpx`](https://www.python-httpx.org/).

## Install

```bash
pip install scrapercompany
```

Python 3.9 or newer. Create an API key as described in the [authentication docs](https://scrapercompany.com/docs/authentication) (access is invite-only while the API is in beta) and export it:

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

`find_property` (2 credits) turns a hotel name into a Google property token; `calendar` (5 credits) prices up to 330 nights in one call. Every method returns an `ApiResponse`: `.data` is the parsed JSON, next to `.credits_charged`, `.credits_remaining`, `.request_id`, `.status_code`, `.headers` and `.attempts`.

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

Covers all **639 operations** across **253 resources** in `spec/openapi.json`. Credits are per successful call; failed calls (4xx/5xx) and empty result pages are free. `+` means the cost grows with options (see the reference page).

<details open>
<summary><strong>Hotels, flights, rentals and travel</strong> (109 methods across 37 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.google_hotels.find_property()` | `POST /v1/search` | 2 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.calendar()` | `POST /v1/calendar` | 8+ | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.stay()` | `POST /v1/stay` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.offers()` | `POST /v1/offers` | 10+ | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.rooms()` | `POST /v1/rooms` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.search()` | `POST /v1/hotels/search` | 4 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.serp_search()` | `POST /v1/serp/google_hotels` | 4 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.property_details()` | `POST /v1/hotels/property` | 5 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.resolve()` | `POST /v1/hotels/resolve` | 12 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.reviews()` | `POST /v1/hotels/reviews` | 2+ | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.google_hotels.serp_property()` | `POST /v1/serp/google_hotels_property` | 12 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_hotels.serp_calendar()` | `POST /v1/serp/google_hotels_calendar` | 8 | [/google-hotels-api](https://scrapercompany.com/google-hotels-api) |
| `client.google_flights.search()` | `POST /v1/serp/google_flights` | 4 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.return_flights()` | `POST /v1/serp/google_flights_return` | 4 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.booking_options()` | `POST /v1/serp/google_flights_booking` | 5 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.locations()` | `POST /v1/serp/google_flights_location_search` | 2 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.calendar()` | `POST /v1/serp/google_flights_calendar` | 6 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.google_flights.explore()` | `POST /v1/serp/google_flights_explore` | 4 | [/google-flights-api](https://scrapercompany.com/google-flights-api) |
| `client.booking.search()` | `POST /v1/ota/booking/search` | 4 | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.booking.hotels()` | `POST /v1/ota/booking/hotels` | 4 | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.booking.calendar()` | `POST /v1/ota/booking` | 12+ | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.booking.reviews()` | `POST /v1/ota/booking/reviews` | 3 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.booking.rooms()` | `POST /v1/ota/booking/rooms` | 12+ | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.booking.rooms_calendar()` | `POST /v1/ota/booking/rooms/calendar` | 12+ | [/booking-com-api](https://scrapercompany.com/booking-com-api) |
| `client.expedia.search()` | `POST /v1/ota/expedia/search` | 2 | [/expedia-api](https://scrapercompany.com/expedia-api) |
| `client.expedia.rates()` | `POST /v1/ota/expedia` | 12 | [/expedia-api](https://scrapercompany.com/expedia-api) |
| `client.expedia.reviews()` | `POST /v1/ota/expedia/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.hotels_com.search()` | `POST /v1/ota/hotels/search` | 2 | [/hotels-com-api](https://scrapercompany.com/hotels-com-api) |
| `client.hotels_com.price()` | `POST /v1/ota/hotels` | 12 | [/hotels-com-api](https://scrapercompany.com/hotels-com-api) |
| `client.hotels_com.reviews()` | `POST /v1/ota/hotels/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.hotels_com.rooms()` | `POST /v1/ota/hotels/rooms` | 12 | [/hotels-com-api](https://scrapercompany.com/hotels-com-api) |
| `client.agoda.search()` | `POST /v1/ota/agoda/search` | 2 | [/agoda-api](https://scrapercompany.com/agoda-api) |
| `client.agoda.rooms()` | `POST /v1/ota/agoda` | 12 | [/agoda-api](https://scrapercompany.com/agoda-api) |
| `client.agoda.reviews()` | `POST /v1/ota/agoda/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.tripadvisor.search()` | `POST /v1/ota/tripadvisor/search` | 2 | [/tripadvisor-api](https://scrapercompany.com/tripadvisor-api) |
| `client.tripadvisor.prices()` | `POST /v1/ota/tripadvisor` | 12 | [/tripadvisor-api](https://scrapercompany.com/tripadvisor-api) |
| `client.tripadvisor.reviews()` | `POST /v1/ota/tripadvisor/reviews` | 1 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.tripadvisor.details()` | `POST /v1/ota/tripadvisor/details` | 2 | [/tripadvisor-api](https://scrapercompany.com/tripadvisor-api) |
| `client.hostelworld.rooms()` | `POST /v1/ota/hostelworld` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.hostelworld.reviews()` | `POST /v1/ota/hostelworld/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.airbnb.reviews()` | `POST /v1/ota/airbnb/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.airbnb.search()` | `POST /v1/serp/airbnb` | 12 | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.airbnb.search_get()` | `GET /api/v1/search` | 12 | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.airbnb.calendar()` | `POST /v1/airbnb/calendar` | 12+ | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.airbnb.availability_calendar()` | `POST /v1/serp/airbnb_property_availability_calendar` | 12+ | [/airbnb-api](https://scrapercompany.com/airbnb-api) |
| `client.vrbo.search()` | `POST /v1/ota/vrbo/search` | 2 | [/vrbo-api](https://scrapercompany.com/vrbo-api) |
| `client.vrbo.quote()` | `POST /v1/ota/vrbo` | 12 | [/vrbo-api](https://scrapercompany.com/vrbo-api) |
| `client.vrbo.calendar()` | `POST /v1/ota/vrbo/calendar` | 3 | [/vrbo-api](https://scrapercompany.com/vrbo-api) |
| `client.vrbo.reviews()` | `POST /v1/ota/vrbo/reviews` | 2 | [/hotel-reviews-api](https://scrapercompany.com/hotel-reviews-api) |
| `client.official.rates()` | `POST /v1/official` | 4+ | [/hotel-direct-rates-api](https://scrapercompany.com/hotel-direct-rates-api) |
| `client.ota.sources()` | `GET /v1/ota/sources` | free | [/use-cases/rate-parity-monitoring](https://scrapercompany.com/use-cases/rate-parity-monitoring) |
| `client.ota.compare()` | `POST /v1/ota/compare` | 30 | [/use-cases/rate-parity-monitoring](https://scrapercompany.com/use-cases/rate-parity-monitoring) |
| `client.calendar_jobs.submit()` | `POST /v1/jobs` | 8+ | [/use-cases/competitor-rate-shopping](https://scrapercompany.com/use-cases/competitor-rate-shopping) |
| `client.calendar_jobs.get()` | `GET /v1/jobs/{job_id}` | free | [/use-cases/competitor-rate-shopping](https://scrapercompany.com/use-cases/competitor-rate-shopping) |
| `client.amadeus.flight_offers()` | `POST /v1/amadeus/flight_offers` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.amadeus.cheapest_dates()` | `POST /v1/amadeus/cheapest_dates` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.amadeus.price_metrics()` | `POST /v1/amadeus/price_metrics` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.attractions.calendar()` | `POST /v1/attractions/calendar` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.attractions.attraction_parks()` | `GET /v1/attractions/parks` | free | [/apis](https://scrapercompany.com/apis) |
| `client.aviation.registration()` | `POST /v1/aircraft/registration` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.aviation.documents()` | `POST /v1/aircraft/documents` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.aviation.records()` | `POST /v1/aircraft/records` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.aviation.search()` | `POST /v1/aircraft/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.car_rental.discovercars_cars()` | `POST /v1/cars/discovercars` | 10 | [/apis](https://scrapercompany.com/apis) |
| `client.car_rental.sixt_cars()` | `POST /v1/cars/sixt` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.car_rental.discovercars_locations()` | `POST /v1/cars/discovercars/locations` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.car_rental.sixt_locations()` | `POST /v1/cars/sixt/locations` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.cruisemapper.cruises()` | `POST /v1/cruisemapper/cruises` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cruisemapper.ship()` | `POST /v1/cruisemapper/ship` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.cruisemapper.positions()` | `POST /v1/cruisemapper/positions` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cruisemapper.port()` | `POST /v1/cruisemapper/port` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.flightstats.airport()` | `POST /v1/flightstats/airport` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.flightstats.route()` | `POST /v1/flightstats/route` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.flightstats.flight()` | `POST /v1/flightstats/flight` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.flixbus.cities()` | `POST /v1/flixbus/cities` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.flixbus.trips()` | `POST /v1/flixbus/trips` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.getyourguide.activities()` | `POST /v1/getyourguide/activities` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.getyourguide.activity()` | `POST /v1/getyourguide/activity` | 10 | [/apis](https://scrapercompany.com/apis) |
| `client.getyourguide.reviews()` | `POST /v1/getyourguide/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.ikyu.rooms()` | `POST /v1/ota/ikyu` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.ikyu.search()` | `POST /v1/ota/ikyu/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.jalan.rooms()` | `POST /v1/ota/jalan` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.jalan.search()` | `POST /v1/ota/jalan/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.klook.activities()` | `POST /v1/klook/activities` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.klook.locations()` | `POST /v1/klook/locations` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.lastminute.price()` | `POST /v1/ota/lastminute` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.lastminute.search()` | `POST /v1/ota/lastminute/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.maritime.vessels()` | `POST /v1/maritime/vessels` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.opentable.search()` | `POST /v1/opentable/search` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.opentable.restaurant()` | `POST /v1/opentable/restaurant` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.rakuten.rooms()` | `POST /v1/ota/rakuten` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.rakuten.search()` | `POST /v1/ota/rakuten/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.ryanair.oneway()` | `POST /v1/ryanair/oneway` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.ryanair.roundtrip()` | `POST /v1/ryanair/roundtrip` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.skyscanner.prices()` | `POST /v1/skyscanner/prices` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tiqets.search()` | `POST /v1/tiqets/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tiqets.activity()` | `POST /v1/tiqets/activity` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tripcom.rates()` | `POST /v1/ota/tripcom` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.tripcom.hotels()` | `POST /v1/ota/tripcom/hotels` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.tripcom.reviews()` | `POST /v1/ota/tripcom/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.trivago.deals()` | `POST /v1/ota/trivago` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.viator.activities()` | `POST /v1/viator/activities` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.viator.activity()` | `POST /v1/viator/activity` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.viator.reviews()` | `POST /v1/viator/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.yahoo_travel.rooms()` | `POST /v1/ota/yahoo_travel` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.yahoo_travel.search()` | `POST /v1/ota/yahoo_travel/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.yanolja.rooms()` | `POST /v1/ota/yanolja` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.yanolja.search()` | `POST /v1/ota/yanolja/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.zenhotels.rooms()` | `POST /v1/ota/zenhotels` | 12 | [/apis](https://scrapercompany.com/apis) |

</details>

<details open>
<summary><strong>Web scraping and screenshots</strong> (3 methods across 2 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.web_scraping.scrape()` | `POST /v1/scrape` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.screenshots.get()` | `GET /v1/screenshot` | 5+ | [/apis](https://scrapercompany.com/apis) |
| `client.screenshots.capture()` | `POST /v1/screenshot` | 5+ | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Search, maps, trends, ads and SEO</strong> (42 methods across 13 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.google_search.news()` | `POST /v1/news` | 2 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.search()` | `POST /v1/google/search` | 7 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.autocomplete()` | `POST /v1/google/autocomplete` | 2 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.images()` | `POST /v1/google/images` | 3 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.videos()` | `POST /v1/google/videos` | 3 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.patents()` | `POST /v1/google/patents` | 2 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.finance()` | `POST /v1/google/finance` | 3 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.shorts()` | `POST /v1/google/shorts` | 2 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.google_search.rank()` | `POST /v1/google/rank` | 7 | [/google-search-api](https://scrapercompany.com/google-search-api) |
| `client.bing.search()` | `POST /v1/bing/search` | 2 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.bing.news()` | `POST /v1/bing/news` | 2 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.bing.images()` | `POST /v1/bing/images` | 2 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.bing.videos()` | `POST /v1/bing/videos` | 2 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.bing.shopping()` | `POST /v1/bing/shopping` | 2 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.google_maps.search()` | `POST /v1/maps/search` | 3 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_maps.detail()` | `POST /v1/maps/detail` | 3 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_maps.leads()` | `POST /v1/maps/leads` | 6 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_maps.reviews()` | `POST /v1/maps/reviews` | 3 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_maps.photos()` | `POST /v1/maps/photos` | 3 | [/google-maps-api](https://scrapercompany.com/google-maps-api) |
| `client.google_trends.interest()` | `POST /v1/trends/interest` | 2 | [/google-trends-api](https://scrapercompany.com/google-trends-api) |
| `client.google_trends.related()` | `POST /v1/trends/related` | 2 | [/google-trends-api](https://scrapercompany.com/google-trends-api) |
| `client.google_trends.trending()` | `POST /v1/trends/trending` | 2 | [/google-trends-api](https://scrapercompany.com/google-trends-api) |
| `client.google_shopping.search()` | `POST /v1/shopping/search` | 5 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.duckduckgo.search()` | `POST /v1/duckduckgo/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.duckduckgo.news()` | `POST /v1/duckduckgo/news` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.duckduckgo.images()` | `POST /v1/duckduckgo/images` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.google_ads.advertisers()` | `POST /v1/google/ads/advertisers` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.google_ads.search()` | `POST /v1/google/ads/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.google_ads.creative()` | `POST /v1/google/ads/creative` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.keywords.suggest()` | `POST /v1/keywords/suggest` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.keywords.questions()` | `POST /v1/keywords/questions` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.keywords.seo_domain_rank()` | `POST /v1/seo/domain_rank` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.linkedin_ads.search()` | `POST /v1/linkedin/ads/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.linkedin_ads.detail()` | `POST /v1/linkedin/ads/detail` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.meta_ads.search()` | `POST /v1/facebook/ads/search` | 2+ | [/apis](https://scrapercompany.com/apis) |
| `client.meta_ads.ad()` | `POST /v1/facebook/ads/ad` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.meta_ads.page()` | `POST /v1/facebook/ads/page` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.naver.search()` | `POST /v1/naver/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.naver.news()` | `POST /v1/naver/news` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.naver.blog()` | `POST /v1/naver/blog` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.similarweb.website()` | `POST /v1/similarweb/website` | 10 | [/apis](https://scrapercompany.com/apis) |
| `client.yahoo.search()` | `POST /v1/yahoo/search` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>E-commerce, retail and marketplaces</strong> (79 methods across 29 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.amazon.search()` | `POST /v1/amazon/search` | 2 | [/amazon-api](https://scrapercompany.com/amazon-api) |
| `client.amazon.reviews()` | `POST /v1/amazon/reviews` | 2 | [/amazon-api](https://scrapercompany.com/amazon-api) |
| `client.amazon.bestsellers()` | `POST /v1/amazon/bestsellers` | 2 | [/amazon-api](https://scrapercompany.com/amazon-api) |
| `client.walmart.search()` | `POST /v1/walmart/search` | 2 | [/walmart-api](https://scrapercompany.com/walmart-api) |
| `client.walmart.reviews()` | `POST /v1/walmart/reviews` | 2 | [/walmart-api](https://scrapercompany.com/walmart-api) |
| `client.walmart.product()` | `POST /v1/walmart/product` | 2 | [/walmart-api](https://scrapercompany.com/walmart-api) |
| `client.walmart.sellers()` | `POST /v1/walmart/sellers` | 2 | [/walmart-api](https://scrapercompany.com/walmart-api) |
| `client.shopify.store_check()` | `POST /v1/retail/shopify/store/check` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.store()` | `POST /v1/retail/shopify/store` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.store_profile()` | `POST /v1/retail/shopify/store/profile` | 14 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.products()` | `POST /v1/retail/shopify/products` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.product()` | `POST /v1/retail/shopify/products/detail` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.products_batch()` | `POST /v1/retail/shopify/products/batch` | 2+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.product_search()` | `POST /v1/retail/shopify/products/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.products_on_sale()` | `POST /v1/retail/shopify/products/on-sale` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.products_new()` | `POST /v1/retail/shopify/products/new-arrivals` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.products_best()` | `POST /v1/retail/shopify/products/best-sellers` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.recommendations()` | `POST /v1/retail/shopify/products/recommendations` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.inventory()` | `POST /v1/retail/shopify/products/inventory` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.reviews()` | `POST /v1/retail/shopify/products/reviews` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.collections()` | `POST /v1/retail/shopify/collections` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.collection_products()` | `POST /v1/retail/shopify/collections/products` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.suggestions()` | `POST /v1/retail/shopify/search/suggestions` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.sitemap()` | `POST /v1/retail/shopify/store/sitemap` | 9 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.catalog_stats()` | `POST /v1/retail/shopify/store/catalog-stats` | 9+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.pages()` | `POST /v1/retail/shopify/pages` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.page()` | `POST /v1/retail/shopify/pages/detail` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.blogs()` | `POST /v1/retail/shopify/blogs` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.articles()` | `POST /v1/retail/shopify/blogs/articles` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.article()` | `POST /v1/retail/shopify/blogs/article` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.stores_search()` | `POST /v1/retail/shopify/stores/search` | 5+ | [/apis](https://scrapercompany.com/apis) |
| `client.shopify.stores_lookup()` | `POST /v1/retail/shopify/stores/lookup` | 5+ | [/apis](https://scrapercompany.com/apis) |
| `client.google_play.app()` | `POST /v1/google_play/app` | 2 | [/google-play-api](https://scrapercompany.com/google-play-api) |
| `client.google_play.reviews()` | `POST /v1/google_play/reviews` | 2 | [/google-play-api](https://scrapercompany.com/google-play-api) |
| `client.google_play.search()` | `POST /v1/google_play/search` | 2 | [/google-play-api](https://scrapercompany.com/google-play-api) |
| `client.app_store.charts()` | `POST /v1/appstore/charts` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.app_store.app()` | `POST /v1/app_store/app` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.app_store.reviews()` | `POST /v1/app_store/reviews` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.app_store.search()` | `POST /v1/app_store/search` | 2 | [/app-store-api](https://scrapercompany.com/app-store-api) |
| `client.alibaba1688.search()` | `POST /v1/1688/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.alibaba1688.product()` | `POST /v1/1688/product` | 12 | [/apis](https://scrapercompany.com/apis) |
| `client.autoscout24.search()` | `POST /v1/autoscout24/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.autoscout24.detail()` | `POST /v1/autoscout24/detail` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.autotrader.search()` | `POST /v1/autotrader/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cargurus.search()` | `POST /v1/cargurus/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cargurus.listing()` | `POST /v1/cargurus/listing` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.craigslist.search()` | `POST /v1/craigslist/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.ebay.search()` | `POST /v1/retail/ebay/search` | 8 | [/apis](https://scrapercompany.com/apis) |
| `client.etsy.search()` | `POST /v1/etsy/search` | 17 | [/apis](https://scrapercompany.com/apis) |
| `client.homedepot.search()` | `POST /v1/homedepot/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.homedepot.product()` | `POST /v1/homedepot/product` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.homedepot.stock()` | `POST /v1/homedepot/stock` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.homedepot.stores()` | `POST /v1/homedepot/stores` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.homedepot.reviews()` | `POST /v1/homedepot/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.idealo.search()` | `POST /v1/retail/idealo/search` | 13 | [/apis](https://scrapercompany.com/apis) |
| `client.idealo.offers()` | `POST /v1/retail/idealo/offers` | 13 | [/apis](https://scrapercompany.com/apis) |
| `client.karrot.search()` | `POST /v1/karrot/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.kickstarter.search()` | `POST /v1/kickstarter/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.kijiji.search()` | `POST /v1/kijiji/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.kleinanzeigen.search()` | `POST /v1/kleinanzeigen/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.open_food_facts.search()` | `POST /v1/openfoodfacts/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.open_food_facts.product()` | `POST /v1/openfoodfacts/product` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pricecharting.search()` | `POST /v1/pricecharting/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.recalls.search()` | `POST /v1/recalls/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.resy.search()` | `POST /v1/resy/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.resy.venue()` | `POST /v1/resy/venue` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.resy.availability()` | `POST /v1/resy/availability` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.reverb.search()` | `POST /v1/reverb/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.reverb.listing()` | `POST /v1/reverb/listing` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.subito.search()` | `POST /v1/subito/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.target.search()` | `POST /v1/retail/target/search` | 6 | [/apis](https://scrapercompany.com/apis) |
| `client.target.stores()` | `POST /v1/retail/target/stores` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.target.product()` | `POST /v1/retail/target/product` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tcgplayer.search()` | `POST /v1/retail/tcgplayer/search` | 13 | [/apis](https://scrapercompany.com/apis) |
| `client.tcgplayer.product()` | `POST /v1/retail/tcgplayer/product` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.ubereats.search()` | `POST /v1/ubereats/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.vinted.search()` | `POST /v1/vinted/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.vinted.item()` | `POST /v1/vinted/item` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.zalando.search()` | `POST /v1/retail/zalando/search` | 5 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Social media, video, music and creators</strong> (85 methods across 27 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.youtube.search()` | `POST /v1/youtube/search` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.video()` | `POST /v1/youtube/video` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.transcript()` | `POST /v1/youtube/transcript` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.comments()` | `POST /v1/youtube/comments` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.playlist()` | `POST /v1/youtube/playlist` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.trending()` | `POST /v1/youtube/trending` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.channels()` | `POST /v1/youtube/channels` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.youtube.channel()` | `POST /v1/youtube/channel` | 2 | [/youtube-api](https://scrapercompany.com/youtube-api) |
| `client.anilist.search()` | `POST /v1/anilist/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.anilist.media()` | `POST /v1/anilist/media` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bilibili.search()` | `POST /v1/bilibili/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bilibili.popular()` | `POST /v1/bilibili/popular` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bilibili.video()` | `POST /v1/bilibili/video` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bilibili.comments()` | `POST /v1/bilibili/comments` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bilibili.user()` | `POST /v1/bilibili/user` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bluesky.users()` | `POST /v1/bluesky/users` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bluesky.profile()` | `POST /v1/bluesky/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bluesky.posts()` | `POST /v1/bluesky/posts` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bluesky.thread()` | `POST /v1/bluesky/thread` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dribbble.designers()` | `POST /v1/dribbble/designers` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dribbble.profile()` | `POST /v1/dribbble/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.facebook_pages.page()` | `POST /v1/facebook/page` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.facebook_pages.posts()` | `POST /v1/facebook/page_posts` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.genius_music.search()` | `POST /v1/genius/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.genius_music.song()` | `POST /v1/genius/song` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.genius_music.artist()` | `POST /v1/genius/artist` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.goodreads.search()` | `POST /v1/goodreads/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.goodreads.book()` | `POST /v1/goodreads/book` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.instagram.profile()` | `POST /v1/instagram/profile` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.instagram.posts()` | `POST /v1/instagram/posts` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.instagram.hashtag()` | `POST /v1/instagram/hashtag` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.instagram.location()` | `POST /v1/instagram/location` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.instagram.comments()` | `POST /v1/instagram/comments` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.instagram.post()` | `POST /v1/instagram/post` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.kick.channel()` | `POST /v1/kick/channel` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.kick.clips()` | `POST /v1/kick/clips` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.kick.livestreams()` | `POST /v1/kick/livestreams` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.letterboxd.search()` | `POST /v1/letterboxd/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.letterboxd.film()` | `POST /v1/letterboxd/film` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.linktree.profile()` | `POST /v1/linktree/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pexels.photos()` | `POST /v1/pexels/photos` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pexels.videos()` | `POST /v1/pexels/videos` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pinterest.search()` | `POST /v1/pinterest/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pinterest.pin()` | `POST /v1/pinterest/pin` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pinterest.profile()` | `POST /v1/pinterest/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pinterest.user_pins()` | `POST /v1/pinterest/user-pins` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.podcasts.search()` | `POST /v1/podcasts/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.podcasts.lookup()` | `POST /v1/podcasts/lookup` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.snapchat.profile()` | `POST /v1/snapchat/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.snapchat.spotlight()` | `POST /v1/snapchat/spotlight` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.soundcloud.user()` | `POST /v1/soundcloud/user` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.soundcloud.track()` | `POST /v1/soundcloud/track` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.spotify.artist()` | `POST /v1/spotify/artist` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.spotify.track()` | `POST /v1/spotify/track` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.spotify.album()` | `POST /v1/spotify/album` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.spotify.playlist()` | `POST /v1/spotify/playlist` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.steam.search()` | `POST /v1/steam/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.steam.app()` | `POST /v1/steam/app` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.steam.reviews()` | `POST /v1/steam/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.substack.search()` | `POST /v1/substack/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.substack.posts()` | `POST /v1/substack/posts` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.substack.post()` | `POST /v1/substack/post` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.substack.comments()` | `POST /v1/substack/comments` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.telegram.channel()` | `POST /v1/telegram/channel` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.telegram.post()` | `POST /v1/telegram/post` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.threads.profile()` | `POST /v1/threads/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.threads.post()` | `POST /v1/threads/post` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.video()` | `POST /v1/tiktok/video` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.profile()` | `POST /v1/tiktok/profile` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.search()` | `POST /v1/tiktok/search` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.hashtag()` | `POST /v1/tiktok/hashtag` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.comments()` | `POST /v1/tiktok/comments` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.music()` | `POST /v1/tiktok/music` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.location()` | `POST /v1/tiktok/location` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.tiktok.users()` | `POST /v1/tiktok/users` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.truth_social.profile()` | `POST /v1/truthsocial/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.truth_social.posts()` | `POST /v1/truthsocial/posts` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.truth_social.post()` | `POST /v1/truthsocial/post` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.twitch.games()` | `POST /v1/twitch/games` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.twitch.streams()` | `POST /v1/twitch/streams` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.twitch.channel()` | `POST /v1/twitch/channel` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.twitch.clips()` | `POST /v1/twitch/clips` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.x.user()` | `POST /v1/x/user` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.x.tweets()` | `POST /v1/x/tweets` | 15+ | [/apis](https://scrapercompany.com/apis) |
| `client.zalo.oa()` | `POST /v1/zalo/oa` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Jobs and careers</strong> (34 methods across 21 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.google_jobs.search()` | `POST /v1/jobs/search` | 4 | [/serp-api](https://scrapercompany.com/serp-api) |
| `client.linkedin.jobs()` | `POST /v1/linkedin/jobs` | 2 | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.linkedin.job()` | `POST /v1/linkedin/job` | 2 | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.linkedin.profile()` | `POST /v1/linkedin/profile` | 20+ | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.linkedin.company()` | `POST /v1/linkedin/company` | 20+ | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.linkedin.post()` | `POST /v1/linkedin/post` | 2 | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.linkedin.employees()` | `POST /v1/linkedin/employees` | 2 | [/linkedin-jobs-api](https://scrapercompany.com/linkedin-jobs-api) |
| `client.indeed.jobs()` | `POST /v1/indeed/jobs` | 3 | [/indeed-api](https://scrapercompany.com/indeed-api) |
| `client.careers.jobs()` | `POST /v1/careers/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.careers.detect()` | `POST /v1/careers/detect` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.arbeitnow.jobs()` | `POST /v1/arbeitnow/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bayt.jobs()` | `POST /v1/bayt/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bayt.job()` | `POST /v1/bayt/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dice.jobs()` | `POST /v1/dice/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dice.job()` | `POST /v1/dice/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.himalayas.jobs()` | `POST /v1/himalayas/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.hiring_cafe.jobs()` | `POST /v1/hiring_cafe/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.jobicy.jobs()` | `POST /v1/jobicy/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.naukri.jobs()` | `POST /v1/naukri/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.naukri.job()` | `POST /v1/naukri/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.naukrigulf.jobs()` | `POST /v1/naukrigulf/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.reed.jobs()` | `POST /v1/reed/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.reed.job()` | `POST /v1/reed/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.remoteok.jobs()` | `POST /v1/remoteok/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.remotive.jobs()` | `POST /v1/remotive/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.seek.jobs()` | `POST /v1/seek/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.seek.job()` | `POST /v1/seek/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.stepstone.jobs()` | `POST /v1/stepstone/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.stepstone.job()` | `POST /v1/stepstone/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.upwork.jobs()` | `POST /v1/upwork/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.upwork.job()` | `POST /v1/upwork/job` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.welcome_to_the_jungle.jobs()` | `POST /v1/wttj/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.wellfound.jobs()` | `POST /v1/wellfound/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.xing.jobs()` | `POST /v1/xing/jobs` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Real estate</strong> (24 methods across 14 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.zillow.search()` | `POST /v1/zillow/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.zillow.property()` | `POST /v1/zillow/property` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.redfin.search()` | `POST /v1/redfin/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.redfin.property()` | `POST /v1/redfin/property` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.realtor.search()` | `POST /v1/realtor/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.realtor.property()` | `POST /v1/realtor/property` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.crexi.search()` | `POST /v1/crexi/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.crexi.property()` | `POST /v1/crexi/property` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.streeteasy.search()` | `POST /v1/streeteasy/search` | 2+ | [/apis](https://scrapercompany.com/apis) |
| `client.streeteasy.building()` | `POST /v1/streeteasy/building` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.streeteasy.agent()` | `POST /v1/streeteasy/agent` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.streeteasy.listing()` | `POST /v1/streeteasy/listing` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.apartments.search()` | `POST /v1/apartments/search` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.apartments.property()` | `POST /v1/apartments/property` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.domain.locations()` | `POST /v1/domain/locations` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.domain.search()` | `POST /v1/domain/search` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.fotocasa.search()` | `POST /v1/fotocasa/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.onthemarket.search()` | `POST /v1/onthemarket/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.otodom.search()` | `POST /v1/otodom/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.properati.search()` | `POST /v1/properati/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.properati.listing()` | `POST /v1/properati/listing` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.rightmove.search()` | `POST /v1/rightmove/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_real_estate_agents.search()` | `POST /v1/us_real_estate_agents/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.zoopla.search()` | `POST /v1/zoopla/search` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Events and ticketing</strong> (32 methods across 7 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.draftkings.slates()` | `POST /v1/draftkings/slates` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.draftkings.contests()` | `POST /v1/draftkings/contests` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.draftkings.salaries()` | `POST /v1/draftkings/salaries` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.espn.scoreboard()` | `POST /v1/espn/scoreboard` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.espn.standings()` | `POST /v1/espn/standings` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.espn.news()` | `POST /v1/espn/news` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.search()` | `POST /v1/events/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.eventbrite_search()` | `POST /v1/events/eventbrite/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.eventbrite_event()` | `POST /v1/events/eventbrite/event` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.luma_search()` | `POST /v1/events/luma/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.residentadvisor_search()` | `POST /v1/events/residentadvisor/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.tradeshows_search()` | `POST /v1/events/tradeshows/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.songkick_search()` | `POST /v1/events/songkick/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.races_search()` | `POST /v1/events/races/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.sports_schedule()` | `POST /v1/events/sports/schedule` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.events.eventim_search()` | `POST /v1/events/eventim/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.bandsintown_search()` | `POST /v1/events/bandsintown/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.livenation_search()` | `POST /v1/events/livenation/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.events.dice_search()` | `POST /v1/events/dice/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.allevents_search()` | `POST /v1/events/allevents/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.university_calendar()` | `POST /v1/events/university/calendar` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.tentimes_search()` | `POST /v1/events/10times/search` | 15 | [/apis](https://scrapercompany.com/apis) |
| `client.events.tentimes_event()` | `POST /v1/events/10times/event` | 15 | [/apis](https://scrapercompany.com/apis) |
| `client.events.seatgeek_search()` | `POST /v1/seatgeek/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.ticketmaster_search()` | `POST /v1/ticketmaster/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.events.stubhub_search()` | `POST /v1/stubhub/search` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.facebook_events.list()` | `POST /v1/facebook/events` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.facebook_events.event()` | `POST /v1/facebook/event` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.meetup.search()` | `POST /v1/meetup/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.odds.compare()` | `POST /v1/odds/compare` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.transfermarkt.search()` | `POST /v1/transfermarkt/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.transfermarkt.player()` | `POST /v1/transfermarkt/player` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Finance, crypto, banking and compliance</strong> (43 methods across 17 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.banking.swift()` | `POST /v1/banking/swift` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.banking.iban()` | `POST /v1/banking/iban` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.banking.routing()` | `POST /v1/banking/routing` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.banking.bin()` | `POST /v1/banking/bin` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.banking.holidays()` | `POST /v1/banking/holidays` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.coingecko.markets()` | `POST /v1/coingecko/markets` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.coingecko.search()` | `POST /v1/coingecko/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.coingecko.coin()` | `POST /v1/coingecko/coin` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.coinpaprika.tickers()` | `POST /v1/coinpaprika/tickers` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.coinpaprika.search()` | `POST /v1/coinpaprika/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.compliance.sanctions()` | `POST /v1/compliance/sanctions` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.crypto_perpetuals.crypto_perps_funding()` | `POST /v1/crypto_perps/funding` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.crypto_perpetuals.crypto_perps_markets()` | `POST /v1/crypto_perps/markets` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.defillama.protocols()` | `POST /v1/defillama/protocols` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.defillama.protocol()` | `POST /v1/defillama/protocol` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.defillama.chains()` | `POST /v1/defillama/chains` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dexscreener.search()` | `POST /v1/dexscreener/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dexscreener.token()` | `POST /v1/dexscreener/token` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.dexscreener.pair()` | `POST /v1/dexscreener/pair` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.earnings_calendar.earnings_calendar()` | `POST /v1/markets/earnings_calendar` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.fdic.institutions()` | `POST /v1/fdic/institutions` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.finance.exchange_rates()` | `POST /v1/finance/exchange_rates` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.finance.treasury_yields()` | `POST /v1/finance/treasury_yields` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.finance.macro()` | `POST /v1/finance/macro` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.finviz.quote()` | `POST /v1/finviz/quote` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geckoterminal.trending()` | `POST /v1/geckoterminal/trending` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geckoterminal.search()` | `POST /v1/geckoterminal/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.companies()` | `POST /v1/sec/companies` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.filings()` | `POST /v1/sec/filings` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.financials()` | `POST /v1/sec/financials` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.insider_trades()` | `POST /v1/sec/insider_trades` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.holdings()` | `POST /v1/sec/holdings` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.search()` | `POST /v1/sec/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.sec_edgar.private_placements()` | `POST /v1/sec/private_placements` | 4 | [/apis](https://scrapercompany.com/apis) |
| `client.tax.vat_validate()` | `POST /v1/tax/vat_validate` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tax.vat_rates()` | `POST /v1/tax/vat_rates` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_treasury.debt()` | `POST /v1/us_treasury/debt` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_treasury.auctions()` | `POST /v1/us_treasury/auctions` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_treasury.exchange_rates()` | `POST /v1/us_treasury/exchange_rates` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.world_bank.indicators()` | `POST /v1/world_bank/indicators` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.world_bank.data()` | `POST /v1/world_bank/data` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.world_bank.countries()` | `POST /v1/world_bank/countries` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.yahoo_finance.quote()` | `POST /v1/yahoo_finance/quote` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Company registries, B2B intel and government</strong> (97 methods across 53 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.bbb.search()` | `POST /v1/bbb/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bbb.business()` | `POST /v1/bbb/business` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.bbb.reviews()` | `POST /v1/bbb/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.brazil_cnpj.lookup()` | `POST /v1/brazil_cnpj/lookup` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.businesses_for_sale.empireflippers_listings()` | `POST /v1/businesses_for_sale/empireflippers` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.california_bar.search()` | `POST /v1/california_bar/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.california_bar.attorney()` | `POST /v1/california_bar/attorney` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.capterra.search()` | `POST /v1/capterra/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.capterra.reviews()` | `POST /v1/capterra/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cfpb.search()` | `POST /v1/cfpb/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cfpb.complaint()` | `POST /v1/cfpb/complaint` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.clutch.directory()` | `POST /v1/clutch/directory` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.clutch.search()` | `POST /v1/clutch/search` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.clutch.company()` | `POST /v1/clutch/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.clutch.reviews()` | `POST /v1/clutch/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.cms_hospitals.search()` | `POST /v1/cms_hospitals/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.code_violations.search()` | `POST /v1/code_violations/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.comexstat.trade()` | `POST /v1/comexstat/trade` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.comexstat.metadata()` | `POST /v1/comexstat/metadata` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.companies_house.search()` | `POST /v1/companies_house/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.companies_house.company()` | `POST /v1/companies_house/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.companies_house.officers()` | `POST /v1/companies_house/officers` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.companies_house.filings()` | `POST /v1/companies_house/filings` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.company_enrichment.domain()` | `POST /v1/company/domain` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.corporate.layoffs()` | `POST /v1/corporate/layoffs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.corporate.naics()` | `POST /v1/corporate/naics` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.domains.intel()` | `POST /v1/domains/intel` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.domains.logo()` | `POST /v1/domains/logo` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.email_verifier.verify()` | `POST /v1/email/verify` | 2+ | [/apis](https://scrapercompany.com/apis) |
| `client.email_verifier.verify_batch()` | `POST /v1/email/verify_batch` | 2+ | [/apis](https://scrapercompany.com/apis) |
| `client.epa_echo.facilities()` | `POST /v1/epa_echo/facilities` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.epa_echo.facility()` | `POST /v1/epa_echo/facility` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.estonia_companies.search()` | `POST /v1/estonia_companies/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.estonia_companies.company()` | `POST /v1/estonia_companies/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.eu_ted.search()` | `POST /v1/eu_ted/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.eu_ted.notice()` | `POST /v1/eu_ted/notice` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.facebook_marketplace.search()` | `POST /v1/facebook/marketplace/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.facebook_marketplace.item()` | `POST /v1/facebook/marketplace/item` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.federal_register.search()` | `POST /v1/federal_register/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.federal_register.document()` | `POST /v1/federal_register/document` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.florida_bar.search()` | `POST /v1/florida_bar/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.florida_bar.attorney()` | `POST /v1/florida_bar/attorney` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.florida_sunbiz.search()` | `POST /v1/florida_sunbiz/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.florida_sunbiz.entity()` | `POST /v1/florida_sunbiz/entity` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.florida_ucc.search()` | `POST /v1/florida_ucc/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.florida_ucc.filing()` | `POST /v1/florida_ucc/filing` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.fmcsa_carriers.fmcsa_search()` | `POST /v1/fmcsa/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.fmcsa_carriers.fmcsa_carrier()` | `POST /v1/fmcsa/carrier` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.france_companies.search()` | `POST /v1/france_companies/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.france_companies.company()` | `POST /v1/france_companies/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.france_rge.search()` | `POST /v1/france_rge/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.g2.reviews()` | `POST /v1/g2/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.gleif_lei.gleif_search()` | `POST /v1/gleif/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.gleif_lei.gleif_entity()` | `POST /v1/gleif/entity` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.gleif_lei.gleif_relationships()` | `POST /v1/gleif/relationships` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.grants_gov.search()` | `POST /v1/grants_gov/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.greece_gemi.search()` | `POST /v1/greece_gemi/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.greece_gemi.company()` | `POST /v1/greece_gemi/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.greece_gemi.persons()` | `POST /v1/greece_gemi/persons` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.importyeti.search()` | `POST /v1/importyeti/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.importyeti.profile()` | `POST /v1/importyeti/profile` | 5 | [/apis](https://scrapercompany.com/apis) |
| `client.importyeti.hs_code()` | `POST /v1/importyeti/hs-code` | 3 | [/apis](https://scrapercompany.com/apis) |
| `client.nhtsa.vin()` | `POST /v1/nhtsa/vin` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nhtsa.recalls()` | `POST /v1/nhtsa/recalls` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nhtsa.complaints()` | `POST /v1/nhtsa/complaints` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.northdata.search()` | `POST /v1/northdata/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.norway_brreg.search()` | `POST /v1/norway_brreg/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.norway_brreg.company()` | `POST /v1/norway_brreg/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.norway_brreg.roles()` | `POST /v1/norway_brreg/roles` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.npi.search()` | `POST /v1/npi/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.npi.provider()` | `POST /v1/npi/provider` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.openvc.search()` | `POST /v1/openvc/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.openvc.fund()` | `POST /v1/openvc/fund` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.people.search()` | `POST /v1/people/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.portugal_companies.search()` | `POST /v1/portugal_companies/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.portugal_companies.company()` | `POST /v1/portugal_companies/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.singapore_acra.search()` | `POST /v1/singapore_acra/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.singapore_acra.company()` | `POST /v1/singapore_acra/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.switzerland_zefix.search()` | `POST /v1/switzerland_zefix/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.switzerland_zefix.company()` | `POST /v1/switzerland_zefix/company` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.thomasnet.search()` | `POST /v1/thomasnet/search` | 22 | [/apis](https://scrapercompany.com/apis) |
| `client.thomasnet.profile()` | `POST /v1/thomasnet/profile` | 22 | [/apis](https://scrapercompany.com/apis) |
| `client.trustpilot.reviews()` | `POST /v1/trustpilot/reviews` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.uk_charities.search()` | `POST /v1/uk_charities/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.uk_charities.charity()` | `POST /v1/uk_charities/charity` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.uk_contracts.search()` | `POST /v1/uk_contracts/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.uk_contracts.notice()` | `POST /v1/uk_contracts/notice` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_attorneys.search()` | `POST /v1/us_attorneys/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_congress.disclosures()` | `POST /v1/us_congress/disclosures` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_entities.search()` | `POST /v1/us_entities/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_licenses.search()` | `POST /v1/us_licenses/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_nonprofits.search()` | `POST /v1/us_nonprofits/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_nonprofits.organization()` | `POST /v1/us_nonprofits/organization` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.us_permits.search()` | `POST /v1/us_permits/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.usaspending.awards()` | `POST /v1/usaspending/awards` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.website_contacts.extract()` | `POST /v1/contacts/extract` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.ycombinator.companies()` | `POST /v1/ycombinator/companies` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Developer, packages, science and reference</strong> (60 methods across 28 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.archive.search()` | `POST /v1/archive/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.archive.item()` | `POST /v1/archive/item` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.archive.wayback()` | `POST /v1/archive/wayback` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.arxiv.search()` | `POST /v1/arxiv/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.arxiv.paper()` | `POST /v1/arxiv/paper` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.clinicaltrials.search()` | `POST /v1/clinicaltrials/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.clinicaltrials.study()` | `POST /v1/clinicaltrials/study` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.crossref.search()` | `POST /v1/crossref/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.crossref.doi()` | `POST /v1/crossref/doi` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.docker_hub.search()` | `POST /v1/dockerhub/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.docker_hub.repository()` | `POST /v1/dockerhub/repository` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.email.disposable()` | `POST /v1/email/disposable` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.firefox_addons.search()` | `POST /v1/firefox_addons/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geo.ip()` | `POST /v1/geo/ip` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geo.weather()` | `POST /v1/geo/weather` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geo.air_quality()` | `POST /v1/geo/air_quality` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geo.zipcode()` | `POST /v1/geo/zipcode` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geo.airports()` | `POST /v1/geo/airports` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.geo.timezone()` | `POST /v1/geo/timezone` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.github.search()` | `POST /v1/github/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.github.repo()` | `POST /v1/github/repo` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.github.user()` | `POST /v1/github/user` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.github.trending()` | `POST /v1/github/trending` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.github.orgs()` | `POST /v1/github/orgs` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.hacker_news.search()` | `POST /v1/hacker_news/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.hacker_news.item()` | `POST /v1/hacker_news/item` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.hacker_news.user()` | `POST /v1/hacker_news/user` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.huggingface.models()` | `POST /v1/huggingface/models` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.huggingface.datasets()` | `POST /v1/huggingface/datasets` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nominatim.search()` | `POST /v1/nominatim/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nominatim.reverse()` | `POST /v1/nominatim/reverse` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.npm.search()` | `POST /v1/npm/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.npm.package()` | `POST /v1/npm/package` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nuget.search()` | `POST /v1/nuget/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nvd.search()` | `POST /v1/nvd/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nvd.cve()` | `POST /v1/nvd/cve` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.nws.forecast()` | `POST /v1/nws/forecast` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.openalex.works()` | `POST /v1/openalex/works` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.openalex.work()` | `POST /v1/openalex/work` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.openalex.authors()` | `POST /v1/openalex/authors` | 11 | [/apis](https://scrapercompany.com/apis) |
| `client.openalex.author()` | `POST /v1/openalex/author` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.orcid.search()` | `POST /v1/orcid/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.orcid.profile()` | `POST /v1/orcid/profile` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.packagist.search()` | `POST /v1/packagist/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.packagist.package()` | `POST /v1/packagist/package` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pubmed.search()` | `POST /v1/pubmed/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.pubmed.article()` | `POST /v1/pubmed/article` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.reference.universities()` | `POST /v1/reference/universities` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.stack_exchange.search()` | `POST /v1/stackexchange/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.stack_exchange.question()` | `POST /v1/stackexchange/question` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.stack_exchange.user()` | `POST /v1/stackexchange/user` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tech_stack.analyze()` | `POST /v1/tech_stack/analyze` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.tech_stack.rdap()` | `POST /v1/tech_stack/rdap` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.telecom.phone()` | `POST /v1/telecom/phone` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.vscode_marketplace.search()` | `POST /v1/vscode_marketplace/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.vscode_marketplace.extension()` | `POST /v1/vscode_marketplace/extension` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.weather.forecast()` | `GET /v1/weather/forecast` | free | [/apis](https://scrapercompany.com/apis) |
| `client.wikipedia.search()` | `POST /v1/wikipedia/search` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.wikipedia.article()` | `POST /v1/wikipedia/article` | 2 | [/apis](https://scrapercompany.com/apis) |
| `client.wordpress.plugins()` | `POST /v1/wordpress/plugins` | 2 | [/apis](https://scrapercompany.com/apis) |

</details>

<details>
<summary><strong>Datasets, async jobs and account</strong> (31 methods across 5 resources)</summary>

| Method | Endpoint | Credits | Page |
|---|---|---|---|
| `client.datasets.list()` | `GET /v1/datasets` | free | [/apis](https://scrapercompany.com/apis) |
| `client.datasets.get()` | `GET /v1/datasets/{name}` | free | [/apis](https://scrapercompany.com/apis) |
| `client.datasets.latest()` | `GET /v1/datasets/{name}/latest` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.datasets.history()` | `GET /v1/datasets/{name}/history` | 1 | [/apis](https://scrapercompany.com/apis) |
| `client.datasets.download()` | `GET /v1/datasets/{name}/download` | 500 | [/apis](https://scrapercompany.com/apis) |
| `client.async_jobs.operations()` | `GET /v1/async/operations` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.get_callback_secret()` | `GET /v1/async/callback-secret` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.rotate_callback_secret()` | `POST /v1/async/callback-secret/rotate` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.list()` | `GET /v1/async/jobs` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.submit()` | `POST /v1/async/jobs` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.get()` | `GET /v1/async/jobs/{job_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.cancel()` | `DELETE /v1/async/jobs/{job_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.list_destinations()` | `GET /v1/async/destinations` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.create_destination()` | `POST /v1/async/destinations` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.get_destination()` | `GET /v1/async/destinations/{destination_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.delete_destination()` | `DELETE /v1/async/destinations/{destination_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.list_schedules()` | `GET /v1/async/schedules` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.create_schedule()` | `POST /v1/async/schedules` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.get_schedule()` | `GET /v1/async/schedules/{schedule_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.update_schedule()` | `PUT /v1/async/schedules/{schedule_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.delete_schedule()` | `DELETE /v1/async/schedules/{schedule_id}` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.async_jobs.run_schedule()` | `POST /v1/async/schedules/{schedule_id}/run` | free | [/docs/reference](https://scrapercompany.com/docs/reference) |
| `client.markets.list()` | `GET /v1/markets` | free | [/docs/reference/markets](https://scrapercompany.com/docs/reference/markets) |
| `client.account.usage()` | `GET /v1/usage` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.list_requests()` | `GET /v1/requests` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.get_request()` | `GET /v1/requests/{request_id}` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.billing()` | `GET /v1/billing` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.billing_ledger()` | `GET /v1/billing/ledger` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.account.billing_plans()` | `GET /v1/billing/plans` | free | [/docs/reference/usage](https://scrapercompany.com/docs/reference/usage) |
| `client.stored_rates.list()` | `GET /v1/rates/stored` | free | [/docs/reference/stored-rates](https://scrapercompany.com/docs/reference/stored-rates) |
| `client.stored_rates.status()` | `GET /v1/storage/status` | free | [/docs/reference/stored-rates](https://scrapercompany.com/docs/reference/stored-rates) |

</details>
<!-- END:methods -->

For an endpoint the SDK does not wrap yet, use the escape hatch, which keeps auth, retries, errors and credit reporting: `client.request("POST", "/v1/some/endpoint", json={...})`.

## DX helpers & drop-in migration shims

**Credit guardrails (`on_charge` & `max_credits`)**, **async job polling (`wait_for_job`)**, and **zero-dep CSV/JSONL exports**:

```python
from scrapercompany import ScraperCompany, to_csv, to_jsonl

guarded = ScraperCompany(
    max_credits=50,
    on_charge=lambda info: print(info.path, info.credits_charged, info.credits_remaining),
)
page = guarded.web_scraping.scrape(url="https://example.com", format="markdown")
csv_text = to_csv([{"url": page.data["url"], "status": page.data["status_code"]}])
jsonl_text = to_jsonl([page.data])
```

**Drop-in SerpApi & Firecrawl shims**:

```python
from scrapercompany.compat.serpapi import GoogleSearch
from scrapercompany.compat.firecrawl import FirecrawlApp

serp = GoogleSearch({"q": "coffee austin", "gl": "us"}).get_dict()
doc = FirecrawlApp().scrape_url("https://example.com", params={"formats": ["markdown"]})
```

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
    http_client=httpx.Client(proxy="http://localhost:8080"),  # bring your own httpx client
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
- The API is in beta: see the [status page](https://status.scrapercompany.com) and the [changelog](https://scrapercompany.com/docs/resources/changelog) for current behaviour and limits.
- Keep your key on the server. This client is meant for back-end code, not browsers.
- This package is generated from the [OpenAPI spec](https://scrapercompany.com/openapi.json) and covers all of it. If you spot a mismatch with the live API, [tell support](https://scrapercompany.com/contact).

## Links

[Website](https://scrapercompany.com) · [Docs](https://scrapercompany.com/docs) · [API reference](https://scrapercompany.com/docs/reference) · [Pricing and credits](https://scrapercompany.com/pricing) · [OpenAPI spec](https://scrapercompany.com/openapi.json) · [Status](https://status.scrapercompany.com) · [Support](https://scrapercompany.com/contact) · [TypeScript client](https://www.npmjs.com/package/scrapercompany)

MIT licensed.
