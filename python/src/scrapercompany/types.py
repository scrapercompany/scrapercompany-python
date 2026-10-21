"""Response and request models for every ScraperCompany API operation.

AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand.

These are ``TypedDict`` definitions: the SDK returns the parsed JSON as plain ``dict`` objects and
does not validate or convert it, so the API can add fields without breaking your code. Enum-valued
request parameters accept any ``str`` at runtime so a newly supported value never needs an SDK upgrade.
"""


# ruff: noqa
# fmt: off

from typing import Any, Dict, List, Literal, Optional, TypedDict, Union


Currency = Literal[
    "AED", "AUD", "BRL", "CAD", "CHF", "CZK", "EUR", "GBP", "HKD", "IDR", "INR", "JPY", "KRW",
    "MYR", "NZD", "PHP", "PLN", "SEK", "SGD", "THB", "TWD", "USD", "ZAR",
]
CountryMarket = Literal[
    "AD", "AE", "AF", "AG", "AI", "AL", "AM", "AO", "AQ", "AR", "AS", "AT", "AU", "AW", "AX",
    "AZ", "BA", "BB", "BD", "BE", "BF", "BG", "BH", "BI", "BJ", "BL", "BM", "BN", "BO", "BQ",
    "BR", "BS", "BT", "BV", "BW", "BY", "BZ", "CA", "CC", "CD", "CF", "CG", "CH", "CI", "CK",
    "CL", "CM", "CN", "CO", "CR", "CU", "CV", "CW", "CX", "CY", "CZ", "DE", "DJ", "DK", "DM",
    "DO", "DZ", "EC", "EE", "EG", "EH", "ER", "ES", "ET", "FI", "FJ", "FK", "FM", "FO", "FR",
    "GA", "GB", "GD", "GE", "GF", "GG", "GH", "GI", "GL", "GM", "GN", "GP", "GQ", "GR", "GS",
    "GT", "GU", "GW", "GY", "HK", "HM", "HN", "HR", "HT", "HU", "ID", "IE", "IL", "IM", "IN",
    "IO", "IQ", "IR", "IS", "IT", "JE", "JM", "JO", "JP", "KE", "KG", "KH", "KI", "KM", "KN",
    "KP", "KR", "KW", "KY", "KZ", "LA", "LB", "LC", "LI", "LK", "LR", "LS", "LT", "LU", "LV",
    "LY", "MA", "MC", "MD", "ME", "MF", "MG", "MH", "MK", "ML", "MM", "MN", "MO", "MP", "MQ",
    "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY", "MZ", "NA", "NC", "NE", "NF", "NG", "NI",
    "NL", "NO", "NP", "NR", "NU", "NZ", "OM", "PA", "PE", "PF", "PG", "PH", "PK", "PL", "PM",
    "PN", "PR", "PS", "PT", "PW", "PY", "QA", "RE", "RO", "RS", "RU", "RW", "SA", "SB", "SC",
    "SD", "SE", "SG", "SH", "SI", "SJ", "SK", "SL", "SM", "SN", "SO", "SR", "SS", "ST", "SV",
    "SX", "SY", "SZ", "TC", "TD", "TF", "TG", "TH", "TJ", "TK", "TL", "TM", "TN", "TO", "TR",
    "TT", "TV", "TW", "TZ", "UA", "UG", "UK", "UM", "US", "UY", "UZ", "VA", "VC", "VE", "VG",
    "VI", "VN", "VU", "WF", "WS", "XK", "YE", "YT", "ZA", "ZM", "ZW",
]
Currency51 = Literal[
    "AED", "AUD", "BAM", "BGN", "BRL", "CAD", "CHF", "CLP", "CNY", "COP", "CRC", "CZK", "DKK",
    "EGP", "EUR", "GBP", "GHS", "GTQ", "HKD", "HNL", "HUF", "IDR", "ILS", "INR", "JPY", "KES",
    "KRW", "KZT", "MAD", "MXN", "MYR", "NOK", "NZD", "PEN", "PHP", "PLN", "QAR", "RON", "RUB",
    "SAR", "SEK", "SGD", "THB", "TRY", "TWD", "UAH", "UGX", "USD", "UYU", "VND", "ZAR",
]
AirbnbDomain = Literal[
    "airbnb.ae", "airbnb.am", "airbnb.at", "airbnb.az", "airbnb.ba", "airbnb.be", "airbnb.ca",
    "airbnb.cat", "airbnb.ch", "airbnb.cl", "airbnb.cn", "airbnb.co.cr", "airbnb.co.id",
    "airbnb.co.in", "airbnb.co.kr", "airbnb.co.nz", "airbnb.co.uk", "airbnb.co.ve",
    "airbnb.com", "airbnb.com.ar", "airbnb.com.au", "airbnb.com.bo", "airbnb.com.br",
    "airbnb.com.bz", "airbnb.com.co", "airbnb.com.ec", "airbnb.com.ee", "airbnb.com.gt",
    "airbnb.com.hk", "airbnb.com.hn", "airbnb.com.my", "airbnb.com.ni", "airbnb.com.pa",
    "airbnb.com.pe", "airbnb.com.ph", "airbnb.com.py", "airbnb.com.ro", "airbnb.com.sg",
    "airbnb.com.sv", "airbnb.com.tr", "airbnb.com.tw", "airbnb.com.ua", "airbnb.com.vn",
    "airbnb.cz", "airbnb.de", "airbnb.dk", "airbnb.es", "airbnb.fi", "airbnb.fr", "airbnb.gr",
    "airbnb.gy", "airbnb.hu", "airbnb.ie", "airbnb.is", "airbnb.it", "airbnb.jp", "airbnb.lt",
    "airbnb.lu", "airbnb.lv", "airbnb.me", "airbnb.mx", "airbnb.nl", "airbnb.no", "airbnb.pl",
    "airbnb.pt", "airbnb.rs", "airbnb.ru", "airbnb.se", "airbnb.si", "ar.airbnb.com",
    "bg.airbnb.com", "de.airbnb.lu", "es.airbnb.com", "fr.airbnb.be", "fr.airbnb.ca",
    "fr.airbnb.ch", "ga.airbnb.ie", "he.airbnb.com", "hi.airbnb.co.in", "hr.airbnb.com",
    "it.airbnb.ch", "ka.airbnb.com", "kn.airbnb.co.in", "mk.airbnb.com", "mr.airbnb.co.in",
    "mt.airbnb.com.mt", "sk.airbnb.com", "sq.airbnb.com", "sw.airbnb.com", "th.airbnb.com",
    "xh.airbnb.co.za", "zh-t.airbnb.com", "zh.airbnb.com", "zu.airbnb.co.za",
]
Country = Literal[
    "ad", "ae", "af", "ag", "ai", "al", "am", "ao", "aq", "ar", "as", "at", "au", "aw", "ax",
    "az", "ba", "bb", "bd", "be", "bf", "bg", "bh", "bi", "bj", "bl", "bm", "bn", "bo", "bq",
    "br", "bs", "bt", "bv", "bw", "by", "bz", "ca", "cc", "cd", "cf", "cg", "ch", "ci", "ck",
    "cl", "cm", "cn", "co", "cr", "cu", "cv", "cw", "cx", "cy", "cz", "de", "dj", "dk", "dm",
    "do", "dz", "ec", "ee", "eg", "eh", "er", "es", "et", "fi", "fj", "fk", "fm", "fo", "fr",
    "ga", "gb", "gd", "ge", "gf", "gg", "gh", "gi", "gl", "gm", "gn", "gp", "gq", "gr", "gs",
    "gt", "gu", "gw", "gy", "hk", "hm", "hn", "hr", "ht", "hu", "id", "ie", "il", "im", "in",
    "io", "iq", "ir", "is", "it", "je", "jm", "jo", "jp", "ke", "kg", "kh", "ki", "km", "kn",
    "kp", "kr", "kw", "ky", "kz", "la", "lb", "lc", "li", "lk", "lr", "ls", "lt", "lu", "lv",
    "ly", "ma", "mc", "md", "me", "mf", "mg", "mh", "mk", "ml", "mm", "mn", "mo", "mp", "mq",
    "mr", "ms", "mt", "mu", "mv", "mw", "mx", "my", "mz", "na", "nc", "ne", "nf", "ng", "ni",
    "nl", "no", "np", "nr", "nu", "nz", "om", "pa", "pe", "pf", "pg", "ph", "pk", "pl", "pm",
    "pn", "pr", "ps", "pt", "pw", "py", "qa", "re", "ro", "rs", "ru", "rw", "sa", "sb", "sc",
    "sd", "se", "sg", "sh", "si", "sj", "sk", "sl", "sm", "sn", "so", "sr", "ss", "st", "sv",
    "sx", "sy", "sz", "tc", "td", "tf", "tg", "th", "tj", "tk", "tl", "tm", "tn", "to", "tr",
    "tt", "tv", "tw", "tz", "ua", "ug", "uk", "um", "us", "uy", "uz", "va", "vc", "ve", "vg",
    "vi", "vn", "vu", "wf", "ws", "xk", "ye", "yt", "za", "zm", "zw",
]
Currency39 = Literal[
    "AED", "ARS", "AUD", "BRL", "CAD", "CHF", "CLP", "CNY", "COP", "CZK", "DKK", "EGP", "EUR",
    "GBP", "HKD", "HUF", "IDR", "ILS", "INR", "JPY", "KRW", "MXN", "MYR", "NOK", "NZD", "PEN",
    "PHP", "PLN", "QAR", "RON", "SAR", "SEK", "SGD", "THB", "TRY", "TWD", "USD", "VND", "ZAR",
]
Market52 = Literal[
    "AE", "AG", "AR", "AT", "AU", "BE", "BR", "BZ", "CA", "CH", "CL", "CN", "CO", "CZ", "DE",
    "DK", "EG", "ES", "FI", "FR", "GB", "GR", "HK", "HR", "HU", "ID", "IE", "IL", "IN", "IT",
    "JP", "KR", "MX", "MY", "NL", "NO", "NZ", "PE", "PH", "PL", "PT", "QA", "RO", "SA", "SE",
    "SG", "TH", "TR", "TW", "US", "VN", "ZA",
]
Color = Literal[
    "black_and_white", "transparent", "red", "orange", "yellow", "green", "teal", "blue",
    "purple", "pink", "white", "gray", "black", "brown",
]
Currency30 = Literal[
    "AED", "ARS", "AUD", "BRL", "CAD", "CHF", "CLP", "CNY", "CZK", "DKK", "EUR", "GBP", "HKD",
    "HUF", "IDR", "INR", "JPY", "KRW", "MXN", "MYR", "NOK", "NZD", "PHP", "PLN", "SAR", "SEK",
    "SGD", "THB", "TWD", "USD",
]


class _AgodaRequestRequired(TypedDict):
    # Numeric id returned by `POST /v1/ota/agoda/search`, or from the Agoda URL — the digits in `agoda.com/…/hotel/…
    property_id: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _AgodaRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Rooms requested.
    rooms: int
    # One of 23 supported. Unlike Hotels.com these ARE comparable — Agoda converts one underlying rate.
    currency: Union["Currency", str]
    # Also read Agoda's "per night before taxes" view and return each offer's `price_before_taxes` plus the derived…
    tax_breakdown: bool
    # Agoda answers a minimum-stay restriction as "sold out" (measured: Moxy Boston 2026-10-20 is sold out at 1-4 n…
    probe_min_stay: bool
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's IP country…
    country_market: Optional[Union["CountryMarket", str]]


class AgodaRequest(_AgodaRequestRequired, _AgodaRequestOptional):
    """Agoda's own room types and rate plans. Its currencies are genuine FX conversions of a single rate."""


class _AgodaSearchRequestRequired(TypedDict):
    # Hotel name as a guest would search for it.
    name: str


class _AgodaSearchRequestOptional(TypedDict, total=False):
    # Strongly recommended. Included in Agoda's query and used to rank same-brand results in the intended city.
    city: str
    # Two-letter user-country context sent to Agoda. This is not the hotel's country; `city` identifies the locatio…
    origin: Union["CountryMarket", str]
    # Maximum hotel candidates to return, best match first.
    limit: int


class AgodaSearchRequest(_AgodaSearchRequestRequired, _AgodaSearchRequestOptional):
    """Find Agoda's numeric property id from a hotel name."""


class _AirbnbAvailabilityCalendarRequestRequired(TypedDict):
    # Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or `properties[].id` from `/v1/…
    property_id: str


class _AirbnbAvailabilityCalendarRequestOptional(TypedDict, total=False):
    # Airbnb-supported ISO 4217 currency for quoted prices. Omit for the domain's default; the currency Airbnb actu…
    currency: Optional[Union["Currency51", str]]
    # Adults aged 13+; quotes are priced for this party.
    adults: int
    # Children aged 2-12.
    children: int
    # Infants under 2.
    infants: int
    # Pets.
    pets: int
    # Upper bound on price quotes, 1-92. The request holds 8 + this many credits and is charged 8 + the nights actu…
    max_price_quotes: Optional[int]
    # Length of the stay each priced date is quoted for. Omit to use each date's own minimum stay. Airbnb folds cle…
    stay_nights: Optional[int]
    # Accepted for SERP API request compatibility; the path already selects the engine.
    engine: str
    # SERP API `start_month`: first month, 1-12. Defaults to the current month.
    start_month: Optional[int]
    # SERP API `start_year`. Defaults to the current year.
    start_year: Optional[int]
    # SERP API `months`: 1-12, default 12.
    months: int
    # Country/language Airbnb host. The host does not change prices; it picks the market and the default currency.
    airbnb_domain: Union["AirbnbDomain", str]
    # ScraperCompany addition. Default `none` returns exactly the standard SERP API fields at the base cost. `none`…
    price_nights: Union[Literal["none", "sample", "all"], str]
    # Accepted for SERP API compatibility; calendars and quotes are never persisted.
    zero_retention: bool


class AirbnbAvailabilityCalendarRequest(_AirbnbAvailabilityCalendarRequestRequired, _AirbnbAvailabilityCalendarRequestOptional):
    """The standard SERP API ``airbnb_property_availability_calendar`` contract, plus prices."""


class _AirbnbCalendarRequestRequired(TypedDict):
    # Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or `properties[].id` from `/v1/…
    listing_id: str


class _AirbnbCalendarRequestOptional(TypedDict, total=False):
    # Airbnb-supported ISO 4217 currency for quoted prices. Omit for the domain's default; the currency Airbnb actu…
    currency: Optional[Union["Currency51", str]]
    # Adults aged 13+; quotes are priced for this party.
    adults: int
    # Children aged 2-12.
    children: int
    # Infants under 2.
    infants: int
    # Pets.
    pets: int
    # Upper bound on price quotes, 1-92. The request holds 8 + this many credits and is charged 8 + the nights actu…
    max_price_quotes: Optional[int]
    # Length of the stay each priced date is quoted for. Omit to use each date's own minimum stay. Airbnb folds cle…
    stay_nights: Optional[int]
    # Country/language Airbnb host. The host does not change prices; it picks the market and the default currency.
    airbnb_domain: Union["AirbnbDomain", str]
    # Calendar months to return, starting at `start_month` (default 3).
    months: int
    # First month, 1-12. Defaults to the current month.
    start_month: Optional[int]
    # Year of `start_month`. Defaults to the current year.
    start_year: Optional[int]
    # `none`: availability only (one upstream request). `sample`: quote `max_price_quotes` check-in dates spread ev…
    price_nights: Union[Literal["none", "sample", "all"], str]
    # Add title, property type, rating, capacity and coordinates from one extra ~10 KB upstream request. No extra c…
    include_listing: bool


class AirbnbCalendarRequest(_AirbnbCalendarRequestRequired, _AirbnbCalendarRequestOptional):
    """Native priced Airbnb nightly calendar."""


class AirbnbSearchRequest(TypedDict, total=False):
    """The standard SERP API ``engine=airbnb`` request contract."""

    # Destination text. Required unless `bounding_box` is supplied; ignored for map bounds only when the two confli…
    q: Optional[str]
    # Map bounds as `[[ne_lat,ne_lng],[sw_lat,sw_lng]]`. Takes precedence over `q`.
    bounding_box: Optional[str]
    # Country/language Airbnb host, such as `airbnb.com`, `airbnb.ca` or `fr.airbnb.ca`.
    airbnb_domain: Union["AirbnbDomain", str]
    # Airbnb-supported ISO 4217 display currency. Omit to use the selected domain's default.
    currency: Optional[Union["Currency51", str]]
    # Expose tax-inclusive totals when Airbnb includes a tax line in the search price breakdown.
    include_taxes: bool
    # Exact check-in date, `YYYY-MM-DD`. Cannot be mixed with `time_period`.
    check_in_date: Optional[str]
    # Exact departure date. Requires `check_in_date`; defaults to the next day when omitted.
    check_out_date: Optional[str]
    # Flexible date search: `weekend_trip`, `one_week` or `one_month`. Defaults to `one_week` when no exact dates a…
    time_period: Optional[Union[Literal["one_month", "one_week", "weekend_trip"], str]]
    # Adults aged 13+, from 0 through 16. Defaults to one when another guest count is set.
    adults: Optional[int]
    # Children aged 2–12. Maximum 15.
    children: Optional[int]
    # Infants under 2. Maximum 5.
    infants: Optional[int]
    # Pets. Maximum 5.
    pets: Optional[int]
    # Minimum displayed trip price.
    price_min: Optional[int]
    # Maximum displayed trip price.
    price_max: Optional[int]
    # `any`, `room`, or `entire_home`.
    type_of_place: Union[Literal["any", "entire_home", "room"], str]
    # Comma-separated `house`, `guesthouse`, `apartment` and/or `hotel`.
    property_types: Optional[str]
    # Minimum bedrooms, 0–8.
    bedrooms: Optional[int]
    # Minimum beds, 0–8.
    beds: Optional[int]
    # Minimum bathrooms, 0–8.
    bathrooms: Optional[int]
    # Comma-separated SERP API amenity names, such as `guest_favorite,wifi,kitchen,instant_book`.
    amenities: Optional[str]
    # Opaque cursor returned in `pagination.next_page_token`.
    next_page_token: Optional[str]
    # Accepted for SERP API request compatibility. This endpoint never stores raw HTML or search results, regardles…
    zero_retention: bool


class AmazonReviewsRequest(TypedDict):
    """A product's ratings histogram and featured reviews."""

    # Product ASIN.
    asin: str


