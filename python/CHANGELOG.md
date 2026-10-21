# Changelog

All notable changes to the Python client are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/) (breaking changes before 1.0 bump the minor version).

## [0.1.0] - Unreleased

First release.

### Added
- `ScraperCompany` and `AsyncScraperCompany` clients covering every operation in the ScraperCompany OpenAPI
  spec (93 operations): Google Hotels, Google Flights, Booking.com, Expedia, Hotels.com, Agoda, Tripadvisor,
  Hostelworld, Airbnb, Vrbo (search, quotes and availability calendars), hotel reviews, official-site direct rates, OTA comparison, calendar batch jobs,
  Google Search/Maps/Trends, jobs, retail, app stores, YouTube, Trustpilot and G2 reviews, Rightmove and Domain.com.au listings, usage and billing.
- `ApiResponse` with `data`, `credits_charged`, `credits_remaining`, `request_id`, `status_code`, `headers`
  and `attempts`.
- Typed exceptions per HTTP status, plus connection and timeout errors.
- Retries with exponential backoff on 429, 500, 502, 503, 504 and connection failures before a response starts (never after the headers arrive); `Idempotency-Key` generated
  and reused for `calendar_jobs.submit`.
- `TypedDict` models for every response and request schema (`scrapercompany.types`), generated from the spec.
