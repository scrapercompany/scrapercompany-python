"""Hand-maintained naming layer + deterministic fallback resolver for the generated SDK surface.

The OpenAPI spec says *what* each operation does; this file decides where it
lives in the SDK (``client.<resource>.<method>``) and which scrapercompany.com
pages the README and docstrings link to. Everything else is generated from
``spec/openapi.json`` by ``tools/generate.py``.

Existing resource/method pairs listed in ``OPERATIONS`` are preserved verbatim
for 100% backwards compatibility. New operations not explicitly listed in
``OPERATIONS`` are automatically grouped by OpenAPI tag / path prefix into
clean, collision-free, predictable resource and method names.
"""

from __future__ import annotations

import keyword
import re
from typing import Any, Optional

SITE = "https://scrapercompany.com"

# Group ordering for READMEs and modular generated files.
GROUPS: list[tuple[str, str]] = [
    ("travel", "Hotels, flights, rentals and travel"),
    ("web", "Web scraping and screenshots"),
    ("search", "Search, maps, trends, ads and SEO"),
    ("ecommerce", "E-commerce, retail and marketplaces"),
    ("social", "Social media, video, music and creators"),
    ("jobs", "Jobs and careers"),
    ("real_estate", "Real estate"),
    ("events", "Events and ticketing"),
    ("finance", "Finance, crypto, banking and compliance"),
    ("business", "Company registries, B2B intel and government"),
    ("developer", "Developer, packages, science and reference"),
    ("data", "Datasets, async jobs and account"),
]

# Resource -> display metadata. ``group`` orders the README tables and modular files,
# ``landing`` is the marketing page that sells that API ("" = none).
RESOURCES: dict[str, dict[str, str]] = {
    # --- Hotels, rentals and flights ------------------------------------------------
    "google_hotels": {"group": "travel", "title": "Google Hotels", "landing": "/google-hotels-api"},
    "google_flights": {"group": "travel", "title": "Google Flights", "landing": "/google-flights-api"},
    "booking": {"group": "travel", "title": "Booking.com", "landing": "/booking-com-api"},
    "expedia": {"group": "travel", "title": "Expedia", "landing": "/expedia-api"},
    "hotels_com": {"group": "travel", "title": "Hotels.com", "landing": "/hotels-com-api"},
    "agoda": {"group": "travel", "title": "Agoda", "landing": "/agoda-api"},
    "tripadvisor": {"group": "travel", "title": "Tripadvisor", "landing": "/tripadvisor-api"},
    "hostelworld": {"group": "travel", "title": "Hostelworld", "landing": "/apis"},
    "airbnb": {"group": "travel", "title": "Airbnb", "landing": "/airbnb-api"},
    "vrbo": {"group": "travel", "title": "Vrbo", "landing": "/vrbo-api"},
    "official": {"group": "travel", "title": "Official hotel sites (direct rates)", "landing": "/hotel-direct-rates-api"},
    "ota": {"group": "travel", "title": "Cross-source comparison", "landing": "/use-cases/rate-parity-monitoring"},
    "calendar_jobs": {"group": "travel", "title": "Calendar batch jobs", "landing": "/use-cases/competitor-rate-shopping"},
    # --- Web scraping & screenshots -------------------------------------------------
    "web_scraping": {"group": "web", "title": "Web Scraping", "landing": "/apis"},
    "screenshots": {"group": "web", "title": "Screenshots", "landing": "/apis"},
    # --- Search, maps, trends -------------------------------------------------------
    "google_search": {"group": "search", "title": "Google Search, News, Images and Videos", "landing": "/google-search-api"},
    "bing": {"group": "search", "title": "Bing", "landing": "/serp-api"},
    "google_maps": {"group": "search", "title": "Google Maps", "landing": "/google-maps-api"},
    "google_trends": {"group": "search", "title": "Google Trends", "landing": "/google-trends-api"},
    "google_shopping": {"group": "search", "title": "Google Shopping", "landing": "/serp-api"},
    # --- Jobs -----------------------------------------------------------------------
    "google_jobs": {"group": "jobs", "title": "Google Jobs", "landing": "/serp-api"},
    "linkedin": {"group": "jobs", "title": "LinkedIn", "landing": "/linkedin-jobs-api"},
    "indeed": {"group": "jobs", "title": "Indeed", "landing": "/indeed-api"},
    "careers": {"group": "jobs", "title": "Company careers boards", "landing": "/apis"},
    # --- Retail, apps, video --------------------------------------------------------
    "amazon": {"group": "ecommerce", "title": "Amazon", "landing": "/amazon-api"},
    "walmart": {"group": "ecommerce", "title": "Walmart", "landing": "/walmart-api"},
    "shopify": {"group": "ecommerce", "title": "Shopify", "landing": "/apis"},
    "google_play": {"group": "ecommerce", "title": "Google Play", "landing": "/google-play-api"},
    "app_store": {"group": "ecommerce", "title": "Apple App Store", "landing": "/app-store-api"},
    "youtube": {"group": "social", "title": "YouTube", "landing": "/youtube-api"},
    # --- Real estate ----------------------------------------------------------------
    "zillow": {"group": "real_estate", "title": "Zillow", "landing": "/apis"},
    "redfin": {"group": "real_estate", "title": "Redfin", "landing": "/apis"},
    "realtor": {"group": "real_estate", "title": "Realtor.com", "landing": "/apis"},
    "crexi": {"group": "real_estate", "title": "Crexi", "landing": "/apis"},
    "streeteasy": {"group": "real_estate", "title": "StreetEasy", "landing": "/apis"},
    # --- Account, datasets, async jobs and reference data ---------------------------
    "datasets": {"group": "data", "title": "Datasets", "landing": "/apis"},
    "async_jobs": {"group": "data", "title": "Async jobs, destinations and schedules", "landing": "/docs/reference"},
    "markets": {"group": "data", "title": "Markets", "landing": "/docs/reference/markets"},
    "account": {"group": "data", "title": "Usage, request history and billing", "landing": "/docs/reference/usage"},
    "stored_rates": {"group": "data", "title": "Stored rates", "landing": "/docs/reference/stored-rates"},
}