class _AmazonSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _AmazonSearchRequestOptional(TypedDict, total=False):
    # Result page.
    page: int
    # Amazon's own `s=` sort value; omit for Amazon's default.
    sort: Optional[Union[Literal["relevanceblender", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank"], str]]
    # Amazon's customer-rating filter (0..4.5).
    min_rating: Optional[float]


class AmazonSearchRequest(_AmazonSearchRequestRequired, _AmazonSearchRequestOptional):
    """Amazon product search over plain HTTP."""


class AppStoreAppRequest(TypedDict, total=False):
    """One app's Apple App Store record (iTunes lookup) with the per-star rating histogram. Give `app_id` or `bundle_id`."""

    # Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL (`apps.apple.com/us/ap…
    app_id: Optional[str]
    # Bundle id instead of `app_id`, e.g. `com.spotify.client` (the iTunes lookup's `bundleId`).
    bundle_id: Optional[str]
    # App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are per storefront.
    country: Union["Country", str]


class _AppStoreReviewsRequestRequired(TypedDict):
    # Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL (`apps.apple.com/us/ap…
    app_id: str


class _AppStoreReviewsRequestOptional(TypedDict, total=False):
    # App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are per storefront.
    country: Union["Country", str]
    # Apple's own review order.
    sort: Union[Literal["most_helpful", "most_recent", "most_favorable", "most_critical"], str]
    # Reviews to skip: 0 for the first page, then the previous answer's `next_offset` (steps of 20).
    offset: int


class AppStoreReviewsRequest(_AppStoreReviewsRequestRequired, _AppStoreReviewsRequestOptional):
    """One page (up to 20) of an app's written App Store reviews."""


class _AppStoreSearchRequestRequired(TypedDict):
    # Search term.
    q: str


class _AppStoreSearchRequestOptional(TypedDict, total=False):
    # App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are per storefront.
    country: Union["Country", str]
    # Apps to return, 1..200 (Apple's own cap; it may answer a few fewer). One page, no offset.
    limit: int


class AppStoreSearchRequest(_AppStoreSearchRequestRequired, _AppStoreSearchRequestOptional):
    """Apple App Store search via the iTunes Search API (apps only)."""


class _BingSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _BingSearchRequestOptional(TypedDict, total=False):
    # 1-based result to start from; 11 pages past the first ten.
    first: Optional[int]
    # Results per page (Bing serves up to 35).
    count: int
    # Bing `mkt` (`en-US`, `fr-CA`). Defaults to `en-US`; without a market Bing would answer for the server's own c…
    market: Optional[str]


class BingSearchRequest(_BingSearchRequestRequired, _BingSearchRequestOptional):
    """Bing organic web search over plain HTTP."""


class _BookingRequestRequired(TypedDict):
    # URL slug returned by `POST /v1/ota/booking/search`. For `booking.com/hotel/us/moxy-boston-downtown.html` the…
    pagename: str


class _BookingRequestOptional(TypedDict, total=False):
    # The two-letter segment in the URL *before* the slug — part of the property's address on Booking, not your own…
    country: Union["Country", str]
    # Defaults to today.
    start: Optional[str]
    # Booking truncates any single response to 61 days, so larger windows are paged automatically — a year is 6 cal…
    days: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Rooms requested.
    rooms: int
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's IP country…
    country_market: Optional[Union["CountryMarket", str]]


class BookingRequest(_BookingRequestRequired, _BookingRequestOptional):
    """Booking.com's own price calendar — 61 priced dates for ~5.5 KB."""


class _BookingReviewsRequestRequired(TypedDict):
    # URL slug returned by `POST /v1/ota/booking/search`.
    pagename: str


class _BookingReviewsRequestOptional(TypedDict, total=False):
    # Two-letter segment before the slug in that URL.
    country: Union["Country", str]
    # Reviews to skip before this page.
    skip: int
    # Reviews per page (Booking caps at 25).
    limit: int
    # One of Booking's own sort enums.
    sort: Union[Literal["MOST_RELEVANT", "NEWEST_FIRST", "OLDEST_FIRST"], str]
    # Keyword filter Booking applies server-side.
    text: Optional[str]


class BookingReviewsRequest(_BookingReviewsRequestRequired, _BookingReviewsRequestOptional):
    """Booking.com guest reviews from the property page's own query document."""


class _BookingRoomsRequestRequired(TypedDict):
    # URL slug returned by `POST /v1/ota/booking/search`, e.g. `moxy-boston-downtown` from `booking.com/hotel/us/mo…
    pagename: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _BookingRoomsRequestOptional(TypedDict, total=False):
    # Two-letter segment before the slug in that URL.
    country: Union["Country", str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Rooms requested.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's IP country…
    country_market: Optional[Union["CountryMarket", str]]


class BookingRoomsRequest(_BookingRoomsRequestRequired, _BookingRoomsRequestOptional):
    """Booking.com room types and rate plans for one night."""


class _BookingSearchRequestRequired(TypedDict):
    # Hotel name as a guest would search for it.
    name: str


class _BookingSearchRequestOptional(TypedDict, total=False):
    # Strongly recommended for common hotel names. It is sent to Booking.com with the name so results come from the…
    city: str
    # Maximum candidates to return, best match first.
    limit: int


class BookingSearchRequest(_BookingSearchRequestRequired, _BookingSearchRequestOptional):
    """Find Booking.com's country and URL slug from a hotel name."""


class _CalendarJobItemRequired(TypedDict):
    # Google property token. Get one from `POST /v1/search` — it is the `token` on each match. Looks like `ChUIoben…
    token: str


class _CalendarJobItemOptional(TypedDict, total=False):
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit to derive it from `cur…
    market: Optional[Union["Market52", str]]
    # Two-letter `gl` override. Normally set by `market`.
    country: Optional[Union["Country", str]]
    # ISO currency for the returned prices.
    currency: Optional[Union["Currency39", str]]
    # Nights to price, starting at `start`. Max 330.
    days: int
    # First stay date. Defaults to tomorrow.
    start: Optional[str]
    # Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
    adults: int
    # Length of stay per quote. Nightly price genuinely moves with LOS.
    los: int
    # Overrides the market default; pass the property's own setting
    rates_include_tax: Optional[bool]
    # Hostels are priced per bed rather than per room, so occupancy changes the rate differently. Set this and the…
    is_hostel: bool
    # Re-ask for any night that will not price as a single night. Google returns a two-night-minimum night identica…
    probe_min_stay: bool
    # What the nightly figure should mean.
    basis: Union[Literal["cheapest", "mainstream"], str]
    # Spot-check this many nights against the per-OTA offers page and return a `source_check` block. The Google cal…
    verify_sources: int
    # Optional customer label returned with this item.
    label: Optional[str]


class CalendarJobItem(_CalendarJobItemRequired, _CalendarJobItemOptional):
    """One property in an asynchronous calendar batch."""


class _CalendarJobRequestRequired(TypedDict):
    # One to 50 Google calendar requests. Each item keeps its own market, currency, horizon, occupancy and price ba…
    items: List["CalendarJobItem"]


class _CalendarJobRequestOptional(TypedDict, total=False):
    # Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the same priority.
    priority: int
    # Optional public HTTPS endpoint. ScraperCompany POSTs a signed `job.completed` event to it after the batch fin…
    callback_url: Optional[str]


class CalendarJobRequest(_CalendarJobRequestRequired, _CalendarJobRequestOptional):
    """A durable, asynchronously executed batch of calendar requests."""


class _CalendarRequestRequired(TypedDict):
    # Google property token. Get one from `POST /v1/search` — it is the `token` on each match. Looks like `ChUIoben…
    token: str


class _CalendarRequestOptional(TypedDict, total=False):
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit to derive it from `cur…
    market: Optional[Union["Market52", str]]
    # Two-letter `gl` override. Normally set by `market`.
    country: Optional[Union["Country", str]]
    # ISO currency for the returned prices.
    currency: Optional[Union["Currency39", str]]
    # Nights to price, starting at `start`. Max 330.
    days: int
    # First stay date. Defaults to tomorrow.
    start: Optional[str]
    # Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
    adults: int
    # Length of stay per quote. Nightly price genuinely moves with LOS.
    los: int
    # Overrides the market default; pass the property's own setting
    rates_include_tax: Optional[bool]
    # Hostels are priced per bed rather than per room, so occupancy changes the rate differently. Set this and the…
    is_hostel: bool
    # Re-ask for any night that will not price as a single night. Google returns a two-night-minimum night identica…
    probe_min_stay: bool
    # What the nightly figure should mean.
    basis: Union[Literal["cheapest", "mainstream"], str]
    # Spot-check this many nights against the per-OTA offers page and return a `source_check` block. The Google cal…
    verify_sources: int


class CalendarRequest(_CalendarRequestRequired, _CalendarRequestOptional):
    """A forward horizon of nightly rates for one property."""


class CareersDetectRequest(TypedDict):
    """Which applicant-tracking system and board a careers page uses."""

    # The company's careers page or its job-board URL. Paste `https://www.figma.com/careers/` or `https://boards.gr…
    url: str


class _CareersJobsRequestRequired(TypedDict):
    # The company's careers page or its job-board URL. Paste `https://www.figma.com/careers/` or `https://boards.gr…
    url: str


class _CareersJobsRequestOptional(TypedDict, total=False):
    # Keep jobs whose title contains this text (case-insensitive).
    q: Optional[str]
    # Keep jobs with a location containing this text (case-insensitive), e.g. `London` or `Remote`.
    location: Optional[str]
    # Keep jobs whose department or team contains this text (case-insensitive).
    department: Optional[str]
    # Keep only jobs the ATS itself labels remote (`workplace_type: remote`).
    remote_only: bool
    # Add each job's `description_text` (the posting as readable text). Off by default: descriptions are most of th…
    include_description: bool
    # Most jobs to return (1-1000). The ATS is paged internally up to a bounded number of requests; `truncated` say…
    limit: int


class CareersJobsRequest(_CareersJobsRequestRequired, _CareersJobsRequestOptional):
    """Every open job behind a company's careers page."""


class _CompareRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _CompareRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Booking slug. Omit to skip Booking entirely.
    booking_pagename: Optional[str]
    # Two-letter segment before the slug in the Booking URL.
    booking_country: Union["Country", str]
    # Hotels.com numeric id. Omit to skip Hotels.com.
    hotels_property_id: Optional[str]
    # Hotels.com point-of-sale; also picks its currency.
    hotels_market: Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]
    # Agoda numeric id. Omit to skip Agoda.
    agoda_property_id: Optional[str]
    # Expedia numeric id from `POST /v1/ota/expedia/search`. Omit to skip Expedia.
    expedia_property_id: Optional[str]
    # Expedia point-of-sale; also picks its currency.
    expedia_market: Union[Literal["CA", "US"], str]
    # Re-ask a sold-out Agoda stay at 2..7 nights to tell a minimum-stay restriction from a sell-out (Agoda reports…
    agoda_probe_min_stay: bool
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's IP country…
    country_market: Optional[Union["CountryMarket", str]]


class CompareRequest(_CompareRequestRequired, _CompareRequestOptional):
    """One night across every source an identifier is supplied for."""


class _DomainSearchRequestRequired(TypedDict):
    # Domain suburb slug, e.g. sydney-nsw-2000.
    location: str


class _DomainSearchRequestOptional(TypedDict, total=False):
    # sale or rent.
    mode: str
    # Result page.
    page: int


class DomainSearchRequest(_DomainSearchRequestRequired, _DomainSearchRequestOptional):
    """One page of Domain.com.au listings (browser-rendered)."""


class _ExpediaRequestRequired(TypedDict):
    # Numeric id returned by `POST /v1/ota/expedia/search`. For `expedia.com/Chicago-Hotels-Hilton-Chicago.h12570.H…
    property_id: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _ExpediaRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room.
    adults: int
    # Expedia point-of-sale, which is how currency is selected - there is no currency field. `US` prices in USD on…
    market: Union[Literal["CA", "US"], str]
    # Return every room type and rate plan (~50-250 KB upstream). False returns the headline price only (~6 KB). Sa…
    rooms: bool
    # StayAPI-style alias for `market` (the point-of-sale). Give one or the other; both must agree if both are give…
    country_market: Optional[Union[Literal["CA", "US"], str]]
    # When the source answers `availability: min_stay`, price that minimum stay once more and return it as `propert…
    retry_min_stay: bool


class ExpediaRequest(_ExpediaRequestRequired, _ExpediaRequestOptional):
    """Expedia rooms, rate plans and headline price for one stay window."""


class _ExpediaReviewsRequestRequired(TypedDict):
    # Numeric id returned by `POST /v1/ota/expedia/search`.
    property_id: str


class _ExpediaReviewsRequestOptional(TypedDict, total=False):
    # Reviews per page.
    size: int
    # Row to start from; page by `start_index += size`.
    start_index: int
    # Point-of-sale; also selects the currency.
    market: Union[Literal["CA", "US"], str]


class ExpediaReviewsRequest(_ExpediaReviewsRequestRequired, _ExpediaReviewsRequestOptional):
    """Expedia guest reviews for one property."""


class _ExpediaSearchRequestRequired(TypedDict):
    # Hotel name as a guest would search for it.
    name: str


class _ExpediaSearchRequestOptional(TypedDict, total=False):
    # Strongly recommended. Sent with the name to Expedia's typeahead and used to rank same-brand hotels in other c…
    city: str
    # Expedia point-of-sale, which is how currency is selected - there is no currency field. `US` prices in USD on…
    market: Union[Literal["CA", "US"], str]
    # Maximum hotel candidates to return, best match first.
    limit: int


class ExpediaSearchRequest(_ExpediaSearchRequestRequired, _ExpediaSearchRequestOptional):
    """Find Expedia's numeric property id from a hotel name."""


class FlightsBookingRequest(TypedDict):
    """Sellers of a complete itinerary: airline direct and OTAs, with prices, fare names and click-through links (SerpApi `booking_options`)."""

    # `booking_token` of a complete itinerary: a one-way result of `/v1/serp/google_flights`, or a return/last-leg…
    booking_token: str


class _FlightsCalendarRequestRequired(TypedDict):
    # IATA departure airport code.
    departure: str
    # IATA arrival airport code.
    arrival: str
    # Target outbound date (center of date range).
    departure_date: str


class _FlightsCalendarRequestOptional(TypedDict, total=False):
    # Target return date for round-trip. Omit for one-way.
    return_date: Optional[str]
    # Number of passengers.
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Language code.
    hl: str
    # Market/country code.
    gl: Union["Country", str]
    # Days before/after target date to include in grid.
    date_window_days: int


class FlightsCalendarRequest(_FlightsCalendarRequestRequired, _FlightsCalendarRequestOptional):
    """Google Flights calendar/date-grid pricing."""


class _FlightsLegSpecRequired(TypedDict):
    # IATA airport code (`JFK`), IATA city code (`NYC`, `LON`, `PAR`: every airport of the city), a Google city id…
    departure: str
    # IATA airport code (`JFK`), IATA city code (`NYC`, `LON`, `PAR`: every airport of the city), a Google city id…
    arrival: str
    # Departure date of this leg, `YYYY-MM-DD`.
    date: str


class _FlightsLegSpecOptional(TypedDict, total=False):
    # Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23; `8,12` = leaves 08:0…
    times: Optional[str]


class FlightsLegSpec(_FlightsLegSpecRequired, _FlightsLegSpecOptional):
    """One leg of a multi-city trip."""


class _FlightsLocationSearchRequestRequired(TypedDict):
    # City, airport or region name, or a code (`paris`, `Heathrow`, `NYC`).
    q: str


class _FlightsLocationSearchRequestOptional(TypedDict, total=False):
    # Language of the returned names.
    hl: str
    # Market/country code (two letters).
    gl: Union["Country", str]


class FlightsLocationSearchRequest(_FlightsLocationSearchRequestRequired, _FlightsLocationSearchRequestOptional):
    """Resolve a city or airport name to IATA codes and Google city ids."""


class FlightsReturnRequest(TypedDict):
    """Options for the next leg after the one a `departure_token` chose."""

    # `departure_token` of an itinerary from `/v1/serp/google_flights` (or of a previous `/v1/serp/google_flights_r…
    departure_token: str


class _FlightsSearchRequestRequired(TypedDict):
    # IATA airport code (`JFK`) or IATA city code (`NYC`, `LON`, `PAR`, `TYO`...: every airport of that city). For…
    departure: str
    # IATA airport code (`JFK`) or IATA city code (`NYC`, `LON`, `PAR`, `TYO`...: every airport of that city). For…
    arrival: str
    # Outbound flight date, `YYYY-MM-DD`.
    departure_date: str


class _FlightsSearchRequestOptional(TypedDict, total=False):
    # Return flight date for round-trip. Omit for one-way.
    return_date: Optional[str]
    # SerpApi's `departure_id`: overrides `departure` with comma-separated IATA airport/city codes and/or Google ci…
    departure_id: Optional[str]
    # SerpApi's `arrival_id`: overrides `arrival` the same way, e.g. a city id from `/v1/serp/google_flights_locati…
    arrival_id: Optional[str]
    # Makes the trip multi-city: the legs after the first (`departure` -> `arrival` on `departure_date`), 1-4 of th…
    multi_city: Optional[List["FlightsLegSpec"]]
    # Number of adult passengers (12+ years old).
    adults: int
    # Number of children (2-11 years old).
    children: int
    # Number of infants with seat (under 2 years old).
    infants_in_seat: int
    # Number of lap infants (under 2 years old); at most one per adult.
    infants_on_lap: int
    # Cabin class: economy, premium_economy, business, first.
    cabin_class: Union[Literal["business", "economy", "first", "premium_economy"], str]
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Language code for results.
    hl: str
    # Market/country code (two letters).
    gl: Union["Country", str]
    # Maximum stops filter: 0=nonstop only, 1=max 1 stop, 2=max 2 stops. Omit for any number of stops.
    stops: Optional[int]
    # Comma-separated IATA airline codes and/or alliances (`STAR_ALLIANCE`, `SKYTEAM`, `ONEWORLD`) to keep, e.g. `A…
    include_airlines: Optional[str]
    # Comma-separated airline codes to drop. Google's rule: an itinerary also sold under a codeshare partner that i…
    exclude_airlines: Optional[str]
    # Only itineraries at or below this price, in `currency`.
    max_price: Optional[int]
    # Maximum door-to-door travel time per leg, minutes.
    max_duration: Optional[int]
    # Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23; `8,12` = leaves 08:0…
    outbound_times: Optional[str]
    # Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23; `8,12` = leaves 08:0…
    return_times: Optional[str]
    # Carry-on bags per passenger to include in the price (Google adds the airline's bag fees).
    carry_on_bags: int
    # Checked bags per passenger to include in the price.
    checked_bags: int
    # Hide basic-economy fares (Google's "Economy (exclude Basic)"; offered on US routes).
    exclude_basic_economy: bool
    # Only flights with lower-than-typical emissions.
    less_emissions: bool
    # Layover length window `min,max` in minutes, e.g. `60,240`.
    layover_duration: Optional[str]
    # Only connect through these airports (comma-separated IATA codes).
    connecting_airports: Optional[str]
    # Never connect through these airports.
    exclude_connecting_airports: Optional[str]
    # Result order (SerpApi `sort_by` 1-6 in the same order): top_flights, price, departure_time, arrival_time, dur…
    sort_by: Union[Literal["arrival_time", "departure_time", "duration", "emissions", "price", "top_flights"], str]


class FlightsSearchRequest(_FlightsSearchRequestRequired, _FlightsSearchRequestOptional):
    """Google Flights search: every itinerary Google offers, with segments."""


class _G2ReviewsRequestRequired(TypedDict):
    # G2 product slug from its URL.
    product: str


class _G2ReviewsRequestOptional(TypedDict, total=False):
    # Review page.
    page: int


class G2ReviewsRequest(_G2ReviewsRequestRequired, _G2ReviewsRequestOptional):
    """One page of G2 reviews for a product slug."""


class _GoogleAutocompleteRequestRequired(TypedDict):
    # The partial query to complete.
    q: str


class _GoogleAutocompleteRequestOptional(TypedDict, total=False):
    # Which Google suggest client to impersonate: `chrome` (type + relevance), `firefox`, `safari`, `toolbar`, `psy…
    client: Union[Literal["chrome", "firefox", "gws-wiz", "psy-ab", "safari", "toolbar", "youtube"], str]
    # Cursor position inside `q` (0 = start). Google completes the word at the cursor; omitted means the end of `q`.
    cp: Optional[int]
    # Country market (Google `gl`): results are localized to this country.
    gl: Union["Country", str]
    # Interface language (Google `hl`).
    hl: str


class GoogleAutocompleteRequest(_GoogleAutocompleteRequestRequired, _GoogleAutocompleteRequestOptional):
    """Google Autocomplete: the suggestions the search box offers for a partial query."""


class _GoogleHotelsPropertyRequestRequired(TypedDict):
    # Token returned by `POST /v1/hotels/search`.
    property_token: str


class _GoogleHotelsPropertyRequestOptional(TypedDict, total=False):
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Country for the request.
    gl: Union["Country", str]
    # Language for the request.
    hl: str


class GoogleHotelsPropertyRequest(_GoogleHotelsPropertyRequestRequired, _GoogleHotelsPropertyRequestOptional):
    """One Google Hotels property's details record, by token."""


class _GoogleHotelsResolveRequestRequired(TypedDict):
    # Hotel name plus city, region or country.
    q: str


class _GoogleHotelsResolveRequestOptional(TypedDict, total=False):
    # Country market for the search.
    gl: Union["Country", str]
    # Language for the search.
    hl: str
    # How many candidates to resolve with addresses (1-3).
    limit: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]


class GoogleHotelsResolveRequest(_GoogleHotelsResolveRequestRequired, _GoogleHotelsResolveRequestOptional):
    """Find Google Hotels properties by name and place, with addresses."""


class _GoogleHotelsReviewsRequestRequired(TypedDict):
    # Token returned by `POST /v1/hotels/search` or `POST /v1/hotels/property`.
    property_token: str


class _GoogleHotelsReviewsRequestOptional(TypedDict, total=False):
    # How many 10-review pages to follow.
    pages: int
    # Continuation token from a previous answer's `next_page_token`.
    page_token: Optional[str]
    # Country for the request.
    gl: Union["Country", str]
    # Language for the request.
    hl: str


class GoogleHotelsReviewsRequest(_GoogleHotelsReviewsRequestRequired, _GoogleHotelsReviewsRequestOptional):
    """Google Hotels guest reviews for one property."""


class _GoogleHotelsSearchRequestRequired(TypedDict):
    # Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels in Montreal`, `Paris`…
    q: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str
    # Departure date, after `check_in`; at most 30 nights.
    check_out: str


class _GoogleHotelsSearchRequestOptional(TypedDict, total=False):
    # Adults in the room. Encoded as one guest entry each, the way Google's own control sends them.
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Two-letter Google country (market). Sets the market; the currency is requested separately.
    gl: Union["Country", str]
    # Interface language. Display strings follow it; hotel amenity names are always English.
    hl: str
    # Result order, as Google's Sort by control.
    sort_by: Union[Literal["highest_rating", "lowest_price", "most_reviewed", "relevance"], str]
    # Minimum nightly price in `currency`.
    price_min: Optional[int]
    # Maximum nightly price in `currency`.
    price_max: Optional[int]
    # Only properties Google lists with free cancellation.
    free_cancellation: bool
    # Only properties with a special offer.
    special_offers: bool
    # Only eco-certified properties.
    eco_certified: bool
    # One age (0-17) per child. Google prices on each age; the response is rejected if Google priced a different pa…
    children_ages: List[int]
    # Opaque cursor from `pagination.next_page_token` of the previous page. Resend the same query, stay, occupancy…
    page_token: Optional[str]
    # Minimum guest rating: 3.5, 4.0 or 4.5.
    min_rating: Optional[float]
    # Star classes to include, 2-5.
    hotel_class: List[int]
    # Amenity filter ids: 1 Free parking, 3 Parking, 4 Indoor pool, 5 Outdoor pool, 6 Pool, 7 Fitness center, 8 Res…
    amenities: List[int]
    # Property-type filter ids: 12 Beach hotels, 13 Boutique hotels, 14 Hostels, 15 Inns, 16 Motels, 17 Resorts, 18…
    property_types: List[int]


class GoogleHotelsSearchRequest(_GoogleHotelsSearchRequestRequired, _GoogleHotelsSearchRequestOptional):
    """Search a destination on Google Hotels (native field names)."""


class _GoogleImagesRequestRequired(TypedDict):
    # Image search query (operators such as `site:` work).
    q: str


class _GoogleImagesRequestOptional(TypedDict, total=False):
    # Country market (Google `gl`): results are localized to this country.
    gl: Union["Country", str]
    # Interface language (Google `hl`).
    hl: str
    # City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United States` (The standard SE…
    location: Optional[str]
    # Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for callers that already e…
    uule: Optional[str]
    # Result page, 100 images per page. Later pages scroll the same render, so each costs more time.
    page: int
    # SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them, `off` shows them.
    safe: Optional[Union[Literal["active", "blur", "off"], str]]
    # Image size (Google `tbs=isz:*`).
    size: Optional[Union[Literal["large", "medium", "icon"], str]]
    # Dominant color or `black_and_white` / `transparent` (Google `tbs=ic:*`).
    color: Optional[Union["Color", str]]
    # Image type (Google `tbs=itp:*`).
    image_type: Optional[Union[Literal["clipart", "line_drawing", "gif", "face", "photo"], str]]
    # Only results from the last hour/day/week/month/year (Google `tbs=qdr:*`).
    time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]]
    # License filter (Google `tbs=sur:cl|ol`).
    usage_rights: Optional[Union[Literal["creative_commons_licenses", "commercial_or_other_licenses"], str]]
    # Aspect ratio (Google `tbs=iar:*`).
    aspect_ratio: Optional[Union[Literal["square", "tall", "wide", "panoramic"], str]]


class GoogleImagesRequest(_GoogleImagesRequestRequired, _GoogleImagesRequestOptional):
    """Google Images: one page (up to 100) of image results."""


class _GoogleJobsRequestRequired(TypedDict):
    # Jobs query.
    q: str


class _GoogleJobsRequestOptional(TypedDict, total=False):
    # Country market.
    gl: Union["Country", str]
    # Language.
    hl: str


class GoogleJobsRequest(_GoogleJobsRequestRequired, _GoogleJobsRequestOptional):
    """Google Jobs listings for a query."""


class GoogleNewsRequest(TypedDict, total=False):
    """Google News search or section headlines, via Google's own RSS feed."""

    # Search query. Omit to read `topic` (or top stories).
    q: Optional[str]
    # Section feed: one of Google's reader sections.
    topic: Optional[Union[Literal["business", "entertainment", "health", "nation", "science", "sports", "technology", "top_stories", "world"], str]]
    # Freshness window appended to `q` (`1h`, `1d`, `7d`, `1y`).
    when: Optional[str]
    # Country market.
    gl: Union["Country", str]
    # Language.
    hl: str
    # Explicit edition override (`CA:fr`, `GB:en`); built from `gl`/`hl` when omitted.
    ceid: Optional[str]


class _GooglePlayAppRequestRequired(TypedDict):
    # Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL (`play.google.com/store/a…
    app_id: str


class _GooglePlayAppRequestOptional(TypedDict, total=False):
    # Language of the listing text (Play's `hl`), e.g. `en`, `fr`.
    hl: str
    # Storefront country (Play's `gl`): sets the price currency and the country's rating histogram.
    gl: Union["Country", str]


class GooglePlayAppRequest(_GooglePlayAppRequestRequired, _GooglePlayAppRequestOptional):
    """One app's Google Play listing, without a browser."""


class _GooglePlayReviewsRequestRequired(TypedDict):
    # Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL (`play.google.com/store/a…
    app_id: str


class _GooglePlayReviewsRequestOptional(TypedDict, total=False):
    # Play's own review order.
    sort: Union[Literal["most_relevant", "newest", "rating"], str]
    # Only reviews with this many stars (Play's own star filter). Omit for all.
    rating: Optional[int]
    # Reviews per page, 1..200. One page is one billed call whatever its size.
    count: int
    # `next_page_token` from the previous page of the same app_id, sort and rating. Omit for the first page.
    page_token: Optional[str]
    # Language of the listing text (Play's `hl`), e.g. `en`, `fr`.
    hl: str
    # Storefront country (Play's `gl`): sets the price currency and the country's rating histogram.
    gl: Union["Country", str]


class GooglePlayReviewsRequest(_GooglePlayReviewsRequestRequired, _GooglePlayReviewsRequestOptional):
    """One page of an app's Google Play reviews, without a browser."""


class _GooglePlaySearchRequestRequired(TypedDict):
    # Search query, as typed in the Play Store.
    q: str


class _GooglePlaySearchRequestOptional(TypedDict, total=False):
    # Language of the listing text (Play's `hl`), e.g. `en`, `fr`.
    hl: str
    # Storefront country (Play's `gl`): sets the price currency and the country's rating histogram.
    gl: Union["Country", str]


class GooglePlaySearchRequest(_GooglePlaySearchRequestRequired, _GooglePlaySearchRequestOptional):
    """Google Play app search, without a browser: one page of up to ~30 apps."""


class _GoogleSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _GoogleSearchRequestOptional(TypedDict, total=False):
    # Country market (Google `gl`): results are localized to this country.
    gl: Union["Country", str]
    # Interface language (Google `hl`).
    hl: str
    # City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United States` (The standard SE…
    location: Optional[str]
    # Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for callers that already e…
    uule: Optional[str]
    # Result page (10 results per page).
    page: int
    # Results per page.
    num: int
    # Follow each result's `/goto` redirect to the destination URL (one HTTP request per result).
    resolve: bool


class GoogleSearchRequest(_GoogleSearchRequestRequired, _GoogleSearchRequestOptional):
    """Google web search: organic results, People Also Ask, AI overview."""


class _GoogleShoppingRequestRequired(TypedDict):
    # Shopping query.
    q: str


class _GoogleShoppingRequestOptional(TypedDict, total=False):
    # Country market.
    gl: Union["Country", str]
    # Language.
    hl: str


class GoogleShoppingRequest(_GoogleShoppingRequestRequired, _GoogleShoppingRequestOptional):
    """Google Shopping products for a query."""


class _GoogleVideosRequestRequired(TypedDict):
    # Video search query (operators such as `site:youtube.com` work).
    q: str


class _GoogleVideosRequestOptional(TypedDict, total=False):
    # Country market (Google `gl`): results are localized to this country.
    gl: Union["Country", str]
    # Interface language (Google `hl`).
    hl: str
    # City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United States` (The standard SE…
    location: Optional[str]
    # Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for callers that already e…
    uule: Optional[str]
    # Result page (10 videos per page).
    page: int
    # SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them, `off` shows them.
    safe: Optional[Union[Literal["active", "blur", "off"], str]]
    # `short` (<4 min), `medium` (4-20 min) or `long` (>20 min) (Google `tbs=dur:*`).
    duration: Optional[Union[Literal["short", "medium", "long"], str]]
    # Only results from the last hour/day/week/month/year (Google `tbs=qdr:*`).
    time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]]
    # `high` keeps high-quality videos only (Google `tbs=hq:h`).
    quality: Optional[str]
    # `closed` keeps closed-captioned videos only (Google `tbs=cc:1`).
    captioned: Optional[str]
    # `raw` keeps Google's `/goto` redirect for non-YouTube results; `resolved` follows each one (one HTTP request…
    link: Union[Literal["raw", "resolved"], str]


class GoogleVideosRequest(_GoogleVideosRequestRequired, _GoogleVideosRequestOptional):
    """Google Videos: one page (~10) of video results."""


class _HostelworldRequestRequired(TypedDict):
    # Numeric property id from Hostelworld URL, e.g. `hostelworld.com/pwa/hosteldetails.php/88047/...`
    property_id: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _HostelworldRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Number of guests. For dorms, this is the number of beds needed. For private rooms, this is the occupancy.
    guests: int


class HostelworldRequest(_HostelworldRequestRequired, _HostelworldRequestOptional):
    """Hostelworld: every dorm bed and private room with rate plans."""


class _HotelsRequestRequired(TypedDict):
    # Numeric id returned by `POST /v1/ota/hotels/search`. For `hotels.com/h38766175.Hotel-Information` it is `3876…
    property_id: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _HotelsRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Point-of-sale, which is how currency is selected — there is no currency field. **Prices are not comparable ac…
    market: Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]
    # StayAPI-style alias for `market` (the point-of-sale). Give one or the other; both must agree if both are give…
    country_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]]
    # When the source answers `availability: min_stay`, price that minimum stay once more and return it as `propert…
    retry_min_stay: bool


class HotelsRequest(_HotelsRequestRequired, _HotelsRequestOptional):
    """Hotels.com headline price for one stay window."""


class _HotelsReviewsRequestRequired(TypedDict):
    # Numeric id returned by `POST /v1/ota/hotels/search`, or from `hotels.com/h38766175.Hotel-Information` (not th…
    property_id: str


class _HotelsReviewsRequestOptional(TypedDict, total=False):
    # Reviews per page.
    size: int
    # Row to start from; page by `start_index += size`.
    start_index: int
    # Point-of-sale; also selects the currency.
    market: Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]


class HotelsReviewsRequest(_HotelsReviewsRequestRequired, _HotelsReviewsRequestOptional):
    """Hotels.com guest reviews for one property."""


class _HotelsRoomsRequestRequired(TypedDict):
    # Numeric id returned by `POST /v1/ota/hotels/search`, or from `hotels.com/h38766175.Hotel-Information` (not th…
    property_id: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _HotelsRoomsRequestOptional(TypedDict, total=False):
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Point-of-sale; also selects the currency.
    market: Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]


class HotelsRoomsRequest(_HotelsRoomsRequestRequired, _HotelsRoomsRequestOptional):
    """Hotels.com room types and rate plans for one stay window."""


class _HotelsSearchRequestRequired(TypedDict):
    # Hotel name as a guest would search for it.
    name: str


class _HotelsSearchRequestOptional(TypedDict, total=False):
    # Strongly recommended. Used both in Hotels.com's query and in local candidate ranking so same-brand hotels in…
    city: str
    # Hotels.com point-of-sale used for search results. This also matches the market accepted by the rate and room…
    market: Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]
    # Maximum hotel candidates to return, best match first.
    limit: int


class HotelsSearchRequest(_HotelsSearchRequestRequired, _HotelsSearchRequestOptional):
    """Find Hotels.com's numeric property id from a hotel name."""


class _IndeedJobsRequestRequired(TypedDict):
    # Job query.
    q: str


class _IndeedJobsRequestOptional(TypedDict, total=False):
    # Indeed's `l` parameter: a city, state or `remote`.
    location: Optional[str]
    # Result page.
    page: int
    # Indeed's `radius`, in km.
    radius_km: Optional[int]
    # Posting age limit, in days (Indeed's `fromage`).
    fromage_days: Optional[int]


class IndeedJobsRequest(_IndeedJobsRequestRequired, _IndeedJobsRequestOptional):
    """Indeed job search over plain HTTP."""


class LinkedInJobRequest(TypedDict, total=False):
    """One LinkedIn posting's detail, without a browser."""

    # LinkedIn's numeric job id: `job_id` of a card from `POST /v1/linkedin/jobs`.
    job_id: Optional[str]
    # A LinkedIn job link instead of `job_id`: `linkedin.com/jobs/view/<id>` (with or without the title slug) or an…
    url: Optional[str]


class LinkedInJobsRequest(TypedDict, total=False):
    """LinkedIn job search, without a browser (the signed-out guest search)."""

    # LinkedIn's `keywords`: title, skill or company words.
    keywords: Optional[str]
    # LinkedIn's `location`, free text (a country, state or city). Without `location` or `geo_id` LinkedIn answered…
    location: Optional[str]
    # LinkedIn's numeric `geoId` (e.g. `103644278` United States, `101174742` Canada), from a linkedin.com/jobs sea…
    geo_id: Optional[str]
    # Result page, 10 cards each (`start` = (page-1)*10). LinkedIn refuses start >= 1000, so 100 is the deepest.
    page: int
    # Posting age (LinkedIn's `f_TPR`: day = r86400, week = r604800, month = r2592000).
    posted_within: Optional[Union[Literal["day", "week", "month"], str]]
    # Only Easy Apply postings (LinkedIn's `f_AL`).
    easy_apply: bool
    # Only postings with fewer than 10 applicants (LinkedIn's `f_EA`).
    under_10_applicants: bool
    # Radius around `location`, in miles (LinkedIn's `distance`; 0 = exact location). Needs a `location` or `geo_id…
    distance_miles: Optional[Union[Literal[0, 5, 10, 25, 50, 100], int]]
    # LinkedIn numeric company ids (LinkedIn's `f_C`). A posting's `company_id` comes from `POST /v1/linkedin/job`.
    company_ids: List[str]


class _MapsDetailRequestRequired(TypedDict):
    # Place token from `POST /v1/maps/search` (`0x…:0x…`).
    place_token: str
    # The place's name, from the same search row as the token.
    name: str


class _MapsDetailRequestOptional(TypedDict, total=False):
    # Country market.
    gl: Union["Country", str]
    # Language.
    hl: str


class MapsDetailRequest(_MapsDetailRequestRequired, _MapsDetailRequestOptional):
    """One Google Maps place's detail record, by token and name."""


class _MapsSearchRequestRequired(TypedDict):
    # Maps search query.
    q: str


class _MapsSearchRequestOptional(TypedDict, total=False):
    # Country market.
    gl: Union["Country", str]
    # Language.
    hl: str


class MapsSearchRequest(_MapsSearchRequestRequired, _MapsSearchRequestOptional):
    """Google Maps places search."""


