"""Hand-maintained naming layer for the generated SDK surface.

The OpenAPI spec says *what* each operation does; this file decides where it
lives in the SDK (``client.<resource>.<method>``) and which scrapercompany.com
pages the README and docstrings link to. Everything else is generated from
``spec/openapi.json`` by ``tools/generate.py``.

``generate.py`` fails when the spec contains an operation that is missing here,
so a spec update forces a naming decision instead of silently shipping a
generated name nobody chose.
"""

from __future__ import annotations

SITE = "https://scrapercompany.com"

# Resource -> display metadata. ``group`` orders the README tables (travel first),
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
    # --- Search, maps, trends -------------------------------------------------------
    "google_search": {"group": "search", "title": "Google Search, News, Images and Videos", "landing": "/google-search-api"},
    "bing": {"group": "search", "title": "Bing", "landing": "/serp-api"},
    "google_maps": {"group": "search", "title": "Google Maps", "landing": "/google-maps-api"},
    "google_trends": {"group": "search", "title": "Google Trends", "landing": "/google-trends-api"},
    "google_shopping": {"group": "search", "title": "Google Shopping", "landing": "/serp-api"},
    # --- Jobs -----------------------------------------------------------------------
    "google_jobs": {"group": "jobs", "title": "Google Jobs", "landing": "/serp-api"},
    "linkedin": {"group": "jobs", "title": "LinkedIn Jobs", "landing": "/linkedin-jobs-api"},
    "indeed": {"group": "jobs", "title": "Indeed", "landing": "/indeed-api"},
    "careers": {"group": "jobs", "title": "Company careers boards", "landing": "/apis"},
    # --- Retail, apps, video ----------------------------------------------------------
    "amazon": {"group": "other", "title": "Amazon", "landing": "/amazon-api"},
    "walmart": {"group": "other", "title": "Walmart", "landing": "/walmart-api"},
    "google_play": {"group": "other", "title": "Google Play", "landing": "/google-play-api"},
    "app_store": {"group": "other", "title": "Apple App Store", "landing": "/app-store-api"},
    "youtube": {"group": "other", "title": "YouTube", "landing": "/youtube-api"},
    "trustpilot": {"group": "other", "title": "Trustpilot", "landing": "/apis"},
    "g2": {"group": "other", "title": "G2", "landing": "/apis"},
    "rightmove": {"group": "other", "title": "Rightmove", "landing": "/apis"},
    "domain_au": {"group": "other", "title": "Domain.com.au", "landing": "/apis"},
    # --- Account and reference data (free) ---------------------------------------------
    "markets": {"group": "account", "title": "Markets", "landing": "/docs/reference/markets"},
    "account": {"group": "account", "title": "Usage, request history and billing", "landing": "/docs/reference/usage"},
    "stored_rates": {"group": "account", "title": "Stored rates", "landing": "/docs/reference/stored-rates"},
}

GROUPS = [
    ("travel", "Hotels, rentals and flights"),
    ("search", "Search, maps and trends"),
    ("jobs", "Jobs"),
    ("other", "Retail, apps and video"),
    ("account", "Account and reference data"),
]

HOTEL_REVIEWS_LANDING = "/hotel-reviews-api"