HOTEL_REVIEWS_LANDING = "/hotel-reviews-api"

# Explicit operationId -> (resource, method, docs reference slug[, landing override])
# Methods are snake_case here; the TypeScript SDK camelCases them.
# All 86 original operations are preserved verbatim for backwards compatibility.
OPERATIONS: dict[str, tuple] = {
    # Google Hotels
    "search_properties": ("google_hotels", "find_property", "search"),
    "google_hotels_search": ("google_hotels", "search", "hotels-destination-search"),
    "google_hotels_property_details": ("google_hotels", "property_details", "hotels-property"),
    "google_hotels_resolve": ("google_hotels", "resolve", "hotels-resolve"),
    "google_hotels_reviews": ("google_hotels", "reviews", "google-hotels-reviews", HOTEL_REVIEWS_LANDING),
    "google_calendar": ("google_hotels", "calendar", "calendar"),
    "google_stay": ("google_hotels", "stay", "stay"),
    "google_offers": ("google_hotels", "offers", "offers"),
    "google_room_matrix": ("google_hotels", "rooms", "rooms"),
    "serp_google_hotels": ("google_hotels", "serp_search", "serp-google-hotels"),
    "serp_google_hotels_property": ("google_hotels", "serp_property", "serp-google-hotels-property"),
    "serp_google_hotels_calendar": ("google_hotels", "serp_calendar", "serp-google-hotels-calendar"),
    # Google Flights
    "serp_google_flights": ("google_flights", "search", "google-flights"),
    "serp_google_flights_return": ("google_flights", "return_flights", "google-flights-return"),
    "serp_google_flights_booking": ("google_flights", "booking_options", "google-flights-booking"),
    "serp_google_flights_location_search": ("google_flights", "locations", "google-flights-locations"),
    "serp_google_flights_calendar": ("google_flights", "calendar", "google-flights-calendar"),
    "serp_google_flights_explore": ("google_flights", "explore", "google-flights-explore"),
    # Booking.com
    "booking_search": ("booking", "search", "booking-search"),
    "booking_calendar": ("booking", "calendar", "booking-calendar"),
    "booking_rooms": ("booking", "rooms", "booking-rooms"),
    "booking_reviews": ("booking", "reviews", "booking-reviews", HOTEL_REVIEWS_LANDING),
    "booking_hotels": ("booking", "hotels", "booking-hotels"),
    "booking_rooms_calendar": ("booking", "rooms_calendar", "booking-rooms-calendar"),
    # Expedia
    "expedia_search": ("expedia", "search", "expedia-search"),
    "expedia_rates": ("expedia", "rates", "expedia-rates"),
    "expedia_reviews": ("expedia", "reviews", "expedia-reviews", HOTEL_REVIEWS_LANDING),
    # Hotels.com
    "hotels_search": ("hotels_com", "search", "hotels-search"),
    "hotels_price": ("hotels_com", "price", "hotels-price"),
    "hotels_rooms": ("hotels_com", "rooms", "hotels-rooms"),
    "hotels_reviews": ("hotels_com", "reviews", "hotels-com-reviews", HOTEL_REVIEWS_LANDING),
    # Agoda
    "agoda_search": ("agoda", "search", "agoda-search"),
    "agoda_rooms": ("agoda", "rooms", "agoda-rooms"),
    "agoda_reviews": ("agoda", "reviews", "agoda-reviews", HOTEL_REVIEWS_LANDING),
    # Tripadvisor
    "tripadvisor_search": ("tripadvisor", "search", "tripadvisor-search"),
    "tripadvisor_prices": ("tripadvisor", "prices", "tripadvisor-prices"),
    "tripadvisor_reviews": ("tripadvisor", "reviews", "tripadvisor-reviews", HOTEL_REVIEWS_LANDING),
    "tripadvisor_details": ("tripadvisor", "details", "tripadvisor-details"),
    # Hostelworld
    "hostelworld_rooms": ("hostelworld", "rooms", "hostelworld-rooms"),
    "hostelworld_reviews": ("hostelworld", "reviews", "hostelworld-reviews", HOTEL_REVIEWS_LANDING),
    # Airbnb
    "serp_airbnb": ("airbnb", "search", "airbnb-search"),
    "airbnb_search_get": ("airbnb", "search_get", "airbnb-search-get"),
    "airbnb_calendar": ("airbnb", "calendar", "airbnb-calendar"),
    "serp_airbnb_property_availability_calendar": ("airbnb", "availability_calendar", "serp-airbnb-calendar"),
    "airbnb_reviews": ("airbnb", "reviews", "airbnb-reviews", HOTEL_REVIEWS_LANDING),
    # Vrbo
    "vrbo_search": ("vrbo", "search", "vrbo-search"),
    "vrbo_quote": ("vrbo", "quote", "vrbo-quote"),
    "vrbo_calendar": ("vrbo", "calendar", "vrbo-calendar"),
    "vrbo_reviews": ("vrbo", "reviews", "vrbo-reviews", HOTEL_REVIEWS_LANDING),
    # Official sites and cross-source
    "official_rates": ("official", "rates", "official"),
    "ota_compare": ("ota", "compare", "ota-compare"),
    "ota_source_matrix": ("ota", "sources", "ota-sources"),
    # Calendar batch jobs
    "submit_calendar_job": ("calendar_jobs", "submit", "jobs-create"),
    "get_calendar_job": ("calendar_jobs", "get", "jobs-get"),
    # Web scraping & screenshots
    "scrape": ("web_scraping", "scrape", "scrape"),
    "screenshot": ("screenshots", "capture", "screenshot"),
    "screenshot_get": ("screenshots", "get", "screenshot-get"),
    # Google Search family
    "google_search": ("google_search", "search", "google-search"),
    "google_autocomplete": ("google_search", "autocomplete", "google-autocomplete"),
    "google_news": ("google_search", "news", "news"),
    "google_images": ("google_search", "images", "google-images"),
    "google_videos": ("google_search", "videos", "google-videos"),
    "google_rank": ("google_search", "rank", "google-rank"),
    "google_patents": ("google_search", "patents", "google-patents"),
    "google_finance": ("google_search", "finance", "google-finance"),
    "google_shorts": ("google_search", "shorts", "google-shorts"),
    # Bing
    "bing_search": ("bing", "search", "bing-search"),
    "bing_news": ("bing", "news", "bing-news"),
    "bing_images": ("bing", "images", "bing-images"),
    "bing_videos": ("bing", "videos", "bing-videos"),
    "bing_shopping": ("bing", "shopping", "bing-shopping"),
    # Google Maps / Trends / Shopping
    "google_maps_search": ("google_maps", "search", "maps-search"),
    "google_maps_detail": ("google_maps", "detail", "maps-detail"),
    "google_maps_leads": ("google_maps", "leads", "maps-leads"),
    "maps_reviews": ("google_maps", "reviews", "maps-reviews"),
    "maps_photos": ("google_maps", "photos", "maps-photos"),
    "google_trends_interest": ("google_trends", "interest", "trends-interest"),
    "google_trends_related": ("google_trends", "related", "trends-related"),
    "google_trends_trending": ("google_trends", "trending", "trends-trending"),
    "google_shopping_search": ("google_shopping", "search", "shopping-search"),
    # Jobs & LinkedIn
    "google_jobs_search": ("google_jobs", "search", "jobs-search"),
    "linkedin_jobs": ("linkedin", "jobs", "linkedin-jobs"),
    "linkedin_job": ("linkedin", "job", "linkedin-job"),
    "linkedin_profile": ("linkedin", "profile", "linkedin-profile"),
    "linkedin_company": ("linkedin", "company", "linkedin-company"),
    "linkedin_post": ("linkedin", "post", "linkedin-post"),
    "linkedin_employees": ("linkedin", "employees", "linkedin-employees"),
    "indeed_jobs": ("indeed", "jobs", "indeed-jobs"),
    "careers_jobs": ("careers", "jobs", "careers-jobs"),
    "careers_detect": ("careers", "detect", "careers-detect"),
    # Retail, apps, video
    "amazon_search": ("amazon", "search", "amazon-search"),
    "amazon_reviews": ("amazon", "reviews", "amazon-reviews"),
    "amazon_bestsellers": ("amazon", "bestsellers", "amazon-bestsellers"),
    "walmart_search": ("walmart", "search", "walmart-search"),
    "walmart_reviews": ("walmart", "reviews", "walmart-reviews"),
    "walmart_product": ("walmart", "product", "walmart-product"),
    "walmart_sellers": ("walmart", "sellers", "walmart-sellers"),
    "google_play_app": ("google_play", "app", "google-play-app"),
    "google_play_reviews": ("google_play", "reviews", "google-play-reviews"),
    "google_play_search": ("google_play", "search", "google-play-search"),
    "app_store_app": ("app_store", "app", "app-store-app"),
    "app_store_reviews": ("app_store", "reviews", "app-store-reviews"),
    "app_store_search": ("app_store", "search", "app-store-search"),
    "appstore_charts": ("app_store", "charts", "app-store-charts"),
    "youtube_search": ("youtube", "search", "youtube-search"),
    "youtube_video": ("youtube", "video", "youtube-video"),
    "youtube_transcript": ("youtube", "transcript", "youtube-transcript"),
    "youtube_comments": ("youtube", "comments", "youtube-comments"),
    "youtube_channel": ("youtube", "channel", "youtube-channel"),
    "youtube_playlist": ("youtube", "playlist", "youtube-playlist"),
    "youtube_trending": ("youtube", "trending", "youtube-trending"),
    "youtube_channels": ("youtube", "channels", "youtube-channels"),
    # Async jobs
    "async_operations": ("async_jobs", "operations", "async-operations"),
    "get_async_callback_secret": ("async_jobs", "get_callback_secret", "async-callback-secret"),
    "rotate_async_callback_secret": ("async_jobs", "rotate_callback_secret", "async-callback-secret-rotate"),
    "list_async_jobs": ("async_jobs", "list", "async-jobs-list"),
    "submit_async_job": ("async_jobs", "submit", "async-jobs-submit"),
    "get_async_job": ("async_jobs", "get", "async-jobs-get"),
    "cancel_async_job": ("async_jobs", "cancel", "async-jobs-cancel"),
    "list_async_destinations": ("async_jobs", "list_destinations", "async-destinations-list"),
    "create_async_destination": ("async_jobs", "create_destination", "async-destinations-create"),
    "get_async_destination": ("async_jobs", "get_destination", "async-destinations-get"),
    "delete_async_destination": ("async_jobs", "delete_destination", "async-destinations-delete"),
    "list_async_schedules": ("async_jobs", "list_schedules", "async-schedules-list"),
    "create_async_schedule": ("async_jobs", "create_schedule", "async-schedules-create"),
    "get_async_schedule": ("async_jobs", "get_schedule", "async-schedules-get"),
    "update_async_schedule": ("async_jobs", "update_schedule", "async-schedules-update"),
    "delete_async_schedule": ("async_jobs", "delete_schedule", "async-schedules-delete"),
    "run_async_schedule": ("async_jobs", "run_schedule", "async-schedules-run"),
    # Datasets
    "datasets_list": ("datasets", "list", "datasets-list"),
    "datasets_get": ("datasets", "get", "datasets-get"),
    "datasets_latest": ("datasets", "latest", "datasets-latest"),
    "datasets_history": ("datasets", "history", "datasets-history"),
    "datasets_download": ("datasets", "download", "datasets-download"),
    # Account and reference data
    "list_markets": ("markets", "list", "markets"),
    "customer_usage": ("account", "usage", "usage"),
    "customer_request_history": ("account", "list_requests", "requests"),
    "customer_request_detail": ("account", "get_request", "request-detail"),
    "billing_summary": ("account", "billing", "billing"),
    "billing_ledger": ("account", "billing_ledger", "billing-ledger"),
    "billing_plans": ("account", "billing_plans", "billing-plans"),
    "stored_rates": ("stored_rates", "list", "stored-rates"),
    "storage_status": ("stored_rates", "status", "storage-status"),
}