class _OffersRequestRequired(TypedDict):
    # Google property token. Get one from `POST /v1/search` — it is the `token` on each match. Looks like `ChUIoben…
    token: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _OffersRequestOptional(TypedDict, total=False):
    # Alternative to `nights`; wins if both are given.
    check_out: Optional[str]
    # Ignored when `check_out` is given.
    nights: int
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit to derive it from `cur…
    market: Optional[Union["Market52", str]]
    # ISO currency for the returned prices.
    currency: Optional[Union["Currency39", str]]
    # Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
    adults: int
    # Which basis the summary price uses. Defaults to the market convention.
    rates_include_tax: Optional[bool]
    # Improves official-site detection
    property_name: str
    # Include metasearch aggregators (Trivago, Vio, Kayak, Goseek) alongside real OTAs. Off by default: they resell…
    include_metasearch: bool
    # Only offers with a stated free-cancellation deadline
    free_cancellation_only: bool
    # Render profile. Google returns a different offer list per device and desktop is the thinnest — iphone found 1…
    device: Union[Literal["android", "desktop", "iphone"], str]
    # Fetch this many device profiles and merge. Costs one ~3 MB page each; 2 is the sensible maximum.
    coverage: int
    # Sources to insist on; retries a thin render. Defaults to official + Booking + Hotels.com + Expedia + Agoda. P…
    require_sources: Optional[List[str]]
    # Re-render (up to 3 extra pages, ~3 MB each) until an offer carries per-room detail. Google omits room detail…
    require_rooms: bool


class OffersRequest(_OffersRequestRequired, _OffersRequestOptional):
    """Per-OTA offers for one night, with the base/mandatory-fee/tax/total split and per-room prices kept separate."""


class _OfficialRequestRequired(TypedDict):
    # The hotel's public homepage or property page. The API finds its booking link and detects the booking engine a…
    url: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _OfficialRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Rooms requested.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Also shop these eligibility-restricted rates where the hotel's engine offers them (Hilton, Marriott, Radisson…
    qualified_rates: List[Union[Literal["aaa", "senior", "government"], str]]


class OfficialRequest(_OfficialRequestRequired, _OfficialRequestOptional):
    """One official-site lookup, whichever booking engine the hotel runs."""


class RightmoveSearchRequest(TypedDict, total=False):
    """One page (24) of Rightmove sale listings, without a browser."""

    # Place name, resolved via Rightmove's typeahead. Ignored when location_identifier is supplied.
    location: Optional[str]
    # Rightmove TYPE^id identifier, e.g. REGION^87490.
    location_identifier: Optional[str]
    # Result page.
    page: int
    # Minimum price (GBP).
    min_price: Optional[int]
    # Maximum price (GBP).
    max_price: Optional[int]
    # Minimum bedrooms.
    min_bedrooms: Optional[int]


class _RoomMatrixRequestRequired(TypedDict):
    # Google property token. Get one from `POST /v1/search` — it is the `token` on each match. Looks like `ChUIoben…
    token: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _RoomMatrixRequestOptional(TypedDict, total=False):
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit to derive it from `cur…
    market: Optional[Union["Market52", str]]
    # ISO currency for the returned prices.
    currency: Optional[Union["Currency39", str]]
    # Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
    adults: int
    # Defaults to ['Official site', 'Booking.com', 'Hotels.com', 'Expedia']
    sources: Optional[List[str]]
    # Extra page renders to try when a render carries no room detail. Google serves a room-less variant of the same…
    room_attempts: int


class RoomMatrixRequest(_RoomMatrixRequestRequired, _RoomMatrixRequestOptional):
    """Room types by OTA, aligned onto one comparable signature per row."""


class _SearchRequestRequired(TypedDict):
    # Property name as a guest would type it. Fuzzy — exact punctuation does not matter.
    name: str


class _SearchRequestOptional(TypedDict, total=False):
    # Strongly recommended. Without it a common brand name matches the wrong city.
    city: str
    # ISO country/Google market to try first, e.g. `US`, `MX`, `GD`. Search accepts markets beyond the pricing mark…
    market: Optional[Union["CountryMarket", str]]
    # Markets tried in order only when the requested market returns zero candidates. Defaults to `US`, which often…
    fallback_markets: List[str]
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Optional[Union["Currency39", str]]
    # Candidates to return, best match first.
    limit: int
    # Fetch each candidate to confirm the token resolves and read back its real name. Slower, far fewer wrong match…
    verify: bool


class SearchRequest(_SearchRequestRequired, _SearchRequestOptional):
    """Find a property token by name. **Start here if you have no token.**"""


class _SerpCalendarRequestRequired(TypedDict):
    # Google property token, as returned by `/v1/search`.
    property_token: str


class _SerpCalendarRequestOptional(TypedDict, total=False):
    # Nights to price in one call. Max 330.
    days: int
    # First stay date. Defaults to tomorrow.
    start: Optional[str]
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Two-letter country for the request.
    gl: Union["Country", str]
    # Length of stay each night is priced at. The per-night figure genuinely moves with LOS.
    los: int


class SerpCalendarRequest(_SerpCalendarRequestRequired, _SerpCalendarRequestOptional):
    """A horizon sweep in the standard SERP API parameter style."""


class _SerpGoogleHotelsRequestRequired(TypedDict):
    # Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels in Montreal`, `Paris`…
    q: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in_date: str
    # Departure date, after `check_in_date`; at most 30 nights.
    check_out_date: str


class _SerpGoogleHotelsRequestOptional(TypedDict, total=False):
    # Adults in the room. Encoded as one guest entry each, the way Google's own control sends them.
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Two-letter Google country (market). Sets the market; the currency is requested separately.
    gl: Union["Country", str]
    # Interface language. Display strings follow it; hotel amenity names are always English.
    hl: str
    # Result order, as Google's Sort by control.
    sort_by: Union[Literal["highest_rating", "lowest_price", "most_reviewed", "relevance"], str]
    # Minimum nightly price in `currency`.
    price_min: Optional[int]
    # Maximum nightly price in `currency`.
    price_max: Optional[int]
    # Only properties Google lists with free cancellation.
    free_cancellation: bool
    # Only properties with a special offer.
    special_offers: bool
    # Only eco-certified properties.
    eco_certified: bool
    # Accepted for SERP API compatibility; must be `google_hotels`.
    engine: Union[Literal["google_hotels"], str]
    # `hotel` (default) is Google's own list, which Google may blend with vacation rentals; each result states its…
    property_type: Union[Literal["hotel", "vacation_rental"], str]
    # Comma-separated child ages, 0-17 (SERP API: `2,5`).
    children_ages: Optional[Union[str, List[int]]]
    # SERP API rating code: 7 (3.5+), 8 (4.0+), 9 (4.5+).
    rating: Optional[Union[Literal[7, 8, 9], int]]
    # Comma-separated star classes, 2-5.
    hotel_class: Optional[Union[str, List[int]]]
    # Comma-separated amenity ids (same ids as SERP API/SerpApi, e.g. 6 Pool, 35 Free Wi-Fi).
    amenities: Optional[Union[str, List[int]]]
    # Comma-separated property-type ids, e.g. 19 Bed and breakfasts, 14 Hostels.
    property_types: Optional[Union[str, List[int]]]
    # Not supported: Google ignores brand filters on this search, so a non-empty value is refused with 422.
    brands: Optional[Union[str, List[int]]]
    # Not supported; `true` is refused with 422.
    for_displaced_individuals: bool
    # Vacation-rental filter. Not supported; a value above 0 is refused with 422.
    bedrooms: Optional[int]
    # Vacation-rental filter. Not supported; a value above 0 is refused with 422.
    bathrooms: Optional[int]
    # Not supported; search by `q`.
    bounding_box: Optional[str]
    # Opaque cursor from `pagination.next_page_token` of the previous page. Resend the same query, stay, occupancy…
    next_page_token: Optional[str]
    # Accepted for SERP API compatibility; search results are never persisted.
    zero_retention: bool


class SerpGoogleHotelsRequest(_SerpGoogleHotelsRequestRequired, _SerpGoogleHotelsRequestOptional):
    """The standard SERP API `engine=google_hotels` request, field for field."""


class _SerpPropertyRequestRequired(TypedDict):
    # Google property token — The standard SERP API name for the same value `/v1/search` returns as `token`.
    property_token: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in_date: str
    # Departure date. Must be after `check_in_date`.
    check_out_date: str


class _SerpPropertyRequestOptional(TypedDict, total=False):
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Two-letter country for the Google request, the standard SERP API spelling of `market`.
    gl: Union["Country", str]
    # Optional. Improves official-site detection when the hotel's own row is labelled with its brand name.
    property_name: str
    # Optional seller allowlist. Names are canonicalized, so `Expedia.com` and `Expedia` are equivalent. Omit for a…
    sources: Optional[List[str]]
    # `full` starts iPhone and desktop renders in parallel for maximum breadth. `adaptive` starts with iPhone and f…
    source_coverage: Union[Literal["adaptive", "full"], str]


class SerpPropertyRequest(_SerpPropertyRequestRequired, _SerpPropertyRequestOptional):
    """Mirrors the standard SERP API `google_hotels_property` parameters."""


class _StayRequestRequired(TypedDict):
    # Google property token. Get one from `POST /v1/search` — it is the `token` on each match. Looks like `ChUIoben…
    token: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str
    # Must be after `check_in`. The gap is the LOS, and the per-night price does change with it.
    check_out: str


class _StayRequestOptional(TypedDict, total=False):
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit to derive it from `cur…
    market: Optional[Union["Market52", str]]
    # `gl` override.
    country: Optional[Union["Country", str]]
    # ISO currency for the returned prices.
    currency: Optional[Union["Currency39", str]]
    # Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
    adults: int
    # Which basis the summary price uses. Omit to take the market convention; pass the property's own setting to ov…
    rates_include_tax: Optional[bool]
    # Hostels are priced per bed rather than per room, so occupancy changes the rate differently. Set this and the…
    is_hostel: bool


class StayRequest(_StayRequestRequired, _StayRequestOptional):
    """One explicit check-in/check-out window."""


class _TrendsInterestRequestRequired(TypedDict):
    # Search term to chart.
    keyword: str


class _TrendsInterestRequestOptional(TypedDict, total=False):
    # Two-letter country.
    geo: Union["CountryMarket", str]
    # Google's window grammar: `today 1-m` (default), `now 7-d`, `today 12-m`, `all`, or `2026-01-01 2026-06-30`.
    time_range: str
    # Language.
    hl: str


class TrendsInterestRequest(_TrendsInterestRequestRequired, _TrendsInterestRequestOptional):
    """Google Trends interest over time for one keyword."""


class _TrendsRelatedRequestRequired(TypedDict):
    # Search term.
    keyword: str


class _TrendsRelatedRequestOptional(TypedDict, total=False):
    # Two-letter country.
    geo: Union["CountryMarket", str]
    # Google's window grammar (see interest over time).
    time_range: str
    # Language.
    hl: str


class TrendsRelatedRequest(_TrendsRelatedRequestRequired, _TrendsRelatedRequestOptional):
    """Google Trends related queries: top and rising."""


class TripadvisorDetailsRequest(TypedDict, total=False):
    """Details of one Tripadvisor hotel, restaurant or attraction."""

    # Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A Tripadvisor page URL is acce…
    location_id: Optional[str]
    # Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`, `Restaurant_Review`, `Attra…
    url: Optional[str]
    # Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly wins; otherwise the…
    name: Optional[str]
    # With `name`: the city, sent with the name and used to rank same-name places elsewhere lower.
    city: str
    # With `name`: kinds of place to search (`hotel`, `restaurant`, `attraction`; default all three).
    types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]]


class _TripadvisorRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _TripadvisorRequestOptional(TypedDict, total=False):
    # Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A Tripadvisor page URL is acce…
    location_id: Optional[str]
    # Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`, `Restaurant_Review`, `Attra…
    url: Optional[str]
    # Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly wins; otherwise the…
    name: Optional[str]
    # With `name`: the city, sent with the name and used to rank same-name places elsewhere lower.
    city: str
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value from…
    adults: int
    # Rooms requested.
    rooms: int
    # One of 30 supported currencies.
    currency: Union["Currency30", str]


class TripadvisorRequest(_TripadvisorRequestRequired, _TripadvisorRequestOptional):
    """Tripadvisor hotel availability and pricing from multiple providers."""


class TripadvisorReviewsRequest(TypedDict, total=False):
    """Tripadvisor reviews of a hotel, restaurant or attraction, newest first as the site orders them."""

    # Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A Tripadvisor page URL is acce…
    location_id: Optional[str]
    # Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`, `Restaurant_Review`, `Attra…
    url: Optional[str]
    # Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly wins; otherwise the…
    name: Optional[str]
    # With `name`: the city, sent with the name and used to rank same-name places elsewhere lower.
    city: str
    # With `name`: kinds of place to search (`hotel`, `restaurant`, `attraction`; default all three).
    types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]]
    # Reviews per page (standard paging only). The backend returns 20 per upstream page; limit=30 fetches 2 pages.
    limit: int
    # Starting row (standard paging). Cannot be combined with `max_reviews`.
    offset: int
    # Bulk fetch: fetch up to this many reviews in parallel. When set, `offset` must be 0 and `limit` is ignored. C…
    max_reviews: Optional[int]
    # Incremental fetch: stop once reviews older than this ISO date (YYYY-MM-DD) are reached. Combines with `max_re…
    since_date: Optional[str]
    # `newest` (default; the owner's pinned review sits near the top) or `detailed`. `since_date` needs `newest`.
    sort: Optional[Union[Literal["newest", "detailed"], str]]
    # Only these ratings (1-5); `total` counts matches.
    ratings: Optional[List[int]]
    # Only these traveler types.
    traveler_types: Optional[List[Union[Literal["family", "couples", "solo", "business", "friends"], str]]]
    # Only reviews mentioning this text.
    keyword: Optional[str]
    # Only reviews in this language (`en`, `fr`, `zh_TW`).
    language: Optional[str]


class _TripadvisorSearchRequestRequired(TypedDict):
    # Place name as a visitor would search for it (`query` is accepted as an alias).
    name: str


class _TripadvisorSearchRequestOptional(TypedDict, total=False):
    # Strongly recommended. Sent with the name to Tripadvisor's typeahead and used to rank same-name places in othe…
    city: str
    # Maximum candidates to return, best match first.
    limit: int
    # Kinds of place to search: any of `hotel`, `restaurant`, `attraction` (default hotels only).
    types: List[Union[Literal["hotel", "restaurant", "attraction"], str]]


class TripadvisorSearchRequest(_TripadvisorSearchRequestRequired, _TripadvisorSearchRequestOptional):
    """Find Tripadvisor's locationId from a hotel, restaurant or attraction name."""


class _TrustpilotReviewsRequestRequired(TypedDict):
    # Company domain as Trustpilot names it.
    domain: str


class _TrustpilotReviewsRequestOptional(TypedDict, total=False):
    # Review page.
    page: int


class TrustpilotReviewsRequest(_TrustpilotReviewsRequestRequired, _TrustpilotReviewsRequestOptional):
    """One page (20) of Trustpilot reviews for a company domain."""


class VrboCalendarRequest(TypedDict, total=False):
    """Per-date availability and stay rules for one Vrbo rental."""

    # Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not the id in the Vrbo URL.
    property_id: Optional[str]
    # The listing id in a Vrbo URL, e.g. `20218736ha` for `vrbo.com/20218736ha`. Resolved to `property_id` with one…
    listing_id: Optional[str]
    # A Vrbo listing URL, e.g. `https://www.vrbo.com/20218736ha`. Its listing id is resolved like `listing_id`.
    url: Optional[str]
    # First date of the calendar (default today). Not in the past.
    start_date: Optional[str]
    # Months of dates from `start_date` (default 12, at most 24: Vrbo's calendar reaches about 730 days ahead). Mor…
    months: int
    # Add Vrbo's date-picker nightly price to each date. These are indicative, not quotes: they do not match the st…
    include_prices: bool
    # Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified.
    market: Union[Literal["US"], str]


class _VrboRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _VrboRequestOptional(TypedDict, total=False):
    # Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not the id in the Vrbo URL.
    property_id: Optional[str]
    # The listing id in a Vrbo URL, e.g. `20218736ha` for `vrbo.com/20218736ha`. Resolved to `property_id` with one…
    listing_id: Optional[str]
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Guests (adults).
    adults: int
    # Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified.
    market: Union[Literal["US"], str]
    # When the source answers `availability: min_stay`, price that minimum stay once more and return it as `propert…
    retry_min_stay: bool


class VrboRequest(_VrboRequestRequired, _VrboRequestOptional):
    """A Vrbo stay quote: nightly and total price, fees, payment model."""


class _VrboSearchRequestRequired(TypedDict):
    # Place as a guest would type it, e.g. `South Lake Tahoe, California`. Vrbo resolves it to a region.
    destination: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _VrboSearchRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Guests (adults).
    adults: int
    # Maximum listings to return, in Vrbo's recommended order.
    limit: int
    # Listings to skip, for paging past the first 50: `limit=50, offset=50` is the second page. Each page is its ow…
    offset: int
    # Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified.
    market: Union[Literal["US"], str]


class VrboSearchRequest(_VrboSearchRequestRequired, _VrboSearchRequestOptional):
    """Vrbo vacation-rental listings for a destination and stay window."""


class _WalmartReviewsRequestRequired(TypedDict):
    # Numeric item id returned by `POST /v1/walmart/search`.
    item_id: str


class _WalmartReviewsRequestOptional(TypedDict, total=False):
    # Review page.
    page: int
    # Walmart's own review sort.
    sort: Union[Literal["relevancy", "most-helpful", "most-recent", "highest-rating", "lowest-rating"], str]


class WalmartReviewsRequest(_WalmartReviewsRequestRequired, _WalmartReviewsRequestOptional):
    """One page (10) of Walmart reviews for an item, without a browser."""


class _WalmartSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _WalmartSearchRequestOptional(TypedDict, total=False):
    # Result page.
    page: int
    # Walmart's own `sort=` value; omit for Walmart's default.
    sort: Optional[Union[Literal["best_match", "price_low", "price_high", "rating", "best_seller", "new"], str]]


class WalmartSearchRequest(_WalmartSearchRequestRequired, _WalmartSearchRequestOptional):
    """Walmart product search over plain HTTP."""


class YouTubeChannelRequest(TypedDict, total=False):
    """A channel's metadata (title, handle, subscriber and video counts, description, avatar, banner, first link) and its latest videos, one ~30-video page at a time."""

    # `@handle`, a `UC…` channel id (`channels[].channel_id` or `video.channel.id` from the other YouTube routes) o…
    channel: Optional[str]
    # `next_page_token` from a previous answer: the next page of videos only (`channel` is then null).
    page_token: Optional[str]
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # Content country (`gl`), two letters.
    gl: str


class YouTubeCommentsRequest(TypedDict, total=False):
    """One page (~20 threads) of a video's comments, Top or Newest, with YouTube's pinned/hearted/creator labels; also pages through a thread's replies."""

    # The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`, `youtu.be/`, `/shorts/`, `/em…
    video_id: Optional[str]
    # YouTube's Sort-by menu: `top` (YouTube's featured order) or `newest` (one extra upstream call on the first pa…
    sort: Union[Literal["newest", "top"], str]
    # `next_page_token` from a previous answer, or a comment's `replies_page_token` to read its replies. It carries…
    page_token: Optional[str]
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # Content country (`gl`), two letters.
    gl: str


class _YouTubeSearchRequestRequired(TypedDict):
    # Search query, as typed in YouTube's box.
    q: str


class _YouTubeSearchRequestOptional(TypedDict, total=False):
    # `next_page_token` from the previous answer of this route. It carries the query and the filters/sort, so send…
    page_token: Optional[str]
    # Result type filter (YouTube's Type menu). Omit for the mixed page.
    type: Optional[Union[Literal["channel", "movie", "playlist", "shorts", "video"], str]]
    # Upload date filter. `today`/`week`/`month`/`year` are YouTube's menu values; `hour` is no longer in the menu…
    upload_date: Optional[Union[Literal["hour", "month", "today", "week", "year"], str]]
    # Length filter, YouTube's buckets: `short` under 3 minutes, `medium` 3-20 minutes, `long` over 20 minutes.
    duration: Optional[Union[Literal["long", "medium", "short"], str]]
    # Feature filters (YouTube's Features menu), combined with AND. `subtitles` keeps videos with creator captions.
    features: List[Union[Literal["hd", "subtitles", "creative_commons", "3d", "live", "purchased", "4k", "360", "location", "hdr", "vr180"], str]]
    # YouTube's Prioritize menu: `relevance` (the default) or `popularity` (most viewed first). Upload-date and rat…
    sort: Optional[Union[Literal["popularity", "relevance"], str]]
    # Raw `sp=` value copied from a YouTube search URL, instead of `type`/`upload_date`/`duration`/`features`/`sort…
    sp: Optional[str]
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # Content country (`gl`), two letters.
    gl: str


class YouTubeSearchRequest(_YouTubeSearchRequestRequired, _YouTubeSearchRequestOptional):
    """YouTube search: one page (~20 rows) of videos, Shorts, channels and playlists, split by kind, with YouTube's own filter encodings."""


class _YouTubeTranscriptRequestRequired(TypedDict):
    # The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`, `youtu.be/`, `/shorts/`, `/em…
    video_id: str


class _YouTubeTranscriptRequestOptional(TypedDict, total=False):
    # Caption language code (`en`, `pt-BR`). Creator captions win over auto-generated ones; `en` also matches `en-G…
    lang: Optional[str]
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # Content country (`gl`), two letters.
    gl: str


class YouTubeTranscriptRequest(_YouTubeTranscriptRequestRequired, _YouTubeTranscriptRequestOptional):
    """A video's transcript: one caption track as timed segments plus the joined text, and every language the video has captions in."""


class _YouTubeVideoRequestRequired(TypedDict):
    # The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`, `youtu.be/`, `/shorts/`, `/em…
    video_id: str


class _YouTubeVideoRequestOptional(TypedDict, total=False):
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # Content country (`gl`), two letters.
    gl: str


class YouTubeVideoRequest(_YouTubeVideoRequestRequired, _YouTubeVideoRequestOptional):
    """One video's metadata: title, full description, channel, exact views and likes, publish/upload dates, category, keywords, live flags, chapters."""


class BillingPlan(TypedDict):
    # Plan code.
    code: Literal["free", "starter", "growth", "scale", "enterprise"]
    name: str
    # Credits granted at the start of each period.
    monthly_credits: int
    # Monthly price in USD; 0 = free, -1 = custom (sales).
    price_usd: int
    # Concurrent metered requests allowed; applied in `enforce` mode.
    concurrency: int


class _BillingSummaryRequired(TypedDict):
    # Credit metering mode. `enforce`: a request that needs more credits than are available gets 402, and the plan'…
    mode: Literal["off", "shadow", "enforce"]
    plan: "BillingPlan"
    credits: "BillingSummaryCredits"
    period: "BillingSummaryPeriod"


class _BillingSummaryOptional(TypedDict, total=False):
    subscription: "BillingSummarySubscription"


class BillingSummary(_BillingSummaryRequired, _BillingSummaryOptional):
    """Response model."""


class BillingSummaryCredits(TypedDict):
    # Credits on the account. In `enforce` mode requests are refused before it would go below zero; in `shadow` mod…
    balance: int
    # Credits held by requests that are still running.
    reserved: int
    # `balance - reserved`.
    available: int
    # Credits charged this period.
    credits_used: int
    # Credits returned this period.
    credits_refunded: int
    # Requests charged this period.
    billable_requests: int


class BillingSummaryPeriod(TypedDict):
    start: str
    # Renewal time; unspent credits expire then.
    end: str


class BillingSummarySubscription(TypedDict, total=False):
    status: str
    stripe_managed: bool


class _BillingLedgerEntryRequired(TypedDict):
    # Entry id; pass the last one as `before` to page.
    id: int
    # `usage`, `grant`, `expiry`, `refund`, `adjustment`, ...
    kind: str
    # Signed credit change (negative for usage).
    amount: int
    balance_after: int
    created_at: str


class _BillingLedgerEntryOptional(TypedDict, total=False):
    # Route template for usage entries.
    route: str
    # `x-request-id` of the charged request.
    request_id: str
    detail: Dict[str, Any]


class BillingLedgerEntry(_BillingLedgerEntryRequired, _BillingLedgerEntryOptional):
    """Response model."""


class _BillingLedgerRequired(TypedDict):
    # Newest first.
    entries: List["BillingLedgerEntry"]


class _BillingLedgerOptional(TypedDict, total=False):
    # Pass as `before` for the next page; null on the last page.
    next_before: Optional[int]


class BillingLedger(_BillingLedgerRequired, _BillingLedgerOptional):
    """Response model."""


class BillingPlans(TypedDict):
    plans: List["BillingPlan"]
    # Base credit cost of every metered operation.
    costs: List["BillingPlansCostsItem"]
    # Operations that never cost credits.
    free: List[str]
    notes: List[str]
    mode: Literal["off", "shadow", "enforce"]


class BillingPlansCostsItem(TypedDict):
    method: str
    path: str
    credits: int


class _RateProvenanceRequired(TypedDict):
    # Provenance schema version (currently 1).
    schema_version: int
    # Deterministic id of this price observation (`rateobs_...`).
    observation_id: str
    # Id shared by every price from one upstream fetch (`ratecol_...`).
    collection_id: str
    # UTC observation time, ISO-8601.
    observed_at: str
    # Upstream source, e.g. `google_hotels_calendar`.
    source: str
    # Kind of source, e.g. `calendar`, `offer`, `ota_calendar`, `official`.
    source_kind: str
    # Property identifier at the source.
    source_property_id: str
    # What the price represents, e.g. `room_base_before_taxes_and_fees`.
    price_basis: str
    # How the figure was derived, e.g. `normalized_upstream`.
    derivation: str


class _RateProvenanceOptional(TypedDict, total=False):
    requested_market: Optional[str]
    requested_currency: Optional[str]
    returned_currency: Optional[str]
    # Source-native rate/room id when available.
    upstream_rate_id: Optional[str]


class RateProvenance(_RateProvenanceRequired, _RateProvenanceOptional):
    """Where, when and how one normalized price was observed."""


class _CalendarRateProvenanceRequired(TypedDict):
    # Provenance schema version (currently 1).
    schema_version: int
    # Deterministic id of this price observation (`rateobs_...`).
    observation_id: str
    # Id shared by every price from one upstream fetch (`ratecol_...`).
    collection_id: str
    # UTC observation time, ISO-8601.
    observed_at: str
    # Upstream source, e.g. `google_hotels_calendar`.
    source: str
    # Kind of source, e.g. `calendar`, `offer`, `ota_calendar`, `official`.
    source_kind: str
    # Property identifier at the source.
    source_property_id: str
    # What the price represents, e.g. `room_base_before_taxes_and_fees`.
    price_basis: str
    # How the figure was derived, e.g. `normalized_upstream`.
    derivation: str
    # Fields computed by ScraperCompany rather than read from the source.
    derived_fields: List[str]


class _CalendarRateProvenanceOptional(TypedDict, total=False):
    requested_market: Optional[str]
    requested_currency: Optional[str]
    returned_currency: Optional[str]
    # Source-native rate/room id when available.
    upstream_rate_id: Optional[str]
    # Present only when mainstream figures were added (`basis: mainstream`).
    mainstream: "CalendarRateProvenanceMainstream"


class CalendarRateProvenance(_CalendarRateProvenanceRequired, _CalendarRateProvenanceOptional):
    """Provenance of one calendar row."""


class _CalendarRateProvenanceMainstreamRequired(TypedDict):
    source: str
    method: str


class _CalendarRateProvenanceMainstreamOptional(TypedDict, total=False):
    supplier: Optional[str]


class CalendarRateProvenanceMainstream(_CalendarRateProvenanceMainstreamRequired, _CalendarRateProvenanceMainstreamOptional):
    """Present only when mainstream figures were added (`basis: mainstream`)."""


class _CalendarRateRequired(TypedDict):
    # Google property token.
    token: str
    # Stay (check-in) date.
    stay_date: str
    # The market-correct figure to store: all-in (`rate_total`) when `rates_include_tax` is true, otherwise the pre…
    rate: float
    currency: str
    market: str
    # Which basis `rate` uses.
    rates_include_tax: bool
    adults: int
    # Length of stay the price was quoted for.
    los: int
    provenance: "CalendarRateProvenance"


class _CalendarRateOptional(TypedDict, total=False):
    # Room-only price before tax and mandatory fees.
    rate_base: Optional[float]
    # `rate_base` + `fees` (The standard SERP API `extracted_price_before_taxes` basis).
    rate_before_taxes_with_fees: Optional[float]
    # All-in price including tax and fees.
    rate_total: Optional[float]
    tax: Optional[float]
    fees: Optional[float]
    # Set when the night only prices at a longer stay; `rate` is then a per-night figure derived from that stay.
    min_length_of_stay: Optional[int]
    # Cheapest mainstream-OTA base price (only populated with `basis: mainstream`).
    rate_mainstream_base: Optional[float]
    # Cheapest mainstream-OTA all-in price (only populated with `basis: mainstream`).
    rate_mainstream_total: Optional[float]
    # OTA that produced the mainstream figure.
    mainstream_source: Optional[str]
    # `rate_mainstream_total - rate_total` when both exist.
    aggregator_discount: Optional[float]
    # `tax / rate_base`.
    implied_tax_rate: Optional[float]


class CalendarRate(_CalendarRateRequired, _CalendarRateOptional):
    """One priced night from the Google Hotels calendar."""


class _CalendarResponseRequired(TypedDict):
    token: str
    # Shared by every row of this collection (`ratecol_...`).
    collection_id: str
    # UTC observation time, ISO-8601.
    observed_at: str
    market: str
    # Nights requested (capped at 330).
    requested_days: int
    # Share of requested nights that returned a priced row, 0-1 rounded to 4 decimals (e.g. `0.9333` = 84 of 90). A…
    coverage: float
    # End-to-end seconds for this request.
    elapsed_s: float
    # Seconds spent on the upstream calendar fetch.
    calendar_elapsed_s: float
    # Requested nights with no bookable offer.
    unpriced_dates: List[str]
    # Plausibility checks on the returned rows.
    validation: "CalendarResponseValidation"
    # One row per priced night.
    rates: List["CalendarRate"]