# operationId -> (resource, method, docs reference slug[, landing override])
# Methods are snake_case here; the TypeScript SDK camelCases them.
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
    # Booking.com
    "booking_search": ("booking", "search", "booking-search"),
    "booking_calendar": ("booking", "calendar", "booking-calendar"),
    "booking_rooms": ("booking", "rooms", "booking-rooms"),
    "booking_reviews": ("booking", "reviews", "booking-reviews", HOTEL_REVIEWS_LANDING),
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
    # Tripadvisor
    "tripadvisor_search": ("tripadvisor", "search", "tripadvisor-search"),
    "tripadvisor_prices": ("tripadvisor", "prices", "tripadvisor-prices"),
    "tripadvisor_reviews": ("tripadvisor", "reviews", "tripadvisor-reviews", HOTEL_REVIEWS_LANDING),
    "tripadvisor_details": ("tripadvisor", "details", "tripadvisor-details"),
    # Hostelworld
    "hostelworld_rooms": ("hostelworld", "rooms", "hostelworld-rooms"),
    # Airbnb
    "serp_airbnb": ("airbnb", "search", "airbnb-search"),
    "airbnb_search_get": ("airbnb", "search_get", "airbnb-search-get"),
    "airbnb_calendar": ("airbnb", "calendar", "airbnb-calendar"),
    "serp_airbnb_property_availability_calendar": ("airbnb", "availability_calendar", "serp-airbnb-calendar"),
    # Vrbo
    "vrbo_search": ("vrbo", "search", "vrbo-search"),
    "vrbo_quote": ("vrbo", "quote", "vrbo-quote"),
    "vrbo_calendar": ("vrbo", "calendar", "vrbo-calendar"),
    # Official sites and cross-source
    "official_rates": ("official", "rates", "official"),
    "official_engines": ("official", "engines", "official-engines"),
    "ota_compare": ("ota", "compare", "ota-compare"),
    "ota_source_matrix": ("ota", "sources", "ota-sources"),
    # Calendar batch jobs
    "submit_calendar_job": ("calendar_jobs", "submit", "jobs-create"),
    "get_calendar_job": ("calendar_jobs", "get", "jobs-get"),
    # Google Search family
    "google_search": ("google_search", "search", "google-search"),
    "google_autocomplete": ("google_search", "autocomplete", "google-autocomplete"),
    "google_news": ("google_search", "news", "news"),
    "google_images": ("google_search", "images", "google-images"),
    "google_videos": ("google_search", "videos", "google-videos"),
    "bing_search": ("bing", "search", "bing-search"),
    "google_maps_search": ("google_maps", "search", "maps-search"),
    "google_maps_detail": ("google_maps", "detail", "maps-detail"),
    "google_trends_interest": ("google_trends", "interest", "trends-interest"),
    "google_trends_related": ("google_trends", "related", "trends-related"),
    "google_shopping_search": ("google_shopping", "search", "shopping-search"),
    # Jobs
    "google_jobs_search": ("google_jobs", "search", "jobs-search"),
    "linkedin_jobs": ("linkedin", "jobs", "linkedin-jobs"),
    "linkedin_job": ("linkedin", "job", "linkedin-job"),
    "indeed_jobs": ("indeed", "jobs", "indeed-jobs"),
    "careers_jobs": ("careers", "jobs", "careers-jobs"),
    "careers_detect": ("careers", "detect", "careers-detect"),
    # Retail, apps, video
    "amazon_search": ("amazon", "search", "amazon-search"),
    "amazon_reviews": ("amazon", "reviews", "amazon-reviews"),
    "walmart_search": ("walmart", "search", "walmart-search"),
    "walmart_reviews": ("walmart", "reviews", "walmart-reviews"),
    "google_play_app": ("google_play", "app", "google-play-app"),
    "google_play_reviews": ("google_play", "reviews", "google-play-reviews"),
    "google_play_search": ("google_play", "search", "google-play-search"),
    "app_store_app": ("app_store", "app", "app-store-app"),
    "app_store_reviews": ("app_store", "reviews", "app-store-reviews"),
    "app_store_search": ("app_store", "search", "app-store-search"),
    "youtube_search": ("youtube", "search", "youtube-search"),
    "youtube_video": ("youtube", "video", "youtube-video"),
    "youtube_transcript": ("youtube", "transcript", "youtube-transcript"),
    "youtube_comments": ("youtube", "comments", "youtube-comments"),
    "youtube_channel": ("youtube", "channel", "youtube-channel"),
    "trustpilot_reviews": ("trustpilot", "reviews", "trustpilot-reviews"),
    "g2_reviews": ("g2", "reviews", "g2-reviews"),
    "rightmove_search": ("rightmove", "search", "rightmove-search"),
    "domain_search": ("domain_au", "search", "domain-search"),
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
AUTO_IDEMPOTENCY = {"submit_calendar_job"}

# Enum lists with more values than this become a named type alias instead of an
# inline literal union.
ENUM_ALIAS_THRESHOLD = 12

# Example values for required path/query parameters the spec gives no example for.
# Only used to build the contract-test fixtures (fixtures/manifest.json).
FIXTURE_FALLBACKS = {
    "token": "ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ",
    "request_id": "req_0123456789abcdef0123456789abcdef",
    "job_id": "job_0123456789abcdef0123456789abcdef",
}