# Operations whose spec marks an Idempotency-Key header as required. The SDK
# generates one per call when the caller does not pass their own, so retries of
# the same call reuse it and cannot create a second job.
AUTO_IDEMPOTENCY = {"submit_calendar_job", "submit_async_job"}

# Enum lists with more values than this become a named type alias instead of an
# inline literal union.
ENUM_ALIAS_THRESHOLD = 12

# Example values for required path/query parameters the spec gives no example for.
# Only used to build the contract-test fixtures (fixtures/manifest.json).
FIXTURE_FALLBACKS: dict[str, Any] = {
    "token": "ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ",
    "request_id": "req_0123456789abcdef0123456789abcdef",
    "job_id": "job_0123456789abcdef0123456789abcdef",
    "destination_id": "dest_0123456789abcdef0123456789abcdef",
    "schedule_id": "sched_0123456789abcdef0123456789abcdef",
    "name": "us-hotels-sample",
    "item_id": "item_0123456789abcdef",
    "lat": 40.7128,
    "lon": -74.006,
}

# --------------------------------------------------------------------------------------
# Automatic resource & method resolution for all remaining operations
# --------------------------------------------------------------------------------------

# Multi-source umbrella tags whose operations are split into per-source resources
# using their URL path segment (e.g. /v1/zillow/search -> zillow.search).
UMBRELLA_PATH_TAGS = {
    "Real estate",
    "Marketplace",
    "Dining & Delivery",
    "Automotive",
    "Corporate & Domain Intel",
    "Banking & Compliance",
    "Geo & Reference Intel",
    "Flights",
}