class _CalendarResponseOptional(TypedDict, total=False):
    # The property's effective tax profile, derived from the returned nights.
    tax_profile: Optional["CalendarResponseTaxProfile"]
    # How far out the property actually sells. Present on successful collections.
    booking_window: "CalendarResponseBookingWindow"
    # Present only with `basis: mainstream`.
    basis_applied: Literal["mainstream:annotated", "mainstream:calendar-already-matched"]
    # Present only when `verify_sources` > 0 or `basis: mainstream` sampled nights against the offers page.
    source_check: "CalendarResponseSourceCheck"


class CalendarResponse(_CalendarResponseRequired, _CalendarResponseOptional):
    """Response of `POST /v1/calendar` (also each item `result` of a calendar job)."""


class CalendarResponseTaxProfile(TypedDict):
    # Median tax / base ratio observed across nights.
    rate: float
    confidence: Literal["high", "low", "none"]
    # Nights where the tax split was itemised.
    itemised: int
    # Nights where only a total was given and the split was derived.
    derived: int


class CalendarResponseValidation(TypedDict):
    """Plausibility checks on the returned rows."""

    # False when any error-level finding exists.
    ok: bool
    errors: List[str]
    warnings: List[str]


class _CalendarResponseBookingWindowRequired(TypedDict):
    requested_days: int
    priced_days: int
    dry_after_day: int
    note: str


class _CalendarResponseBookingWindowOptional(TypedDict, total=False):
    # 1-based day of the last priced night.
    last_priced_day: Optional[int]
    # Priced nights from the start with no gap (absent when nothing priced).
    contiguous_days: int


class CalendarResponseBookingWindow(_CalendarResponseBookingWindowRequired, _CalendarResponseBookingWindowOptional):
    """How far out the property actually sells. Present on successful collections."""


class _CalendarResponseSourceCheckRequired(TypedDict):
    sampled: int
    mainstream_sources: List[str]
    calendar_matches_mainstream: bool
    note: str
    checks: List["CalendarResponseSourceCheckChecksItem"]


class _CalendarResponseSourceCheckOptional(TypedDict, total=False):
    # Present when mainstream re-pricing ran.
    reprice: "CalendarResponseSourceCheckReprice"


class CalendarResponseSourceCheck(_CalendarResponseSourceCheckRequired, _CalendarResponseSourceCheckOptional):
    """Present only when `verify_sources` > 0 or `basis: mainstream` sampled nights against the offers page."""


class _CalendarResponseSourceCheckChecksItemRequired(TypedDict):
    stay_date: str
    cheapest_any_source: float
    cheapest_source: str
    calendar_is_mainstream: bool


class _CalendarResponseSourceCheckChecksItemOptional(TypedDict, total=False):
    calendar_total: Optional[float]
    cheapest_mainstream: Optional[float]


class CalendarResponseSourceCheckChecksItem(_CalendarResponseSourceCheckChecksItemRequired, _CalendarResponseSourceCheckChecksItemOptional):
    """Response model."""


class CalendarResponseSourceCheckReprice(TypedDict):
    """Present when mainstream re-pricing ran."""

    replaced: int
    dropped_no_mainstream_offer: int


class _StayResponseRequired(TypedDict):
    # Nights between check_in and check_out.
    nights: int
    # Google property token.
    token: str
    # Stay (check-in) date.
    stay_date: str
    # The market-correct figure to store: all-in (`rate_total`) when `rates_include_tax` is true, otherwise the pre…
    rate: float
    currency: str
    market: str
    # Which basis `rate` uses.
    rates_include_tax: bool
    adults: int
    # Length of stay the price was quoted for.
    los: int
    provenance: "CalendarRateProvenance"


class _StayResponseOptional(TypedDict, total=False):
    # Room-only price before tax and mandatory fees.
    rate_base: Optional[float]
    # `rate_base` + `fees` (The standard SERP API `extracted_price_before_taxes` basis).
    rate_before_taxes_with_fees: Optional[float]
    # All-in price including tax and fees.
    rate_total: Optional[float]
    tax: Optional[float]
    fees: Optional[float]
    # Set when the night only prices at a longer stay; `rate` is then a per-night figure derived from that stay.
    min_length_of_stay: Optional[int]
    # Cheapest mainstream-OTA base price (only populated with `basis: mainstream`).
    rate_mainstream_base: Optional[float]
    # Cheapest mainstream-OTA all-in price (only populated with `basis: mainstream`).
    rate_mainstream_total: Optional[float]
    # OTA that produced the mainstream figure.
    mainstream_source: Optional[str]
    # `rate_mainstream_total - rate_total` when both exist.
    aggregator_discount: Optional[float]
    # `tax / rate_base`.
    implied_tax_rate: Optional[float]


class StayResponse(_StayResponseRequired, _StayResponseOptional):
    """One priced stay window. `rate` is the WHOLE-STAY figure."""


class _SearchMatchRequired(TypedDict):
    # Google property token; pass it as `token` / `property_token`.
    token: str
    # Google's own ordering, 0 = first.
    rank: int


class _SearchMatchOptional(TypedDict, total=False):
    # Whether the token prices. `null` when `verify` was false.
    verified: Optional[bool]
    # Property name read back from Google. `null` when unchecked, empty string when checked but unreadable.
    name: Optional[str]
    # 0-1 word-overlap between the requested and real name. `null` when unchecked.
    name_score: Optional[float]


class SearchMatch(_SearchMatchRequired, _SearchMatchOptional):
    """Response model."""


class _SearchResponseRequired(TypedDict):
    # `name` and `city` as searched.
    query: str
    # Google country (`gl`) of the market that matched, or of the first market tried.
    gl: str
    requested_market: str
    # Markets tried, in order, up to and including the one that matched.
    attempted_markets: List[str]
    market_fallback_used: bool
    search_status: Literal["matched", "not_found"]
    # True when nothing matched.
    external_fallback_recommended: bool
    # Best match first when `verify` is on (verified, then name score, then Google rank).
    matches: List["SearchMatch"]


class _SearchResponseOptional(TypedDict, total=False):
    matched_market: Optional[str]


class SearchResponse(_SearchResponseRequired, _SearchResponseOptional):
    """Response model."""


class Market(TypedDict):
    code: str
    currency: str
    label: str
    # Default tax basis for the market.
    rates_include_tax: bool


class MarketsResponse(TypedDict):
    markets: List["Market"]


class _GoogleOfferRoomRequired(TypedDict):
    name: str
    description: str
    is_suite: bool
    has_free_cancellation: bool


class _GoogleOfferRoomOptional(TypedDict, total=False):
    link: Optional[str]
    price_before_taxes: Optional[float]
    price_total: Optional[float]
    beds: Optional[int]
    free_cancellation_until: Optional[str]
    free_cancellation_time: Optional[str]
    thumbnail: Optional[str]


class GoogleOfferRoom(_GoogleOfferRoomRequired, _GoogleOfferRoomOptional):
    """Response model."""


class _GoogleOfferRequired(TypedDict):
    # Normalized seller name, e.g. `Booking.com`, `Official site`.
    source: str
    # Seller name exactly as Google rendered it.
    raw_source: str
    is_official: bool
    nights: int
    has_free_cancellation: bool
    # Member/loyalty remarks shown beside the offer.
    discount_remarks: List[str]
    has_member_rate: bool
    rooms: List["GoogleOfferRoom"]
    price_derived_from_room: bool
    provenance: "RateProvenance"


class _GoogleOfferOptional(TypedDict, total=False):
    currency: Optional[str]
    # Seller-native room / rate-plan id.
    room_id: Optional[str]
    # All-in price per night.
    price_per_night: Optional[float]
    price_per_night_before_taxes: Optional[float]
    # All-in price for the stay window.
    total: Optional[float]
    tax: Optional[float]
    fees: Optional[float]
    free_cancellation_until: Optional[str]
    free_cancellation_time: Optional[str]
    headline_price_total: Optional[float]
    headline_price_before_taxes: Optional[float]


class GoogleOffer(_GoogleOfferRequired, _GoogleOfferOptional):
    """Response model."""


class PriceInsights(TypedDict, total=False):
    # As Google displays it, e.g. `$304`.
    lowest_price: Optional[str]
    price_level: Optional[str]
    price_level_code: Optional[int]
    typical_price_range: Optional["PriceInsightsTypicalPriceRange"]


class PriceInsightsTypicalPriceRange(TypedDict, total=False):
    low_price: Optional[str]
    high_price: Optional[str]


class _OffersResponseRequired(TypedDict):
    token: str
    check_in: str
    check_out: str
    nights: int
    adults: int
    device: str
    # Device profiles fetched (echo of the request).
    coverage: int
    currency_matches_request: bool
    requested_market: str
    egress_geo_locked_ok: bool
    price_insights_market_verified: bool
    # Basis used for `lowest_price_per_night`.
    rates_include_tax: bool
    rooms_total: int
    name: str
    hotel_class: str
    has_deal: bool
    price_insights: "PriceInsights"
    # Distinct sellers in `offers`.
    sources: List[str]
    # Required sources not offered after retry.
    missing_sources: List[str]
    refundable_offers: int
    elapsed_s: float
    warnings: List[str]
    offers: List["GoogleOffer"]


class _OffersResponseOptional(TypedDict, total=False):
    # Currency the page actually priced in.
    currency: Optional[str]
    # Market the seller list is verified for, or null when unverified.
    egress_market: Optional[str]
    lowest_price_per_night: Optional[float]
    hotel_class_stars: Optional[int]
    rating: Optional[float]
    reviews: Optional[int]
    deal: Optional[str]
    deal_description: Optional[str]


class OffersResponse(_OffersResponseRequired, _OffersResponseOptional):
    """Response model."""


class RoomMatrixResponse(TypedDict):
    search_parameters: "RoomMatrixResponseSearchParameters"
    property: "RoomMatrixResponseProperty"
    render: "RoomMatrixResponseRender"
    sources: List["RoomMatrixResponseSourcesItem"]
    rows: List["RoomMatrixResponseRowsItem"]
    totals: "RoomMatrixResponseTotals"


class RoomMatrixResponseSearchParameters(TypedDict):
    engine: Literal["google_hotels_rooms"]
    token: str
    check_in_date: str
    check_out_date: str
    adults: int
    currency: str
    sources: List[str]


class _RoomMatrixResponsePropertyRequired(TypedDict):
    name: str
    currency: str
    currency_matches_request: bool
    requested_market: str
    egress_geo_locked_ok: bool


class _RoomMatrixResponsePropertyOptional(TypedDict, total=False):
    egress_market: Optional[str]


class RoomMatrixResponseProperty(_RoomMatrixResponsePropertyRequired, _RoomMatrixResponsePropertyOptional):
    """Response model."""


class RoomMatrixResponseRender(TypedDict):
    carried_room_detail: bool


class _RoomMatrixResponseSourcesItemRequired(TypedDict):
    source: str
    # Distinct rooms this render carried for the source; 0 does NOT mean no inventory.
    rooms: int
    currency: str
    is_official: bool


class _RoomMatrixResponseSourcesItemOptional(TypedDict, total=False):
    cheapest: Optional[float]
    dearest: Optional[float]
    duplicate_of: Optional[str]
    provenance: Optional["RateProvenance"]


class RoomMatrixResponseSourcesItem(_RoomMatrixResponseSourcesItemRequired, _RoomMatrixResponseSourcesItemOptional):
    """Response model."""


class RoomMatrixResponseRowsItem(TypedDict):
    # Normalized room signature, e.g. `1 king`.
    signature: str
    # Keyed by source name.
    cells: Dict[str, "RoomMatrixResponseRowsItemCellsValue"]


class _RoomMatrixResponseRowsItemCellsValueRequired(TypedDict):
    # The source's own room name.
    name: str


class _RoomMatrixResponseRowsItemCellsValueOptional(TypedDict, total=False):
    # Price before taxes.
    price: Optional[float]
    total: Optional[float]
    provenance: Optional["RateProvenance"]


class RoomMatrixResponseRowsItemCellsValue(_RoomMatrixResponseRowsItemCellsValueRequired, _RoomMatrixResponseRowsItemCellsValueOptional):
    """Response model."""


class RoomMatrixResponseTotals(TypedDict):
    sources_present: int
    sources_with_rooms: int
    distinct_signatures: int


class _CalendarJobItemStatusRequired(TypedDict):
    # `refreshitem_...`
    id: str
    item_index: int
    token: str
    status: Literal["queued", "running", "succeeded", "failed"]
    request: "CalendarJobItem"
    attempts: int
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    updated_at: str


class _CalendarJobItemStatusOptional(TypedDict, total=False):
    label: Optional[str]
    # The item's calendar payload. Only populated with `include_results=true` once the item succeeded; otherwise nu…
    result: Optional["CalendarResponse"]
    error: Optional[str]
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    started_at: Optional[str]
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    finished_at: Optional[str]


class CalendarJobItemStatus(_CalendarJobItemStatusRequired, _CalendarJobItemStatusOptional):
    """Response model."""


class _CalendarJobRequired(TypedDict):
    # `refreshjob_...`
    id: str
    # Same as `id`.
    job_id: str
    # `/v1/jobs/{job_id}`
    poll_url: str
    status: Literal["queued", "running", "succeeded", "partial", "failed"]
    priority: int
    callback_status: Literal["not_configured", "pending", "delivered", "failed"]
    callback_attempts: int
    # Empty object until the job finishes.
    result_summary: "CalendarJobResultSummary"
    items_total: int
    items_succeeded: int
    items_failed: int
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    created_at: str
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    updated_at: str
    items: List["CalendarJobItemStatus"]


class _CalendarJobOptional(TypedDict, total=False):
    callback_url: Optional[str]
    callback_last_error: Optional[str]
    artifact_uri: Optional[str]
    artifact_sha256: Optional[str]
    error: Optional[str]
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    started_at: Optional[str]
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    finished_at: Optional[str]


class CalendarJob(_CalendarJobRequired, _CalendarJobOptional):
    """A calendar batch and its per-item status (same shape for submit and poll)."""


class CalendarJobResultSummary(TypedDict, total=False):
    """Empty object until the job finishes."""

    rates: int
    database: "CalendarJobResultSummaryDatabase"


class CalendarJobResultSummaryDatabase(TypedDict):
    run_id: str
    rows_written: int
    rows_changed: int
    rows_removed: int


class UsageResponse(TypedDict):
    key: "UsageResponseKey"
    period: "UsageResponsePeriod"
    totals: "UsageResponseTotals"
    by_status: List["UsageResponseByStatusItem"]
    # Top 50 endpoints by request count.
    by_endpoint: List["UsageResponseByEndpointItem"]
    by_day: List["UsageResponseByDayItem"]


class UsageResponseKey(TypedDict):
    name: str
    # First characters of the key, for display.
    prefix: str
    # This key's requests-per-minute limit.
    rate_limit_per_min: int
    role: str


class UsageResponsePeriod(TypedDict):
    name: Literal["24h", "7d", "30d", "90d"]
    start: str
    end: str


class UsageResponseTotals(TypedDict):
    requests: int
    successful: int
    errors: int
    rate_limited: int
    response_bytes: int
    avg_duration_ms: int
    p95_duration_ms: int


class UsageResponseByStatusItem(TypedDict):
    status: int
    requests: int


class UsageResponseByEndpointItem(TypedDict):
    method: str
    path: str
    requests: int
    errors: int
    avg_duration_ms: int
    p95_duration_ms: int


class UsageResponseByDayItem(TypedDict):
    date: str
    requests: int
    errors: int
    response_bytes: int


class RequestRecord(TypedDict):
    # `req_...`; equals the `x-request-id` response header.
    id: str
    method: str
    # Route path, e.g. `/v1/calendar`.
    path: str
    status: int
    duration_ms: int
    response_bytes: int
    # Sanitized request metadata; each key present only when the request had it.
    request: "RequestRecordRequest"
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    created_at: str


class RequestRecordRequest(TypedDict, total=False):
    """Sanitized request metadata; each key present only when the request had it."""

    # Path parameters.
    path: Dict[str, Any]
    # Query parameters (credentials redacted).
    query: Dict[str, Any]
    # JSON body (credentials redacted), or `{truncated, bytes}` / `{invalid_json, bytes}`.
    body: Any


class _RequestHistoryResponseRequired(TypedDict):
    # Newest first.
    requests: List["RequestRecord"]
    count: int
    has_more: bool


class _RequestHistoryResponseOptional(TypedDict, total=False):
    # Present only when `has_more` is true; pass it back as the `cursor` query parameter.
    next_cursor: str


class RequestHistoryResponse(_RequestHistoryResponseRequired, _RequestHistoryResponseOptional):
    """Response model."""


class _StoredRateRequired(TypedDict):
    property_name: str
    stay_date: str
    # e.g. `adults=2`
    occupancy_key: str
    los: int
    currency: str
    rates_include_tax: bool
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    observed_at: str
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    last_changed_at: str
    collection_id: str
    observation_id: str
    provenance: "CalendarRateProvenance"


class _StoredRateOptional(TypedDict, total=False):
    rate: Optional[float]
    rate_base: Optional[float]
    rate_before_taxes_with_fees: Optional[float]
    rate_total: Optional[float]
    tax: Optional[float]
    fees: Optional[float]
    market: Optional[str]
    min_length_of_stay: Optional[int]


class StoredRate(_StoredRateRequired, _StoredRateOptional):
    """Response model."""


class _StoredRatesResponseRequired(TypedDict):
    source: Literal["google_hotels"]
    # The requested token.
    source_property_id: str
    count: int
    # `fresh` <= 24 h, `stale` <= 48 h, `expired` older, `missing` when never collected.
    freshness: Literal["missing", "fresh", "stale", "expired"]
    rates: List["StoredRate"]


class _StoredRatesResponseOptional(TypedDict, total=False):
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    last_observed_at: Optional[str]
    # Timestamp string, e.g. `2026-08-10 14:05:00.123456+00`.
    last_success_at: Optional[str]
    age_seconds: Optional[int]


class StoredRatesResponse(_StoredRatesResponseRequired, _StoredRatesResponseOptional):
    """Response model."""


class OtaSearchMeta(TypedDict):
    source: str
    matches: int
    selection_method: str
    match_threshold: float
    match_margin: float
    elapsed_s: float


class BookingSearchMatch(TypedDict):
    # URL slug; pass as `pagename`.
    pagename: str
    # Two-letter URL segment; pass as `country`.
    country: str
    name: str
    url: str
    rank: int
    name_score: float
    identity_score: float
    match_score: float
    confidence: Literal["high", "medium", "low"]


class _BookingSearchResponseRequired(TypedDict):
    search_parameters: "BookingSearchResponseSearchParameters"
    # `matched` only when the top candidate clears the identity threshold and margin.
    search_status: Literal["matched", "ambiguous", "not_found"]
    warnings: List[str]
    # Candidates, best first, for manual review.
    matches: List["BookingSearchMatch"]
    meta: "OtaSearchMeta"


class _BookingSearchResponseOptional(TypedDict, total=False):
    # Safe to store; null unless `search_status` is `matched`.
    recommended_match: Optional["BookingSearchMatch"]


class BookingSearchResponse(_BookingSearchResponseRequired, _BookingSearchResponseOptional):
    """Response of `POST /v1/ota/booking/search`."""


class BookingSearchResponseSearchParameters(TypedDict):
    engine: Literal["booking_search"]
    name: str
    city: str
    limit: int


class _HotelsSearchMatchRequired(TypedDict):
    # Numeric Hotels.com id (digits); pass as `property_id`.
    property_id: str
    name: str
    city: str
    address: str
    country: str
    url: str
    rank: int
    score: float
    name_score: float
    identity_score: float
    match_score: float
    confidence: Literal["high", "medium", "low"]
    winner_reason: str


class _HotelsSearchMatchOptional(TypedDict, total=False):
    # Present only when `city` was supplied.
    city_score: float
    # Present only when the source returned coordinates.
    coordinates: "HotelsSearchMatchCoordinates"


class HotelsSearchMatch(_HotelsSearchMatchRequired, _HotelsSearchMatchOptional):
    """Response model."""


class HotelsSearchMatchCoordinates(TypedDict):
    """Present only when the source returned coordinates."""

    latitude: float
    longitude: float


class _HotelsSearchResponseRequired(TypedDict):
    search_parameters: "HotelsSearchResponseSearchParameters"
    # `matched` only when the top candidate clears the identity threshold and margin.
    search_status: Literal["matched", "ambiguous", "not_found"]
    warnings: List[str]
    # Candidates, best first, for manual review.
    matches: List["HotelsSearchMatch"]
    meta: "OtaSearchMeta"


class _HotelsSearchResponseOptional(TypedDict, total=False):
    # Safe to store; null unless `search_status` is `matched`.
    recommended_match: Optional["HotelsSearchMatch"]


class HotelsSearchResponse(_HotelsSearchResponseRequired, _HotelsSearchResponseOptional):
    """Response of `POST /v1/ota/hotels/search`."""


class HotelsSearchResponseSearchParameters(TypedDict):
    engine: Literal["hotels_search"]
    name: str
    city: str
    market: str
    limit: int


class _AgodaSearchMatchRequired(TypedDict):
    # Numeric Agoda id; pass as `property_id`.
    property_id: str
    name: str
    city: str
    country: str
    location: str
    rank: int
    score: float
    name_score: float
    identity_score: float
    match_score: float
    confidence: Literal["high", "medium", "low"]


class _AgodaSearchMatchOptional(TypedDict, total=False):
    # Present only when `city` was supplied.
    city_score: float


class AgodaSearchMatch(_AgodaSearchMatchRequired, _AgodaSearchMatchOptional):
    """Response model."""


class _AgodaSearchResponseRequired(TypedDict):
    search_parameters: "AgodaSearchResponseSearchParameters"
    # `matched` only when the top candidate clears the identity threshold and margin.
    search_status: Literal["matched", "ambiguous", "not_found"]
    warnings: List[str]
    # Candidates, best first, for manual review.
    matches: List["AgodaSearchMatch"]
    meta: "OtaSearchMeta"


class _AgodaSearchResponseOptional(TypedDict, total=False):
    # Safe to store; null unless `search_status` is `matched`.
    recommended_match: Optional["AgodaSearchMatch"]


class AgodaSearchResponse(_AgodaSearchResponseRequired, _AgodaSearchResponseOptional):
    """Response of `POST /v1/ota/agoda/search`."""


class AgodaSearchResponseSearchParameters(TypedDict):
    engine: Literal["agoda_search"]
    name: str
    city: str
    origin: str
    limit: int


class _BookingCalendarNightRequired(TypedDict):
    stay_date: str
    available: bool
    currency: str
    provenance: "RateProvenance"


class _BookingCalendarNightOptional(TypedDict, total=False):
    # Null for unsellable dates.
    price: Optional[float]
    min_length_of_stay: Optional[int]


class BookingCalendarNight(_BookingCalendarNightRequired, _BookingCalendarNightOptional):
    """Response model."""


class BookingCalendarResponse(TypedDict):
    """Response of `POST /v1/ota/booking`."""

    search_parameters: "BookingCalendarResponseSearchParameters"
    property: "BookingCalendarResponseProperty"
    calendar: List["BookingCalendarNight"]
    unavailable_dates: List[str]
    meta: "BookingCalendarResponseMeta"


class BookingCalendarResponseSearchParameters(TypedDict):
    engine: Literal["booking_calendar"]
    pagename: str
    country: str
    start_date: str
    days: int
    currency: str
    adults: int
    rooms: int


class _BookingCalendarResponsePropertyRequired(TypedDict):
    pagename: str


class _BookingCalendarResponsePropertyOptional(TypedDict, total=False):
    # Booking.com's numeric hotel id as returned upstream.
    hotel_id: Optional[int]


class BookingCalendarResponseProperty(_BookingCalendarResponsePropertyRequired, _BookingCalendarResponsePropertyOptional):
    """Response model."""


class BookingCalendarResponseMeta(TypedDict):
    source: Literal["booking"]
    collection_id: str
    observed_at: str
    calls: int
    elapsed_s: float
    dates: int
    priced: int


class _BookingRoomRatePlanRequired(TypedDict):
    block_id: str
    # ISO 4217 code, per plan. The currency Booking.com actually priced in (normally the requested one).
    currency: str
    free_cancellation: bool
    no_prepayment: bool
    breakfast_included: bool
    non_refundable: bool
    # True when `price` is a Genius member preview (sign-in needed).
    member_rate: bool
    # A Booking.com Partner Offer row (sold by a partner company).
    partner_offer: bool
    provenance: "RateProvenance"


class _BookingRoomRatePlanOptional(TypedDict, total=False):
    # Stay total for this plan in `currency`. Taxes are included only when `tax_included` is true. Null when no pri…
    price: Optional[float]
    # Guests the plan is priced for (its occupancy).
    guests: Optional[int]
    max_children: Optional[int]
    # Whether the plan seats the requested party; null when its occupancy is unknown.
    fits_occupancy: Optional[bool]
    # True: `price` includes taxes and fees. False: they come on top (`taxes_and_fees`). Null: the page did not say.
    tax_included: Optional[bool]
    # Taxes and fees not included in `price`, in `currency`, when stated. Add to `price` for the payable total.
    taxes_and_fees: Optional[float]
    # Crossed-out pre-discount price, when shown.
    original_price: Optional[float]
    # Where `price` was read: `page_json` (the page's price data), `grid` (room table, hotel currency equals reques…
    price_source: Optional[Optional[Literal["page_json", "grid", "partner_display", "grid_unverified"]]]
    # The property's own currency (ISO 4217), when the page names it.
    hotel_currency: Optional[str]
    # The same plan in `hotel_currency`, when known.
    hotel_price: Optional[float]
    # Price without sign-in: `price` for public plans, the pre-member-discount price for member plans; null when un…
    public_price: Optional[float]
    # Why `price` is null, e.g. a grid price in the hotel currency or a Partner Offer row without a display price.
    price_unavailable_reason: Optional[str]
    # Present when Booking.com priced in a currency other than the requested one.
    currency_note: str
    rate_code: Optional[str]
    rate_category: str
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class BookingRoomRatePlan(_BookingRoomRatePlanRequired, _BookingRoomRatePlanOptional):
    """Response model."""


class _BookingRoomsResponseRequired(TypedDict):
    pagename: str
    # Empty string when the room catalogue was unavailable.
    hotel_id: str
    property_name: str
    check_in: str
    check_out: str
    nights: int
    # The requested currency.
    currency: str
    # ISO 4217 code you asked for.
    requested_currency: str
    # `available` (a plan is priced), `sold_out` (Booking.com marks the property sold out) or `error` (see `availab…
    availability: Literal["available", "sold_out", "error"]
    # False when the page came back without a populated room grid.
    rendered: bool
    # Whether room size / occupancy enrichment was available.
    catalogue_from_graphql: bool
    children: int
    # How `cheapest_rate` was chosen.
    cheapest_rate_basis: Literal["requested_occupancy", "occupancy_unknown", "no_plan_fits", "none"]
    rooms: List["BookingRoomsResponseRoomsItem"]


class _BookingRoomsResponseOptional(TypedDict, total=False):
    # ISO 4217 code the page priced in; null when it did not say.
    returned_currency: Optional[str]
    # The property's own currency (ISO 4217); null when not stated.
    hotel_currency: Optional[str]
    sold_out: Optional[bool]
    is_soldout: Optional[bool]
    # Why the property is not `available`, in words (for example the page's room data was cut off, or rooms are lis…
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Party size per room that `cheapest_rate` must seat.
    adults: Optional[int]
    # Lowest `price` among plans that seat the party, in `returned_currency`.
    cheapest_rate: Optional[float]
    cheapest_rate_any_occupancy: Optional[float]
    # Lowest price for the party that needs no sign-in: member plans count at their `public_price`.
    cheapest_public_rate: Optional[float]
    # True/False when every plan that says agrees; null otherwise. Check `tax_included` per plan.
    price_includes_tax: Optional[bool]
    collection_id: str
    observed_at: str


class BookingRoomsResponse(_BookingRoomsResponseRequired, _BookingRoomsResponseOptional):
    """Response of `POST /v1/ota/booking/rooms`."""


class _BookingRoomsResponseRoomsItemRequired(TypedDict):
    name: str
    room_id: str
    beds: str
    rate_plans: List["BookingRoomRatePlan"]


class _BookingRoomsResponseRoomsItemOptional(TypedDict, total=False):
    room_size: Optional[float]
    max_persons: Optional[int]
    # Lowest price in this room that seats the party.
    cheapest_rate: Optional[float]
    cheapest_rate_any_occupancy: Optional[float]


class BookingRoomsResponseRoomsItem(_BookingRoomsResponseRoomsItemRequired, _BookingRoomsResponseRoomsItemOptional):
    """Response model."""


class HotelsPriceResponse(TypedDict):
    """Response of `POST /v1/ota/hotels`."""

    search_parameters: "HotelsPriceResponseSearchParameters"
    property: "HotelsPriceResponseProperty"
    meta: "HotelsPriceResponseMeta"


