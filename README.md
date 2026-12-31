# ScraperCompany Python library

[![CI](https://github.com/scrapercompany/scrapercompany-python/actions/workflows/ci.yml/badge.svg)](https://github.com/scrapercompany/scrapercompany-python/actions/workflows/ci.yml)

The official Python client for the [ScraperCompany API](https://scrapercompany.com): live hotel rates from Google Hotels, Booking.com, Expedia, Hotels.com, Agoda, Tripadvisor, Airbnb and Vrbo, Google Flights itineraries, guest reviews and hotels' own direct booking-engine rates, plus Google Search, Maps and Trends, jobs, retail, app-store, YouTube, review-site and real-estate data, as JSON.

Sync and async clients, typed end to end, covering all **598 operations across 222 modular resources** in the [OpenAPI spec](https://scrapercompany.com/openapi.json). Every response reports the credits it used, errors are typed per HTTP status, and 429/5xx responses are retried with exponential backoff. Includes credit guardrails (`on_charge`, `max_credits`), async job polling (`wait_for_job`), zero-dep `to_csv`/`to_jsonl` helpers, and 1-line drop-in compatibility shims for **SerpApi** (`scrapercompany.compat.serpapi`) and **Firecrawl** (`scrapercompany.compat.firecrawl`).

## Install

```bash
pip install scrapercompany
```

> The package is not on PyPI yet. Until then, install from this repository:
> `pip install "git+https://github.com/scrapercompany/scrapercompany-python.git#subdirectory=python"`

Python 3.9 or newer. Create an API key at [scrapercompany.com](https://scrapercompany.com) and export it:

```bash
export SCRAPERCOMPANY_API_KEY="sk_your_key"
```

## Quickstart

```python
from scrapercompany import ScraperCompany

client = ScraperCompany()  # reads SCRAPERCOMPANY_API_KEY; talks to https://api.scrapercompany.com

match = client.google_hotels.find_property(name="Hilton Chicago", city="Chicago")
calendar = client.google_hotels.calendar(token=match.data["matches"][0]["token"], days=90)
print(calendar.data["rates"][0]["rate"], calendar.credits_charged, calendar.credits_remaining)

# Any public URL as clean Markdown:
page = client.web_scraping.scrape(url="https://example.com", format="markdown")

# Drop-in Firecrawl / SerpApi shims:
# from scrapercompany.compat.firecrawl import FirecrawlApp
# from scrapercompany.compat.serpapi import GoogleSearch
```

Async: `from scrapercompany import AsyncScraperCompany` and `await` the same methods.

Full usage, every method with its credit cost, errors and retries: [python/README.md](python/README.md). API docs: [scrapercompany.com/docs](https://scrapercompany.com/docs).

## Repository layout

The SDK surface is **generated** from [`spec/openapi.json`](spec/openapi.json) (a snapshot of the live spec) by [`tools/generate.py`](tools/generate.py); only the transport, retries, errors and client are hand-written. Method names live in [`tools/sdk_config.py`](tools/sdk_config.py).

```
python/      the PyPI package (src/scrapercompany, tests)
spec/        snapshot of https://scrapercompany.com/openapi.json
tools/       generator, naming config, spec fetch, link check, fake API and smoke test
fixtures/    contract-test fixtures built from the spec's own examples (generated)
docs/        DEVELOPING.md, SPEC_GAPS.md (generated)
```

See [docs/DEVELOPING.md](docs/DEVELOPING.md) to regenerate and test, and [RELEASING.md](RELEASING.md) for releases.

ScraperCompany is an independent company. It is not affiliated with Google, Booking.com, Expedia, Hotels.com, Agoda, Tripadvisor, Airbnb, Vrbo or the other sites it collects public data from, and its APIs are not their official APIs.

## License

[MIT](LICENSE)