# Clean resource name overrides for specific OpenAPI tags.
TAG_RESOURCE_OVERRIDES: dict[str, str] = {
    "1688": "alibaba1688",
    "Amadeus compatibility": "amadeus",
    "Apartments.com": "apartments",
    "Apple Podcasts": "podcasts",
    "Arbeitnow Jobs": "arbeitnow",
    "Bayt Jobs": "bayt",
    "Brazil ComexStat": "comexstat",
    "CFPB Consumer Complaints": "cfpb",
    "CMS NPI Registry": "npi",
    "California State Bar": "california_bar",
    "Car rental": "car_rental",
    "Cruises": "cruisemapper",
    "Dice Jobs": "dice",
    "Email Verifier": "email_verifier",
    "GitHub Orgs": "github",
    "Google Ads Transparency": "google_ads",
    "Grants.gov": "grants_gov",
    "Home Depot": "homedepot",
    "Industrial Suppliers": "thomasnet",
    "Internet Archive": "archive",
    "Keyword Research": "keywords",
    "Kick.com": "kick",
    "LinkedIn Ad Library": "linkedin_ads",
    "Meta Ad Library": "meta_ads",
    "Meta Threads": "threads",
    "NHTSA Vehicles": "nhtsa",
    "NVD CVE": "nvd",
    "NWS Weather": "nws",
    "Naukri Jobs": "naukri",
    "Naver Search": "naver",
    "Norway Companies (BRREG)": "norway_brreg",
    "Odds Comparison": "odds",
    "OpenStreetMap Nominatim": "nominatim",
    "OpenVC Investors": "openvc",
    "Product Recalls": "recalls",
    "Rakuten Travel": "rakuten",
    "Remotive Jobs": "remotive",
    "SEC EDGAR": "sec_edgar",
    "SEEK Jobs": "seek",
    "StepStone Jobs": "stepstone",
    "Switzerland Companies (ZEFIX)": "switzerland_zefix",
    "Tech Stack & RDAP": "tech_stack",
    "Trip.com": "tripcom",
    "UK Charity Commission": "uk_charities",
    "UK Contracts Finder": "uk_contracts",
    "US Federal Register": "federal_register",
    "US Import Records": "importyeti",
    "US Nonprofits (IRS 990)": "us_nonprofits",
    "Upwork Jobs": "upwork",
    "VS Code Marketplace": "vscode_marketplace",
    "Website Contacts": "website_contacts",
    "Yahoo! Travel": "yahoo_travel",
    "lastminute.com": "lastminute",
    "npm Registry": "npm",
    "ClinicalTrials.gov": "clinicaltrials",
    "CMS US Hospitals": "cms_hospitals",
    "CoinPaprika Crypto": "coinpaprika",
    "CrossRef DOIs": "crossref",
    "ESPN Sports": "espn",
    "FDIC US Banks": "fdic",
    "Firefox Add-ons": "firefox_addons",
    "Fotocasa Spain": "fotocasa",
    "GeckoTerminal DEX": "geckoterminal",
    "Himalayas Remote Jobs": "himalayas",
    "Hiring.Cafe Jobs": "hiring_cafe",
    "Hugging Face Hub": "huggingface",
    "Jobicy Remote Jobs": "jobicy",
    "Kleinanzeigen.de": "kleinanzeigen",
    "Naukrigulf Jobs": "naukrigulf",
    "North Data EU Companies": "northdata",
    "Otodom Poland Property": "otodom",
    "Reed UK Jobs": "reed",
    "RemoteOK Jobs": "remoteok",
    "Subito.it Italy": "subito",
    "US Congress Disclosures": "us_congress",
    "Wellfound Jobs": "wellfound",
    "WordPress Plugins": "wordpress",
    "Xing Jobs": "xing",
    "Y Combinator Directory": "ycombinator",
}