class HotelsPriceResponseSearchParameters(TypedDict):
    engine: Literal["hotels_property"]
    property_id: str
    check_in_date: str
    check_out_date: str
    adults: int
    market: str
    # The market's currency.
    currency: str


class _HotelsPriceResponsePropertyRequired(TypedDict):
    property_id: str
    # Currency the point-of-sale actually priced in.
    currency: str
    currency_verified: bool
    available: bool
    provenance: "RateProvenance"


class _HotelsPriceResponsePropertyOptional(TypedDict, total=False):
    price_per_night: Optional[float]


class HotelsPriceResponseProperty(_HotelsPriceResponsePropertyRequired, _HotelsPriceResponsePropertyOptional):
    """Response model."""


class HotelsPriceResponseMeta(TypedDict):
    source: Literal["hotels"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    # Always false.
    comparable_across_markets: bool


class _HotelsRoomRatePlanRequired(TypedDict):
    plan_id: str
    price_text: str
    currency: str
    refundable_until: str
    pay_now: bool
    provenance: "RateProvenance"


class _HotelsRoomRatePlanOptional(TypedDict, total=False):
    price: Optional[float]
    # Tri-state: null means the source stated nothing, which is not the same as non-refundable.
    refundable: Optional[bool]


class HotelsRoomRatePlan(_HotelsRoomRatePlanRequired, _HotelsRoomRatePlanOptional):
    """Response model."""


class _HotelsRoomsResponseRequired(TypedDict):
    property_id: str
    market: str
    check_in: str
    check_out: str
    nights: int
    currency: str
    sold_out: bool
    rooms: List["HotelsRoomsResponseRoomsItem"]


class _HotelsRoomsResponseOptional(TypedDict, total=False):
    cheapest_rate: Optional[float]
    collection_id: str
    observed_at: str


class HotelsRoomsResponse(_HotelsRoomsResponseRequired, _HotelsRoomsResponseOptional):
    """Response of `POST /v1/ota/hotels/rooms`."""


class _HotelsRoomsResponseRoomsItemRequired(TypedDict):
    name: str
    unit_id: str
    rate_plans: List["HotelsRoomRatePlan"]


class _HotelsRoomsResponseRoomsItemOptional(TypedDict, total=False):
    cheapest_rate: Optional[float]


class HotelsRoomsResponseRoomsItem(_HotelsRoomsResponseRoomsItemRequired, _HotelsRoomsResponseRoomsItemOptional):
    """Response model."""


class _AgodaOfferRequired(TypedDict):
    # Agoda's display token (may be a symbol such as `€`).
    currency: str
    # ISO 4217 code.
    currency_code: str
    price_text: str
    free_cancellation: bool
    provenance: "RateProvenance"


class _AgodaOfferOptional(TypedDict, total=False):
    price: Optional[float]
    tax_inclusive: Optional[bool]
    # e.g. `-29%`
    discount: Optional[str]


class AgodaOffer(_AgodaOfferRequired, _AgodaOfferOptional):
    """Response model."""


class AgodaRoomsResponse(TypedDict):
    """Response of `POST /v1/ota/agoda`."""

    search_parameters: "AgodaRoomsResponseSearchParameters"
    property: "AgodaRoomsResponseProperty"
    meta: "AgodaRoomsResponseMeta"


class AgodaRoomsResponseSearchParameters(TypedDict):
    engine: Literal["agoda_property"]
    property_id: str
    check_in_date: str
    check_out_date: str
    adults: int
    rooms: int
    currency: str


class _AgodaRoomsResponsePropertyRequired(TypedDict):
    property_id: str
    name: str
    # ISO code of the cheapest offer (the requested currency when nothing priced).
    currency: str
    sold_out: bool
    rooms: List["AgodaRoomsResponsePropertyRoomsItem"]


class _AgodaRoomsResponsePropertyOptional(TypedDict, total=False):
    # Cheapest priced offer.
    price_per_night: Optional[float]
    currency_display: Optional[str]
    tax_inclusive: Optional[bool]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class AgodaRoomsResponseProperty(_AgodaRoomsResponsePropertyRequired, _AgodaRoomsResponsePropertyOptional):
    """Response model."""


class AgodaRoomsResponsePropertyRoomsItem(TypedDict):
    name: str
    offers: List["AgodaOffer"]


class AgodaRoomsResponseMeta(TypedDict):
    source: Literal["agoda"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    room_types: int
    offers: int
    # Always true.
    comparable_across_markets: bool


class TripadvisorOffer(TypedDict):
    provider: str
    # Same value as `provider`.
    provider_name: str
    location_id: str
    check_in: str
    check_out: str
    price: float
    # Same value as `price`.
    price_value: float
    currency: str
    # Same value as `currency`.
    price_currency: str
    room_plan: Literal["", "CP", "EP", "MAP", "AP"]
    offer_type: Literal["chevron", "hidden"]
    provenance: "RateProvenance"


class TripadvisorPricesResponse(TypedDict):
    """Response of `POST /v1/ota/tripadvisor`."""

    search_parameters: "TripadvisorPricesResponseSearchParameters"
    property: "TripadvisorPricesResponseProperty"
    offers: List["TripadvisorOffer"]
    meta: "TripadvisorPricesResponseMeta"


class TripadvisorPricesResponseSearchParameters(TypedDict):
    engine: Literal["tripadvisor_property"]
    location_id: str
    check_in_date: str
    check_out_date: str
    nights: int
    adults: int
    rooms: int
    currency: str


class _TripadvisorPricesResponsePropertyRequired(TypedDict):
    location_id: str
    hotel_id: str
    # The requested currency.
    currency: str


class _TripadvisorPricesResponsePropertyOptional(TypedDict, total=False):
    # Cheapest provider offer.
    price_per_night: Optional[float]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class TripadvisorPricesResponseProperty(_TripadvisorPricesResponsePropertyRequired, _TripadvisorPricesResponsePropertyOptional):
    """Response model."""


class TripadvisorPricesResponseMeta(TypedDict):
    source: Literal["tripadvisor"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    offers: int


class _HostelworldRatePlanRequired(TypedDict):
    rate_plan_id: int
    rate_plan_type: str
    payment_procedure: str
    payment_label: str
    is_default: bool
    currency: str
    restrictions: List[str]
    provenance: "RateProvenance"


class _HostelworldRatePlanOptional(TypedDict, total=False):
    price: Optional[float]
    original_price: Optional[float]
    min_nights: Optional[int]
    promotions: Optional["HostelworldRatePlanPromotions"]


class HostelworldRatePlan(_HostelworldRatePlanRequired, _HostelworldRatePlanOptional):
    """Response model."""


class HostelworldRatePlanPromotions(TypedDict):
    # e.g. `20.00`
    discount: str
    promotion_ids: List[Any]


class _HostelworldRoomRequired(TypedDict):
    room_id: int
    name: str
    room_type: Literal["dorm", "private"]
    basic_type: str
    capacity: int
    ensuite: bool
    description: str
    label_description: str
    available: bool
    rate_plans: List["HostelworldRatePlan"]


class _HostelworldRoomOptional(TypedDict, total=False):
    beds_available: Optional[int]
    rooms_available: Optional[int]


class HostelworldRoom(_HostelworldRoomRequired, _HostelworldRoomOptional):
    """Response model."""


class HostelworldResponse(TypedDict):
    """Response of `POST /v1/ota/hostelworld`."""

    search_parameters: "HostelworldResponseSearchParameters"
    property: "HostelworldResponseProperty"
    meta: "HostelworldResponseMeta"


class HostelworldResponseSearchParameters(TypedDict):
    engine: Literal["hostelworld_property"]
    property_id: str
    check_in_date: str
    check_out_date: str
    guests: int


class _HostelworldResponsePropertyRequired(TypedDict):
    property_id: str
    # The property's native currency.
    currency: str
    sold_out: bool
    free_cancellation_available: bool
    vat: float
    rooms: List["HostelworldRoom"]


class _HostelworldResponsePropertyOptional(TypedDict, total=False):
    price_per_night: Optional[float]
    deposit_percentage: Optional[float]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class HostelworldResponseProperty(_HostelworldResponsePropertyRequired, _HostelworldResponsePropertyOptional):
    """Response model."""


class HostelworldResponseMeta(TypedDict):
    source: Literal["hostelworld"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    dorms_count: int
    privates_count: int
    total_rate_plans: int
    # Always false.
    comparable_across_markets: bool
    notes: str


class CompareResponse(TypedDict):
    """Response of `POST /v1/ota/compare`."""

    search_parameters: "CompareResponseSearchParameters"
    comparison: "CompareResponseComparison"
    # One entry per requested source (`booking`, `hotels`, `agoda`, `expedia`). Fail-soft: a failed source is an en…
    sources: Dict[str, Union["CompareResponseSourcesValueOption1", "CompareResponseSourcesValueOption2", "CompareResponseSourcesValueOption3"]]
    meta: "CompareResponseMeta"


class _CompareResponseSearchParametersRequired(TypedDict):
    engine: Literal["ota_compare"]
    check_in_date: str
    check_out_date: str
    adults: int
    # Requested currency; used by Booking.com and Agoda. Hotels.com and Expedia price in their market's currency.
    currency: str


class _CompareResponseSearchParametersOptional(TypedDict, total=False):
    # Present only when supplied.
    booking_pagename: str
    # Present only when supplied.
    hotels_property_id: str
    # Present only when supplied.
    agoda_property_id: str
    # Present only when supplied.
    expedia_property_id: str


class CompareResponseSearchParameters(_CompareResponseSearchParametersRequired, _CompareResponseSearchParametersOptional):
    """Response model."""


class _CompareResponseComparisonRequired(TypedDict):
    status: Literal["no_prices", "single_source", "mixed_currency", "comparable"]
    # True when at least two sources priced in one currency.
    comparable: bool
    # Echo of the identifiers used, keyed `booking` / `hotels` / `agoda` / `expedia` (supplied ones only).
    identifiers: Dict[str, str]
    # Source -> price per night (priced sources only).
    prices: Dict[str, float]
    # Source -> upper-case currency code (priced sources only).
    currencies: Dict[str, str]
    # True when every priced source shares one price basis (also true when at most one priced).
    price_basis_consistent: bool
    # Priced sources grouped by price basis (keys as in `sources.<name>.price_basis`), so like is compared with lik…
    by_price_basis: Dict[str, "CompareResponseComparisonByPriceBasisValue"]
    # Source -> provenance of the compared price (priced sources only).
    price_provenance: Dict[str, "RateProvenance"]


class _CompareResponseComparisonOptional(TypedDict, total=False):
    # Why the prices are not (fully) comparable. Null only when `status` is `comparable` and every price shares one…
    reason: Optional[str]
    # Null when nothing priced or currencies are mixed. May span different price bases; see `price_basis_consistent…
    lowest_price: Optional[float]
    lowest_source: Optional[str]
    # Highest minus lowest price per night; non-null only when `comparable` is true.
    spread: Optional[float]


class CompareResponseComparison(_CompareResponseComparisonRequired, _CompareResponseComparisonOptional):
    """Response model."""


class _CompareResponseComparisonByPriceBasisValueRequired(TypedDict):
    sources: List[str]
    currencies: List[str]


class _CompareResponseComparisonByPriceBasisValueOptional(TypedDict, total=False):
    # Null when the group mixes currencies.
    lowest_source: Optional[str]
    # Null when the group mixes currencies.
    lowest_price_per_night: Optional[float]


class CompareResponseComparisonByPriceBasisValue(_CompareResponseComparisonByPriceBasisValueRequired, _CompareResponseComparisonByPriceBasisValueOptional):
    """Response model."""


class CompareResponseSourcesValueOption1(TypedDict):
    status: Literal["ok"]
    # Expedia: its headline stay total divided by nights (its nightly figure is before taxes).
    price_per_night: float
    currency: str
    # Basis of `price_per_night`. Expedia: `total_including_taxes_and_fees`, `total_fees_included` or `stay_total_p…
    price_basis: str
    # The full response of that source's endpoint (Expedia's is the headline-only form, with empty `rooms`).
    payload: Union["BookingCalendarResponse", "HotelsPriceResponse", "AgodaRoomsResponse", "ExpediaRatesResponse"]


class CompareResponseSourcesValueOption2(TypedDict):
    # The source answered but returned no price (sold out or unpriced).
    status: Literal["no_price"]
    price_per_night: None
    currency: str
    # The full response of that source's endpoint.
    payload: Union["BookingCalendarResponse", "HotelsPriceResponse", "AgodaRoomsResponse", "ExpediaRatesResponse"]


class CompareResponseSourcesValueOption3(TypedDict):
    status: Literal["error"]
    # `ExceptionName: message`.
    error: str


class CompareResponseMeta(TypedDict):
    requested: int
    # Sources that returned a price.
    ok: int
    elapsed_s: float


class _OtaSourceCapabilityRequired(TypedDict):
    engine: str
    primary_operation: str
    identifier: str
    granularity: str
    multi_date: bool
    max_dates_per_call: int
    per_room: bool
    currency_selectable: bool
    needs_browser_token: bool
    operations: "OtaSourceCapabilityOperations"
    notes: str
    available: bool


class _OtaSourceCapabilityOptional(TypedDict, total=False):
    # Present only when `available` is false.
    unavailable_reason: str
    # `point-of-sale`: currency follows the market. Hotels.com, Expedia and Vrbo only.
    currency_mechanism: str
    # Supported point-of-sale codes. Hotels.com, Expedia and Vrbo only.
    markets: List[str]
    # Selectable currencies. Agoda, Tripadvisor and Hostelworld only (empty for Hostelworld).
    currencies: List[str]


class OtaSourceCapability(_OtaSourceCapabilityRequired, _OtaSourceCapabilityOptional):
    """Response model."""


class OtaSourceCapabilityOperations(TypedDict):
    search: "OtaSourceCapabilityOperationsSearch"
    rates: "OtaSourceCapabilityOperationsRates"
    rooms: "OtaSourceCapabilityOperationsRooms"
    calendar: "OtaSourceCapabilityOperationsCalendar"


class _OtaSourceCapabilityOperationsSearchRequired(TypedDict):
    supported: bool
    needs_browser_token: bool
    available: bool


class _OtaSourceCapabilityOperationsSearchOptional(TypedDict, total=False):
    # Present only when `available` is false.
    unavailable_reason: str


class OtaSourceCapabilityOperationsSearch(_OtaSourceCapabilityOperationsSearchRequired, _OtaSourceCapabilityOperationsSearchOptional):
    """Response model."""


class _OtaSourceCapabilityOperationsRatesRequired(TypedDict):
    supported: bool
    needs_browser_token: bool
    available: bool


class _OtaSourceCapabilityOperationsRatesOptional(TypedDict, total=False):
    # Present only when `available` is false.
    unavailable_reason: str


class OtaSourceCapabilityOperationsRates(_OtaSourceCapabilityOperationsRatesRequired, _OtaSourceCapabilityOperationsRatesOptional):
    """Response model."""


class _OtaSourceCapabilityOperationsRoomsRequired(TypedDict):
    supported: bool
    needs_browser_token: bool
    available: bool


class _OtaSourceCapabilityOperationsRoomsOptional(TypedDict, total=False):
    # Present only when `available` is false.
    unavailable_reason: str


class OtaSourceCapabilityOperationsRooms(_OtaSourceCapabilityOperationsRoomsRequired, _OtaSourceCapabilityOperationsRoomsOptional):
    """Response model."""


class _OtaSourceCapabilityOperationsCalendarRequired(TypedDict):
    supported: bool
    needs_browser_token: bool
    available: bool


class _OtaSourceCapabilityOperationsCalendarOptional(TypedDict, total=False):
    # Present only when `available` is false.
    unavailable_reason: str


class OtaSourceCapabilityOperationsCalendar(_OtaSourceCapabilityOperationsCalendarRequired, _OtaSourceCapabilityOperationsCalendarOptional):
    """Response model."""


class OtaSourcesResponse(TypedDict):
    sources: "OtaSourcesResponseSources"


class OtaSourcesResponseSources(TypedDict):
    booking: "OtaSourceCapability"
    hotels: "OtaSourceCapability"
    agoda: "OtaSourceCapability"
    tripadvisor: "OtaSourceCapability"
    hostelworld: "OtaSourceCapability"
    expedia: "OtaSourceCapability"
    vrbo: "OtaSourceCapability"


class OfficialEnginesResponse(TypedDict):
    """Response of `GET /v1/official/engines`."""

    # Booking engines rates can be extracted from, keyed by engine id.
    extractable: Dict[str, "OfficialEnginesResponseExtractableValue"]
    # Engines that are detected but not yet extractable.
    identified_only: List[str]
    # Historical engines with no live booking flow.
    retired: List[str]


class _OfficialEnginesResponseExtractableValueRequired(TypedDict):
    # Typical seconds per query.
    cost_s: float


class _OfficialEnginesResponseExtractableValueOptional(TypedDict, total=False):
    # When a headless browser is needed: `every query`, `once per session`, `once per token (hours)`, or null when…
    browser: Optional[str]


class OfficialEnginesResponseExtractableValue(_OfficialEnginesResponseExtractableValueRequired, _OfficialEnginesResponseExtractableValueOptional):
    """Response model."""


class _OfficialRateRequired(TypedDict):
    currency: str
    rate_plan: str
    # `public`, `member`, `points_and_cash` or `points`.
    access_type: str
    is_discounted: bool
    provenance: "RateProvenance"


class _OfficialRateOptional(TypedDict, total=False):
    # Headline price for the stay on the engine's own basis.
    price: Optional[float]
    price_total: Optional[float]
    reference_price: Optional[float]
    tax: Optional[float]
    fees: Optional[float]
    original_price: Optional[float]
    # Null means the engine did not state a basis, not that tax is excluded.
    tax_inclusive: Optional[bool]
    loyalty_points: Optional[int]
    loyalty_cash: Optional[float]


class OfficialRate(_OfficialRateRequired, _OfficialRateOptional):
    """Response model."""


class _OfficialRoomRequired(TypedDict):
    name: str
    code: str
    available: bool
    rates: List["OfficialRate"]


class _OfficialRoomOptional(TypedDict, total=False):
    max_occupancy: Optional[int]
    quantity: Optional[int]
    # Cheapest PUBLIC rate in `rates`.
    cheapest_rate: Optional[float]


class OfficialRoom(_OfficialRoomRequired, _OfficialRoomOptional):
    """Response model."""


class _OfficialResponseRequired(TypedDict):
    search_parameters: "OfficialResponseSearchParameters"
    # Detected engine id.
    engine: str
    source_url: str
    booking_url: str
    # How the engine was detected, e.g. `url`, `redirect`, `booking_link`, `html_fingerprint`.
    detected_by: str
    discovery_pages: int
    wrapper_resolutions: int
    discovery_cache_hit: bool
    discovery_elapsed_s: float
    collection_id: str
    observed_at: str
    # Engine-native property id (may be empty).
    property_ref: str
    check_in: str
    check_out: str
    nights: int
    currency: str
    sold_out: bool
    member_rates_returned: int
    rooms_returned: int
    elapsed_s: float
    rooms: List["OfficialRoom"]


class _OfficialResponseOptional(TypedDict, total=False):
    # Cheapest public rate across available rooms.
    cheapest_rate: Optional[float]
    cheapest_member_rate: Optional[float]


class OfficialResponse(_OfficialResponseRequired, _OfficialResponseOptional):
    """Response of `POST /v1/official`."""


class OfficialResponseSearchParameters(TypedDict):
    # `official_` + engine id.
    engine: str
    source_url: str
    booking_url: str
    check_in_date: str
    check_out_date: str
    adults: int
    currency: str


class _AirbnbPriceRequired(TypedDict):
    # As displayed.
    total_price: str
    provenance: "RateProvenance"


class _AirbnbPriceOptional(TypedDict, total=False):
    extracted_total_price: Optional[float]
    # e.g. `for 2 nights`
    qualifier: str
    extracted_qualifier: int
    price_per_qualifier: str
    extracted_price_per_qualifier: Optional[float]
    original_price: str
    extracted_original_price: float
    discount: str
    extracted_discount: float
    breakdown: List["AirbnbPriceBreakdownItem"]
    # Only with `include_taxes` and a tax line.
    total_with_taxes: str
    extracted_total_with_taxes: Optional[float]


class AirbnbPrice(_AirbnbPriceRequired, _AirbnbPriceOptional):
    """Response model."""


class _AirbnbPriceBreakdownItemRequired(TypedDict):
    description: str
    price: str


class _AirbnbPriceBreakdownItemOptional(TypedDict, total=False):
    extracted_price: Optional[float]


class AirbnbPriceBreakdownItem(_AirbnbPriceBreakdownItemRequired, _AirbnbPriceBreakdownItemOptional):
    """Response model."""


class _AirbnbPropertyRequired(TypedDict):
    position: int
    id: str
    link: str
    booking_link: str
    booking_token: str


class _AirbnbPropertyOptional(TypedDict, total=False):
    title: str
    description: str
    rating: float
    reviews: int
    price: "AirbnbPrice"
    check_in_date: str
    check_out_date: str
    time_period: str
    accommodations: List[str]
    gps_coordinates: "AirbnbPropertyGpsCoordinates"
    # Only present (as true) when advertised.
    has_free_cancellation: bool
    badges: List[str]
    images: List[str]
    distance: str
    extracted_distance: float


class AirbnbProperty(_AirbnbPropertyRequired, _AirbnbPropertyOptional):
    """One listing. Keys whose value would be null are omitted."""


class AirbnbPropertyGpsCoordinates(TypedDict):
    latitude: float
    longitude: float


class _AirbnbSearchResponseRequired(TypedDict):
    search_metadata: "AirbnbSearchResponseSearchMetadata"
    # Echo of the effective request. Every value is a string; parameters that were not set are omitted.
    search_parameters: "AirbnbSearchResponseSearchParameters"
    search_information: "AirbnbSearchResponseSearchInformation"
    properties: List["AirbnbProperty"]


class _AirbnbSearchResponseOptional(TypedDict, total=False):
    # Present only when another page exists.
    pagination: "AirbnbSearchResponsePagination"


class AirbnbSearchResponse(_AirbnbSearchResponseRequired, _AirbnbSearchResponseOptional):
    """SERP-compatible Airbnb search response."""


class AirbnbSearchResponseSearchMetadata(TypedDict):
    id: str
    status: str
    created_at: str
    collection_id: str
    observed_at: str
    request_time_taken: float
    parsing_time_taken: float
    total_time_taken: float
    request_url: str


class AirbnbSearchResponseSearchParameters(TypedDict):
    """Echo of the effective request. Every value is a string; parameters that were not set are omitted."""

    engine: Literal["airbnb"]
    airbnb_domain: str


class _AirbnbSearchResponseSearchInformationRequired(TypedDict):
    query_displayed: str
    results: str
    # e.g. `2 guests` or `Add guests`.
    guests: str


class _AirbnbSearchResponseSearchInformationOptional(TypedDict, total=False):
    check_in_date: str
    check_out_date: str
    time_period: str
    adults: int
    children: int
    infants: int
    pets: int


class AirbnbSearchResponseSearchInformation(_AirbnbSearchResponseSearchInformationRequired, _AirbnbSearchResponseSearchInformationOptional):
    """Response model."""


class AirbnbSearchResponsePagination(TypedDict):
    """Present only when another page exists."""

    next_page_token: str


class _SerpMoneyRequired(TypedDict):
    currency: str


class _SerpMoneyOptional(TypedDict, total=False):
    # Display string, e.g. `$2,907`. Omitted when unknown.
    price: str
    # Omitted when unknown.
    extracted_price: float
    extracted_price_before_taxes: Optional[float]


class SerpMoney(_SerpMoneyRequired, _SerpMoneyOptional):
    """Response model."""


class _SerpOfferRoomRequired(TypedDict):
    name: str
    num_guests: int
    price_per_night: "SerpMoney"
    total_price: "SerpMoney"
    is_suite: bool
    provenance: "RateProvenance"


class _SerpOfferRoomOptional(TypedDict, total=False):
    link: Optional[str]
    beds: Optional[int]
    free_cancellation_until: Optional[str]
    thumbnail: Optional[str]


class SerpOfferRoom(_SerpOfferRoomRequired, _SerpOfferRoomOptional):
    """Response model."""


class _SerpOfferRequired(TypedDict):
    # Seller label (official offers use the hotel's rendered name).
    source: str
    raw_source: str
    is_official: bool
    num_guests: int
    price_per_night: "SerpMoney"
    total_price: "SerpMoney"
    tax_basis: Literal["deeplink", "derived", "unknown"]
    is_outlier: bool
    rooms: List["SerpOfferRoom"]
    is_featured: bool
    has_free_cancellation: bool
    price_derived_from_room: bool
    provenance: "RateProvenance"


class _SerpOfferOptional(TypedDict, total=False):
    room_id: Optional[str]
    free_cancellation_until: Optional[str]
    free_cancellation_time: Optional[str]
    headline_price_total: Optional[float]
    headline_price_before_taxes: Optional[float]


class SerpOffer(_SerpOfferRequired, _SerpOfferOptional):
    """Response model."""


class SerpPropertyResponse(TypedDict):
    """SERP-compatible `google_hotels_property` response."""

    search_parameters: "SerpPropertyResponseSearchParameters"
    property: "SerpPropertyResponseProperty"
    meta: "SerpPropertyResponseMeta"


class _SerpPropertyResponseSearchParametersRequired(TypedDict):
    engine: Literal["google_hotels_property"]
    property_token: str
    check_in_date: str
    check_out_date: str
    adults: int
    currency: str
    gl: str
    nights: int


class _SerpPropertyResponseSearchParametersOptional(TypedDict, total=False):
    # Present only when `sources` was requested.
    sources: List[str]
    # Present only when `sources` was requested.
    source_coverage: str


class SerpPropertyResponseSearchParameters(_SerpPropertyResponseSearchParametersRequired, _SerpPropertyResponseSearchParametersOptional):
    """Response model."""


class _SerpPropertyResponsePropertyRequired(TypedDict):
    property_token: str
    name: str
    hotel_class: str
    has_deal: bool
    price_insights: "PriceInsights"
    all_offers: List["SerpOffer"]
    # Offers Google rendered as featured cards.
    featured_offers: List["SerpOffer"]
    currency_verified: bool
    requested_market: str
    egress_geo_locked_ok: bool
    price_insights_market_verified: bool


class _SerpPropertyResponsePropertyOptional(TypedDict, total=False):
    hotel_class_stars: Optional[int]
    rating: Optional[float]
    reviews: Optional[int]
    deal: Optional[str]
    deal_description: Optional[str]
    # Lowest all-in nightly price across offers.
    price_per_night: Optional["SerpPropertyResponsePropertyPricePerNight"]
    # Provenance of the lowest-priced offer.
    provenance: Optional["RateProvenance"]
    egress_market: Optional[str]
    tax_profile: Optional["SerpPropertyResponsePropertyTaxProfile"]


class SerpPropertyResponseProperty(_SerpPropertyResponsePropertyRequired, _SerpPropertyResponsePropertyOptional):
    """Response model."""


class SerpPropertyResponsePropertyPricePerNight(TypedDict):
    price: str
    extracted_price: float


class SerpPropertyResponsePropertyTaxProfile(TypedDict):
    rate: float
    confidence: Literal["high", "low", "none"]


class SerpPropertyResponseMeta(TypedDict):
    elapsed_s: float
    offers: int
    priced: int
    property_fetch: str
    tax_profile_cache: str


class _SerpCalendarDayRequired(TypedDict):
    date: str
    # The market-correct nightly figure (same as `rate` on `/v1/calendar`).
    price: "SerpCalendarDayPrice"
    currency: str
    rates_include_tax: bool
    provenance: "CalendarRateProvenance"


class _SerpCalendarDayOptional(TypedDict, total=False):
    # Base + mandatory fees (SERP API basis).
    extracted_price_before_taxes: Optional[float]
    extracted_price_base: Optional[float]
    extracted_price_total: Optional[float]
    tax: Optional[float]
    fees: Optional[float]


class SerpCalendarDay(_SerpCalendarDayRequired, _SerpCalendarDayOptional):
    """Response model."""


class SerpCalendarDayPrice(TypedDict):
    """The market-correct nightly figure (same as `rate` on `/v1/calendar`)."""

    price: str
    extracted_price: float


class _SerpCalendarResponseRequired(TypedDict):
    search_parameters: "SerpCalendarResponseSearchParameters"
    # One row per priced night.
    calendar: List["SerpCalendarDay"]
    unavailable_dates: List[str]
    meta: "SerpCalendarResponseMeta"


class _SerpCalendarResponseOptional(TypedDict, total=False):
    tax_profile: Optional["SerpCalendarResponseTaxProfile"]


class SerpCalendarResponse(_SerpCalendarResponseRequired, _SerpCalendarResponseOptional):
    """Response of `POST /v1/serp/google_hotels_calendar`."""


class SerpCalendarResponseSearchParameters(TypedDict):
    engine: Literal["google_hotels_calendar"]
    property_token: str
    days: int
    adults: int
    currency: str
    gl: str
    los: int


class SerpCalendarResponseTaxProfile(TypedDict):
    rate: float
    confidence: Literal["high", "low", "none"]


class SerpCalendarResponseMeta(TypedDict):
    # Share of requested nights priced, 0-1.
    coverage: float
    collection_id: str
    observed_at: str
    elapsed_s: float
    retries: int


class _FlightSegmentRequired(TypedDict):
    # IATA code.
    departure_airport: str
    # IATA code.
    arrival_airport: str
    # Marketing airline name (empty string when Google gives none).
    airline: str
    # Codeshare flight numbers the same flight is also sold under, e.g. `LH 6809`.
    ticket_also_sold_by: List[str]
    # Lands on a later calendar day than it departs (local times).
    overnight: bool
    # Heuristic: departs 20:00-02:59 and lands 04:00-10:59 after the night (local times). `overnight` is exact; thi…
    red_eye: bool
    # Google's flag that this flight is often delayed by more than 30 minutes.
    often_delayed_by_over_30_min: bool
    # Google's amenity lines, e.g. `Average legroom (31 in)`, `Free Wi-Fi`, `Wi-Fi for a fee`, `In-seat power & USB…
    extensions: List[str]


class _FlightSegmentOptional(TypedDict, total=False):
    # Airport-local wall-clock time as Google shows it, ISO 8601 without a UTC offset, e.g. `2026-11-04T18:10:00`.…
    departure_time: Optional[str]
    # Airport-local wall-clock time as Google shows it, ISO 8601 without a UTC offset, e.g. `2026-11-04T18:10:00`.…
    arrival_time: Optional[str]
    # IATA code of the marketing airline.
    airline_code: Optional[str]
    # Marketing carrier and number, e.g. `AC 874`.
    flight_number: Optional[str]
    # Flight time, minutes.
    duration_minutes: Optional[int]
    # e.g. `Airbus A330`.
    aircraft: Optional[str]
    cabin_class: Optional[Optional[Literal["economy", "premium_economy", "business", "first"]]]
    departure_airport_name: Optional[str]
    arrival_airport_name: Optional[str]
    # The airline actually flying it when Google names one other than the marketing carrier, e.g. `Endeavor Air DBA…
    operated_by: Optional[str]
    # Seat pitch as Google shows it, e.g. `31 in`.
    legroom: Optional[str]
    legroom_category: Optional[Optional[Literal["average", "below_average", "above_average"]]]
    # CO2e estimate for this flight, kilograms (rounded).
    carbon_emissions_kg: Optional[int]
    # Logo URL of the marketing airline.
    airline_logo: Optional[str]


class FlightSegment(_FlightSegmentRequired, _FlightSegmentOptional):
    """One flight: a single takeoff and landing."""


class _FlightLegRequired(TypedDict):
    # Flights in order.
    segments: List["FlightSegment"]
    # IATA code.
    departure_airport: str
    # IATA code.
    arrival_airport: str
    stops: int
    # IATA codes of the connection airports.
    layover_airports: List[str]
    # `stops` is 0.
    is_direct: bool
    layovers: List["FlightLayover"]
    # Airline names Google lists for this leg.
    airlines: List[str]


class _FlightLegOptional(TypedDict, total=False):
    # Airport-local wall-clock time as Google shows it, ISO 8601 without a UTC offset, e.g. `2026-11-04T18:10:00`.…
    departure_time: str
    # Airport-local wall-clock time as Google shows it, ISO 8601 without a UTC offset, e.g. `2026-11-04T18:10:00`.…
    arrival_time: str
    # Door-to-door travel time including layovers, minutes.
    duration_minutes: Optional[int]


class FlightLeg(_FlightLegRequired, _FlightLegOptional):
    """One direction of travel, possibly with connections."""


class _FlightItineraryRequired(TypedDict):
    # The leg chosen in this call (one entry). Earlier legs are not repeated; `/v1/serp/google_flights_booking` ret…
    legs: List["FlightLeg"]
    # The requested currency.
    currency: str
    # `one_way`, `round_trip` or `multi_city`.
    trip_type: Literal["one_way", "round_trip", "multi_city"]
    # Stops across `legs`.
    total_stops: int
    # `total_stops` is 0.
    is_direct: bool
    # `best` (Google's top flights) or `other`. Every option is `other` when `sort_by` is not `top_flights`.
    group: Literal["best", "other"]


class _FlightItineraryOptional(TypedDict, total=False):
    # Google's displayed whole amount for the whole trip (every leg, all passengers), in `currency`. Google rounds…
    price: Optional[float]
    # `price` with its currency symbol, e.g. `$527`. Null when `price` is null or `priced_in` is set.
    display_price: Optional[str]
    # Pass to `POST /v1/serp/google_flights_booking` for sellers, prices and booking links. Set only on complete it…
    booking_token: Optional[str]
    # Google Flights booking page for the complete itinerary. Set together with `booking_token`.
    booking_url: Optional[str]
    # CO2e estimate for this itinerary, kilograms (rounded). `carbon_emissions` has the same figure in grams.
    carbon_emissions_kg: Optional[int]
    # e.g. `19% lower than typical` or `typical for this route`.
    carbon_emissions_comparison: Optional[str]
    # Pass to `POST /v1/serp/google_flights_return` for the next leg's options after choosing this one. Set while l…
    departure_token: Optional[str]
    # Google Flights page for this option: the search page with the earlier legs chosen, or the booking page once e…
    google_flights_url: Optional[str]
    # Price with minor units, from Google's price token (526.19 where `price` is 527). Null when the token has no a…
    price_exact: Optional[float]
    # Google's own opaque price token for this option, on every itinerary (returned as `booking_token` until 2026-0…
    price_token: Optional[str]
    # Set only when Google priced this option in another currency than requested: that ISO 4217 code. `price` is th…
    priced_in: Optional[str]
    # Null when Google gives no estimate.
    carbon_emissions: Optional["FlightCarbonEmissions"]
    # Sum of the legs' door-to-door durations, minutes; null when one is unknown.
    total_duration_minutes: Optional[int]
    # Carry-on bags included in the fare, as Google states it; null when not stated.
    carry_on_bags_included: Optional[int]
    # Checked bags included in the fare, as Google states it; null when not stated.
    checked_bags_included: Optional[int]
    # Logo URL of the main airline; null when several airlines share the itinerary.
    airline_logo: Optional[str]


class FlightItinerary(_FlightItineraryRequired, _FlightItineraryOptional):
    """One option for the leg being chosen. A one-way option is the whole trip; on a round trip or multi-city trip each option is priced for the whole trip and carries `departure_token` (more legs to choose…"""


class _FlightsSearchResponseRequired(TypedDict):
    # Echo of the request's `departure`.
    departure_airport: str
    # Echo of the request's `arrival`.
    arrival_airport: str
    # Date of the leg these options are for.
    departure_date: str
    # The requested currency.
    currency: str
    adults: int
    # Options for the leg being chosen: Google's best flights first, then the others.
    itineraries: List["FlightItinerary"]
    # Time Google took to answer, seconds.
    elapsed_s: float
    # `one_way`, `round_trip` or `multi_city`.
    trip_type: Literal["one_way", "round_trip", "multi_city"]
    # Which leg these options are for: 0 = first (outbound), 1 = return or second multi-city leg, and so on.
    leg_index: int
    # Legs in the trip: 1 one-way, 2 round trip, 2-5 multi-city.
    legs_total: int
    # Number of entries in `itineraries`.
    itinerary_count: int
    # How many `itineraries` have `group: best`.
    best_count: int
    # Airlines and alliances Google offers as filters for this search; the codes work in `include_airlines`.
    airlines_available: List["FlightsSearchResponseAirlinesAvailableItem"]
    # Google Flights search page for this trip.
    google_flights_url: str
    # `rpc` normally; `html` when the results came from Google's server-rendered page fallback, which holds only Go…
    source: Literal["rpc", "html"]


class _FlightsSearchResponseOptional(TypedDict, total=False):
    # Present only for round trips.
    return_date: str
    # Lowest `price` in `itineraries`; null when none is priced.
    cheapest_price: Optional[float]
    # Null when Google gives none (some filtered searches). Omitted when `itineraries` is empty; that answer is not…
    price_insights: Optional["FlightPriceInsights"]
    # Notices about this answer, e.g. that Google priced some options in another currency (see each itinerary's `pr…
    warnings: List[str]


class FlightsSearchResponse(_FlightsSearchResponseRequired, _FlightsSearchResponseOptional):
    """Response of `POST /v1/serp/google_flights`."""


class _FlightsSearchResponseAirlinesAvailableItemRequired(TypedDict):
    # IATA airline code, or `STAR_ALLIANCE` / `SKYTEAM` / `ONEWORLD`.
    code: str
    type: Literal["alliance", "airline"]


class _FlightsSearchResponseAirlinesAvailableItemOptional(TypedDict, total=False):
    name: Optional[str]


class FlightsSearchResponseAirlinesAvailableItem(_FlightsSearchResponseAirlinesAvailableItemRequired, _FlightsSearchResponseAirlinesAvailableItemOptional):
    """Response model."""


class _FlightsCalendarPriceRequired(TypedDict):
    departure_date: str
    currency: str
    # `price` is not null.
    is_priced: bool


class _FlightsCalendarPriceOptional(TypedDict, total=False):
    # Present only for round trips.
    return_date: str
    # Cheapest fare Google shows for this date combination (whole trip), in `currency`; null when unpriced.
    price: Optional[float]
    # `price` with its currency symbol, e.g. `$245`.
    display_price: Optional[str]


class FlightsCalendarPrice(_FlightsCalendarPriceRequired, _FlightsCalendarPriceOptional):
    """Response model."""


class _FlightsCalendarResponseRequired(TypedDict):
    # Echo of the request's `departure`.
    departure_airport: str
    # Echo of the request's `arrival`.
    arrival_airport: str
    currency: str
    adults: int
    trip_type: Literal["one_way", "round_trip"]
    # One row per date combination in the window.
    prices: List["FlightsCalendarPrice"]
    # Seconds.
    elapsed_s: float
    # `priced/total`, e.g. `14/15` (a string here).
    coverage: str


class _FlightsCalendarResponseOptional(TypedDict, total=False):
    # Lowest `price` in `prices`.
    cheapest_price: Optional[float]


class FlightsCalendarResponse(_FlightsCalendarResponseRequired, _FlightsCalendarResponseOptional):
    """Response of `POST /v1/serp/google_flights_calendar`."""


AirbnbCalendarPriceStatus = Literal["priced", "not_sampled", "quote_cap_reached", "not_requested", "unavailable", "past", "check_in_not_allowed", "check_out_not_allowed", "stay_blocked", "stay_exceeds_max_nights", "quote_refused", "no_price", "quote_failed", "quote_skipped"]


class _AirbnbCalendarSummaryRequired(TypedDict):
    # Days returned.
    days: int
    # Days whose night is open.
    available: int
    # Days Airbnb allows arriving on.
    available_for_checkin: int
    # Days Airbnb marks bookable.
    bookable: int
    # Days with a quoted price (each is charged 1 credit).
    priced: int
    # Number of days per `price_status` value, keys sorted; only statuses that occur are present.
    price_status: "AirbnbCalendarSummaryPriceStatus"


class _AirbnbCalendarSummaryOptional(TypedDict, total=False):
    # Lowest `price_per_night` among priced days. Present only when at least one day was priced.
    min_price_per_night: float
    # Highest `price_per_night` among priced days. Present only when at least one day was priced.
    max_price_per_night: float
    # Median `price_per_night` among priced days, 2 decimals. Present only when at least one day was priced.
    median_price_per_night: float


class AirbnbCalendarSummary(_AirbnbCalendarSummaryRequired, _AirbnbCalendarSummaryOptional):
    """Counts over the returned days, and the spread of quoted nightly prices."""


class AirbnbCalendarSummaryPriceStatus(TypedDict, total=False):
    """Number of days per `price_status` value, keys sorted; only statuses that occur are present."""

    priced: int
    not_sampled: int
    quote_cap_reached: int
    not_requested: int
    unavailable: int
    past: int
    check_in_not_allowed: int
    check_out_not_allowed: int
    stay_blocked: int
    stay_exceeds_max_nights: int
    quote_refused: int
    no_price: int
    quote_failed: int
    quote_skipped: int


class _AirbnbCalendarPriceLineRequired(TypedDict):
    # Line label as Airbnb shows it, e.g. `2 nights x $178.00 CAD`, `Long stay discount`, `Taxes`, `Total`.
    description: str
    # Amount as displayed, e.g. `$356.00 CAD`.
    price: str
    # Line type.
    kind: Literal["nights", "discount", "fee", "tax", "total", "other"]


class _AirbnbCalendarPriceLineOptional(TypedDict, total=False):
    # Signed amount (discounts are negative). Omitted when the amount can't be read.
    extracted_price: float


class AirbnbCalendarPriceLine(_AirbnbCalendarPriceLineRequired, _AirbnbCalendarPriceLineOptional):
    """One line of Airbnb's price breakdown."""


class _AirbnbCalendarPriceRequired(TypedDict):
    # Airbnb's own nightly figure for the quoted stay (the `N nights x $X` line): all-in, with cleaning and service…
    price_per_night: float
    # Check-in of the quoted stay (this date).
    check_in: str
    # Check-out of the quoted stay.
    check_out: str
    # Nights in the quoted stay: `stay_nights`, or the date's minimum stay when that is longer or `stay_nights` was…
    nights: int
    # Nightly figure as displayed, e.g. `$178.00 CAD`.
    price_per_night_text: str
    # What `price_per_night` includes. `nightly_all_in_before_taxes`: fees folded in, taxes separate. `nightly_befo…
    price_basis: Literal["nightly_all_in_before_taxes", "nightly_before_listed_fees_and_taxes"]
    # Airbnb's price lines in display order.
    breakdown: List["AirbnbCalendarPriceLine"]
    provenance: "RateProvenance"


class _AirbnbCalendarPriceOptional(TypedDict, total=False):
    # Currency Airbnb priced the quote in (ISO 4217). Omitted when it can't be read from the price text.
    currency: str
    # Exact subtotal of the nightly line (`nights` x nightly rate). Omitted when the amount can't be read.
    accommodation: float
    # Total discount as a positive amount (e.g. a long-stay discount). Present only when the quote has a discount l…
    discount: float
    # Sum of separately listed fee lines. Present only when Airbnb itemizes fees; `price_basis` is then `nightly_be…
    fees: float
    # Sum of tax lines. Present only when Airbnb itemizes taxes.
    taxes: float
    # Stay total including taxes, from the quote's Total line. Present only when the quote has one.
    total: float
    # Total line as displayed. Present only when the quote has one.
    total_text: str
    # Headline price Airbnb shows for the stay, rounded as displayed (e.g. `$424 CAD`). Present only when shown.
    display_total: str
    # Airbnb's price display style for the quote, e.g. `REGULATED_TOTAL`. Present only when Airbnb returns one.
    display_style: str


class AirbnbCalendarPrice(_AirbnbCalendarPriceRequired, _AirbnbCalendarPriceOptional):
    """Airbnb's quote for one stay checking in on this date, as the listing page's booking sidebar shows it."""


class _AirbnbCalendarDayRequired(TypedDict):
    # Calendar date; the night starts on this date.
    date: str
    # The night is open (not booked or blocked).
    available: bool
    # Airbnb allows arriving on this date.
    available_for_checkin: bool
    # Airbnb allows departing on this date.
    available_for_checkout: bool
    # Airbnb's bookable flag for this date.
    bookable: bool


class _AirbnbCalendarDayOptional(TypedDict, total=False):
    # Minimum stay for a check-in on this date. Present only when Airbnb reports it.
    min_nights: int
    # Maximum stay for a check-in on this date. Present only when Airbnb reports it.
    max_nights: int
    # Arrival restriction for this date. Present only when Airbnb returns arrival/departure rules for it.
    closed_to_arrival: bool
    # Departure restriction for this date. Present only when Airbnb returns arrival/departure rules for it.
    closed_to_departure: bool
    # Present unless `price_nights` is `none`.
    price_status: "AirbnbCalendarPriceStatus"
    # Reason behind `quote_refused` (Airbnb's message), `no_price`, `quote_failed` or `quote_skipped` (`deadline_ex…
    price_error: str
    # Present only when `price_status` is `priced`.
    price: "AirbnbCalendarPrice"


class AirbnbCalendarDay(_AirbnbCalendarDayRequired, _AirbnbCalendarDayOptional):
    """One calendar date with Airbnb's rules and, when priced, the quoted stay."""


class AirbnbCalendarListing(TypedDict, total=False):
    """Listing facts gathered along the way: `constant_min_nights` from the calendar, capacity and guest policy from the price quotes, and the rest from one extra request with `include_listing: true`. Unkno…"""

    # Minimum stay that applies to every date, when Airbnb reports one.
    constant_min_nights: int
    # Guest capacity.
    max_guests: int
    pets_allowed: bool
    children_allowed: bool
    infants_allowed: bool
    # Airbnb's guest-policy sentence, e.g. `This place has a maximum of 2 guests, not including infants.`
    guest_policy: str
    # Listing title. Only with `include_listing`.
    title: str
    # Airbnb property type, e.g. `PRIVATE_SUITE`. Only with `include_listing`.
    property_type: str
    # Airbnb space type, e.g. `ENTIRE_HOME`. Only with `include_listing`.
    room_type: str
    # Displayed location, e.g. `Toronto`. Only with `include_listing`.
    location: str
    # Summary items, e.g. `Entire guest suite`, `1 bed`, `1 bath`. Only with `include_listing`.
    overview: List[str]
    # Average rating. Only with `include_listing`.
    rating: float
    # Review count. Only with `include_listing`.
    reviews: int
    # Only with `include_listing`.
    is_guest_favorite: bool
    # Only with `include_listing`.
    is_luxe: bool
    # Only with `include_listing`.
    gps_coordinates: "AirbnbCalendarListingGpsCoordinates"


class AirbnbCalendarListingGpsCoordinates(TypedDict):
    """Only with `include_listing`."""

    latitude: float
    longitude: float


class AirbnbCalendarMetadata(TypedDict):
    # Shared by every price in this response (`ratecol_...`).
    collection_id: str
    # UTC observation time, ISO-8601.
    observed_at: str
    # Upstream requests made, including retried attempts.
    upstream_requests: int
    # Stays planned for quoting (skipped quotes included).
    price_quotes: int
    # Seconds spent in upstream requests, summed. Quotes run in parallel, so this can exceed `total_time_taken`.
    request_time_taken: float
    # Seconds spent parsing the calendar.
    parsing_time_taken: float
    # End-to-end seconds for this request.
    total_time_taken: float


class _AirbnbCalendarResponseRequired(TypedDict):
    # Airbnb listing id.
    listing_id: str
    # Listing URL on `airbnb_domain`.
    link: str
    airbnb_domain: str
    # Party the quotes were priced for.
    guests: "AirbnbCalendarResponseGuests"
    # Effective first month (defaults to the current UTC month).
    start_month: int
    # Effective year of `start_month`.
    start_year: int
    months: int
    price_nights: Literal["none", "sample", "all"]
    # Quote budget that applied: the requested `max_price_quotes` or the mode default (12 for `sample`, 92 for `all…
    max_price_quotes: int
    summary: "AirbnbCalendarSummary"
    # One row per date of the requested months, in date order.
    days: List["AirbnbCalendarDay"]
    metadata: "AirbnbCalendarMetadata"


class _AirbnbCalendarResponseOptional(TypedDict, total=False):
    # Currency of the quoted prices: the one Airbnb priced in, else the requested `currency`. Omitted when neither…
    currency: str
    # Present only when `currency` was sent.
    requested_currency: str
    # Present only when `stay_nights` was sent.
    stay_nights: int
    # Present only when at least one listing fact is known.
    listing: "AirbnbCalendarListing"
    # Things worth checking: refused, failed or skipped quotes, a currency other than the one asked for, stays quot…
    warnings: List[str]


class AirbnbCalendarResponse(_AirbnbCalendarResponseRequired, _AirbnbCalendarResponseOptional):
    """Response of `POST /v1/airbnb/calendar`."""


class AirbnbCalendarResponseGuests(TypedDict):
    """Party the quotes were priced for."""

    adults: int
    children: int
    infants: int
    pets: int


class _AirbnbAvailabilityPriceRequired(TypedDict):
    # Check-in of the quoted stay (this date).
    check_in_date: str
    # Check-out of the quoted stay.
    check_out_date: str
    # Airbnb's nightly figure for the quoted stay as displayed, e.g. `$178.00 CAD`: all-in, with cleaning and servi…
    price_per_night: str
    # `price_per_night` as a number.
    extracted_price_per_night: float
    # e.g. `for 2 nights`.
    qualifier: str
    # Nights in the quoted stay.
    extracted_qualifier: int
    # Airbnb's nightly line, e.g. `2 nights x $178.00 CAD`.
    price_per_qualifier: str
    # Nightly figure; same as `extracted_price_per_night`.
    extracted_price_per_qualifier: float
    # Airbnb's price lines in display order.
    breakdown: List["AirbnbAvailabilityPriceBreakdownItem"]
    provenance: "RateProvenance"


class _AirbnbAvailabilityPriceOptional(TypedDict, total=False):
    # Currency Airbnb priced the quote in. Omitted when it can't be read from the price text.
    currency: str
    # Headline price Airbnb shows for the stay, e.g. `$424 CAD`; falls back to the Total line. Omitted when neither…
    total_price: str
    # `total_price` as a number (rounded as displayed); falls back to `extracted_total_with_taxes`. Omitted when ne…
    extracted_total_price: float
    # Total line as displayed, taxes included. Present only when the quote has one.
    total_with_taxes: str
    # `total_with_taxes` as a number. Present only when the quote has one.
    extracted_total_with_taxes: float


class AirbnbAvailabilityPrice(_AirbnbAvailabilityPriceRequired, _AirbnbAvailabilityPriceOptional):
    """Airbnb's quote for one stay checking in on this date, in the standard SERP API Airbnb search price vocabulary."""


class _AirbnbAvailabilityPriceBreakdownItemRequired(TypedDict):
    description: str
    # As displayed.
    price: str


class _AirbnbAvailabilityPriceBreakdownItemOptional(TypedDict, total=False):
    # Signed amount (discounts are negative); null when it can't be read.
    extracted_price: Optional[float]


class AirbnbAvailabilityPriceBreakdownItem(_AirbnbAvailabilityPriceBreakdownItemRequired, _AirbnbAvailabilityPriceBreakdownItemOptional):
    """Response model."""


class _AirbnbAvailabilityDayRequired(TypedDict):
    # Calendar date; the night starts on this date.
    date: str
    # The night is open (not booked or blocked).
    is_available: bool
    # Airbnb allows arriving on this date.
    is_available_for_checkin: bool
    # Airbnb allows departing on this date.
    is_available_for_checkout: bool
    is_bookable: bool


class _AirbnbAvailabilityDayOptional(TypedDict, total=False):
    # Minimum stay for a check-in on this date. Present only when Airbnb reports it.
    min_nights: int
    # Maximum stay for a check-in on this date. Present only when Airbnb reports it.
    max_nights: int
    # Present only when `price_nights` isn't `none`.
    price_status: "AirbnbCalendarPriceStatus"
    # Present only when `price_status` is `priced`.
    price: "AirbnbAvailabilityPrice"


class AirbnbAvailabilityDay(_AirbnbAvailabilityDayRequired, _AirbnbAvailabilityDayOptional):
    """One calendar date. The standard SERP API fields, plus `price_status` and `price` when prices were requested."""


class AirbnbAvailabilityMonth(TypedDict):
    year: int
    # 1-12.
    month: int
    # In date order.
    days: List["AirbnbAvailabilityDay"]


class _AirbnbAvailabilityCalendarResponseRequired(TypedDict):
    search_metadata: "AirbnbAvailabilityCalendarResponseSearchMetadata"
    # Echo of the effective request.
    search_parameters: "AirbnbAvailabilityCalendarResponseSearchParameters"
    # One entry per requested month, in order.
    months: List["AirbnbAvailabilityMonth"]


class _AirbnbAvailabilityCalendarResponseOptional(TypedDict, total=False):
    # Present only when `price_nights` isn't `none`.
    price_summary: "AirbnbCalendarSummary"
    # Things worth checking: refused, failed or skipped quotes, a currency other than the one asked for, stays quot…
    warnings: List[str]


class AirbnbAvailabilityCalendarResponse(_AirbnbAvailabilityCalendarResponseRequired, _AirbnbAvailabilityCalendarResponseOptional):
    """Response of `POST /v1/serp/airbnb_property_availability_calendar`."""


class AirbnbAvailabilityCalendarResponseSearchMetadata(TypedDict):
    id: str
    status: Literal["Success"]
    # UTC, ISO-8601.
    created_at: str
    # Seconds spent in upstream requests, summed; can exceed `total_time_taken` because quotes run in parallel.
    request_time_taken: float
    parsing_time_taken: float
    total_time_taken: float
    # Listing URL.
    request_url: str
    # Shared by every price in this response (`ratecol_...`).
    collection_id: str
    # UTC observation time, ISO-8601.
    observed_at: str
    # Upstream requests made: 1 for the calendar plus one per quote attempt.
    upstream_requests: int


class _AirbnbAvailabilityCalendarResponseSearchParametersRequired(TypedDict):
    engine: Literal["airbnb_property_availability_calendar"]
    airbnb_domain: str
    property_id: str
    # Effective first month (defaults resolved).
    start_month: int
    start_year: int
    months: int


class _AirbnbAvailabilityCalendarResponseSearchParametersOptional(TypedDict, total=False):
    # Present only when sent.
    currency: str
    # Present only when `price_nights` isn't `none`.
    adults: int
    # Present only when non-zero and `price_nights` isn't `none`.
    children: int
    # Present only when non-zero and `price_nights` isn't `none`.
    infants: int
    # Present only when non-zero and `price_nights` isn't `none`.
    pets: int
    # Present only when not `none`.
    price_nights: Literal["sample", "all"]
    # As sent. Present only when sent and `price_nights` isn't `none`.
    max_price_quotes: int
    # Present only when sent and `price_nights` isn't `none`.
    stay_nights: int


class AirbnbAvailabilityCalendarResponseSearchParameters(_AirbnbAvailabilityCalendarResponseSearchParametersRequired, _AirbnbAvailabilityCalendarResponseSearchParametersOptional):
    """Echo of the effective request."""


class _ExpediaSearchMatchRequired(TypedDict):
    # Numeric Expedia id (digits); pass as `property_id` to `POST /v1/ota/expedia` or as `expedia_property_id` to `…
    property_id: str
    name: str
    city: str
    address: str
    country: str
    # Expedia property page, `https://<host>/h<property_id>.Hotel-Information`.
    url: str
    rank: int
    score: float
    name_score: float
    identity_score: float
    match_score: float
    confidence: Literal["high", "medium", "low"]
    winner_reason: str


class _ExpediaSearchMatchOptional(TypedDict, total=False):
    # Present only when `city` was supplied.
    city_score: float
    # Present only when the source returned coordinates.
    coordinates: "ExpediaSearchMatchCoordinates"


class ExpediaSearchMatch(_ExpediaSearchMatchRequired, _ExpediaSearchMatchOptional):
    """Response model."""


class ExpediaSearchMatchCoordinates(TypedDict):
    """Present only when the source returned coordinates."""

    latitude: float
    longitude: float


class _ExpediaSearchResponseRequired(TypedDict):
    search_parameters: "ExpediaSearchResponseSearchParameters"
    # `matched` only when the top candidate clears the identity threshold and margin.
    search_status: Literal["matched", "ambiguous", "not_found"]
    warnings: List[str]
    # Candidates, best first, for manual review.
    matches: List["ExpediaSearchMatch"]
    meta: "ExpediaSearchResponseMeta"


class _ExpediaSearchResponseOptional(TypedDict, total=False):
    # Safe to store; null unless `search_status` is `matched`.
    recommended_match: Optional["ExpediaSearchMatch"]


class ExpediaSearchResponse(_ExpediaSearchResponseRequired, _ExpediaSearchResponseOptional):
    """Response of `POST /v1/ota/expedia/search`."""


class ExpediaSearchResponseSearchParameters(TypedDict):
    engine: Literal["expedia_search"]
    name: str
    city: str
    # Point-of-sale searched: `US` (www.expedia.com) or `CA` (www.expedia.ca).
    market: str
    limit: int


class ExpediaSearchResponseMeta(TypedDict):
    source: Literal["expedia"]
    matches: int
    selection_method: str
    match_threshold: float
    match_margin: float
    elapsed_s: float


class _ExpediaOfferRequired(TypedDict):
    # Expedia rate-plan id.
    plan_id: str
    room_type_id: str
    # ISO 4217 code read back from the reply.
    currency: str
    # Total as displayed, e.g. `$635 total`.
    total_text: str
    # Nightly price as displayed, e.g. `$509 nightly`.
    nightly_text: str
    # `PAY_NOW`, `PAY_LATER` or `PAY_LATER_WITH_DEPOSIT`; empty when not stated. A plan sold both ways is two offer…
    payment_model: Literal["PAY_NOW", "PAY_LATER", "PAY_LATER_WITH_DEPOSIT", ""]
    # True when booking the plan requires signing in as a member.
    member_only: bool
    # Cancellation option as displayed, e.g. `Fully refundable before Nov 14`; for display only, use `refundable`.…
    cancellation_text: str
    # Add-on as displayed, e.g. `No extras`; empty when not stated.
    extras_text: str
    # Struck-through comparison price as displayed; empty when none.
    strikeout_text: str
    # Source inventory type, e.g. `MERCHANT`, `TRIPCOM`, `DIRECT_AGENCY`, `VRBO`; empty when not stated.
    inventory_type: str
    # `EXPEDIA_COLLECT` or `HOTEL_COLLECT`; empty when not stated.
    business_model: str
    # Highlighted plan messages, e.g. `Reserve now, pay deposit`; usually empty for hotel rooms.
    messages: List[str]
    provenance: "RateProvenance"


class _ExpediaOfferOptional(TypedDict, total=False):
    # Stay total for all nights, as the source states it; `taxes_and_fees_included` / `fees_included` repeat its la…
    total: Optional[float]
    # Average nightly price before taxes and fees; Expedia rounds it to whole units.
    nightly: Optional[float]
    # Derived, not read from the source: `total - nightly × nights`, set only when `taxes_and_fees_included` is tru…
    taxes_and_fees: Optional[float]
    # True when the source labels the total "Total with taxes and fees". Null means no such label was shown, not th…
    taxes_and_fees_included: Optional[bool]
    # True when the source labels the total "All fees included". Null means no such label was shown.
    fees_included: Optional[bool]
    # True when the property collects payment; null when not stated.
    hotel_collect: Optional[bool]
    # Tri-state, from the room card's cancellation option: true = refundable / free cancellation, false = non-refun…
    refundable: Optional[bool]
    # Add-on code, e.g. `breakfast`, `breakfast-for-two`; null for no extras or when not stated.
    extras: Optional[str]
    # Provenance of `taxes_and_fees` (`price_basis: taxes_and_fees_combined`, `derivation: total_minus_nightly_time…
    taxes_and_fees_provenance: Optional["RateProvenance"]


class ExpediaOffer(_ExpediaOfferRequired, _ExpediaOfferOptional):
    """One bookable price: a rate plan under one payment model. `provenance.price_basis` is `stay_total_including_taxes_and_fees`, `stay_total_fees_included` or `stay_total`."""


class _ExpediaRoomRequired(TypedDict):
    # Room type id. A vacation rental listed on Expedia is one room with `unit_id` = `property_id` and name `entire…
    unit_id: str
    # Room name as displayed, e.g. `Room, 1 King Bed`.
    name: str
    offers: List["ExpediaOffer"]


class _ExpediaRoomOptional(TypedDict, total=False):
    # Lowest `total` among this room's offers; null when none priced.
    cheapest_total: Optional[float]


class ExpediaRoom(_ExpediaRoomRequired, _ExpediaRoomOptional):
    """Response model."""


class ExpediaRatesResponse(TypedDict):
    """Response of `POST /v1/ota/expedia`."""

    search_parameters: "ExpediaRatesResponseSearchParameters"
    property: "ExpediaRatesResponseProperty"
    # Every room type with its offers. Empty when the request set `rooms: false`.
    rooms: List["ExpediaRoom"]
    meta: "ExpediaRatesResponseMeta"


class ExpediaRatesResponseSearchParameters(TypedDict):
    engine: Literal["expedia_property"]
    property_id: str
    check_in_date: str
    check_out_date: str
    adults: int
    # `US` or `CA`.
    market: str
    # The market's currency (`USD` for `US`, `CAD` for `CA`).
    currency: str
    # Whether room types and rate plans were requested.
    rooms: bool


class _ExpediaRatesResponsePropertyRequired(TypedDict):
    property_id: str
    # Headline total as displayed; empty when not shown.
    total_text: str
    # Headline nightly price as displayed; empty when not shown.
    nightly_text: str
    # Currency the point-of-sale actually priced in.
    currency: str
    # Whether `currency` equals the market's currency.
    currency_verified: bool
    # False when nothing is bookable for this stay as asked.
    available: bool
    provenance: "RateProvenance"


class _ExpediaRatesResponsePropertyOptional(TypedDict, total=False):
    # Headline stay total for all nights; see `basis` and `taxes_and_fees_included`. Null when nothing priced.
    total: Optional[float]
    # Headline nightly price, before taxes and fees (Expedia rounds it to whole units).
    price_per_night: Optional[float]
    # Where the headline comes from: `sticky_bar` (the page's own headline price, read by its labels) or `cheapest_…
    basis: Optional[Optional[Literal["sticky_bar", "cheapest_offer"]]]
    # True when the headline total is labelled "with taxes and fees"; null when no such label was shown.
    taxes_and_fees_included: Optional[bool]
    # True when the headline total is labelled "All fees included"; null when no such label was shown.
    fees_included: Optional[bool]
    # Expedia's own message when it says why the stay cannot be booked, e.g. `This property requires you to stay at…
    unavailable_reason: Optional[str]
    # Lowest offer `total` across `rooms`; null when `rooms` was false or no offer priced.
    cheapest_total: Optional[float]


class ExpediaRatesResponseProperty(_ExpediaRatesResponsePropertyRequired, _ExpediaRatesResponsePropertyOptional):
    """Response model."""


class ExpediaRatesResponseMeta(TypedDict):
    source: Literal["expedia"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    # 0 when `rooms` was false.
    room_types: int
    # Offers across all rooms; 0 when `rooms` was false.
    offers: int
    # Always false: the display basis differs by market.
    comparable_across_markets: bool


class _VrboListingRequired(TypedDict):
    # Numeric Vrbo property id; pass as `property_id` to `POST /v1/ota/vrbo`.
    property_id: str
    # Id in the listing's Vrbo URL, e.g. `20218736ha`; empty when the card carried no listing link.
    listing_id: str
    name: str
    # Card details joined with ` · `, e.g. `House · 4 bedrooms · 4 Queen Beds`.
    summary: str
    # `https://www.vrbo.com/<listing_id>`; empty when `listing_id` is empty.
    url: str
    currency: str
    # As displayed, e.g. `$462`.
    nightly_text: str
    # As displayed, e.g. `$1,386 for 3 nights`.
    total_text: str
    # 0-based position in Vrbo's recommended order.
    rank: int
    provenance: "RateProvenance"


class _VrboListingOptional(TypedDict, total=False):
    # Vrbo's nightly price, to the cent. Null when the card's price carried no recognised label.
    nightly: Optional[float]
    # Stay total for all nights; null when the card did not state one.
    total: Optional[float]
    # True when Vrbo labels the price "All fees included"; null when no such label was shown.
    fees_included: Optional[bool]
    # True when labelled as including taxes and fees; null when no such label was shown.
    taxes_and_fees_included: Optional[bool]


class VrboListing(_VrboListingRequired, _VrboListingOptional):
    """Response model."""


class VrboSearchResponse(TypedDict):
    """Response of `POST /v1/ota/vrbo/search`."""

    search_parameters: "VrboSearchResponseSearchParameters"
    summary: "VrboSearchResponseSummary"
    # At most `limit` listings, in Vrbo's recommended order; sponsored placements are skipped.
    listings: List["VrboListing"]
    meta: "VrboSearchResponseMeta"


class VrboSearchResponseSearchParameters(TypedDict):
    engine: Literal["vrbo_search"]
    destination: str
    check_in_date: str
    check_out_date: str
    adults: int
    # `US`.
    market: str
    # The market's currency (`USD`).
    currency: str
    limit: int


class VrboSearchResponseSummary(TypedDict, total=False):
    # Total listings Vrbo matched for the destination and dates.
    matched_properties: Optional[int]
    # Vrbo's heading, e.g. `Search results showing 359 properties in ...`.
    results_heading: Optional[str]


class VrboSearchResponseMeta(TypedDict):
    source: Literal["vrbo"]
    listings: int
    collection_id: str
    observed_at: str
    elapsed_s: float


class _VrboOfferRequired(TypedDict):
    # Vrbo rate-plan id.
    plan_id: str
    room_type_id: str
    # ISO 4217 code read back from the reply.
    currency: str
    # Total as displayed, e.g. `$635 total`.
    total_text: str
    # Nightly price as displayed, e.g. `$509 nightly`.
    nightly_text: str
    # `PAY_NOW`, `PAY_LATER` or `PAY_LATER_WITH_DEPOSIT`; empty when not stated. A plan sold both ways is two offer…
    payment_model: Literal["PAY_NOW", "PAY_LATER", "PAY_LATER_WITH_DEPOSIT", ""]
    # True when booking the plan requires signing in as a member.
    member_only: bool
    # Always empty on Vrbo.
    cancellation_text: str
    # Always empty on Vrbo.
    extras_text: str
    # Struck-through comparison price as displayed; empty when none.
    strikeout_text: str
    # Source inventory type, e.g. `MERCHANT`, `TRIPCOM`, `DIRECT_AGENCY`, `VRBO`; empty when not stated.
    inventory_type: str
    # `EXPEDIA_COLLECT` or `HOTEL_COLLECT`; empty when not stated.
    business_model: str
    # Vrbo's highlighted messages for the plan, e.g. `Reserve now, pay deposit`, `Your dates are available`.
    messages: List[str]
    provenance: "RateProvenance"


class _VrboOfferOptional(TypedDict, total=False):
    # Stay total for all nights, Vrbo's own figure; `fees_included` repeats its "All fees included" label. Cleaning…
    total: Optional[float]
    # Vrbo's nightly price.
    nightly: Optional[float]
    # Derived, not read from the source: `total - nightly × nights`, set only when `taxes_and_fees_included` is tru…
    taxes_and_fees: Optional[float]
    # True when the source labels the total "Total with taxes and fees". Null means no such label was shown, not th…
    taxes_and_fees_included: Optional[bool]
    # True when the source labels the total "All fees included". Null means no such label was shown.
    fees_included: Optional[bool]
    # True when the property collects payment; null when not stated.
    hotel_collect: Optional[bool]
    # Always null on Vrbo: refundability is not read, rather than guessed.
    refundable: Optional[bool]
    # Always null on Vrbo.
    extras: Optional[str]
    # Provenance of `taxes_and_fees` (`price_basis: taxes_and_fees_combined`, `derivation: total_minus_nightly_time…
    taxes_and_fees_provenance: Optional["RateProvenance"]


class VrboOffer(_VrboOfferRequired, _VrboOfferOptional):
    """One bookable price for the rental: a rate plan under one payment model."""


class VrboQuoteResponse(TypedDict):
    """Response of `POST /v1/ota/vrbo`."""

    search_parameters: "VrboQuoteResponseSearchParameters"
    property: "VrboQuoteResponseProperty"
    # Every rate plan for the rental.
    offers: List["VrboOffer"]
    meta: "VrboQuoteResponseMeta"


class _VrboQuoteResponseSearchParametersRequired(TypedDict):
    engine: Literal["vrbo_property"]
    # The property id quoted (resolved from `listing_id` when only that was sent).
    property_id: str
    check_in_date: str
    check_out_date: str
    adults: int
    # `US`.
    market: str
    # The market's currency (`USD`).
    currency: str


class _VrboQuoteResponseSearchParametersOptional(TypedDict, total=False):
    # Present only when `listing_id` was supplied.
    listing_id: str


class VrboQuoteResponseSearchParameters(_VrboQuoteResponseSearchParametersRequired, _VrboQuoteResponseSearchParametersOptional):
    """Response model."""


class _VrboQuoteResponsePropertyRequired(TypedDict):
    # Numeric Vrbo property id; store it to skip listing resolution next time.
    property_id: str
    # Headline total as displayed; empty when not shown.
    total_text: str
    # Headline nightly price as displayed; empty when not shown.
    nightly_text: str
    # Currency the point-of-sale actually priced in.
    currency: str
    # Whether `currency` equals the market's currency.
    currency_verified: bool
    # False when Vrbo will not sell the stay as asked.
    available: bool
    provenance: "RateProvenance"


class _VrboQuoteResponsePropertyOptional(TypedDict, total=False):
    # The `listing_id` you sent, echoed; null when you sent only `property_id`. When both are sent, `property_id` i…
    listing_id: Optional[str]
    # Headline stay total for all nights (Vrbo's own figure); see `basis`. Null when nothing priced.
    total: Optional[float]
    # Headline nightly price.
    price_per_night: Optional[float]
    # Where the headline comes from: `sticky_bar` (the page's own headline price, read by its labels) or `cheapest_…
    basis: Optional[Optional[Literal["sticky_bar", "cheapest_offer"]]]
    # True when the headline total is labelled "with taxes and fees"; null when no such label was shown.
    taxes_and_fees_included: Optional[bool]
    # True when the headline total is labelled "All fees included"; null when no such label was shown.
    fees_included: Optional[bool]
    # Vrbo's own message when the stay cannot be booked (minimum stay, dates taken). Null otherwise; `available` ca…
    unavailable_reason: Optional[str]
    # `payment_model` of the cheapest offer; null when nothing priced.
    payment_model: Optional[Optional[Literal["PAY_NOW", "PAY_LATER", "PAY_LATER_WITH_DEPOSIT", ""]]]


class VrboQuoteResponseProperty(_VrboQuoteResponsePropertyRequired, _VrboQuoteResponsePropertyOptional):
    """Response model."""


class VrboQuoteResponseMeta(TypedDict):
    source: Literal["vrbo"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    # True when `listing_id` was resolved to `property_id` in this call.
    listing_resolved: bool


class _FlightLayoverRequired(TypedDict):
    # IATA code of the airport the traveller lands at.
    airport: str
    # Airport the next flight leaves from; equals `airport` unless the connection changes airports.
    departure_airport: str
    # The next flight leaves from a different airport.
    change_of_airport: bool
    # The next flight leaves on a later calendar day than the previous one lands.
    overnight: bool


class _FlightLayoverOptional(TypedDict, total=False):
    # Connection time, minutes.
    duration_minutes: Optional[int]
    airport_name: Optional[str]
    city: Optional[str]


class FlightLayover(_FlightLayoverRequired, _FlightLayoverOptional):
    """A connection between two segments of a leg."""


class _FlightCarbonEmissionsRequired(TypedDict):
    # Estimate for this itinerary, grams of CO2e.
    this_flight: int


class _FlightCarbonEmissionsOptional(TypedDict, total=False):
    # Typical estimate for this route, grams of CO2e.
    typical_for_this_route: Optional[int]
    # This itinerary vs typical, percent (negative = lower).
    difference_percent: Optional[int]


class FlightCarbonEmissions(_FlightCarbonEmissionsRequired, _FlightCarbonEmissionsOptional):
    """Emissions in grams of CO2e (SerpApi's `carbon_emissions` shape)."""


class _FlightPriceInsightsRequired(TypedDict):
    # `[[unix_seconds, price], ...]`: Google's price history for this trip, about 60 days. Empty when Google gives…
    price_history: List[List[float]]


class _FlightPriceInsightsOptional(TypedDict, total=False):
    # Lowest price Google shows for this search, in `currency`.
    lowest_price: Optional[float]
    # Google's verdict on today's price: `low` (below its typical range), `typical` (inside it) or `high` (above it…
    price_level: Optional[Optional[Literal["low", "typical", "high"]]]
    # `[low, high]`: Google's typical price range for this trip.
    typical_price_range: Optional[List[float]]


class FlightPriceInsights(_FlightPriceInsightsRequired, _FlightPriceInsightsOptional):
    """Google Flights price insights."""


class _FlightsReturnResponseRequired(TypedDict):
    # Origin of the leg these options are for: airport codes or Google city ids, comma-separated.
    departure_airport: str
    # Destination of the leg these options are for: airport codes or Google city ids, comma-separated.
    arrival_airport: str
    # Date of the leg these options are for (the return date of a round trip).
    departure_date: str
    # The requested currency.
    currency: str
    adults: int
    # Options for the leg being chosen: Google's best flights first, then the others.
    itineraries: List["FlightItinerary"]
    # Time Google took to answer, seconds.
    elapsed_s: float
    # `one_way`, `round_trip` or `multi_city`.
    trip_type: Literal["one_way", "round_trip", "multi_city"]
    # Which leg these options are for: 1 = return or second multi-city leg, and so on.
    leg_index: int
    # Legs in the trip: 1 one-way, 2 round trip, 2-5 multi-city.
    legs_total: int
    # Number of entries in `itineraries`.
    itinerary_count: int
    # How many `itineraries` have `group: best`.
    best_count: int
    # Airlines and alliances Google offers as filters for this search; the codes work in `include_airlines`.
    airlines_available: List["FlightsReturnResponseAirlinesAvailableItem"]
    # Google Flights search page for this trip.
    google_flights_url: str
    # Always `rpc` for this call.
    source: Literal["rpc", "html"]


class _FlightsReturnResponseOptional(TypedDict, total=False):
    # Present only for round trips (the same date as `departure_date`).
    return_date: str
    # Lowest `price` in `itineraries`; null when none is priced.
    cheapest_price: Optional[float]
    # Usually null: Google rarely gives insights for a return or later leg. Omitted when `itineraries` is empty; th…
    price_insights: Optional["FlightPriceInsights"]
    # Notices about this answer, e.g. that Google priced some options in another currency (see each itinerary's `pr…
    warnings: List[str]


class FlightsReturnResponse(_FlightsReturnResponseRequired, _FlightsReturnResponseOptional):
    """Response of `POST /v1/serp/google_flights_return`. Same shape as the `/v1/serp/google_flights` response, for the leg after the one the `departure_token` chose. Options of the trip's last leg carry `b…"""


class _FlightsReturnResponseAirlinesAvailableItemRequired(TypedDict):
    # IATA airline code, or `STAR_ALLIANCE` / `SKYTEAM` / `ONEWORLD`.
    code: str
    type: Literal["alliance", "airline"]


class _FlightsReturnResponseAirlinesAvailableItemOptional(TypedDict, total=False):
    name: Optional[str]


class FlightsReturnResponseAirlinesAvailableItem(_FlightsReturnResponseAirlinesAvailableItemRequired, _FlightsReturnResponseAirlinesAvailableItemOptional):
    """Response model."""


class _FlightBookingOptionRequired(TypedDict):
    # Seller name; several sellers are joined with ` and ` when the option is separate tickets.
    book_with: str
    # Every seller is an airline (airline direct).
    is_airline: bool
    # Currency of the original search.
    currency: str
    # The seller's own price when it charges in another currency, e.g. CAD 749.
    local_prices: List["FlightBookingOptionLocalPricesItem"]
    # Flight numbers this seller sells the itinerary under, e.g. `LX 647`.
    marketed_as: List[str]
    # The option is several tickets bought from different sellers (see `sellers`).
    separate_tickets: bool
    # Every seller of this option.
    sellers: List[str]
    # Fare rules Google lists, e.g. `No refunds`, `Free seat selection`, `Ticket changes for a fee`. Mostly shown f…
    extensions: List[str]
    # Bag fees as Google words them, e.g. `1st checked bag: $45`, `1 free carry-on`.
    baggage_prices: List[str]


class _FlightBookingOptionOptional(TypedDict, total=False):
    # Google's code for the (first) seller: the IATA code for an airline, e.g. `LX`.
    seller_code: Optional[str]
    # This seller's price for the whole trip, in `currency`, as Google shows it.
    price: Optional[float]
    # `price` with its currency symbol, e.g. `$527`.
    display_price: Optional[str]
    # Google's click-through as a form (SerpApi's shape): POST `post_data` as `application/x-www-form-urlencoded` t…
    booking_request: Optional["FlightBookingOptionBookingRequest"]
    # The same click-through as a GET link; Google answers it with a redirect to the seller's page. Null when `book…
    booking_url: Optional[str]
    # The seller's site as Google shows it, e.g. `www.swiss.com/...`.
    seller_domain: Optional[str]
    # Phone number of a call-to-book seller (which has no link).
    booking_phone: Optional[str]
    # Fare family when Google names one, e.g. `Delta Main Basic`.
    option_title: Optional[str]


class FlightBookingOption(_FlightBookingOptionRequired, _FlightBookingOptionOptional):
    """One way to buy the itinerary (SerpApi's `booking_options`)."""


class FlightBookingOptionLocalPricesItem(TypedDict):
    currency: str
    price: float


class FlightBookingOptionBookingRequest(TypedDict):
    # Google's click-through URL.
    url: str
    # URL-encoded form body.
    post_data: str


class _FlightsBookingResponseRequired(TypedDict):
    # Currency of the original search.
    currency: str
    # `one_way`, `round_trip` or `multi_city`.
    trip_type: Literal["one_way", "round_trip", "multi_city"]
    # Every leg of the chosen itinerary, in order.
    legs: List["FlightLeg"]
    # Airline-direct and online travel agency sellers.
    booking_options: List["FlightBookingOption"]
    # Number of entries in `booking_options`.
    option_count: int
    # Google Flights booking page for this itinerary.
    google_flights_url: str
    # Time Google took to answer, seconds (typically 3-12 s: Google checks seller prices while the request is open).
    elapsed_s: float


class _FlightsBookingResponseOptional(TypedDict, total=False):
    # Lowest `price` in `booking_options`; null when none is priced.
    cheapest_price: Optional[float]
    # Null when Google gives none. Omitted when `booking_options` is empty; that answer is not billed.
    price_insights: Optional["FlightPriceInsights"]


class FlightsBookingResponse(_FlightsBookingResponseRequired, _FlightsBookingResponseOptional):
    """Response of `POST /v1/serp/google_flights_booking`."""


class _FlightLocationRequired(TypedDict):
    type: Literal["airport", "city", "region", "train_station"]
    # e.g. `Paris, France`.
    name: str
    # For a city: its airports and train stations. Empty otherwise.
    airports: List["FlightLocationAirportsItem"]


class _FlightLocationOptional(TypedDict, total=False):
    # IATA code of an airport or train station; null for cities and regions.
    iata: Optional[str]
    # Google entity id, e.g. `/m/05qtj`. A city's id can be passed as `departure_id`/`arrival_id` (or a `multi_city…
    id: Optional[str]
    city: Optional[str]
    # e.g. `Capital of France`, `Airport in France`.
    description: Optional[str]


class FlightLocation(_FlightLocationRequired, _FlightLocationOptional):
    """One autocomplete result."""


class _FlightLocationAirportsItemRequired(TypedDict):
    iata: str
    type: Literal["airport", "city", "region", "train_station"]


class _FlightLocationAirportsItemOptional(TypedDict, total=False):
    name: Optional[str]
    city: Optional[str]
    # Distance from the city as Google shows it, e.g. `14 mi`.
    distance: Optional[str]


class FlightLocationAirportsItem(_FlightLocationAirportsItemRequired, _FlightLocationAirportsItemOptional):
    """Response model."""


class FlightsLocationSearchResponse(TypedDict):
    """Response of `POST /v1/serp/google_flights_location_search`."""

    # Echo of the request's `q`.
    q: str
    # Google's autocomplete results, in its order. An empty list is not billed.
    locations: List["FlightLocation"]
    # Number of entries in `locations`.
    count: int
    # Time Google took to answer, seconds; 0 when served from cache.
    elapsed_s: float
    # Served from the 6-hour cache of repeated queries.
    cached: bool


class GoogleHotelsSearchImage(TypedDict):
    # Image URL as Google sent it (card size).
    thumbnail: str
    # Largest rendition of the same image; equals `thumbnail` when no larger size is available.
    original: str


class GoogleHotelsSearchReviewCategory(TypedDict):
    # Review topic, e.g. `Fitness`.
    name: str
    description: str
    # Reviews that mention the topic.
    total: int
    positive: int
    # `total - positive - negative`, never below 0.
    neutral: int
    negative: int


class _GoogleHotelsSearchNearbyPlaceRequired(TypedDict):
    name: str
    transportations: List["GoogleHotelsSearchNearbyPlaceTransportationsItem"]


class _GoogleHotelsSearchNearbyPlaceOptional(TypedDict, total=False):
    # Google's place category code, as sent.
    category_code: Optional[int]


class GoogleHotelsSearchNearbyPlace(_GoogleHotelsSearchNearbyPlaceRequired, _GoogleHotelsSearchNearbyPlaceOptional):
    """Response model."""


class _GoogleHotelsSearchNearbyPlaceTransportationsItemRequired(TypedDict):
    # As displayed, e.g. `35 min`.
    duration: str


class _GoogleHotelsSearchNearbyPlaceTransportationsItemOptional(TypedDict, total=False):
    # `Taxi`, `Walking` or `Public transport`; null for an unmapped `type_code`.
    type: Optional[str]
    # Google's code: 0 taxi, 2 walking, 3 public transport.
    type_code: Optional[int]


class GoogleHotelsSearchNearbyPlaceTransportationsItem(_GoogleHotelsSearchNearbyPlaceTransportationsItemRequired, _GoogleHotelsSearchNearbyPlaceTransportationsItemOptional):
    """Response model."""


class _GoogleHotelsSearchSellerPriceRequired(TypedDict):
    # Seller name, with country-domain variants merged (e.g. `Booking.com`).
    source: str
    # Seller name as displayed.
    raw_source: str
    # Every price string on the row, as displayed, including a lone one whose basis Google does not label.
    displayed_prices: List[str]
    has_free_cancellation: bool
    # True for rows from Google's featured list.
    is_featured: bool


class _GoogleHotelsSearchSellerPriceOptional(TypedDict, total=False):
    # Google's partner id for the seller.
    partner_id: Optional[str]
    # Logo URL; may be protocol-relative (`//...`).
    logo: Optional[str]
    # Nightly display string including taxes and fees. Null unless the row shows a before-taxes / all-in pair.
    price_per_night: Optional[str]
    # Nightly display string before taxes. Null unless the row shows a pair.
    price_per_night_before_taxes: Optional[str]
    # Nightly price including taxes and fees.
    extracted_price_per_night: Optional[float]
    # Nightly price before taxes.
    extracted_price_per_night_before_taxes: Optional[float]
    # Last free-cancellation date as displayed, e.g. `Oct 16`.
    free_cancellation_until: Optional[str]
    # e.g. `4:00 PM`.
    free_cancellation_time: Optional[str]


class GoogleHotelsSearchSellerPrice(_GoogleHotelsSearchSellerPriceRequired, _GoogleHotelsSearchSellerPriceOptional):
    """One seller row Google attached to a result card; mostly on vacation rentals. All prices are in the property's currency."""


class GoogleHotelsSearchBrand(TypedDict):
    """A brand family Google offers as a filter for this destination. Informational only: brand filtering is not supported."""

    # Google brand id.
    id: int
    # Brand name; empty string when Google did not name it.
    title: str
    # Sub-brands.
    children: List["GoogleHotelsSearchBrandChildrenItem"]


class GoogleHotelsSearchBrandChildrenItem(TypedDict):
    id: int
    title: str


class GoogleHotelsSearchPagination(TypedDict, total=False):
    """Pages overlap by a few results (page 2 starts before page 1 ends); de-duplicate by `property_token`."""

    # 1-based position of the first result on this page.
    records_from: Optional[int]
    # 1-based position of the last result on this page.
    records_to: Optional[int]
    # Send it back (as `page_token` on `/v1/hotels/search`, `next_page_token` on `/v1/serp/google_hotels`) with the…
    next_page_token: Optional[str]


class _GoogleHotelsSearchRateRequired(TypedDict):
    # True when Google sent no itemised amounts and `total`/`base` were parsed from the display strings; `taxes` an…
    from_display_text: bool


class _GoogleHotelsSearchRateOptional(TypedDict, total=False):
    # ISO 4217 code every figure in `rate` is in.
    currency: Optional[str]
    # Stay Google priced (equals the requested stay whenever `total` is set).
    check_in: Optional[str]
    check_out: Optional[str]
    nights: Optional[int]
    # Nightly display string including taxes and fees, e.g. `$121`.
    price_per_night: Optional[str]
    # Nightly display string before taxes (base + mandatory fees); the price Google's card shows.
    price_per_night_before_taxes: Optional[str]
    # `total / nights`, rounded to 2 decimals: nightly price including taxes and fees.
    extracted_price_per_night: Optional[float]
    # Google's exact nightly figure before taxes: `(base + fees) / nights`.
    extracted_price_per_night_before_taxes: Optional[float]
    # Whole-stay display string including taxes and fees.
    total_price: Optional[str]
    # Whole-stay display string before taxes.
    total_price_before_taxes: Optional[str]
    # Whole-stay room price before taxes and fees.
    base: Optional[float]
    # Whole-stay taxes.
    taxes: Optional[float]
    # Whole-stay mandatory fees (e.g. a rental's cleaning fee), kept separate from taxes.
    fees: Optional[float]
    # Whole-stay price: `base + taxes + fees`. Null when Google showed only a nightly display price.
    total: Optional[float]
    # Whole-stay `base + fees`, rounded to 2 decimals (The standard SERP API before-taxes basis).
    before_taxes: Optional[float]


class GoogleHotelsSearchRate(_GoogleHotelsSearchRateRequired, _GoogleHotelsSearchRateOptional):
    """Lowest price Google shows for the stay, itemised. Every figure is in `currency`."""


class _GoogleHotelsSearchPropertyRequired(TypedDict):
    # Google blends vacation rentals into the default list; this says which each result is.
    type: Literal["hotel", "vacation_rental"]
    # Google property token; pass it to `/v1/calendar` or `/v1/offers`.
    property_token: str
    name: str
    # Review topics with mention counts; empty when Google gave none.
    reviews_breakdown: List["GoogleHotelsSearchReviewCategory"]
    # Amenity names. Hotel amenity names are always English; rentals use Google's own labels.
    amenities: List[str]
    # Raw `[flag, code]` pairs from the card. Codes are not the `amenities` filter ids; codes without a known name…
    amenity_codes: List[List[int]]
    # Amenities a rental states it lacks, e.g. `No balcony`; usually empty for hotels.
    excluded_amenities: List[str]
    # Rental basics such as `Entire apartment` or `Sleeps 2`; usually empty for hotels.
    essential_info: List[str]
    images: List["GoogleHotelsSearchImage"]
    nearby_places: List["GoogleHotelsSearchNearbyPlace"]
    # Seller rows Google attached to the card; mostly vacation rentals, usually empty for hotels.
    sources: List["GoogleHotelsSearchSellerPrice"]


class _GoogleHotelsSearchPropertyOptional(TypedDict, total=False):
    # Google Maps data id (`0x...:0x...`).
    data_id: Optional[str]
    description: Optional[str]
    # The property's own website, when Google lists one.
    link: Optional[str]
    gps_coordinates: Optional["GoogleHotelsSearchPropertyGpsCoordinates"]
    # ISO 3166-1 alpha-2 country code.
    country: Optional[str]
    # As displayed, e.g. `3:00 PM`.
    check_in_time: Optional[str]
    # As displayed, e.g. `11:00 AM`.
    check_out_time: Optional[str]
    # As displayed, e.g. `4-star hotel`.
    hotel_class: Optional[str]
    # Star class, 1-5.
    extracted_hotel_class: Optional[int]
    # Guest rating out of 5.
    rating: Optional[float]
    # Number of reviews.
    reviews: Optional[int]
    # Review count per star rating, keyed `1`-`5` (only the stars Google reported). Null when Google gave none.
    reviews_histogram: Optional["GoogleHotelsSearchPropertyReviewsHistogram"]
    # Overall location score, out of 5. Null when Google has no score.
    location_rating: Optional[float]
    # Score for proximity to things to do, out of 5. Null when Google has no score.
    proximity_to_things_to_do_rating: Optional[float]
    # Score for proximity to restaurants, out of 5. Null when Google has no score.
    proximity_to_restaurants_rating: Optional[float]
    # Score for proximity to public transit, out of 5. Null when Google has no score.
    proximity_to_transit_rating: Optional[float]
    # Score for airport access, out of 5. Null when Google has no score.
    airport_access_rating: Optional[float]
    thumbnail: Optional[str]
    # Deal text, e.g. `27% less than usual` or `Great price for a 4-star hotel`. Null when there is no deal.
    deal: Optional[str]
    # Badge Google renders: `Deal`, `Great Deal`, `Great Price`, or another label.
    deal_description: Optional[str]
    # `below_usual_price`, `great_price`, or `code_<n>` for a deal type not yet mapped. Null when there is no deal.
    deal_kind: Optional[str]
    # Lowest price for the stay. Null when the card carried no price, or Google priced other dates and the price wa…
    rate: Optional["GoogleHotelsSearchRate"]
    # Provenance of `rate`; null unless `rate.total` is known.
    provenance: Optional["RateProvenance"]


class GoogleHotelsSearchProperty(_GoogleHotelsSearchPropertyRequired, _GoogleHotelsSearchPropertyOptional):
    """One result card. Every key is always present; unknown values are null."""


class GoogleHotelsSearchPropertyGpsCoordinates(TypedDict):
    latitude: float
    longitude: float


GoogleHotelsSearchPropertyReviewsHistogram = TypedDict(
    "GoogleHotelsSearchPropertyReviewsHistogram",
    {
        "1": int,
        "2": int,
        "3": int,
        "4": int,
        "5": int,
    }, total=False,
)


class GoogleHotelsSearchResponse(TypedDict):
    """Response of `POST /v1/hotels/search`."""

    # Echo of the effective request. Optional filters appear only when set.
    search_parameters: "GoogleHotelsSearchResponseSearchParameters"
    search_information: "GoogleHotelsSearchResponseSearchInformation"
    # About 20 per page.
    properties: List["GoogleHotelsSearchProperty"]
    brands: List["GoogleHotelsSearchBrand"]
    pagination: "GoogleHotelsSearchPagination"
    # Notices about this page: prices removed because Google priced other dates, a currency other than the one requ…
    warnings: List[str]
    meta: "GoogleHotelsSearchResponseMeta"


class _GoogleHotelsSearchResponseSearchParametersRequired(TypedDict):
    engine: Literal["google_hotels_search"]
    q: str
    check_in_date: str
    check_out_date: str
    adults: int
    # One age per child; empty when none.
    children_ages: List[int]
    # Requested currency, upper-case.
    currency: str
    # Market country code, lower-case.
    gl: str
    hl: str
    sort_by: Literal["relevance", "lowest_price", "highest_rating", "most_reviewed"]


class _GoogleHotelsSearchResponseSearchParametersOptional(TypedDict, total=False):
    # Present only when set in the request.
    price_min: int
    # Present only when set in the request.
    price_max: int
    # 3.5, 4.0 or 4.5. Present only when set in the request.
    min_rating: float
    # Present only when set in the request.
    hotel_class: List[int]
    # Present only when set in the request.
    amenities: List[int]
    # Present only when set in the request.
    property_types: List[int]
    # Present only when true.
    free_cancellation: bool
    # Present only when true.
    special_offers: bool
    # Present only when true.
    eco_certified: bool
    # Page token this page was fetched with. Present only when one was sent.
    next_page_token: str


class GoogleHotelsSearchResponseSearchParameters(_GoogleHotelsSearchResponseSearchParametersRequired, _GoogleHotelsSearchResponseSearchParametersOptional):
    """Echo of the effective request. Optional filters appear only when set."""


class _GoogleHotelsSearchResponseSearchInformationRequired(TypedDict):
    nights: int
    # Properties on this page.
    returned: int
    # Properties on this page with a known stay total.
    priced: int
    requested_currency: str
    # False when Google returned another currency (also reported in `warnings`).
    currency_matches_request: bool
    # `gl`, upper-cased.
    requested_market: str
    # Property-type filters Google offers for this destination.
    available_property_types: List["GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItem"]


class _GoogleHotelsSearchResponseSearchInformationOptional(TypedDict, total=False):
    # Total properties Google reports for the search.
    total_results: Optional[int]
    # Place Google resolved `q` to.
    location: Optional[str]
    # Google's place id for `location`.
    location_data_id: Optional[str]
    # Currency the prices came back in; `MIXED` when properties differ; null when no property carried a currency.
    returned_currency: Optional[str]


class GoogleHotelsSearchResponseSearchInformation(_GoogleHotelsSearchResponseSearchInformationRequired, _GoogleHotelsSearchResponseSearchInformationOptional):
    """Response model."""


class _GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItemRequired(TypedDict):
    # Pass in `property_types` to filter.
    id: int


class _GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItemOptional(TypedDict, total=False):
    # Null for an id without a known name.
    name: Optional[str]


class GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItem(_GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItemRequired, _GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItemOptional):
    """Response model."""


class GoogleHotelsSearchResponseMeta(TypedDict):
    # Seconds spent fetching from Google.
    elapsed_s: float
    # Result cards that could not be read and were left out.
    skipped_records: int


class _GoogleHotelsSearchSerpPropertyRequired(TypedDict):
    # Google blends vacation rentals into the default list; this says which each result is.
    type: Literal["hotel", "vacation_rental"]
    # Google property token; pass it to `/v1/serp/google_hotels_property` or `/v1/calendar`.
    property_token: str
    name: str
    nearby_places: List["GoogleHotelsSearchSerpPropertyNearbyPlacesItem"]
    # Empty when Google gave none.
    reviews_breakdown: List["GoogleHotelsSearchReviewCategory"]
    # Hotel amenity names are always English; rentals use Google's own labels.
    amenities: List[str]
    images: List["GoogleHotelsSearchImage"]


class _GoogleHotelsSearchSerpPropertyOptional(TypedDict, total=False):
    # Google Maps data id (`0x...:0x...`).
    data_id: str
    # The property's own website.
    link: str
    description: str
    gps_coordinates: "GoogleHotelsSearchSerpPropertyGpsCoordinates"
    # The place Google resolved `q` to (same as `search_information.location`), not a per-property city.
    city: str
    # ISO 3166-1 alpha-2 country code.
    country: str
    # As displayed, e.g. `3:00 PM`.
    check_in_time: str
    check_out_time: str
    # Present only when the stay total is known.
    price_per_night: "GoogleHotelsSearchSerpPropertyPricePerNight"
    # Present only when the stay total is known.
    total_price: "GoogleHotelsSearchSerpPropertyTotalPrice"
    # Deal text, e.g. `27% less than usual`.
    deal: str
    # Badge Google renders: `Deal`, `Great Deal`, `Great Price`, or another label.
    deal_description: str
    # As displayed, e.g. `4-star hotel`.
    hotel_class: str
    # Star class, 1-5.
    extracted_hotel_class: int
    # Guest rating out of 5.
    rating: float
    reviews: int
    # Review count per star rating, keyed `1`-`5`.
    reviews_histogram: "GoogleHotelsSearchSerpPropertyReviewsHistogram"
    # Overall location score, out of 5.
    location_rating: float
    # Score for proximity to things to do, out of 5.
    proximity_to_things_to_do_rating: float
    # Score for proximity to restaurants, out of 5.
    proximity_to_restaurants_rating: float
    # Score for proximity to public transit, out of 5.
    proximity_to_transit_rating: float
    # Score for airport access, out of 5.
    airport_access_rating: float
    # Amenities a rental states it lacks, e.g. `No balcony`.
    excluded_amenities: List[str]
    # Rental basics such as `Entire apartment` or `Sleeps 2`.
    essential_info: List[str]
    thumbnail: str
    # Seller rows Google attached to the card (an addition to the standard SERP API shape); mostly vacation rentals.
    prices: List["GoogleHotelsSearchSellerPrice"]
    # ISO 4217 code of every price on the property.
    currency: str


class GoogleHotelsSearchSerpProperty(_GoogleHotelsSearchSerpPropertyRequired, _GoogleHotelsSearchSerpPropertyOptional):
    """One result card, SERP API field names. Keys whose value would be null are omitted, so every key outside `required` is present only when Google supplied it."""


class GoogleHotelsSearchSerpPropertyGpsCoordinates(TypedDict):
    latitude: float
    longitude: float


class GoogleHotelsSearchSerpPropertyPricePerNight(TypedDict, total=False):
    """Present only when the stay total is known."""

    # Display string including taxes and fees.
    price: Optional[str]
    # Stay total / nights: nightly price including taxes and fees.
    extracted_price: Optional[float]
    # Display string before taxes; the price Google's card shows.
    price_before_taxes: Optional[str]
    # Google's exact nightly figure before taxes (base + mandatory fees).
    extracted_price_before_taxes: Optional[float]


class _GoogleHotelsSearchSerpPropertyTotalPriceRequired(TypedDict):
    # Whole-stay price including taxes and fees.
    extracted_price: float


class _GoogleHotelsSearchSerpPropertyTotalPriceOptional(TypedDict, total=False):
    # Whole-stay display string including taxes and fees.
    price: Optional[str]
    # Whole-stay display string before taxes.
    price_before_taxes: Optional[str]
    # Whole-stay base + mandatory fees.
    extracted_price_before_taxes: Optional[float]


class GoogleHotelsSearchSerpPropertyTotalPrice(_GoogleHotelsSearchSerpPropertyTotalPriceRequired, _GoogleHotelsSearchSerpPropertyTotalPriceOptional):
    """Present only when the stay total is known."""


class GoogleHotelsSearchSerpPropertyNearbyPlacesItem(TypedDict):
    name: str
    transportations: List["GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItem"]


class _GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItemRequired(TypedDict):
    # As displayed, e.g. `35 min`.
    duration: str


class _GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItemOptional(TypedDict, total=False):
    # `Taxi`, `Walking` or `Public transport`; null for an unmapped mode.
    type: Optional[str]


class GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItem(_GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItemRequired, _GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItemOptional):
    """Response model."""


GoogleHotelsSearchSerpPropertyReviewsHistogram = TypedDict(
    "GoogleHotelsSearchSerpPropertyReviewsHistogram",
    {
        "1": int,
        "2": int,
        "3": int,
        "4": int,
        "5": int,
    }, total=False,
)


class SerpGoogleHotelsResponse(TypedDict):
    """Response of `POST /v1/serp/google_hotels`."""

    search_metadata: "SerpGoogleHotelsResponseSearchMetadata"
    # Echo of the effective request. Optional filters appear only when set.
    search_parameters: "SerpGoogleHotelsResponseSearchParameters"
    search_information: "SerpGoogleHotelsResponseSearchInformation"
    # About 20 per page.
    properties: List["GoogleHotelsSearchSerpProperty"]
    brands: List["GoogleHotelsSearchBrand"]
    pagination: "GoogleHotelsSearchPagination"


class SerpGoogleHotelsResponseSearchMetadata(TypedDict):
    status: Literal["Success"]
    # UTC, ISO-8601 with `Z`.
    created_at: str
    # Seconds.
    request_time_taken: float
    # Seconds.
    total_time_taken: float


class _SerpGoogleHotelsResponseSearchParametersRequired(TypedDict):
    engine: Literal["google_hotels"]
    q: str
    check_in_date: str
    check_out_date: str
    adults: int
    # One age per child; empty when none.
    children_ages: List[int]
    # Requested currency, upper-case.
    currency: str
    # Market country code, lower-case.
    gl: str
    hl: str
    sort_by: Literal["relevance", "lowest_price", "highest_rating", "most_reviewed"]
    # Always `hotel`.
    property_type: Literal["hotel"]


class _SerpGoogleHotelsResponseSearchParametersOptional(TypedDict, total=False):
    # Present only when set in the request.
    price_min: int
    # Present only when set in the request.
    price_max: int
    # 3.5, 4.0 or 4.5. Present only when set in the request. Converted from the `rating` code (7, 8, 9).
    min_rating: float
    # Present only when set in the request.
    hotel_class: List[int]
    # Present only when set in the request.
    amenities: List[int]
    # Present only when set in the request.
    property_types: List[int]
    # Present only when true.
    free_cancellation: bool
    # Present only when true.
    special_offers: bool
    # Present only when true.
    eco_certified: bool
    # Page token this page was fetched with. Present only when one was sent.
    next_page_token: str


class SerpGoogleHotelsResponseSearchParameters(_SerpGoogleHotelsResponseSearchParametersRequired, _SerpGoogleHotelsResponseSearchParametersOptional):
    """Echo of the effective request. Optional filters appear only when set."""


class _SerpGoogleHotelsResponseSearchInformationRequired(TypedDict):
    # False when Google returned a currency other than the one requested.
    currency_matches_request: bool


class _SerpGoogleHotelsResponseSearchInformationOptional(TypedDict, total=False):
    # Total properties Google reports for the search.
    total_results: Optional[int]
    # Place Google resolved `q` to.
    location: Optional[str]


class SerpGoogleHotelsResponseSearchInformation(_SerpGoogleHotelsResponseSearchInformationRequired, _SerpGoogleHotelsResponseSearchInformationOptional):
    """Response model."""


__all__ = [
    "Currency",
    "CountryMarket",
    "Currency51",
    "AirbnbDomain",
    "Country",
    "Currency39",
    "Market52",
    "Color",
    "Currency30",
    "AgodaRequest",
    "AgodaSearchRequest",
    "AirbnbAvailabilityCalendarRequest",
    "AirbnbCalendarRequest",
    "AirbnbSearchRequest",
    "AmazonReviewsRequest",
    "AmazonSearchRequest",
    "AppStoreAppRequest",
    "AppStoreReviewsRequest",
    "AppStoreSearchRequest",
    "BingSearchRequest",
    "BookingRequest",
    "BookingReviewsRequest",
    "BookingRoomsRequest",
    "BookingSearchRequest",
    "CalendarJobItem",
    "CalendarJobRequest",
    "CalendarRequest",
    "CareersDetectRequest",
    "CareersJobsRequest",
    "CompareRequest",
    "DomainSearchRequest",
    "ExpediaRequest",
    "ExpediaReviewsRequest",
    "ExpediaSearchRequest",
    "FlightsBookingRequest",
    "FlightsCalendarRequest",
    "FlightsLegSpec",
    "FlightsLocationSearchRequest",
    "FlightsReturnRequest",
    "FlightsSearchRequest",
    "G2ReviewsRequest",
    "GoogleAutocompleteRequest",
    "GoogleHotelsPropertyRequest",
    "GoogleHotelsResolveRequest",
    "GoogleHotelsReviewsRequest",
    "GoogleHotelsSearchRequest",
    "GoogleImagesRequest",
    "GoogleJobsRequest",
    "GoogleNewsRequest",
    "GooglePlayAppRequest",
    "GooglePlayReviewsRequest",
    "GooglePlaySearchRequest",
    "GoogleSearchRequest",
    "GoogleShoppingRequest",
    "GoogleVideosRequest",
    "HostelworldRequest",
    "HotelsRequest",
    "HotelsReviewsRequest",
    "HotelsRoomsRequest",
    "HotelsSearchRequest",
    "IndeedJobsRequest",
    "LinkedInJobRequest",
    "LinkedInJobsRequest",
    "MapsDetailRequest",
    "MapsSearchRequest",
    "OffersRequest",
    "OfficialRequest",
    "RightmoveSearchRequest",
    "RoomMatrixRequest",
    "SearchRequest",
    "SerpCalendarRequest",
    "SerpGoogleHotelsRequest",
    "SerpPropertyRequest",
    "StayRequest",
    "TrendsInterestRequest",
    "TrendsRelatedRequest",
    "TripadvisorDetailsRequest",
    "TripadvisorRequest",
    "TripadvisorReviewsRequest",
    "TripadvisorSearchRequest",
    "TrustpilotReviewsRequest",
    "VrboCalendarRequest",
    "VrboRequest",
    "VrboSearchRequest",
    "WalmartReviewsRequest",
    "WalmartSearchRequest",
    "YouTubeChannelRequest",
    "YouTubeCommentsRequest",
    "YouTubeSearchRequest",
    "YouTubeTranscriptRequest",
    "YouTubeVideoRequest",
    "BillingPlan",
    "BillingSummary",
    "BillingSummaryCredits",
    "BillingSummaryPeriod",
    "BillingSummarySubscription",
    "BillingLedgerEntry",
    "BillingLedger",
    "BillingPlans",
    "BillingPlansCostsItem",
    "RateProvenance",
    "CalendarRateProvenance",
    "CalendarRateProvenanceMainstream",
    "CalendarRate",
    "CalendarResponse",
    "CalendarResponseTaxProfile",
    "CalendarResponseValidation",
    "CalendarResponseBookingWindow",
    "CalendarResponseSourceCheck",
    "CalendarResponseSourceCheckChecksItem",
    "CalendarResponseSourceCheckReprice",
    "StayResponse",
    "SearchMatch",
    "SearchResponse",
    "Market",
    "MarketsResponse",
    "GoogleOfferRoom",
    "GoogleOffer",
    "PriceInsights",
    "PriceInsightsTypicalPriceRange",
    "OffersResponse",
    "RoomMatrixResponse",
    "RoomMatrixResponseSearchParameters",
    "RoomMatrixResponseProperty",
    "RoomMatrixResponseRender",
    "RoomMatrixResponseSourcesItem",
    "RoomMatrixResponseRowsItem",
    "RoomMatrixResponseRowsItemCellsValue",
    "RoomMatrixResponseTotals",
    "CalendarJobItemStatus",
    "CalendarJob",
    "CalendarJobResultSummary",
    "CalendarJobResultSummaryDatabase",
    "UsageResponse",
    "UsageResponseKey",
    "UsageResponsePeriod",
    "UsageResponseTotals",
    "UsageResponseByStatusItem",
    "UsageResponseByEndpointItem",
    "UsageResponseByDayItem",
    "RequestRecord",
    "RequestRecordRequest",
    "RequestHistoryResponse",
    "StoredRate",
    "StoredRatesResponse",
    "OtaSearchMeta",
    "BookingSearchMatch",
    "BookingSearchResponse",
    "BookingSearchResponseSearchParameters",
    "HotelsSearchMatch",
    "HotelsSearchMatchCoordinates",
    "HotelsSearchResponse",
    "HotelsSearchResponseSearchParameters",
    "AgodaSearchMatch",
    "AgodaSearchResponse",
    "AgodaSearchResponseSearchParameters",
    "BookingCalendarNight",
    "BookingCalendarResponse",
    "BookingCalendarResponseSearchParameters",
    "BookingCalendarResponseProperty",
    "BookingCalendarResponseMeta",
    "BookingRoomRatePlan",
    "BookingRoomsResponse",
    "BookingRoomsResponseRoomsItem",
    "HotelsPriceResponse",
    "HotelsPriceResponseSearchParameters",
    "HotelsPriceResponseProperty",
    "HotelsPriceResponseMeta",
    "HotelsRoomRatePlan",
    "HotelsRoomsResponse",
    "HotelsRoomsResponseRoomsItem",
    "AgodaOffer",
    "AgodaRoomsResponse",
    "AgodaRoomsResponseSearchParameters",
    "AgodaRoomsResponseProperty",
    "AgodaRoomsResponsePropertyRoomsItem",
    "AgodaRoomsResponseMeta",
    "TripadvisorOffer",
    "TripadvisorPricesResponse",
    "TripadvisorPricesResponseSearchParameters",
    "TripadvisorPricesResponseProperty",
    "TripadvisorPricesResponseMeta",
    "HostelworldRatePlan",
    "HostelworldRatePlanPromotions",
    "HostelworldRoom",
    "HostelworldResponse",
    "HostelworldResponseSearchParameters",
    "HostelworldResponseProperty",
    "HostelworldResponseMeta",
    "CompareResponse",
    "CompareResponseSearchParameters",
    "CompareResponseComparison",
    "CompareResponseComparisonByPriceBasisValue",
    "CompareResponseSourcesValueOption1",
    "CompareResponseSourcesValueOption2",
    "CompareResponseSourcesValueOption3",
    "CompareResponseMeta",
    "OtaSourceCapability",
    "OtaSourceCapabilityOperations",
    "OtaSourceCapabilityOperationsSearch",
    "OtaSourceCapabilityOperationsRates",
    "OtaSourceCapabilityOperationsRooms",
    "OtaSourceCapabilityOperationsCalendar",
    "OtaSourcesResponse",
    "OtaSourcesResponseSources",
    "OfficialEnginesResponse",
    "OfficialEnginesResponseExtractableValue",
    "OfficialRate",
    "OfficialRoom",
    "OfficialResponse",
    "OfficialResponseSearchParameters",
    "AirbnbPrice",
    "AirbnbPriceBreakdownItem",
    "AirbnbProperty",
    "AirbnbPropertyGpsCoordinates",
    "AirbnbSearchResponse",
    "AirbnbSearchResponseSearchMetadata",
    "AirbnbSearchResponseSearchParameters",
    "AirbnbSearchResponseSearchInformation",
    "AirbnbSearchResponsePagination",
    "SerpMoney",
    "SerpOfferRoom",
    "SerpOffer",
    "SerpPropertyResponse",
    "SerpPropertyResponseSearchParameters",
    "SerpPropertyResponseProperty",
    "SerpPropertyResponsePropertyPricePerNight",
    "SerpPropertyResponsePropertyTaxProfile",
    "SerpPropertyResponseMeta",
    "SerpCalendarDay",
    "SerpCalendarDayPrice",
    "SerpCalendarResponse",
    "SerpCalendarResponseSearchParameters",
    "SerpCalendarResponseTaxProfile",
    "SerpCalendarResponseMeta",
    "FlightSegment",
    "FlightLeg",
    "FlightItinerary",
    "FlightsSearchResponse",
    "FlightsSearchResponseAirlinesAvailableItem",
    "FlightsCalendarPrice",
    "FlightsCalendarResponse",
    "AirbnbCalendarPriceStatus",
    "AirbnbCalendarSummary",
    "AirbnbCalendarSummaryPriceStatus",
    "AirbnbCalendarPriceLine",
    "AirbnbCalendarPrice",
    "AirbnbCalendarDay",
    "AirbnbCalendarListing",
    "AirbnbCalendarListingGpsCoordinates",
    "AirbnbCalendarMetadata",
    "AirbnbCalendarResponse",
    "AirbnbCalendarResponseGuests",
    "AirbnbAvailabilityPrice",
    "AirbnbAvailabilityPriceBreakdownItem",
    "AirbnbAvailabilityDay",
    "AirbnbAvailabilityMonth",
    "AirbnbAvailabilityCalendarResponse",
    "AirbnbAvailabilityCalendarResponseSearchMetadata",
    "AirbnbAvailabilityCalendarResponseSearchParameters",
    "ExpediaSearchMatch",
    "ExpediaSearchMatchCoordinates",
    "ExpediaSearchResponse",
    "ExpediaSearchResponseSearchParameters",
    "ExpediaSearchResponseMeta",
    "ExpediaOffer",
    "ExpediaRoom",
    "ExpediaRatesResponse",
    "ExpediaRatesResponseSearchParameters",
    "ExpediaRatesResponseProperty",
    "ExpediaRatesResponseMeta",
    "VrboListing",
    "VrboSearchResponse",
    "VrboSearchResponseSearchParameters",
    "VrboSearchResponseSummary",
    "VrboSearchResponseMeta",
    "VrboOffer",
    "VrboQuoteResponse",
    "VrboQuoteResponseSearchParameters",
    "VrboQuoteResponseProperty",
    "VrboQuoteResponseMeta",
    "FlightLayover",
    "FlightCarbonEmissions",
    "FlightPriceInsights",
    "FlightsReturnResponse",
    "FlightsReturnResponseAirlinesAvailableItem",
    "FlightBookingOption",
    "FlightBookingOptionLocalPricesItem",
    "FlightBookingOptionBookingRequest",
    "FlightsBookingResponse",
    "FlightLocation",
    "FlightLocationAirportsItem",
    "FlightsLocationSearchResponse",
    "GoogleHotelsSearchImage",
    "GoogleHotelsSearchReviewCategory",
    "GoogleHotelsSearchNearbyPlace",
    "GoogleHotelsSearchNearbyPlaceTransportationsItem",
    "GoogleHotelsSearchSellerPrice",
    "GoogleHotelsSearchBrand",
    "GoogleHotelsSearchBrandChildrenItem",
    "GoogleHotelsSearchPagination",
    "GoogleHotelsSearchRate",
    "GoogleHotelsSearchProperty",
    "GoogleHotelsSearchPropertyGpsCoordinates",
    "GoogleHotelsSearchPropertyReviewsHistogram",
    "GoogleHotelsSearchResponse",
    "GoogleHotelsSearchResponseSearchParameters",
    "GoogleHotelsSearchResponseSearchInformation",
    "GoogleHotelsSearchResponseSearchInformationAvailablePropertyTypesItem",
    "GoogleHotelsSearchResponseMeta",
    "GoogleHotelsSearchSerpProperty",
    "GoogleHotelsSearchSerpPropertyGpsCoordinates",
    "GoogleHotelsSearchSerpPropertyPricePerNight",
    "GoogleHotelsSearchSerpPropertyTotalPrice",
    "GoogleHotelsSearchSerpPropertyNearbyPlacesItem",
    "GoogleHotelsSearchSerpPropertyNearbyPlacesItemTransportationsItem",
    "GoogleHotelsSearchSerpPropertyReviewsHistogram",
    "SerpGoogleHotelsResponse",
    "SerpGoogleHotelsResponseSearchMetadata",
    "SerpGoogleHotelsResponseSearchParameters",
    "SerpGoogleHotelsResponseSearchInformation",
]