# Map resource or tag to README/module group.
TAG_GROUP_OVERRIDES: dict[str, str] = {
    # Travel
    "Amadeus compatibility": "travel",
    "Attractions": "travel",
    "Aviation": "travel",
    "Car rental": "travel",
    "Cruises": "travel",
    "FlightStats": "travel",
    "Flights": "travel",
    "FlixBus": "travel",
    "GetYourGuide": "travel",
    "Ikyu": "travel",
    "Jalan": "travel",
    "Klook": "travel",
    "Maritime": "travel",
    "OpenTable": "travel",
    "Rakuten Travel": "travel",
    "Ryanair": "travel",
    "Tiqets": "travel",
    "Trip.com": "travel",
    "Trivago": "travel",
    "Viator": "travel",
    "Yahoo! Travel": "travel",
    "Yanolja": "travel",
    "ZenHotels": "travel",
    "lastminute.com": "travel",
    # Web
    "Web Scraping": "web",
    "Screenshots": "web",
    # Search, Ads, SEO
    "DuckDuckGo": "search",
    "Google Ads Transparency": "search",
    "Keyword Research": "search",
    "LinkedIn Ad Library": "search",
    "Meta Ad Library": "search",
    "Naver Search": "search",
    "Similarweb": "search",
    "Yahoo": "search",
    # E-commerce & Retail
    "Kickstarter": "ecommerce",
    "Kleinanzeigen.de": "ecommerce",
    "Open Food Facts": "ecommerce",
    "Subito.it Italy": "ecommerce",
    "1688": "ecommerce",
    "Automotive": "ecommerce",
    "CarGurus": "ecommerce",
    "Dining & Delivery": "ecommerce",
    "Home Depot": "ecommerce",
    "Idealo": "ecommerce",
    "Marketplace": "ecommerce",
    "PriceCharting": "ecommerce",
    "Product Recalls": "ecommerce",
    "Reverb": "ecommerce",
    "Shopify": "ecommerce",
    "TCGplayer": "ecommerce",
    "Target": "ecommerce",
    "Vinted": "ecommerce",
    "Zalando": "ecommerce",
    "eBay": "ecommerce",
    # Social, video, music, creators
    "AniList": "social",
    "Apple Podcasts": "social",
    "Bilibili": "social",
    "Bluesky": "social",
    "Dribbble": "social",
    "Facebook Pages": "social",
    "Genius Music": "social",
    "Goodreads": "social",
    "Instagram": "social",
    "Kick.com": "social",
    "Letterboxd": "social",
    "Linktree": "social",
    "Meta Threads": "social",
    "Pexels": "social",
    "Pinterest": "social",
    "Snapchat": "social",
    "SoundCloud": "social",
    "Spotify": "social",
    "Steam": "social",
    "Substack": "social",
    "Telegram": "social",
    "TikTok": "social",
    "Truth Social": "social",
    "Twitch": "social",
    "X": "social",
    "Zalo": "social",
    # Jobs
    "Himalayas Remote Jobs": "jobs",
    "Hiring.Cafe Jobs": "jobs",
    "Jobicy Remote Jobs": "jobs",
    "Naukrigulf Jobs": "jobs",
    "Reed UK Jobs": "jobs",
    "RemoteOK Jobs": "jobs",
    "Wellfound Jobs": "jobs",
    "Welcome to the Jungle": "jobs",
    "Xing Jobs": "jobs",
    "Arbeitnow Jobs": "jobs",
    "Bayt Jobs": "jobs",
    "Dice Jobs": "jobs",
    "Naukri Jobs": "jobs",
    "Remotive Jobs": "jobs",
    "SEEK Jobs": "jobs",
    "StepStone Jobs": "jobs",
    "Upwork Jobs": "jobs",
    # Real Estate
    "Fotocasa Spain": "real_estate",
    "Otodom Poland Property": "real_estate",
    "US Real Estate Agents": "real_estate",
    "Apartments.com": "real_estate",
    "Domain": "real_estate",
    "OnTheMarket": "real_estate",
    "Properati": "real_estate",
    "Real estate": "real_estate",
    "Rightmove": "real_estate",
    "Zoopla": "real_estate",
    # Events & Betting/Sports
    "ESPN Sports": "events",
    "Transfermarkt": "events",
    "DraftKings": "events",
    "Events": "events",
    "Facebook Events": "events",
    "Meetup": "events",
    "Odds Comparison": "events",
    # Finance & Crypto
    "CoinPaprika Crypto": "finance",
    "FDIC US Banks": "finance",
    "GeckoTerminal DEX": "finance",
    "Banking & Compliance": "finance",
    "CoinGecko": "finance",
    "Crypto Perpetuals": "finance",
    "DEXScreener": "finance",
    "DefiLlama": "finance",
    "Earnings calendar": "finance",
    "Finviz": "finance",
    "SEC EDGAR": "finance",
    "US Treasury": "finance",
    "World Bank": "finance",
    "Yahoo Finance": "finance",
    # Business, B2B, Legal & Government
    "CMS US Hospitals": "business",
    "North Data EU Companies": "business",
    "US Attorneys": "business",
    "US Congress Disclosures": "business",
    "Y Combinator Directory": "business",
    "BBB": "business",
    "Brazil CNPJ": "business",
    "Brazil ComexStat": "business",
    "Businesses for sale": "business",
    "CFPB Consumer Complaints": "business",
    "CMS NPI Registry": "business",
    "California State Bar": "business",
    "Capterra": "business",
    "Clutch": "business",
    "Code Violations": "business",
    "Companies House": "business",
    "Company Enrichment": "business",
    "Corporate & Domain Intel": "business",
    "EPA ECHO": "business",
    "EU TED": "business",
    "Email Verifier": "business",
    "Estonia Companies": "business",
    "FMCSA Carriers": "business",
    "Florida Bar": "business",
    "Florida Sunbiz": "business",
    "Florida UCC": "business",
    "France Companies": "business",
    "France RGE": "business",
    "G2": "business",
    "GLEIF LEI": "business",
    "Grants.gov": "business",
    "Greece GEMI": "business",
    "Industrial Suppliers": "business",
    "NHTSA Vehicles": "business",
    "Norway Companies (BRREG)": "business",
    "OpenVC Investors": "business",
    "People": "business",
    "Portugal Companies": "business",
    "Singapore ACRA": "business",
    "Switzerland Companies (ZEFIX)": "business",
    "Trustpilot": "business",
    "UK Charity Commission": "business",
    "UK Contracts Finder": "business",
    "US Entities": "business",
    "US Federal Register": "business",
    "US Import Records": "business",
    "US Licenses": "business",
    "US Nonprofits (IRS 990)": "business",
    "US Permits": "business",
    "USASpending": "business",
    "Website Contacts": "business",
    # Developer, Science & Reference
    "ClinicalTrials.gov": "developer",
    "CrossRef DOIs": "developer",
    "Firefox Add-ons": "developer",
    "Hugging Face Hub": "developer",
    "WordPress Plugins": "developer",
    "Docker Hub": "developer",
    "Geo & Reference Intel": "developer",
    "GitHub": "developer",
    "GitHub Orgs": "developer",
    "Hacker News": "developer",
    "Internet Archive": "developer",
    "NVD CVE": "developer",
    "NWS Weather": "developer",
    "NuGet": "developer",
    "ORCID": "developer",
    "OpenAlex": "developer",
    "OpenStreetMap Nominatim": "developer",
    "Packagist": "developer",
    "PubMed": "developer",
    "Stack Exchange": "developer",
    "Tech Stack & RDAP": "developer",
    "VS Code Marketplace": "developer",
    "Weather": "developer",
    "Wikipedia": "developer",
    "arXiv": "developer",
    "npm Registry": "developer",
    # Data
    "Async jobs": "data",
    "Datasets": "data",
}

# Client attribute names reserved by ScraperCompany / AsyncScraperCompany.
RESERVED_RESOURCES = {
    "api_key",
    "base_url",
    "timeout",
    "max_retries",
    "max_credits",
    "on_charge",
    "credits_spent",
    "request",
    "close",
    "aclose",
    "with_options",
    "wait_for_job",
    "user_agent",
}

# Extra prefix aliases to strip when forming a clean method name inside a resource.
METHOD_PREFIX_ALIASES: dict[str, tuple[str, ...]] = {
    "sec_edgar": ("sec_edgar_", "sec_"),
    "meta_ads": ("facebook_ads_", "facebook_", "meta_ads_"),
    "linkedin_ads": ("linkedin_ads_",),
    "google_ads": ("google_ads_",),
    "email_verifier": ("email_verifier_", "email_"),
    "website_contacts": ("website_contacts_", "contacts_"),
    "company_enrichment": ("company_enrichment_", "company_"),
    "tech_stack": ("tech_stack_",),
    "alibaba1688": ("alibaba1688_", "1688_"),
    "archive": ("archive_",),
    "aviation": ("aircraft_", "aviation_"),
    "cruisemapper": ("cruisemapper_",),
    "thomasnet": ("thomasnet_",),
    "businesses_for_sale": ("businesses_for_sale_",),
    "facebook_events": ("facebook_events_", "facebook_"),
    "facebook_marketplace": ("facebook_marketplace_",),
    "facebook_pages": ("facebook_page_", "facebook_pages_", "facebook_"),
    "earnings_calendar": ("earnings_calendar_",),
    "keywords": ("keywords_",),
    "odds": ("odds_",),
    "recalls": ("recalls_",),
    "podcasts": ("podcasts_",),
    "npi": ("npi_",),
    "cfpb": ("cfpb_",),
    "federal_register": ("federal_register_",),
    "importyeti": ("importyeti_",),
    "us_nonprofits": ("us_nonprofits_",),
    "uk_charities": ("uk_charities_",),
    "uk_contracts": ("uk_contracts_",),
    "norway_brreg": ("norway_brreg_",),
    "switzerland_zefix": ("switzerland_zefix_",),
    "vscode_marketplace": ("vscode_marketplace_",),
    "npm": ("npm_",),
    "docker_hub": ("dockerhub_", "docker_hub_"),
    "stack_exchange": ("stackexchange_", "stack_exchange_"),
    "truth_social": ("truthsocial_", "truth_social_"),
    "hacker_news": ("hacker_news_",),
    "world_bank": ("world_bank_",),
    "us_treasury": ("us_treasury_",),
    "google_play": ("google_play_",),
    "app_store": ("app_store_", "appstore_"),
    "nhtsa": ("nhtsa_",),
    "nvd": ("nvd_",),
    "nws": ("nws_",),
    "genius_music": ("genius_",),
    "ebay": ("ebay_",),
    "welcome_to_the_jungle": ("wttj_",),
}


def slugify_ident(text: str) -> str:
    """Turn an arbitrary label or path segment into a valid snake_case identifier."""
    s = re.sub(r"[^0-9A-Za-z]+", "_", text).strip("_").lower()
    if not s:
        s = "misc"
    if s[0].isdigit():
        s = f"r_{s}"
    if keyword.iskeyword(s):
        s = f"{s}_"
    return s


def _path_source_segment(path: str) -> str:
    parts = [p for p in path.split("/") if p and not p.startswith("{")]
    if parts and parts[0] == "v1":
        parts = parts[1:]
    if parts and parts[0] in ("ota", "retail", "serp") and len(parts) > 1:
        return parts[1]
    return parts[0] if parts else "misc"


def _strip_prefix(op_id: str, resource: str) -> str:
    prefixes = METHOD_PREFIX_ALIASES.get(resource, ()) + (f"{resource}_", f"{resource.replace('_', '')}_")
    method = op_id
    for pref in prefixes:
        if method.startswith(pref) and len(method) > len(pref):
            method = method[len(pref) :]
            break
    method = slugify_ident(method)
    return method


def resolve_operation(
    op_id: str,
    http: str,
    path: str,
    tags: list[str],
    dynamic_resources: dict[str, dict[str, str]],
) -> tuple[str, str, str, str]:
    """Return ``(resource, method, docs_slug, landing)`` for any operation in the spec.

    Explicit ``OPERATIONS`` entries win verbatim; everything else is derived
    deterministically from its OpenAPI tag and URL path, registering resource
    metadata into ``dynamic_resources`` when needed.
    """
    if op_id in OPERATIONS:
        conf = OPERATIONS[op_id]
        resource, method, slug = conf[:3]
        landing = conf[3] if len(conf) > 3 else RESOURCES[resource]["landing"]
        return resource, method, slug, landing

    tag = tags[0] if tags else "Misc"
    if tag in UMBRELLA_PATH_TAGS:
        seg = _path_source_segment(path)
        resource = slugify_ident(seg)
        title = resource.replace("_", " ").title()
    elif tag in TAG_RESOURCE_OVERRIDES:
        resource = TAG_RESOURCE_OVERRIDES[tag]
        title = tag
    else:
        resource = slugify_ident(tag)
        title = tag

    if resource in RESERVED_RESOURCES:
        resource = f"{resource}_api"

    if resource not in RESOURCES and resource not in dynamic_resources:
        group = TAG_GROUP_OVERRIDES.get(tag, "business")
        dynamic_resources[resource] = {
            "group": group,
            "title": title,
            "landing": "/apis",
        }

    method = _strip_prefix(op_id, resource)
    slug = op_id.replace("_", "-")
    meta = RESOURCES.get(resource) or dynamic_resources[resource]
    landing = meta["landing"]
    return resource, method, slug, landing
