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
    "AED", "ARS", "AUD", "BHD", "BRL", "CAD", "CHF", "CNY", "COP", "CZK", "EGP", "EUR", "GBP",
    "HKD", "HUF", "IDR", "ILS", "INR", "JOD", "JPY", "KRW", "KWD", "MXN", "MYR", "NZD", "OMR",
    "PHP", "PLN", "QAR", "RON", "SAR", "SEK", "SGD", "THB", "TRY", "TWD", "UAH", "USD", "VND",
    "ZAR",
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
Country14 = Literal[
    "international", "uae", "saudi-arabia", "qatar", "egypt", "kuwait", "bahrain", "oman",
    "jordan", "lebanon", "morocco", "iraq", "pakistan", "india",
]
MinRating = Literal["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "D-", "F"]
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
Sport = Literal[
    "NFL", "NBA", "MLB", "NHL", "PGA", "SOC", "MMA", "CFB", "CBB", "NASCAR", "WNBA", "TEN",
    "LOL", "CSGO",
]
Color = Literal[
    "color", "Monochrome", "Red", "Orange", "Yellow", "Green", "Blue", "Purple", "Pink",
    "Brown", "Black", "Gray", "Teal", "White",
]
Source = Literal[
    "eventbrite", "luma", "residentadvisor", "tradeshows", "songkick", "runsignup", "sports",
    "eventim", "bandsintown", "livenation", "dice", "allevents", "university", "10times",
]
Color14 = Literal[
    "black_and_white", "transparent", "red", "orange", "yellow", "green", "teal", "blue",
    "purple", "pink", "white", "gray", "black", "brown",
]
Currency30 = Literal[
    "AED", "ARS", "AUD", "BRL", "CAD", "CHF", "CLP", "CNY", "CZK", "DKK", "EUR", "GBP", "HKD",
    "HUF", "IDR", "INR", "JPY", "KRW", "MXN", "MYR", "NOK", "NZD", "PHP", "PLN", "SAR", "SEK",
    "SGD", "THB", "TWD", "USD",
]
Market52V2 = Literal[
    "AE", "AR", "AT", "AU", "BE", "BG", "BR", "CA", "CH", "CL", "CO", "CZ", "DE", "DK", "EC",
    "ES", "FI", "FR", "GB", "GR", "HK", "HR", "HU", "ID", "IE", "IL", "IN", "IT", "JP", "KR",
    "MX", "MY", "NL", "NO", "NZ", "PE", "PH", "PL", "PT", "RO", "RS", "SE", "SG", "SI", "SK",
    "TH", "TR", "TW", "US", "UY", "VN", "ZA",
]
Currency36 = Literal[
    "AED", "ARS", "AUD", "BRL", "CAD", "CHF", "CLP", "COP", "CZK", "DKK", "EUR", "GBP", "HKD",
    "HUF", "IDR", "ILS", "INR", "JPY", "KRW", "MXN", "MYR", "NOK", "NZD", "PEN", "PHP", "PLN",
    "RON", "SEK", "SGD", "THB", "TRY", "TWD", "USD", "UYU", "VND", "ZAR",
]
Region = Literal[
    "us", "uk", "gb", "ca", "ie", "in", "sg", "ph", "my", "id", "de", "at", "ch", "fr", "es",
    "it", "nl", "se", "dk", "no", "fi", "pl", "br", "mx", "ar", "cl", "co", "pe", "ve", "hk",
    "tw", "vn", "ru", "tr", "gr",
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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # Rooms requested.
    rooms: int
    # One of 40 supported. Unlike Hotels.com these ARE comparable — Agoda converts one underlying rate.
    currency: Union["Currency", str]
    # Also read Agoda's "per night before taxes" view and return each offer's `price_before_taxes` plus the derived…
    tax_breakdown: bool
    # Agoda answers a minimum-stay restriction as "sold out" (measured: Moxy Boston 2026-10-20 is sold out at 1-4 n…
    probe_min_stay: bool
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's country - m…
    country_market: Optional[Union["CountryMarket", str]]


class AgodaRequest(_AgodaRequestRequired, _AgodaRequestOptional):
    """Agoda's own room types and rate plans. Its currencies are genuine FX conversions of a single rate."""


class _AgodaReviewsRequestRequired(TypedDict):
    # Numeric id from `POST /v1/ota/agoda/search`, or the `hotel_id` in an Agoda URL.
    property_id: str


class _AgodaReviewsRequestOptional(TypedDict, total=False):
    # Page, from 1.
    page: int
    # Reviews per page per provider.
    page_size: int
    # Agoda's own sort options.
    sort: Union[Literal["recent", "rating_high", "rating_low", "helpful"], str]
    # Keep only these providers' reviews.
    providers: Optional[List[Union[Literal["agoda", "booking"], str]]]


class AgodaReviewsRequest(_AgodaReviewsRequestRequired, _AgodaReviewsRequestOptional):
    """Agoda guest reviews: Agoda's own and the Booking.com reviews Agoda republishes, each row naming its `provider`."""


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
    # Country/language Airbnb host. The host does not change prices; it picks the market and the default currency.…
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
    # Country/language Airbnb host. The host does not change prices; it picks the market and the default currency.…
    airbnb_domain: Union["AirbnbDomain", str]
    # Calendar months to return, starting at `start_month` (default 3).
    months: int
    # First month, 1-12. Defaults to the current month.
    start_month: Optional[int]
    # Year of `start_month`. Defaults to the current year.
    start_year: Optional[int]
    # `none`: availability only (one upstream request). `sample`: quote `max_price_quotes` check-in dates spread ev…
    price_nights: Union[Literal["none", "sample", "all"], str]
    # Add title, property type, rating, capacity and coordinates. No extra credits.
    include_listing: bool


class AirbnbCalendarRequest(_AirbnbCalendarRequestRequired, _AirbnbCalendarRequestOptional):
    """Native priced Airbnb nightly calendar."""


class _AirbnbReviewsRequestRequired(TypedDict):
    # Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or `properties[].id` from `/v1/…
    listing_id: str


class _AirbnbReviewsRequestOptional(TypedDict, total=False):
    # Rows to skip; page by `offset += limit` or use `next_page_token`.
    offset: int
    # Reviews per page.
    limit: int
    # Airbnb's own review sorts.
    sort: Union[Literal["recent", "relevant", "rating_high", "rating_low"], str]
    # Airbnb domain to ask.
    airbnb_domain: Union["AirbnbDomain", str]


class AirbnbReviewsRequest(_AirbnbReviewsRequestRequired, _AirbnbReviewsRequestOptional):
    """Airbnb listing reviews with the host's replies. Ratings 1-5; reply dates are month precision (`YYYY-MM`), as Airbnb publishes them."""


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
    # Comma-separated or list of Airbnb amenity keys, such as `guest_favorite,wifi,kitchen,instant_book`.
    amenities: Optional[Union[str, List[str]]]
    # Opaque cursor returned in `pagination.next_page_token`.
    next_page_token: Optional[str]
    # Accepted for SERP API request compatibility. This endpoint never stores raw HTML or search results, regardles…
    zero_retention: bool


class AircraftRequest(TypedDict):
    # US registration number, e.g. N172SP (the N is optional in the source's own form but required here).
    n_number: str


class AircraftSearchRequest(TypedDict, total=False):
    """Search the FAA registry. Every field is optional; set the ones you need."""

    # registered (current registrations), deregistered, reserved (N-numbers), dealers, documents (FAA document inde…
    dataset: Union[Literal["registered", "deregistered", "reserved", "dealers", "documents", "models", "engines"], str]
    # Tail number, e.g. N172SP (the N is optional).
    n_number: Optional[str]
    # Manufacturer serial number, exact.
    serial_number: Optional[str]
    # Mode S code, hex (ICAO 24-bit address).
    mode_s_hex: Optional[str]
    # Owner, registrant, dealer or document party: names starting with this. Individuals are LAST FIRST.
    name: Optional[str]
    # Aircraft manufacturer, starting with this.
    manufacturer: Optional[str]
    # Aircraft model, starting with this.
    model: Optional[str]
    # FAA aircraft model code.
    mfr_mdl_code: Optional[str]
    # Engine manufacturer, starting with this.
    engine_manufacturer: Optional[str]
    # FAA engine model code (engines dataset).
    eng_mfr_mdl: Optional[str]
    # Two-letter state.
    state: Optional[str]
    # Owner's or dealer's city, exact (e.g. AUSTIN).
    city: Optional[str]
    # Five-digit ZIP code.
    zip: Optional[str]
    # FAA country code, e.g. US.
    country: Optional[str]
    # Deregistered: country exported to.
    export_country: Optional[str]
    # Aircraft type, as the FAA labels it.
    type_aircraft: Optional[Union[Literal["Glider", "Balloon", "Blimp/Dirigible", "Fixed Wing Single-Engine", "Fixed Wing Multi-Engine", "Rotorcraft", "Weight-Shift-Control", "Powered Parachute", "Gyroplane", "Hybrid Lift", "Other"], str]]
    # Engine type, as the FAA labels it.
    type_engine: Optional[Union[Literal["None", "Reciprocating", "Turbo-prop", "Turbo-shaft", "Turbo-jet", "Turbo-fan", "Ramjet", "2 Cycle", "4 Cycle", "Unknown", "Electric", "Rotary"], str]]
    # Who the aircraft is registered to.
    type_registrant: Optional[Union[Literal["Individual", "Partnership", "Corporation", "Co-Owned", "Government", "LLC", "Non-Citizen Corporation", "Non-Citizen Co-Owned"], str]]
    # FAA status code, e.g. V (valid).
    status_code: Optional[str]
    # Reserved: FAA reservation type, e.g. AA.
    reservation_type: Optional[str]
    # Dealers: certificate number.
    certificate_number: Optional[str]
    # Dealers: only expired (true) or current (false).
    expired: Optional[bool]
    # Documents: collateral as the FAA writes it.
    collateral: Optional[str]
    # Documents: BOS, S/A, REL, ...
    document_type: Optional[str]
    # Documents: FAA document id, exact.
    document_id: Optional[str]
    # Year manufactured, from.
    year_from: Optional[int]
    # Year manufactured, up to.
    year_to: Optional[int]
    # Seats, from.
    seats_from: Optional[int]
    # Seats, up to.
    seats_to: Optional[int]
    # Number of engines, from.
    engines_from: Optional[int]
    # Number of engines, up to.
    engines_to: Optional[int]
    # Engine horsepower, from.
    horsepower_from: Optional[int]
    # Engine horsepower, up to.
    horsepower_to: Optional[int]
    # Engine thrust in pounds, from.
    thrust_from: Optional[int]
    # Engine thrust in pounds, up to.
    thrust_to: Optional[int]
    # YYYY-MM-DD
    expiration_from: Optional[str]
    # Registration expiration date, up to (YYYY-MM-DD).
    expiration_to: Optional[str]
    # Certificate issue date, from (YYYY-MM-DD).
    certificate_issue_from: Optional[str]
    # Certificate issue date, up to (YYYY-MM-DD).
    certificate_issue_to: Optional[str]
    # Deregistered: cancel date, from.
    cancel_from: Optional[str]
    # Deregistered: cancel date, up to (YYYY-MM-DD).
    cancel_to: Optional[str]
    # Reserved: date reserved, from (YYYY-MM-DD).
    reserved_from: Optional[str]
    # Reserved: date reserved, up to (YYYY-MM-DD).
    reserved_to: Optional[str]
    # Documents: received date, from.
    received_from: Optional[str]
    # Documents: received date, up to (YYYY-MM-DD).
    received_to: Optional[str]
    # Records per page (up to 100).
    limit: int
    # Page number, from 1.
    page: int


class Alibaba1688ProductRequest(TypedDict, total=False):
    """One 1688.com product by link or offer id."""

    # A 1688.com product link, e.g. https://detail.1688.com/offer/1057376718563.html.
    url: Optional[str]
    # The product's numeric offer id (the digits in its link). Give this or url.
    offer_id: Optional[str]


class _Alibaba1688SearchRequestRequired(TypedDict):
    # Search keyword. Chinese finds the most products; English matches products whose titles contain the English wo…
    q: str


class _Alibaba1688SearchRequestOptional(TypedDict, total=False):
    # 1-based results page. Only the first 2,000 results can be paged through.
    page: int
    # Products per page (1-60).
    page_size: int
    # Sort order: price_asc (cheapest first), price_desc, or sales (best recent sellers first). Default: the site's…
    sort: Optional[Union[Literal["price_asc", "price_desc", "sales"], str]]
    # Lowest price in Chinese yuan (CNY).
    min_price_cny: Optional[float]
    # Highest price in Chinese yuan (CNY). The filter uses the site's lowest listed price, so a product priced per…
    max_price_cny: Optional[float]
    # Only suppliers in this mainland China province, in English or Chinese, e.g. 'Guangdong', 'Zhejiang' or '浙江'.
    province: Optional[str]


class Alibaba1688SearchRequest(_Alibaba1688SearchRequestRequired, _Alibaba1688SearchRequestOptional):
    """One page of 1688.com wholesale products for a keyword."""


class _AllEventsSearchRequestRequired(TypedDict):
    # City slug as in the site's URL, e.g. 'nashville', 'toronto'
    city: str


class _AllEventsSearchRequestOptional(TypedDict, total=False):
    # Category slug (e.g. 'music', 'festivals'); default all
    category: Optional[str]


class AllEventsSearchRequest(_AllEventsSearchRequestRequired, _AllEventsSearchRequestOptional):
    """Events on one AllEvents.in city page (optionally one category)."""


class _AmadeusCheapestDatesRequestRequired(TypedDict):
    # 3-letter IATA origin airport code.
    origin: str
    # 3-letter IATA destination airport code.
    destination: str
    # Center departure date (`YYYY-MM-DD`).
    departureDate: str


class _AmadeusCheapestDatesRequestOptional(TypedDict, total=False):
    # When true, scan one-way fares.
    oneWay: bool
    # Sets the return date: `departureDate` plus this many days. Every scanned departure keeps that return date, so…
    duration: Optional[int]
    # Number of departure days to scan around `departureDate` (3-60).
    dateWindowDays: int
    # Optional maximum price filter.
    maxPrice: Optional[float]
    # 3-letter ISO currency code.
    currencyCode: str


class AmadeusCheapestDatesRequest(_AmadeusCheapestDatesRequestRequired, _AmadeusCheapestDatesRequestOptional):
    """Drop-in replacement for retired Amadeus Self-Service Flight Cheapest Date Search (`GET /v1/shopping/flight-dates`)."""


class _AmadeusFlightOffersRequestRequired(TypedDict):
    # 3-letter IATA origin airport code (e.g. `JFK`).
    originLocationCode: str
    # 3-letter IATA destination airport code (e.g. `LAX`).
    destinationLocationCode: str
    # Outbound departure date (`YYYY-MM-DD`).
    departureDate: str


class _AmadeusFlightOffersRequestOptional(TypedDict, total=False):
    # Optional return date (`YYYY-MM-DD`). Omit for one-way.
    returnDate: Optional[str]
    # Number of adult passengers (1-9).
    adults: int
    # Number of child passengers (0-9).
    children: int
    # Number of infant passengers (0-9).
    infants: int
    # Cabin class.
    travelClass: Union[Literal["ECONOMY", "PREMIUM_ECONOMY", "BUSINESS", "FIRST"], str]
    # When true, return only nonstop flights.
    nonStop: bool
    # Optional list of 2-letter IATA airline codes to include.
    includedAirlineCodes: Optional[List[str]]
    # Optional list of 2-letter IATA airline codes to exclude.
    excludedAirlineCodes: Optional[List[str]]
    # Optional maximum total price filter.
    maxPrice: Optional[float]
    # 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`).
    currencyCode: str
    # Maximum flight offers to return (1-250).
    max: int


class AmadeusFlightOffersRequest(_AmadeusFlightOffersRequestRequired, _AmadeusFlightOffersRequestOptional):
    """Drop-in replacement for retired Amadeus Self-Service Flight Offers Search (`GET /v2/shopping/flight-offers`)."""


class _AmadeusPriceMetricsRequestRequired(TypedDict):
    # 3-letter IATA origin airport code.
    originIataCode: str
    # 3-letter IATA destination airport code.
    destinationIataCode: str
    # Departure date (`YYYY-MM-DD`).
    departureDate: str


class _AmadeusPriceMetricsRequestOptional(TypedDict, total=False):
    # 3-letter ISO currency code.
    currencyCode: str
    # Return date (`YYYY-MM-DD`) to analyze round-trip prices. Needed when `oneWay` is false.
    returnDate: Optional[str]
    # True for one-way prices, false for round-trip prices (send `returnDate` too). Defaults to one-way unless `ret…
    oneWay: Optional[bool]


class AmadeusPriceMetricsRequest(_AmadeusPriceMetricsRequestRequired, _AmadeusPriceMetricsRequestOptional):
    """Drop-in replacement for retired Amadeus Self-Service Flight Price Analysis (`GET /v1/analytics/itinerary-price-metrics`)."""


class AmazonBestsellersRequest(TypedDict, total=False):
    """Amazon Best Sellers, New Releases, Movers & Shakers, or Most Wished For charts."""

    # Category slug (e.g. `electronics`, `books`, `home-garden`, `beauty`, `toys-and-games`, `kitchen`). Omit for t…
    category: Optional[str]
    # Amazon chart type: `bestsellers`, `new-releases`, `movers-and-shakers`, or `most-wished-for`.
    list_type: Union[Literal["bestsellers", "new-releases", "movers-and-shakers", "most-wished-for"], str]
    # Optional full Amazon Best Sellers / New Releases URL (overrides `category`, `list_type`, and `domain`).
    url: Optional[str]
    # Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`, `amazon.co.jp`) or 2-letter country…
    domain: Optional[str]
    # Chart page (1 or 2).
    page: int


class _AmazonReviewsRequestRequired(TypedDict):
    # Amazon's 10-character product id: `asin` of a result from `POST /v1/amazon/search`, or the code after `/dp/`…
    asin: str


class _AmazonReviewsRequestOptional(TypedDict, total=False):
    # Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`) or 2-letter country code. Defaults…
    domain: Optional[str]


class AmazonReviewsRequest(_AmazonReviewsRequestRequired, _AmazonReviewsRequestOptional):
    """A product's ratings histogram and featured reviews."""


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
    # Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`, `amazon.co.jp`, `amazon.ca`) or 2-l…
    domain: Optional[str]


class AmazonSearchRequest(_AmazonSearchRequestRequired, _AmazonSearchRequestOptional):
    """Amazon product search."""


class AniListMediaRequest(TypedDict):
    """Read complete AniList anime or manga metadata by numeric AniList ID."""

    # Numeric AniList media ID (e.g. 16498).
    media_id: int


class AniListSearchRequest(TypedDict, total=False):
    """Search AniList anime and manga titles by keyword, genre, year, and sort order."""

    # Optional anime or manga title keyword (e.g. 'Attack on Titan').
    query: Optional[str]
    # Media type: ANIME or MANGA.
    media_type: Union[Literal["ANIME", "MANGA"], str]
    # Optional genre filter (e.g. 'Action', 'Sci-Fi', 'Fantasy').
    genre: Optional[str]
    # Optional release season year.
    year: Optional[int]
    # Sort order.
    sort: Union[Literal["POPULARITY_DESC", "SCORE_DESC", "TRENDING_DESC", "START_DATE_DESC", "FAVOURITES_DESC"], str]
    # 1-based page number (1-50).
    page: int
    # Items per page (1-50).
    limit: int


class ApartmentsPropertyRequest(TypedDict):
    """One Apartments.com property with floor plans and unit availability."""

    # An apartments.com property URL matching https://www.apartments.com/<slug>/<listing_id>/.
    url: str


class _ApartmentsSearchRequestRequired(TypedDict):
    # US city and state ('Austin, TX', 'austin-tx') or Apartments.com city URL.
    location: str


class _ApartmentsSearchRequestOptional(TypedDict, total=False):
    # Minimum bedrooms (0 for studio).
    min_beds: Optional[int]
    # Maximum bedrooms.
    max_beds: Optional[int]
    # Minimum monthly rent in USD.
    min_price: Optional[int]
    # Maximum monthly rent in USD.
    max_price: Optional[int]
    # Optional pet filter: 'dogs', 'cats', or 'both'.
    pet_friendly: Optional[str]
    # Result page (1-28).
    page: int


class ApartmentsSearchRequest(_ApartmentsSearchRequestRequired, _ApartmentsSearchRequestOptional):
    """Apartments.com US rental search."""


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


class AppstoreChartsRequest(TypedDict, total=False):
    """Fetch Apple App Store top free or top paid app charts."""

    # 2-letter App Store country code.
    country: str
    # Chart type (`top-free` or `top-paid`).
    chart: Union[Literal["top-free", "top-paid"], str]
    # Number of ranked apps to return (1-100).
    limit: int


class ArbeitnowJobsRequest(TypedDict, total=False):
    """Search European and remote tech jobs on Arbeitnow."""

    # Optional keyword matched against title, company, and tags.
    query: Optional[str]
    # Optional city or country substring filter (e.g. 'Berlin', 'Munich', 'Remote').
    location: Optional[str]
    # Return only remote-eligible jobs.
    remote_only: bool
    # Optional job tag filter.
    tag: Optional[str]
    # 1-based page number (1-50).
    page: int
    # Maximum jobs to return (1-100).
    limit: int


class _ArchiveItemRequestRequired(TypedDict):
    # Item identifier, or its archive.org details, download or metadata URL.
    identifier: str


class _ArchiveItemRequestOptional(TypedDict, total=False):
    # Also return the item's files with direct download URLs.
    include_files: bool
    # With include_files, keep only these formats (e.g. EPUB, Text PDF, MP3) or extensions (pdf, epub).
    file_formats: Optional[List[str]]


class ArchiveItemRequest(_ArchiveItemRequestRequired, _ArchiveItemRequestOptional):
    """One archive.org item's metadata, optionally with its files."""


class ArchiveSearchRequest(TypedDict, total=False):
    """One page of archive.org items matching the filters."""

    # Free text, or archive.org query syntax (e.g. 'title:(moby dick) AND year:[1900 TO 1930]').
    query: Optional[str]
    # Match titles only.
    title: Optional[str]
    # Match creators/authors only.
    creator: Optional[str]
    # Keep one media type: texts, movies, audio, software, image, data, collection, web or opensource.
    mediatype: Optional[Union[Literal["texts", "movies", "audio", "software", "image", "data", "collection", "web", "opensource"], str]]
    # Keep one collection id.
    collection: Optional[str]
    # Language code, e.g. eng.
    language: Optional[str]
    # Earliest year (inclusive).
    year_from: Optional[int]
    # Latest year (inclusive).
    year_to: Optional[int]
    # Result order.
    sort: Union[Literal["relevance", "downloads_desc", "downloads_asc", "date_desc", "date_asc", "title_asc", "title_desc", "creator_asc", "rating_desc"], str]
    # Results page.
    page: int
    # Results per page (1-100).
    rows: int


class _ArchiveWaybackRequestRequired(TypedDict):
    # Page URL (scheme optional).
    url: str


class _ArchiveWaybackRequestOptional(TypedDict, total=False):
    # available: the closest snapshot. snapshots: the capture list, oldest first.
    mode: Union[Literal["available", "snapshots"], str]
    # With mode=available, prefer snapshots near this YYYYMMDDhhmmss time.
    timestamp: Optional[str]
    # With mode=snapshots, max captures.
    limit: int
    # With snapshots, first year.
    year_from: Optional[int]
    # With snapshots, last year.
    year_to: Optional[int]


class ArchiveWaybackRequest(_ArchiveWaybackRequestRequired, _ArchiveWaybackRequestOptional):
    """Wayback Machine snapshots of one URL."""


class ArxivPaperRequest(TypedDict):
    """Read complete arXiv preprint metadata by arXiv ID or URL."""

    # arXiv ID (e.g. '1706.03762', '2402.05964v2') or arxiv.org URL.
    arxiv_id: str


class _ArxivSearchRequestRequired(TypedDict):
    # Search keywords or arXiv field expression (e.g. 'transformer', 'ti:diffusion').
    query: str


class _ArxivSearchRequestOptional(TypedDict, total=False):
    # Optional arXiv category filter (e.g. 'cs.AI', 'cs.CL', 'cs.LG', 'q-fin.PM').
    category: Optional[str]
    # Sort order.
    sort_by: Union[Literal["relevance", "submitted", "updated"], str]
    # Zero-based result offset for pagination (0-5000).
    start: int
    # Papers per page (1-50).
    limit: int


class ArxivSearchRequest(_ArxivSearchRequestRequired, _ArxivSearchRequestOptional):
    """Search arXiv research preprints by keyword and optional subject category."""


class _AsyncDestinationRequestRequired(TypedDict):
    # Display name, unique per account.
    name: str
    # Bucket name. It must already exist and the credentials must be allowed to write to it.
    bucket: str
    # S3 access key id, or a GCS HMAC key id.
    access_key_id: str
    # S3 secret access key, or a GCS HMAC secret. Stored encrypted and never returned.
    secret_access_key: str


class _AsyncDestinationRequestOptional(TypedDict, total=False):
    # `s3` for AWS/R2/B2/MinIO and any S3-compatible store; `gcs` for a Google Cloud Storage HMAC key (its S3-compa…
    kind: Union[Literal["s3", "gcs"], str]
    # Optional key prefix inside the bucket, for example `scrapercompany`. A job writes `<prefix>/async-jobs/<date>…
    prefix: Optional[str]
    # S3 region (ignored for GCS, which uses `auto`).
    region: Optional[str]
    # Optional custom S3 endpoint (R2, B2, MinIO). It must be public HTTPS: the hostname is resolved when the desti…
    endpoint: Optional[str]
    # Use path-style addressing, needed by some S3-compatible stores (MinIO, B2). GCS always uses virtual-host styl…
    path_style: bool
    # How each item object is encoded. `json` and `jsonl` are one gzipped JSON document per item; `csv` is one gzip…
    format: Union[Literal["json", "jsonl", "csv"], str]


class AsyncDestinationRequest(_AsyncDestinationRequestRequired, _AsyncDestinationRequestOptional):
    """A customer-owned S3 or GCS bucket for finished async jobs."""


class _AsyncJobCallbackRequired(TypedDict):
    # Public HTTPS endpoint that receives the signed completion event.
    url: str


class _AsyncJobCallbackOptional(TypedDict, total=False):
    # Callback transport. `webhook` is the only supported value.
    type: str


class AsyncJobCallback(_AsyncJobCallbackRequired, _AsyncJobCallbackOptional):
    """A ScraperAPI-style callback object; only webhooks are supported."""


class AsyncJobItem(TypedDict, total=False):
    """One operation in an asynchronous job."""

    # Operation id (`google_calendar`) or `METHOD /path` (`POST /v1/calendar`). Get the list from `GET /v1/async/op…
    operation: Optional[str]
    # HTTP method for a `path` item. Defaults to `POST`.
    method: Optional[str]
    # Route path for a `path` item, for example `/v1/calendar`.
    path: Optional[str]
    # Shorthand for the generic scrape endpoint: this URL is fetched as a `/v1/scrape` job. Other item fields in `b…
    url: Optional[str]
    # The operation's JSON request body, exactly as the synchronous endpoint takes it.
    body: Dict[str, Any]
    # Query-string parameters, for a GET operation.
    query: Dict[str, Any]
    # Optional customer label returned with this item.
    label: Optional[str]


class AsyncJobRequest(TypedDict, total=False):
    """Submit one operation or a batch of operations to run in the background."""

    # One to 500 operations. Each keeps its own method, path, body, query and label. Omit when submitting a single…
    items: Optional[List["AsyncJobItem"]]
    # Single-job shorthand: operation id or `METHOD /path`.
    operation: Optional[str]
    # Single-job shorthand: HTTP method for `path`.
    method: Optional[str]
    # Single-job shorthand: route path such as `/v1/calendar`.
    path: Optional[str]
    # Single-job shorthand for the generic scrape endpoint.
    url: Optional[str]
    # Single-job shorthand: the operation's JSON body.
    body: Dict[str, Any]
    # Single-job shorthand: query-string parameters.
    query: Dict[str, Any]
    # Single-job shorthand: label returned with the item.
    label: Optional[str]
    # Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the same priority.
    priority: int
    # Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the job reaches a termin…
    callback_url: Optional[str]
    # ScraperAPI-style webhook callback object. An alternative to `callback_url`.
    callback: Optional["AsyncJobCallback"]
    # Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to. Delivery is independe…
    destination_id: Optional[str]
    # Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
    meta: Dict[str, Any]
    # Stop starting items once this many credits are spent or reserved. An item starts only when credits already sp…
    max_credits: Optional[int]
    # When true, the completion webhook includes item response bodies if they fit in 256 KB. Otherwise the webhook…
    include_results: bool


class _AsyncScheduleRequestRequired(TypedDict):
    # Display name, unique per account.
    name: str


class _AsyncScheduleRequestOptional(TypedDict, total=False):
    # One to 500 operations. Each keeps its own method, path, body, query and label. Omit when submitting a single…
    items: Optional[List["AsyncJobItem"]]
    # Single-job shorthand: operation id or `METHOD /path`.
    operation: Optional[str]
    # Single-job shorthand: HTTP method for `path`.
    method: Optional[str]
    # Single-job shorthand: route path such as `/v1/calendar`.
    path: Optional[str]
    # Single-job shorthand for the generic scrape endpoint.
    url: Optional[str]
    # Single-job shorthand: the operation's JSON body.
    body: Dict[str, Any]
    # Single-job shorthand: query-string parameters.
    query: Dict[str, Any]
    # Single-job shorthand: label returned with the item.
    label: Optional[str]
    # Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the same priority.
    priority: int
    # Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the job reaches a termin…
    callback_url: Optional[str]
    # ScraperAPI-style webhook callback object. An alternative to `callback_url`.
    callback: Optional["AsyncJobCallback"]
    # Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to. Delivery is independe…
    destination_id: Optional[str]
    # Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
    meta: Dict[str, Any]
    # Stop starting items once this many credits are spent or reserved. An item starts only when credits already sp…
    max_credits: Optional[int]
    # When true, the completion webhook includes item response bodies if they fit in 256 KB. Otherwise the webhook…
    include_results: bool
    # How often to run. `hourly` is the fastest; `manual` creates a schedule that only `POST .../run` starts. Misse…
    cadence: Union[Literal["hourly", "every_6h", "twice_daily", "daily", "weekly", "manual"], str]
    # Hour of the day in `timezone` for `daily`/`weekly`; ignored by interval cadences.
    run_hour: int
    # Day for `weekly`: 0 = Monday, 6 = Sunday.
    weekday: int
    # IANA timezone for `run_hour`/`weekday` (`America/New_York`). Interval cadences advance from the previous run…
    timezone: str
    # Pause a schedule (false) without deleting it.
    enabled: bool


class AsyncScheduleRequest(_AsyncScheduleRequestRequired, _AsyncScheduleRequestOptional):
    """A recurring async job: one operation/batch, run on a cadence."""


class AttractionCalendarRequest(TypedDict, total=False):
    """One theme park's ticket price and status for every visit date."""

    # Park id from GET /v1/attractions/parks, e.g. `dollywood` or `alton-towers`.
    park: Optional[str]
    # The park's website or ticket-shop URL, instead of `park`. Parks sharing one site are told apart by path (`htt…
    url: Optional[str]
    # First visit date, `YYYY-MM-DD`; defaults to today where the park is.
    start_date: Optional[str]
    # Visit dates to return from start_date, 1 to 92. Each started 31 days is billed separately.
    days: int
    # Also return each date's capacity numbers (daily capacity, tickets sold, remaining, percent available) where t…
    include_capacity: bool


class AutoScoutDetailRequest(TypedDict):
    # An AutoScout24 listing URL on a country site: /offers/ on .com, or that site's own listing path (/angebote/,…
    url: str


class AutoScoutSearchRequest(TypedDict, total=False):
    # An AutoScout24 search URL (any country site); overrides make/model.
    url: Optional[str]
    # Vehicle make slug, e.g. 'bmw'. Needed unless url is given.
    make: Optional[str]
    # Model group slug, e.g. '3-series'.
    model: Optional[str]
    # Maximum vehicles to return (one page).
    limit: int


class AutoTraderSearchRequest(TypedDict, total=False):
    # An AutoTrader search URL; overrides the make/model/zip fields.
    url: Optional[str]
    # Vehicle make slug, e.g. 'honda'. Needed unless url is given.
    make: Optional[str]
    # Vehicle model slug, e.g. 'civic'.
    model: Optional[str]
    # 5-digit US ZIP code for the search area.
    zip: Optional[str]
    # Maximum vehicles to return (one page).
    limit: int


class _BandsintownSearchRequestRequired(TypedDict):
    # City slug as in the site's URL (e.g. 'nashville-tn', 'new-york-ny')
    city: str


class _BandsintownSearchRequestOptional(TypedDict, total=False):
    # Optional date YYYY-MM-DD
    date: Optional[str]


class BandsintownSearchRequest(_BandsintownSearchRequestRequired, _BandsintownSearchRequestOptional):
    """Upcoming concerts on one Bandsintown city page."""


class BankingBinRequest(TypedDict):
    """Look up payment card scheme, type, tier, issuing bank, and country by 6-8 digit BIN/IIN."""

    # First 6 to 8 digits of a payment card (BIN / IIN).
    bin: str


class _BankingHolidaysRequestRequired(TypedDict):
    # ISO 3166-1 alpha-2 country code (e.g. `US`, `GB`, `DE`, `FR`, `JP`).
    country_code: str


class _BankingHolidaysRequestOptional(TypedDict, total=False):
    # Calendar year (defaults to current UTC year).
    year: Optional[int]


class BankingHolidaysRequest(_BankingHolidaysRequestRequired, _BankingHolidaysRequestOptional):
    """Official public and bank holidays for 100+ countries."""


class BankingIbanRequest(TypedDict):
    """Validate an IBAN (ISO 13616 mod-97) and resolve issuing bank & BIC."""

    # International Bank Account Number (spaces/hyphens allowed).
    iban: str


class BankingRoutingRequest(TypedDict):
    """Validate a 9-digit US ABA routing number and look up bank & ACH/Wire support."""

    # 9-digit US ABA routing transit number (e.g. `021000021`).
    routing_number: str


class BankingSwiftRequest(TypedDict):
    """Validate and look up a SWIFT / BIC code (8 or 11 characters)."""

    # 8- or 11-character SWIFT / BIC code (e.g. `CHASUS33`, `COBADEFFXXX`).
    bic: str


class BaytJobRequest(TypedDict):
    """Fetch one Bayt.com job posting in full."""

    # Full Bayt job URL or relative /en/... path.
    url: str


class BaytJobsRequest(TypedDict, total=False):
    """Search Bayt.com MENA job listings."""

    # Job title or keywords (e.g. 'python', 'accountant').
    query: Optional[str]
    # Bayt country or 'international' for all MENA markets.
    country: Union["Country14", str]
    # Result page (1-based, up to 30 jobs per page).
    page: int


class BbbBusinessRequest(TypedDict):
    """Full Better Business Bureau business profile."""

    # BBB business profile URL or relative path (e.g. '/us/tx/austin/profile/...').
    url: str


class BbbReviewsRequest(TypedDict, total=False):
    """Paginated customer reviews for a Better Business Bureau business."""

    # BBB business profile URL (business_id and bbb_id are extracted automatically).
    url: Optional[str]
    # BBB businessId when url is omitted.
    business_id: Optional[str]
    # Local BBB bureau ID (bbbId) when url is omitted.
    bbb_id: Optional[str]
    # Review page (1-based).
    page: int
    # Reviews per page (1-50).
    page_size: int


class _BbbSearchRequestRequired(TypedDict):
    # Business name, service, or category (e.g. 'plumber', 'roofing').
    query: str


class _BbbSearchRequestOptional(TypedDict, total=False):
    # US or Canadian city, state/province, or postal code (e.g. 'Austin, TX').
    location: Optional[str]
    # When true, return only BBB Accredited businesses.
    accredited_only: bool
    # Filter by BBB letter grade.
    min_rating: Optional[Union["MinRating", str]]
    # Result sort order.
    sort: Union[Literal["Relevance", "Distance", "Rating", "AToZ", "ZToA"], str]
    # Result page (1-based).
    page: int
    # Businesses per page (1-50).
    page_size: int


class BbbSearchRequest(_BbbSearchRequestRequired, _BbbSearchRequestOptional):
    """Better Business Bureau (BBB.org) business directory search."""


class _BilibiliCommentsRequestRequired(TypedDict):
    # Bilibili BV ID, aid, or video URL.
    video: str


class _BilibiliCommentsRequestOptional(TypedDict, total=False):
    # Comment page (1-based).
    page: int
    # Comments per page (1-40).
    page_size: int
    # Comment sort: 2 (hot/top), 1 (likes), 0 (newest).
    sort: Union[Literal[0, 1, 2], int]


class BilibiliCommentsRequest(_BilibiliCommentsRequestRequired, _BilibiliCommentsRequestOptional):
    """Fetch paginated comments for a Bilibili video."""


class BilibiliPopularRequest(TypedDict, total=False):
    """List trending/popular Bilibili videos."""

    # Result page (1-based).
    page: int
    # Videos per page (1-50).
    page_size: int


class _BilibiliSearchRequestRequired(TypedDict):
    # Search keyword.
    query: str


class _BilibiliSearchRequestOptional(TypedDict, total=False):
    # Sort order: relevance, views (click), newest (pubdate), danmaku (dm), or favorites (stow).
    order: Union[Literal["totalrank", "click", "pubdate", "dm", "stow"], str]
    # Result page (1-based, 20 videos per page).
    page: int


class BilibiliSearchRequest(_BilibiliSearchRequestRequired, _BilibiliSearchRequestOptional):
    """Search Bilibili videos by keyword."""


class BilibiliUserRequest(TypedDict):
    """Fetch a Bilibili creator profile card."""

    # Numeric Bilibili mid or space.bilibili.com URL.
    user: str


class BilibiliVideoRequest(TypedDict):
    """Fetch full Bilibili video metadata and stats."""

    # Bilibili BV ID (e.g. 'BV1BR1uzxE2C'), av ID, or video URL.
    video: str


class _BingImagesRequestRequired(TypedDict):
    # Search query.
    q: str


class _BingImagesRequestOptional(TypedDict, total=False):
    # 1-based image to start from; 36 is the second page of 35.
    first: int
    # Images per page (Bing serves up to 35).
    count: int
    # Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer for the server's own c…
    market: Optional[str]


class BingImagesRequest(_BingImagesRequestRequired, _BingImagesRequestOptional):
    """Bing Images: one page of image results for a query."""


class _BingNewsRequestRequired(TypedDict):
    # Search query.
    q: str


class _BingNewsRequestOptional(TypedDict, total=False):
    # 1-based card to start from; 11 skips the first ten.
    first: int
    # Cards to ask for (Bing often answers a few fewer).
    count: int
    # Only stories from the past hour, day, week or month.
    freshness: Optional[Union[Literal["hour", "day", "week", "month"], str]]
    # `date` puts the newest stories first.
    sort: Union[Literal["relevance", "date"], str]
    # Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer for the server's own c…
    market: Optional[str]


class BingNewsRequest(_BingNewsRequestRequired, _BingNewsRequestOptional):
    """Bing News: one page of news cards for a query."""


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
    """Bing organic web search."""


class _BingShoppingRequestRequired(TypedDict):
    # Product search.
    q: str


class _BingShoppingRequestOptional(TypedDict, total=False):
    # Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer for the server's own c…
    market: Optional[str]


class BingShoppingRequest(_BingShoppingRequestRequired, _BingShoppingRequestOptional):
    """Bing Shopping: product offers for a query."""


class _BingVideosRequestRequired(TypedDict):
    # Search query.
    q: str


class _BingVideosRequestOptional(TypedDict, total=False):
    # 1-based video to start from; the first page holds about 30, later pages about 24.
    first: int
    # Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer for the server's own c…
    market: Optional[str]


class BingVideosRequest(_BingVideosRequestRequired, _BingVideosRequestOptional):
    """Bing Videos: one page of video results for a query."""


class _BlueskyPostsRequestRequired(TypedDict):
    # Bluesky handle, DID, or bsky.app profile URL.
    actor: str


class _BlueskyPostsRequestOptional(TypedDict, total=False):
    # Posts per page (1-100).
    limit: int
    # Pagination cursor from the previous response.
    cursor: Optional[str]
    # Feed filter mode.
    feed_filter: Union[Literal["posts_with_replies", "posts_no_replies", "posts_with_media", "posts_and_author_threads"], str]


class BlueskyPostsRequest(_BlueskyPostsRequestRequired, _BlueskyPostsRequestOptional):
    """Read cursor-paginated posts from a Bluesky account feed."""


class BlueskyProfileRequest(TypedDict):
    """Read a Bluesky user profile by handle, DID, or bsky.app profile URL."""

    # Bluesky handle (e.g. 'bsky.app'), DID, or bsky.app profile URL.
    actor: str


class _BlueskyThreadRequestRequired(TypedDict):
    # Bluesky post URL (bsky.app/profile/<handle>/post/<id>) or at:// URI.
    post: str


class _BlueskyThreadRequestOptional(TypedDict, total=False):
    # Maximum reply tree depth to fetch (0-20).
    depth: int


class BlueskyThreadRequest(_BlueskyThreadRequestRequired, _BlueskyThreadRequestOptional):
    """Read a Bluesky post and its nested replies."""


class _BlueskyUsersRequestRequired(TypedDict):
    # Search term for Bluesky handles, display names, or bios.
    query: str


class _BlueskyUsersRequestOptional(TypedDict, total=False):
    # Accounts per page (1-100).
    limit: int
    # Pagination cursor from the previous response.
    cursor: Optional[str]


class BlueskyUsersRequest(_BlueskyUsersRequestRequired, _BlueskyUsersRequestOptional):
    """Search Bluesky accounts and creators by keyword."""


class _BookingHotelsRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`. Taken from `url` when it has one.
    check_in: str


class _BookingHotelsRequestOptional(TypedDict, total=False):
    # Destination as a guest would type it: a city, region, district, landmark or airport. Booking resolves free te…
    query: Optional[str]
    # Booking's destination id from `POST /v1/ota/booking/destinations` (negative for most cities, e.g. Lisbon is `…
    dest_id: Optional[int]
    # The `dest_type` that came with `dest_id`.
    dest_type: Optional[Union[Literal["airport", "city", "country", "district", "hotel", "landmark", "region"], str]]
    # A `booking.com/searchresults.html` link. Its destination, dates, guests, filters (`nflt`), sort (`order`), cu…
    url: Optional[str]
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults across all rooms.
    adults: int
    # One age (0-17) per child. Booking prices children by age.
    children_ages: List[int]
    # Rooms requested.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Booking's site language for names and labels (`en-us`, `en-gb`, `fr`, `de`, `es`, `it`, `pt-pt`, `ja`...).
    language: str
    # Booking's own sort orders:
    sort: Union[Literal["bayesian_review_score", "class", "class_and_price", "class_asc", "distance_from_search", "popularity", "price", "price_from_high_to_low", "review_score_and_price", "upsort_bh"], str]
    # Star classes to keep: any of `1`-`5` and `unrated`.
    stars: List[str]
    # Booking's review filter: 6, 7, 8 or 9 and up. Booking also keeps properties with no reviews yet (`review_scor…
    min_review_score: Optional[Union[Literal[6, 7, 8, 9], int]]
    # Booking's property types by name (`Hotels`, `Apartments`, `Hostels`, `Resorts`, `Villas`...) or numeric `ht_i…
    property_types: List[str]
    # Lowest price per night, in `currency`.
    price_min: Optional[int]
    # Highest price per night, in `currency`.
    price_max: Optional[int]
    # Only properties with a free-cancellation rate.
    free_cancellation: bool
    # Only properties that take no prepayment.
    no_prepayment: bool
    # Keep properties with this meal plan.
    meal_plan: Optional[Union[Literal["all_inclusive", "all_meals", "breakfast", "breakfast_and_dinner", "breakfast_and_lunch", "kitchen"], str]]
    # Advanced: Booking's own filter string (the `nflt` parameter of a search link, e.g. `hotelfacility=107;di=929`…
    filters: str
    # Properties to return, in Booking's order. Billed per started 25 returned.
    limit: int
    # Properties to skip: page on with `pagination.next_offset`. Booking lists about 1,000 properties per search at…
    offset: int
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's country - m…
    country_market: Optional[Union["CountryMarket", str]]


class BookingHotelsRequest(_BookingHotelsRequestRequired, _BookingHotelsRequestOptional):
    """Booking.com destination search: the properties Booking lists for a place and a stay, with the stay price, review score and stars."""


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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # Rooms requested.
    rooms: int
    # Only price one room that seats every adult. Booking's calendar answers a party no single room fits that night…
    single_room: bool
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's country - m…
    country_market: Optional[Union["CountryMarket", str]]
    # `after_promotions` (default): each available night is re-priced from Booking's own search listing for the hot…
    price_mode: Union[Literal["standard", "after_promotions"], str]


class BookingRequest(_BookingRequestRequired, _BookingRequestOptional):
    """Booking.com's own price calendar — 61 priced dates in one call."""


class _BookingReviewsRequestRequired(TypedDict):
    # URL slug returned by `POST /v1/ota/booking/search`. Taken from `url` when it is given.
    pagename: str


class _BookingReviewsRequestOptional(TypedDict, total=False):
    # Two-letter segment before the slug in that URL.
    country: Union["Country", str]
    # A Booking.com hotel page link, instead of `pagename` and `country`.
    url: Optional[str]
    # Reviews to skip before this page.
    skip: int
    # Reviews per page (Booking caps at 25).
    limit: int
    # One of Booking's own sort enums: `MOST_RELEVANT`, `NEWEST_FIRST`, `OLDEST_FIRST`, `SCORE_DESC` (highest score…
    sort: Union[Literal["MOST_RELEVANT", "NEWEST_FIRST", "OLDEST_FIRST", "SCORE_ASC", "SCORE_DESC"], str]
    # Keyword filter Booking applies server-side.
    text: Optional[str]


class BookingReviewsRequest(_BookingReviewsRequestRequired, _BookingReviewsRequestOptional):
    """Booking.com guest reviews for one property."""


class _BookingRoomsCalendarRequestRequired(TypedDict):
    # URL slug returned by `POST /v1/ota/booking/search`, e.g. `avenir-montmartre` from `booking.com/hotel/fr/aveni…
    pagename: str


class _BookingRoomsCalendarRequestOptional(TypedDict, total=False):
    # Two-letter segment before the slug in that URL.
    country: Union["Country", str]
    # First check-in date (defaults to today).
    start: Optional[str]
    # Number of consecutive check-in dates to price (1-31).
    days: int
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # Rooms requested.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Keep only rate plans whose room seats the full party (`fits_occupancy` true when occupancy is labelled). Nigh…
    single_room: bool
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's country - m…
    country_market: Optional[Union["CountryMarket", str]]


class BookingRoomsCalendarRequest(_BookingRoomsCalendarRequestRequired, _BookingRoomsCalendarRequestOptional):
    """Booking.com room types and after-promotion rate plans across a date range (up to 31 check-in dates in one call)."""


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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # Rooms requested.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's country - m…
    country_market: Optional[Union["CountryMarket", str]]
    # Browser profile for the Booking.com page: `desktop` (default, 12 credits) or `mobile` (18 credits, requests t…
    device: Union[Literal["desktop", "mobile"], str]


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


class BrazilCnpjLookupRequest(TypedDict):
    """Lookup a Brazilian company by 14-digit CNPJ (Receita Federal)."""

    # 14-digit Brazilian CNPJ (digits or formatted).
    cnpj: str


class _CalendarJobItemRequired(TypedDict):
    # Google property token. Get one from `POST /v1/search` — it is the `token` on each match. Looks like `ChUIoben…
    token: str


class _CalendarJobItemOptional(TypedDict, total=False):
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit to derive it from `cur…
    market: Optional[Union["Market52", str]]
    # Two-letter `gl` override. Normally set by `market`.
    country: Optional[Union["Country", str]]
    # ISO currency for the returned prices. It is part of the request, so it does not depend on where the request i…
    currency: Optional[Union["Currency39", str]]
    # Nights to price, starting at `start`. Max 330.
    days: int
    # First stay date. Defaults to tomorrow.
    start: Optional[str]
    # Occupancy. Any value 1-8 works. Children are not supported by the calendar.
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
    # Spot-check this many nights against the per-OTA offers page and return a `source_check` block. The calendar g…
    verify_sources: int
    # Return only essential fields per night (stay_date, rate, rate_total, rate_including_vat, currency, rates_incl…
    compact: bool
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
    # Optional public HTTPS endpoint. A signed `job.completed` event is POSTed after the batch finishes. Verify `x-…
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
    # ISO currency for the returned prices. It is part of the request, so it does not depend on where the request i…
    currency: Optional[Union["Currency39", str]]
    # Nights to price, starting at `start`. Max 330.
    days: int
    # First stay date. Defaults to tomorrow.
    start: Optional[str]
    # Occupancy. Any value 1-8 works. Children are not supported by the calendar.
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
    # Spot-check this many nights against the per-OTA offers page and return a `source_check` block. The calendar g…
    verify_sources: int
    # Return only essential fields per night (stay_date, rate, rate_total, rate_including_vat, currency, rates_incl…
    compact: bool


class CalendarRequest(_CalendarRequestRequired, _CalendarRequestOptional):
    """A forward horizon of nightly rates for one property."""


class CaliforniaBarAttorneyRequest(TypedDict):
    """Read full California State Bar attorney profile including email, law school, and status history."""

    # California State Bar number (e.g. '230000').
    bar_number: str


class _CaliforniaBarSearchRequestRequired(TypedDict):
    # Attorney name or California Bar number (e.g. 'Smith', '230000').
    query: str


class _CaliforniaBarSearchRequestOptional(TypedDict, total=False):
    # Maximum attorneys to return (1-100).
    limit: int


class CaliforniaBarSearchRequest(_CaliforniaBarSearchRequestRequired, _CaliforniaBarSearchRequestOptional):
    """Search California State Bar licensed attorneys by name or Bar number."""


class _CapterraReviewsRequestRequired(TypedDict):
    # The product's Capterra id (`product_id` from `POST /v1/capterra/search`, the number in `capterra.com/p/<id>/<…
    product: str


class _CapterraReviewsRequestOptional(TypedDict, total=False):
    # Review page, 25 reviews each.
    page: int


class CapterraReviewsRequest(_CapterraReviewsRequestRequired, _CapterraReviewsRequestOptional):
    """One page (25) of a Capterra product's reviews, newest first."""


class _CapterraSearchRequestRequired(TypedDict):
    # Product or company name, as you would type it into Capterra's search box.
    query: str


class _CapterraSearchRequestOptional(TypedDict, total=False):
    # Most products to return.
    limit: int


class CapterraSearchRequest(_CapterraSearchRequestRequired, _CapterraSearchRequestOptional):
    """Capterra product search: find a product's id by its name."""


class CarGurusListingRequest(TypedDict, total=False):
    """One CarGurus vehicle listing in full, by listing_id or URL."""

    # Numeric CarGurus listing_id from /v1/cargurus/search.
    listing_id: Optional[str]
    # A cargurus.com vehicle detail URL containing listingId.
    url: Optional[str]


class _CarGurusSearchRequestRequired(TypedDict):
    # 5-digit US ZIP code for distance search.
    zip_code: str


class _CarGurusSearchRequestOptional(TypedDict, total=False):
    # Search radius in miles (10-500).
    distance: int
    # Explicit CarGurus make ('m7') or model ('d292') entity id.
    entity_id: Optional[str]
    # Vehicle make name (e.g. 'Toyota', 'Honda', 'BMW').
    make: Optional[str]
    # Vehicle model name (e.g. 'Camry', 'CR-V', 'Model 3').
    model: Optional[str]
    # Body type filter: sedan, suv, truck, coupe, hatchback, minivan, convertible, wagon, van.
    body_type: Optional[str]
    # Inventory condition: used, new, or all.
    condition: str
    # Minimum price in USD.
    min_price: Optional[int]
    # Maximum price in USD.
    max_price: Optional[int]
    # Minimum model year.
    min_year: Optional[int]
    # Maximum model year.
    max_year: Optional[int]
    # Maximum mileage.
    max_mileage: Optional[int]
    # Sort order: best_match, price_asc, price_desc, mileage_asc, distance.
    sort: str
    # Result page (1-50).
    page: int
    # Listings per page (1-48).
    page_size: int


class CarGurusSearchRequest(_CarGurusSearchRequestRequired, _CarGurusSearchRequestOptional):
    """CarGurus US vehicle listings search."""


class _CarLocationsRequestRequired(TypedDict):
    # Airport code, airport, city, station or address, as typed into the site's own search box.
    query: str


class _CarLocationsRequestOptional(TypedDict, total=False):
    # Most results returned.
    limit: int


class CarLocationsRequest(_CarLocationsRequestRequired, _CarLocationsRequestOptional):
    """Find the place or branch ids a car-rental search takes."""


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


class CfpbComplaintRequest(TypedDict):
    """Read a single US CFPB consumer complaint record by ID."""

    # Numeric CFPB complaint ID (e.g. '9995967') or detail URL.
    complaint_id: str


class CfpbSearchRequest(TypedDict, total=False):
    """Search US CFPB consumer complaints against banks, lenders, and fintechs."""

    # Free-text search term across complaint narratives and metadata.
    query: Optional[str]
    # Exact or partial financial company name (e.g. 'WELLS FARGO & COMPANY', 'EQUIFAX, INC.').
    company: Optional[str]
    # Optional CFPB product category (e.g. 'Credit card', 'Mortgage', 'Checking or savings account').
    product: Optional[str]
    # Optional 2-letter US state code (e.g. 'CA', 'NY', 'TX').
    state: Optional[str]
    # Optional earliest date received (YYYY-MM-DD).
    date_from: Optional[str]
    # Optional latest date received (YYYY-MM-DD).
    date_to: Optional[str]
    # Only return complaints with published consumer narratives.
    has_narrative: bool
    # Complaints per page (1-100).
    limit: int
    # Pagination offset (0-9900).
    offset: int


class ClinicalTrialsSearchRequest(TypedDict, total=False):
    """Search ClinicalTrials.gov v2 clinical studies."""

    # Disease or medical condition (e.g. `diabetes`, `lung cancer`, `obesity`).
    condition: Optional[str]
    # Drug, therapy, device, or intervention name (e.g. `semaglutide`, `pembrolizumab`).
    intervention: Optional[str]
    # Lead sponsor or pharmaceutical company (e.g. `Pfizer`, `Eli Lilly`, `Novartis`).
    sponsor: Optional[str]
    # Recruitment status filter: `RECRUITING`, `NOT_YET_RECRUITING`, `ACTIVE_NOT_RECRUITING`, `COMPLETED`, `TERMINA…
    status: Optional[str]
    # Trial site city, state, or country (e.g. `Boston`, `United States`).
    location: Optional[str]
    # Cursor token returned by `next_page_token` to fetch the next page.
    page_token: Optional[str]
    # Studies per page (1-100).
    limit: int


class ClinicalTrialsStudyRequest(TypedDict):
    """Fetch a single ClinicalTrials.gov v2 study record by NCT ID."""

    # ClinicalTrials.gov NCT identifier or study URL (e.g. `NCT04280705`).
    nct_id: str


class ClutchCompanyRequest(TypedDict, total=False):
    """One Clutch.co B2B agency profile in full, by slug or profile URL."""

    # Company slug after /profile/ in a Clutch.co link (e.g. 'bairesdev').
    slug: Optional[str]
    # A clutch.co/profile/<slug> URL.
    url: Optional[str]


class ClutchDirectoryRequest(TypedDict, total=False):
    """One page (up to 50) of Clutch.co B2B agency directory listings."""

    # Clutch.co directory category path (e.g. 'developers', 'developers/new-york', 'us/developers', 'agencies/digit…
    category: Optional[str]
    # A clutch.co directory page URL (alternative to category).
    url: Optional[str]
    # Result page (1-1000, up to 50 agencies per page).
    page: int
    # Minimum project budget filter (e.g. '10000', '25000', '50000').
    min_budget: Optional[str]
    # Hourly rate filter (e.g. '25-49', '50-99', '100-149').
    hourly_rate: Optional[str]
    # Company size filter (e.g. '10-49', '50-249', '250-999').
    agency_size: Optional[str]
    # Minimum verified review count.
    min_reviews: Optional[int]
    # Optional Clutch.co sort order (e.g. 'reviews', 'rating', 'hourly_rate').
    sort_by: Optional[str]


class ClutchReviewsRequest(TypedDict, total=False):
    """Verified B2B client reviews of one Clutch.co company, 10 per page."""

    # Company slug after /profile/ in a Clutch.co link (e.g. 'bairesdev').
    slug: Optional[str]
    # A clutch.co/profile/<slug> URL.
    url: Optional[str]
    # Review page (1-500, 10 reviews per page).
    page: int


class ClutchSearchRequest(TypedDict):
    """Search Clutch.co for matching B2B companies and directory categories."""

    # Agency name, technology, or service keyword.
    query: str


class CmsHospitalsSearchRequest(TypedDict, total=False):
    """Search US Medicare-certified hospitals from official CMS Provider Data."""

    # Hospital name keyword (e.g. `Mayo`, `Mount Sinai`, `Memorial`).
    query: Optional[str]
    # 2-letter US state abbreviation (e.g. `NY`, `CA`, `TX`, `FL`).
    state: Optional[str]
    # Optional US city filter (e.g. `Boston`, `Chicago`).
    city: Optional[str]
    # Optional facility type filter (e.g. `Acute Care`, `Critical Access`, `Childrens`).
    hospital_type: Optional[str]
    # Optional CMS Overall Star Rating filter (1-5).
    overall_rating: Optional[int]
    # Zero-based pagination offset.
    offset: int
    # Hospitals per page (1-100).
    limit: int


class CodeViolationsSearchRequest(TypedDict, total=False):
    """Search Chicago municipal building code violations."""

    # Address, ordinance, or violation keyword.
    query: Optional[str]
    # Optional violation status filter.
    status: Optional[Union[Literal["OPEN", "COMPLIED", "NO ENTRY"], str]]
    # Maximum violations to return (1-100).
    limit: int


class CoinGeckoCoinRequest(TypedDict):
    """Read complete CoinGecko token fundamentals, links, supply, and market metrics."""

    # CoinGecko coin ID (e.g. 'bitcoin', 'ethereum', 'solana') or coingecko.com URL.
    coin_id: str


class CoinGeckoMarketsRequest(TypedDict, total=False):
    """List top cryptocurrencies with live price, market cap, 24h volume, and ATH metrics."""

    # Target fiat or crypto quote currency (e.g. 'usd', 'eur', 'btc').
    vs_currency: str
    # Optional CoinGecko category slug (e.g. 'decentralized-finance-defi', 'layer-1').
    category: Optional[str]
    # Sort order.
    order: Union[Literal["market_cap_desc", "market_cap_asc", "volume_desc", "volume_asc", "id_asc", "id_desc"], str]
    # 1-based page number (1-50).
    page: int
    # Coins per page (1-100).
    limit: int


class _CoinGeckoSearchRequestRequired(TypedDict):
    # Coin name or ticker symbol (e.g. 'solana', 'btc', 'chainlink').
    query: str


class _CoinGeckoSearchRequestOptional(TypedDict, total=False):
    # Maximum coins to return (1-50).
    limit: int


class CoinGeckoSearchRequest(_CoinGeckoSearchRequestRequired, _CoinGeckoSearchRequestOptional):
    """Search CoinGecko coins and exchanges by keyword or ticker symbol."""


class _CoinPaprikaSearchRequestRequired(TypedDict):
    # Coin name, ticker symbol, or exchange name (e.g. 'bitcoin', 'sol', 'binance').
    query: str


class _CoinPaprikaSearchRequestOptional(TypedDict, total=False):
    # Maximum matches per entity type (1-100).
    limit: int


class CoinPaprikaSearchRequest(_CoinPaprikaSearchRequestRequired, _CoinPaprikaSearchRequestOptional):
    """Search cryptocurrencies and exchanges on CoinPaprika."""


class CoinPaprikaTickersRequest(TypedDict, total=False):
    """Fetch top cryptocurrency tickers with market cap, 24h volume, beta, and ATH drawdown."""

    # Quote currency code (e.g. 'USD', 'EUR', 'BTC').
    quotes: str
    # Number of top-ranked tickers to return (1-250).
    limit: int


class ComexStatMetadataRequest(TypedDict, total=False):
    """Look up Brazil ComexStat filter codes and latest data release date."""

    # Dimension table to look up.
    filter_name: Union[Literal["country", "economicBlock", "state", "via", "urf", "ncm", "subHeading", "heading", "chapter"], str]
    # Optional substring filter on code or label (e.g. 'United', 'coffee', '2710').
    query: Optional[str]
    # Label language.
    language: Union[Literal["en", "pt", "es"], str]
    # Maximum filter values to return (1-200).
    limit: int


class ComexStatTradeRequest(TypedDict, total=False):
    """Query Brazil MDIC ComexStat bilateral import/export trade flows (USD FOB & KG)."""

    # Trade flow direction ('export' or 'import').
    flow: Union[Literal["export", "import"], str]
    # Start year-month in YYYY-MM format (e.g. '2026-01').
    period_from: str
    # End year-month in YYYY-MM format (e.g. '2026-10').
    period_to: str
    # Breakdown dimensions (default: ['country']).
    details: Optional[List[Union[Literal["country", "economicBlock", "state", "via", "urf", "ncm", "subHeading", "heading", "chapter"], str]]]
    # Optional ComexStat partner country IDs (from /v1/comexstat/metadata).
    country_ids: Optional[List[str]]
    # Optional Brazilian state (UF) IDs.
    state_ids: Optional[List[str]]
    # Optional 8-digit NCM commodity codes.
    ncm_codes: Optional[List[str]]
    # Optional 4-digit HS heading (SH4) codes.
    heading_codes: Optional[List[str]]
    # When true, break down rows by individual month instead of yearly totals.
    month_detail: bool
    # Response label language.
    language: Union[Literal["en", "pt", "es"], str]
    # Maximum aggregated rows to return (1-500).
    limit: int


class CompaniesHouseCompanyRequest(TypedDict):
    """Read a UK company overview from Companies House."""

    # UK company number (e.g. '09446231') or Companies House URL.
    company: str


class _CompaniesHouseFilingsRequestRequired(TypedDict):
    # UK company number or Companies House URL.
    company: str


class _CompaniesHouseFilingsRequestOptional(TypedDict, total=False):
    # Result page (1-based).
    page: int


class CompaniesHouseFilingsRequest(_CompaniesHouseFilingsRequestRequired, _CompaniesHouseFilingsRequestOptional):
    """List statutory filing history for a UK company."""


class _CompaniesHouseOfficersRequestRequired(TypedDict):
    # UK company number or Companies House URL.
    company: str


class _CompaniesHouseOfficersRequestOptional(TypedDict, total=False):
    # Result page (1-based).
    page: int


class CompaniesHouseOfficersRequest(_CompaniesHouseOfficersRequestRequired, _CompaniesHouseOfficersRequestOptional):
    """List directors and secretaries for a UK company."""


class _CompaniesHouseSearchRequestRequired(TypedDict):
    # UK company name or number.
    query: str


class _CompaniesHouseSearchRequestOptional(TypedDict, total=False):
    # Result page (1-based, 20 companies per page).
    page: int


class CompaniesHouseSearchRequest(_CompaniesHouseSearchRequestRequired, _CompaniesHouseSearchRequestOptional):
    """Search UK Companies House by company name or number."""


class _CompanyDomainRequestRequired(TypedDict):
    # Company name to resolve (for example `Stripe`, `Datadog`, `Deutsche Telekom AG`).
    company_name: str


class _CompanyDomainRequestOptional(TypedDict, total=False):
    # Optional ISO 3166-1 alpha-2 country hint (for example `US`, `DE`, `FR`, `AU`) used to prefer regional entitie…
    country: Optional[str]
    # Maximum number of alternative candidate domains to return (1-10, default 5).
    limit: int


class CompanyDomainRequest(_CompanyDomainRequestRequired, _CompanyDomainRequestOptional):
    """Resolve a company name to its canonical apex domain and website URL."""


class _CompareRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _CompareRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Booking slug. Omit to skip Booking entirely.
    booking_pagename: Optional[str]
    # Two-letter segment before the slug in the Booking URL.
    booking_country: Union["Country", str]
    # Hotels.com numeric id from `POST /v1/ota/hotels/search`. Omit to skip Hotels.com.
    hotels_property_id: Optional[str]
    # Hotels.com point-of-sale; also picks its currency.
    hotels_market: Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]
    # Agoda numeric id from `POST /v1/ota/agoda/search`. Omit to skip Agoda.
    agoda_property_id: Optional[str]
    # Expedia numeric id from `POST /v1/ota/expedia/search`. Omit to skip Expedia.
    expedia_property_id: Optional[str]
    # Expedia point-of-sale; also picks its currency.
    expedia_market: Union[Literal["CA", "US"], str]
    # Re-ask a sold-out Agoda stay at 2..7 nights to tell a minimum-stay restriction from a sell-out (Agoda reports…
    agoda_probe_min_stay: bool
    # Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the visitor's country - m…
    country_market: Optional[Union["CountryMarket", str]]


class CompareRequest(_CompareRequestRequired, _CompareRequestOptional):
    """One night across every source an identifier is supplied for."""


class _ComplianceSanctionsRequestRequired(TypedDict):
    # Person, company, vessel, or alias to screen.
    query: str


class _ComplianceSanctionsRequestOptional(TypedDict, total=False):
    # Sanctions lists to screen: `all`, `ofac` (US Treasury SDN), or `un` (UN Security Council).
    sources: Union[Literal["all", "ofac", "un"], str]
    # Optional entity type filter (e.g. `individual`, `entity`, `vessel`, `aircraft`).
    entity_type: Optional[str]
    # Maximum matches to return (1-100).
    limit: int


class ComplianceSanctionsRequest(_ComplianceSanctionsRequestRequired, _ComplianceSanctionsRequestOptional):
    """Screen a person, company, or vessel against official US OFAC SDN and UN Security Council sanctions lists."""


class CorporateLayoffsRequest(TypedDict, total=False):
    """US WARN Act corporate layoff notices (official state workforce agency filings)."""

    # US state code (currently `TX` — Texas Workforce Commission WARN feed).
    state: str
    # Optional case-insensitive company name filter.
    company: Optional[str]
    # Optional city name filter.
    city: Optional[str]
    # Optional earliest notice date (`YYYY-MM-DD`).
    since: Optional[str]
    # Optional minimum affected employee count.
    min_employees: Optional[int]
    # Maximum notices to return (1-200).
    limit: int


class CorporateNaicsRequest(TypedDict, total=False):
    """Official US Federal NAICS industry code hierarchy and search."""

    # 2- to 6-digit NAICS industry code (e.g. `54`, `5415`, `541511`). Omit to list all 20 top-level sectors.
    code: Optional[str]
    # Optional keyword filter on NAICS descriptions.
    query: Optional[str]


class _CraigslistSearchRequestRequired(TypedDict):
    # Craigslist city subdomain, e.g. newyork.
    city: str
    # Search keywords.
    query: str


class _CraigslistSearchRequestOptional(TypedDict, total=False):
    # Maximum listings to return. One Craigslist page holds up to about 350; the default returns all of them.
    limit: int


class CraigslistSearchRequest(_CraigslistSearchRequestRequired, _CraigslistSearchRequestOptional):
    """Response model."""


class CrexiBounds(TypedDict):
    """Map bounding box for Crexi geographic filtering."""

    # Southern latitude bound.
    lat_min: float
    # Northern latitude bound.
    lat_max: float
    # Western longitude bound.
    lng_min: float
    # Eastern longitude bound.
    lng_max: float


class CrexiPropertyRequest(TypedDict, total=False):
    """Fetch one Crexi commercial property detail record by URL or property_id."""

    # A crexi.com property URL (/properties/<id> or /lease/properties/<id>).
    url: Optional[str]
    # Crexi numeric asset id (from /v1/crexi/search).
    property_id: Optional[int]
    # Transaction mode ('sale' or 'lease'). Inferred from url when omitted; defaults to 'sale' with property_id.
    mode: Optional[Union[Literal["sale", "lease"], str]]
    # Fetch listing broker contacts.
    include_brokers: bool
    # Fetch full property photo gallery.
    include_gallery: bool


class CrexiSearchRequest(TypedDict, total=False):
    """Search Crexi commercial real-estate listings (for sale or for lease)."""

    # Listing transaction type: 'sale' or 'lease'.
    mode: Union[Literal["sale", "lease"], str]
    # Free-text US location: 'Austin, TX', 'TX', 'Texas', or '78701'.
    location: Optional[str]
    # City filter (overrides city in location).
    city: Optional[str]
    # US state code or name, e.g. 'TX'.
    state: Optional[str]
    # 5-digit US ZIP code.
    zip_code: Optional[str]
    # Commercial property types: Retail, Office, Industrial, Multifamily, Land, Hospitality, Mixed Use, etc.
    property_types: Optional[List[str]]
    # Minimum asking price (sale) or rate (lease).
    min_price: Optional[float]
    # Maximum asking price (sale) or rate (lease).
    max_price: Optional[float]
    # Minimum cap rate (%) for sale listings.
    min_cap_rate: Optional[float]
    # Maximum cap rate (%) for sale listings.
    max_cap_rate: Optional[float]
    # Minimum square footage.
    min_sqft: Optional[int]
    # Maximum square footage.
    max_sqft: Optional[int]
    # Optional map bounding box.
    bounds: Optional["CrexiBounds"]
    # Include unpriced / undisclosed-rate listings.
    include_unpriced: bool
    # Sort order.
    sort: Union[Literal["rank", "price", "newest", "updated", "sqft", "cap_rate", "rate"], str]
    # Sort direction.
    sort_direction: Union[Literal["desc", "asc"], str]
    # Maximum listings to return (1-100).
    limit: int
    # Pagination offset.
    offset: int


class CrossRefDoiRequest(TypedDict):
    """Look up bibliographic metadata and citation counts for one DOI."""

    # Digital Object Identifier (e.g. `10.1038/nature14539`) or `doi.org/...` URL.
    doi: str


class CrossRefSearchRequest(TypedDict, total=False):
    """Search 160M+ scholarly works and DOIs in CrossRef."""

    # Bibliographic search keywords, title, or author (e.g. `CRISPR gene editing`).
    query: Optional[str]
    # Optional CrossRef type filter (e.g. `journal-article`, `proceedings-article`, `book-chapter`, `posted-content…
    work_type: Optional[str]
    # Optional minimum publication year (e.g. `2022`).
    from_year: Optional[int]
    # Sort field: `relevance`, `is-referenced-by-count`, `published`, `updated`, or `deposited`.
    sort: str
    # Zero-based pagination offset.
    offset: int
    # Works per page (1-100).
    limit: int


class _CruisePortRequestRequired(TypedDict):
    # Port name ('Miami'), CruiseMapper port URL or port id.
    port: Union[str, int]


class _CruisePortRequestOptional(TypedDict, total=False):
    # YYYY-MM. Default: the current month.
    month: Optional[str]


class CruisePortRequest(_CruisePortRequestRequired, _CruisePortRequestOptional):
    """One cruise port's ship calls for a month."""


class CruisePositionsRequest(TypedDict, total=False):
    """Latest reported positions of tracked cruise ships."""

    # Only ships of this cruise line (name or id), or of this operating brand (e.g. 'MOBY LINES').
    line: Optional[Union[str, int]]
    # Box south edge.
    min_lat: Optional[float]
    # Box north edge.
    max_lat: Optional[float]
    # Box west edge.
    min_lon: Optional[float]
    # Box east edge (must be greater than min_lon).
    max_lon: Optional[float]


class CruiseSearchRequest(TypedDict, total=False):
    """One page of cruises matching the filters, earliest departure first."""

    # Destination region, by name or id, e.g. 'Bahamas - Caribbean - Bermuda' (8), 'Alaska' (22), 'Mediterranean -…
    region: Optional[Union[str, int]]
    # Cruise theme, by name or id, e.g. 'Christmas', 'New Year', 'Transatlantic', 'Panama Canal', 'Reposition Sprin…
    cruise_type: Optional[Union[str, int]]
    # Port the cruise leaves from: a port name ('Miami'), a CruiseMapper port URL or a port id.
    departure_port: Optional[Union[str, int]]
    # A port the cruise visits: name, CruiseMapper port URL or port id.
    port_of_call: Optional[Union[str, int]]
    # Ship name ('Wonder Of The Seas'), CruiseMapper ship URL or ship id.
    ship: Optional[Union[str, int]]
    # Cruise line name ('Royal Caribbean'), CruiseMapper cruise-line URL or line id.
    line: Optional[Union[str, int]]
    # Cruise length in nights.
    nights: Union[Literal["any", "1-2", "3-5", "6-10", "11-14", "15+"], str]
    # YYYY-MM. Lists cruises departing on or after the first day of this month (results are sorted by departure dat…
    month: Optional[str]
    # Highest price per person in USD (up to 10000). Cruises with no listed price are still included, with price_us…
    max_price_usd: Optional[int]
    # Result page, 15 cruises per page.
    page: int
    # Also return each cruise's day-by-day itinerary (ports, dates, arrival and departure times), route distance in…
    include_itinerary: bool


class CruiseShipRequest(TypedDict):
    """One cruise ship's specifications, position and schedule."""

    # Ship name, CruiseMapper ship URL or ship id.
    ship: Union[str, int]


class _CryptoPerpsFundingRequestRequired(TypedDict):
    # Base crypto ticker or USDT pair (e.g. 'BTC', 'ETH', 'SOL', 'BTCUSDT').
    symbol: str


class _CryptoPerpsFundingRequestOptional(TypedDict, total=False):
    # Optional subset of exchanges to query (defaults to all three: binance, bybit, okx).
    exchanges: Optional[List[Union[Literal["binance", "bybit", "okx"], str]]]


class CryptoPerpsFundingRequest(_CryptoPerpsFundingRequestRequired, _CryptoPerpsFundingRequestOptional):
    """Fetch cross-exchange perpetual funding rates, annualized APR, and open interest."""


class CryptoPerpsMarketsRequest(TypedDict, total=False):
    """Screen top USDT perpetual futures contracts by open interest, funding rate, or 24h volume."""

    # Derivatives exchange to screen.
    exchange: Union[Literal["bybit", "binance"], str]
    # Ranking metric.
    sort_by: Union[Literal["open_interest_usd", "funding_rate_desc", "funding_rate_asc", "volume_24h_usd"], str]
    # Maximum contracts to return (1-100).
    limit: int


class DefiLlamaChainsRequest(TypedDict, total=False):
    """List blockchains ranked by Total Value Locked (TVL) on DefiLlama."""

    # Maximum blockchains to return (1-100).
    limit: int


class DefiLlamaProtocolRequest(TypedDict):
    """Read one DefiLlama protocol's chain TVL breakdown, audits, funding raises, and links."""

    # DefiLlama protocol slug (e.g. 'aave', 'lido', 'uniswap') or defillama.com URL.
    slug: str


class DefiLlamaProtocolsRequest(TypedDict, total=False):
    """List and filter DeFi protocols ranked by Total Value Locked (TVL)."""

    # Optional protocol name, slug, or token symbol filter.
    query: Optional[str]
    # Optional DeFi category (e.g. 'Lending', 'Dexes', 'Liquid Staking', 'Bridge').
    category: Optional[str]
    # Optional blockchain filter (e.g. 'Ethereum', 'Solana', 'Arbitrum', 'Base').
    chain: Optional[str]
    # Optional minimum TVL in USD.
    min_tvl: Optional[float]
    # Maximum protocols to return (1-100).
    limit: int


class DexScreenerPairRequest(TypedDict, total=False):
    """Read real-time market data for a single DEX trading pair."""

    # Chain ID (e.g. 'solana', 'ethereum', 'base'). Required unless url is provided.
    chain_id: Optional[str]
    # DEX pair/pool address. Required unless url is provided.
    pair_address: Optional[str]
    # Full dexscreener.com pair URL instead of chain_id + pair_address.
    url: Optional[str]


class _DexScreenerSearchRequestRequired(TypedDict):
    # Token symbol, name, pair (e.g. 'SOL/USDC'), or contract address.
    query: str


class _DexScreenerSearchRequestOptional(TypedDict, total=False):
    # Optional chain filter (e.g. 'solana', 'ethereum', 'base', 'arbitrum', 'bsc').
    chain_id: Optional[str]
    # Maximum pairs to return (1-50).
    limit: int


class DexScreenerSearchRequest(_DexScreenerSearchRequestRequired, _DexScreenerSearchRequestOptional):
    """Search DEX trading pairs across 80+ blockchains on DEXScreener."""


class _DexScreenerTokenRequestRequired(TypedDict):
    # Token mint or contract address.
    token_address: str


class _DexScreenerTokenRequestOptional(TypedDict, total=False):
    # Optional chain ID (e.g. 'solana', 'ethereum', 'base').
    chain_id: Optional[str]
    # Maximum pairs to return (1-50).
    limit: int


class DexScreenerTokenRequest(_DexScreenerTokenRequestRequired, _DexScreenerTokenRequestOptional):
    """List all active DEX pairs for a token contract address."""


class DiceJobRequest(TypedDict, total=False):
    """One Dice.com job posting in full."""

    # Full Dice job detail URL.
    url: Optional[str]
    # Dice job UUID/ID when url is omitted.
    job_id: Optional[str]


class DiceJobsRequest(TypedDict, total=False):
    """Dice.com US technology job search."""

    # Keywords, skills, or job title (e.g. 'python', 'machine learning').
    query: Optional[str]
    # US city, state, or ZIP code (e.g. 'New York, NY', 'Austin, TX').
    location: Optional[str]
    # Search radius in miles around location.
    radius: Optional[int]
    # Employment type filter.
    employment_type: Optional[Union[Literal["FULLTIME", "PARTTIME", "CONTRACTS", "THIRD_PARTY"], str]]
    # When true, return only remote jobs.
    work_from_home: Optional[bool]
    # Freshness filter: ONE (today), THREE (last 3 days), or SEVEN (last 7 days).
    posted_date: Optional[Union[Literal["ONE", "THREE", "SEVEN"], str]]
    # Optional employer type filter (e.g. 'Direct Hire', 'Recruiter').
    employer_type: Optional[str]
    # When true, return only jobs open to work-visa sponsorship.
    willing_to_sponsor: Optional[bool]
    # When true, return only Easy Apply listings.
    easy_apply: Optional[bool]
    # Sort order: 'relevance' or 'date'.
    sort: Union[Literal["relevance", "date"], str]
    # Result page (1-based).
    page: int
    # Jobs per page (1-100).
    page_size: int


class _DiceSearchRequestRequired(TypedDict):
    # Dice city slug: london, new-york, berlin, paris, ...
    city: str


class _DiceSearchRequestOptional(TypedDict, total=False):
    # Optional date YYYY-MM-DD
    date: Optional[str]


class DiceSearchRequest(_DiceSearchRequestRequired, _DiceSearchRequestOptional):
    """The first page (up to 30) of Dice events for a city."""


class _DiscoverCarsRequestRequired(TypedDict):
    # Pick-up date and local time, `YYYY-MM-DDTHH:MM`.
    pickup: str
    # Drop-off date and local time, `YYYY-MM-DDTHH:MM`; same place as pick-up.
    dropoff: str


class _DiscoverCarsRequestOptional(TypedDict, total=False):
    # Currency of every price.
    currency: str
    # Offers to return, cheapest first.
    limit: int
    # Airport code, airport or city name, looked up with DiscoverCars' own search box. A numeric DiscoverCars `plac…
    location: Optional[str]
    # DiscoverCars place id (LAX is 4798): `place_id` of a result from `POST /v1/cars/discovercars/locations`.
    place_id: Optional[int]
    # Driver's age.
    driver_age: int
    # Driver's country of residence (ISO code); some suppliers price by it.
    residence_country: str


class DiscoverCarsRequest(_DiscoverCarsRequestRequired, _DiscoverCarsRequestOptional):
    """Every DiscoverCars offer for one pick-up place and rental window."""


class _DockerHubRepositoryRequestRequired(TypedDict):
    # Repository name (e.g. 'nginx', 'bitnami/redis') or hub.docker.com URL.
    repository: str


class _DockerHubRepositoryRequestOptional(TypedDict, total=False):
    # Maximum recent image tags to include (0-50).
    tags_limit: int


class DockerHubRepositoryRequest(_DockerHubRepositoryRequestRequired, _DockerHubRepositoryRequestOptional):
    """Read Docker Hub repository pull count, stars, and recent published tags."""


class _DockerHubSearchRequestRequired(TypedDict):
    # Container image keyword (e.g. 'nginx', 'redis', 'python').
    query: str


class _DockerHubSearchRequestOptional(TypedDict, total=False):
    # 1-based page number (1-100).
    page: int
    # Repositories per page (1-100).
    limit: int


class DockerHubSearchRequest(_DockerHubSearchRequestRequired, _DockerHubSearchRequestOptional):
    """Search public Docker Hub container repositories."""


class _DomainLocationsRequestRequired(TypedDict):
    # Suburb, area, region or postcode, e.g. `Bondi Beach`, `Surry Hills NSW`, `3000`.
    query: str


class _DomainLocationsRequestOptional(TypedDict, total=False):
    # Most results returned.
    limit: int


class DomainLocationsRequest(_DomainLocationsRequestRequired, _DomainLocationsRequestOptional):
    """Find Domain.com.au location slugs by place name."""


class _DomainSearchRequestRequired(TypedDict):
    # Domain location slug (`sydney-nsw-2000`, `eastern-suburbs-nsw`) or a place name (`Bondi Beach`, `Surry Hills…
    location: str


class _DomainSearchRequestOptional(TypedDict, total=False):
    # sale or rent.
    mode: str
    # Result page.
    page: int


class DomainSearchRequest(_DomainSearchRequestRequired, _DomainSearchRequestOptional):
    """One page of Domain.com.au listings."""


class DomainsIntelRequest(TypedDict):
    """RDAP registration metadata and live DNS / MX / SPF / DMARC intelligence for any domain."""

    # Domain name or URL (e.g. `stripe.com`).
    domain: str


class DomainsLogoRequest(TypedDict):
    """Resolve company logo, apple-touch-icon, high-res favicon, and og:image URLs for any domain."""

    # Domain name or URL (e.g. `stripe.com`).
    domain: str


class DraftKingsContestsRequest(TypedDict, total=False):
    """List live DraftKings DFS contests ranked by prize pool."""

    # DraftKings sport code.
    sport: Union["Sport", str]
    # Optional DraftKings draft group (slate) ID to filter contests.
    draft_group_id: Optional[int]
    # Return only guaranteed prize pool (GPP) contests.
    guaranteed_only: bool
    # Optional minimum prize pool in USD.
    min_prize_pool: Optional[float]
    # Optional maximum entry fee in USD.
    max_entry_fee: Optional[float]
    # Maximum contests to return (1-200).
    limit: int


class _DraftKingsSalariesRequestRequired(TypedDict):
    # DraftKings draft group (slate) ID from /v1/draftkings/slates.
    draft_group_id: int


class _DraftKingsSalariesRequestOptional(TypedDict, total=False):
    # Optional position filter (e.g. 'PG', 'QB', 'C', 'WR').
    position: Optional[str]
    # Optional team abbreviation filter (e.g. 'MIL', 'LAL', 'KC').
    team: Optional[str]
    # Maximum players to return (1-500).
    limit: int


class DraftKingsSalariesRequest(_DraftKingsSalariesRequestRequired, _DraftKingsSalariesRequestOptional):
    """Fetch the DFS player salary pool, positions, injury status and FPPG for a DraftKings slate."""


class DraftKingsSlatesRequest(TypedDict, total=False):
    """List active DraftKings DFS slates (draft groups) for a sport."""

    # DraftKings sport code (e.g. 'NBA', 'NFL', 'MLB', 'NHL', 'PGA', 'SOC').
    sport: Union["Sport", str]
    # Maximum slates to return (1-100).
    limit: int


class DribbbleDesignersRequest(TypedDict, total=False):
    """Search Dribbble designers and design agencies."""

    # Skill, keyword, or specialty (e.g. 'saas', 'branding', 'webflow').
    query: Optional[str]
    # Optional city or country filter.
    location: Optional[str]
    # Result page (1-based).
    page: int


class DribbbleProfileRequest(TypedDict):
    """Read a public Dribbble designer profile and published shots."""

    # Dribbble username (e.g. 'ramotion') or profile URL.
    username: str


class _DuckDuckGoImagesRequestRequired(TypedDict):
    # Search query.
    q: str


class _DuckDuckGoImagesRequestOptional(TypedDict, total=False):
    # DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for no region).
    region: Optional[str]
    # Safe search: 'strict' or 'off' ('moderate' is strict for images).
    safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]]
    # Image size.
    size: Optional[Union[Literal["Small", "Medium", "Large", "Wallpaper"], str]]
    # 'color' (any colour), 'Monochrome' or a colour.
    color: Optional[Union["Color", str]]
    # Image type: photo, clip art, animated GIF, transparent background or line drawing.
    type: Optional[Union[Literal["photo", "clipart", "gif", "transparent", "line"], str]]
    # Image shape.
    layout: Optional[Union[Literal["Square", "Tall", "Wide"], str]]
    # Usage rights the image is published under.
    license: Optional[Union[Literal["any", "Public", "Share", "ShareCommercially", "Modify", "ModifyCommercially"], str]]
    # Only images from the past day, week, month or year.
    time: Optional[Union[Literal["d", "w", "m", "y"], str]]
    # Result page.
    page: int


class DuckDuckGoImagesRequest(_DuckDuckGoImagesRequestRequired, _DuckDuckGoImagesRequestOptional):
    """DuckDuckGo images, about 100 a page, with DuckDuckGo's image filters."""


class _DuckDuckGoNewsRequestRequired(TypedDict):
    # Search query.
    q: str


class _DuckDuckGoNewsRequestOptional(TypedDict, total=False):
    # DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for no region).
    region: Optional[str]
    # Safe search: 'strict', 'moderate' (DuckDuckGo's default) or 'off'.
    safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]]
    # Only stories from the past day (d), week (w) or month (m).
    time: Optional[Union[Literal["d", "w", "m"], str]]
    # Result page.
    page: int


class DuckDuckGoNewsRequest(_DuckDuckGoNewsRequestRequired, _DuckDuckGoNewsRequestOptional):
    """DuckDuckGo news stories, about 30 a page."""


class _DuckDuckGoSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _DuckDuckGoSearchRequestOptional(TypedDict, total=False):
    # DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for no region).
    region: Optional[str]
    # Safe search: 'strict', 'moderate' (DuckDuckGo's default) or 'off'.
    safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]]
    # Only pages from the past day (d), week (w), month (m) or year (y).
    time: Optional[Union[Literal["d", "w", "m", "y"], str]]
    # Result page.
    page: int


class DuckDuckGoSearchRequest(_DuckDuckGoSearchRequestRequired, _DuckDuckGoSearchRequestOptional):
    """DuckDuckGo web results: 10 on page 1, about 15 on later pages."""


class _EarningsCalendarRequestRequired(TypedDict):
    # The report day.
    day: str


class _EarningsCalendarRequestOptional(TypedDict, total=False):
    # Most companies returned, largest market cap first.
    limit: int


class EarningsCalendarRequest(_EarningsCalendarRequestRequired, _EarningsCalendarRequestOptional):
    """Every US company due to report earnings on one day."""


class _EbaySearchRequestRequired(TypedDict):
    # Search terms, as typed into eBay.
    q: str


class _EbaySearchRequestOptional(TypedDict, total=False):
    # Which eBay site: US (ebay.com), GB, DE, AU, CA, FR, IT or ES. Prices are in that site's currency.
    market: str
    # Result page.
    page: int
    # best_match, price_low, price_high, newly_listed or ending_soonest.
    sort: str
    # new or used.
    condition: Optional[str]
    # auction or buy_it_now.
    buying_format: Optional[str]
    # Minimum price.
    min_price: Optional[float]
    # Maximum price.
    max_price: Optional[float]


class EbaySearchRequest(_EbaySearchRequestRequired, _EbaySearchRequestOptional):
    """One page (up to 60) of eBay search results."""


class EmailDisposableRequest(TypedDict):
    """Check whether an email address or domain is a disposable/throwaway or free webmail provider."""

    # Email address or domain name to check against 11,000+ known disposable domains.
    email_or_domain: str


class _EmailVerifyBatchRequestRequired(TypedDict):
    # List of 1-100 email addresses to validate (max 25 when check_mailbox=true).
    emails: List[str]


class _EmailVerifyBatchRequestOptional(TypedDict, total=False):
    # Run live mailbox-level deliverability checks (max 25 emails; holds up to 10 credits/email, settled from actua…
    check_mailbox: bool


class EmailVerifyBatchRequest(_EmailVerifyBatchRequestRequired, _EmailVerifyBatchRequestOptional):
    """Verify up to 100 email addresses via DNS (or up to 25 with live mailbox checks) in one batch."""


class _EmailVerifyRequestRequired(TypedDict):
    # Email address to validate (e.g. 'satya@microsoft.com').
    email: str


class _EmailVerifyRequestOptional(TypedDict, total=False):
    # Run live mailbox-level deliverability check (holds up to 10 credits, settled from actual cost; requires paid…
    check_mailbox: bool


class EmailVerifyRequest(_EmailVerifyRequestRequired, _EmailVerifyRequestOptional):
    """Verify a single email address via RFC syntax, DNS MX, SPF, DMARC, disposable/role detection and optional live mailbox check."""


class EmpireFlippersRequest(TypedDict, total=False):
    """Online businesses for sale on Empire Flippers, or the ones sold."""

    # `for_sale`, `sold` (comparables: asking price and multiple at sale) or `pending_sold`.
    status: Union[Literal["for_sale", "sold", "pending_sold"], str]
    # One business model as the marketplace names it: `SaaS`, `eCommerce`, `Amazon FBA`, `Subscription`, `Applicati…
    monetization: Optional[str]
    # One niche: `Business`, `Technology`, `Health & Fitness`, `Home`.
    niche: Optional[str]
    # Words in the title or summary.
    query: Optional[str]
    # Lowest asking price in USD.
    min_price: Optional[int]
    # Highest asking price in USD.
    max_price: Optional[int]
    # Page number.
    page: int
    # Listings per page.
    limit: int
    # Add each listing's monthly revenue, expenses and profit.
    include_monthly: bool


class EpaEchoFacilitiesRequest(TypedDict, total=False):
    """Search US EPA ECHO regulated facilities and environmental compliance history."""

    # Facility or operator name substring.
    name: Optional[str]
    # US city name (e.g. 'Boston', 'Houston').
    city: Optional[str]
    # 2-letter US state code (e.g. 'MA', 'TX', 'CA').
    state: Optional[str]
    # 5-digit US ZIP code.
    zip_code: Optional[str]
    # NAICS industry code prefix (e.g. '325' chemical manufacturing).
    naics: Optional[str]
    # When true, return only facilities with quarters in noncompliance.
    significant_noncompliance_only: bool
    # 1-based page number (1-100).
    page: int
    # Facilities per page (1-100).
    limit: int


class EpaEchoFacilityRequest(TypedDict):
    """Read an EPA ECHO Detailed Facility Report (DFR) by Registry ID."""

    # Numeric EPA FRS Registry ID (e.g. '3602345822') or echo.epa.gov DFR URL.
    registry_id: str


class _EspnNewsRequestRequired(TypedDict):
    # League alias ('atp', 'wta', 'nba', 'nfl', 'epl', 'ucl', 'ufc', 'f1') or ESPN league slug.
    league: str


class _EspnNewsRequestOptional(TypedDict, total=False):
    # Optional ESPN sport slug; inferred automatically for built-in aliases.
    sport: Optional[str]
    # Maximum news articles to return (1-50).
    limit: int


class EspnNewsRequest(_EspnNewsRequestRequired, _EspnNewsRequestOptional):
    """Fetch latest ESPN news headlines and articles for a league."""


class _EspnScoreboardRequestRequired(TypedDict):
    # League alias ('atp', 'wta', 'nba', 'nfl', 'mlb', 'nhl', 'epl', 'ucl', 'laliga', 'bundesliga', 'mls', 'ufc', '…
    league: str


class _EspnScoreboardRequestOptional(TypedDict, total=False):
    # Optional ESPN sport slug ('tennis', 'basketball', 'football', 'baseball', 'hockey', 'soccer', 'mma'). Inferre…
    sport: Optional[str]
    # Optional date filter in YYYYMMDD or YYYY-MM-DD format (e.g. '20261224').
    dates: Optional[str]
    # Maximum events/matches to return (1-200).
    limit: int


class EspnScoreboardRequest(_EspnScoreboardRequestRequired, _EspnScoreboardRequestOptional):
    """Fetch live or scheduled ESPN scores, match results, and linescores."""


class _EspnStandingsRequestRequired(TypedDict):
    # League alias ('epl', 'nba', 'nfl', 'mlb', 'nhl', 'laliga', 'bundesliga', 'seriea', 'mls') or ESPN league slug.
    league: str


class _EspnStandingsRequestOptional(TypedDict, total=False):
    # Optional ESPN sport slug; inferred automatically for built-in aliases.
    sport: Optional[str]
    # Optional season year (e.g. 2026).
    season: Optional[int]


class EspnStandingsRequest(_EspnStandingsRequestRequired, _EspnStandingsRequestOptional):
    """Fetch ESPN league standings tables by conference/division."""


class EstoniaCompaniesCompanyRequest(TypedDict):
    """Read full Estonian Äriregister company profile by registry code or URL."""

    # Estonian 8-digit registry code (e.g. '17449106') or full ariregister.rik.ee URL.
    reg_code: str


class _EstoniaCompaniesSearchRequestRequired(TypedDict):
    # Company name or 8-digit Estonian registry code.
    query: str


class _EstoniaCompaniesSearchRequestOptional(TypedDict, total=False):
    # Maximum companies to return (1-50).
    limit: int


class EstoniaCompaniesSearchRequest(_EstoniaCompaniesSearchRequestRequired, _EstoniaCompaniesSearchRequestOptional):
    """Search Estonian legal entities in the e-Business Register (Äriregister)."""


class _EtsySearchRequestRequired(TypedDict):
    # Search keywords.
    q: str


class _EtsySearchRequestOptional(TypedDict, total=False):
    # Maximum listings (one search page).
    limit: int


class EtsySearchRequest(_EtsySearchRequestRequired, _EtsySearchRequestOptional):
    """Response model."""


class EuTedNoticeRequest(TypedDict):
    """Read one EU TED procurement notice by publication number."""

    # EU TED publication number (e.g. '370737-2026') or ted.europa.eu notice URL.
    publication_number: str


class EuTedSearchRequest(TypedDict, total=False):
    """Search EU TED public procurement tenders."""

    # Full-text search keywords (e.g. 'software', 'solar panels').
    query: Optional[str]
    # Optional 3-letter ISO country code of contracting authority (e.g. 'DEU', 'FRA', 'ESP').
    buyer_country: Optional[str]
    # Optional TED notice type (e.g. 'cn-standard', 'can-standard', 'pin-only').
    notice_type: Optional[str]
    # Optional numeric CPV procurement classification code (e.g. '48000000').
    cpv: Optional[str]
    # Optional earliest publication date (YYYY-MM-DD or YYYYMMDD).
    date_from: Optional[str]
    # Optional latest publication date (YYYY-MM-DD or YYYYMMDD).
    date_to: Optional[str]
    # Optional raw EU TED v3 expert query overriding individual filters.
    expert_query: Optional[str]
    # Result page (1-based).
    page: int
    # Notices per page (1-100).
    limit: int


class EventbriteEventRequest(TypedDict):
    """Get full Eventbrite event details."""

    # Full Eventbrite event URL
    url: str


class _EventbriteSearchRequestRequired(TypedDict):
    # Place slug, e.g. canada--toronto
    city: str


class _EventbriteSearchRequestOptional(TypedDict, total=False):
    # Page number
    page: int
    # Browse slug, e.g. science-and-tech
    category: Optional[str]


class EventbriteSearchRequest(_EventbriteSearchRequestRequired, _EventbriteSearchRequestOptional):
    """Search Eventbrite events by city."""


class _EventimSearchRequestRequired(TypedDict):
    # Storefront: de (eventim.de), at (oeticket.com), ch (ticketcorner.ch), nl (eventim.nl)
    country: str
    # Storefront city id, e.g. '1' for Berlin on eventim.de
    city: str


class _EventimSearchRequestOptional(TypedDict, total=False):
    # Event category (optional)
    category: Optional[str]
    # Events on or after this date, YYYY-MM-DD (optional)
    date: Optional[str]
    # Events on or before this date, YYYY-MM-DD (optional)
    date_to: Optional[str]


class EventimSearchRequest(_EventimSearchRequestRequired, _EventimSearchRequestOptional):
    """Eventim events in one city of one storefront (DE, AT, CH, NL)."""


class _EventsSearchRequestRequired(TypedDict):
    # Event provider to query
    source: Union["Source", str]


class _EventsSearchRequestOptional(TypedDict, total=False):
    # Plain city name (e.g. Toronto, or 'Paris, France' / 'Seattle, WA' to disambiguate). Translated per source; a…
    city: Optional[str]
    # Country name or code when the source needs one (tradeshows, Eventim, 10times)
    country: Optional[str]
    # Events on or after this date, YYYY-MM-DD
    start_date: Optional[str]
    # Events on or before this date, YYYY-MM-DD
    end_date: Optional[str]
    # Category, genre or query text
    category: Optional[str]
    # Optional free-text query
    query: Optional[str]
    # Maximum events to return
    limit: Optional[int]
    # Page number where the source paginates
    page: int
    # Provider-specific fields (area_id, metro_area, league, institution_id, site, state, zipcode, ...)
    source_params: Optional[Dict[str, Any]]


class EventsSearchRequest(_EventsSearchRequestRequired, _EventsSearchRequestOptional):
    """One events search, dispatched to a single provider by ``source``."""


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
    # One age (0-17) per child.
    children_ages: List[int]
    # Expedia point-of-sale, which is how currency is selected - there is no currency field. `US` prices in USD on…
    market: Union[Literal["CA", "US"], str]
    # Return every room type and rate plan. False returns the headline price only. Same credit cost.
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
    # Strongly recommended. Sent with the name to Expedia's search and used to rank same-brand hotels in other citi…
    city: str
    # Expedia point-of-sale, which is how currency is selected - there is no currency field. `US` prices in USD on…
    market: Union[Literal["CA", "US"], str]
    # Maximum hotel candidates to return, best match first.
    limit: int


class ExpediaSearchRequest(_ExpediaSearchRequestRequired, _ExpediaSearchRequestOptional):
    """Find Expedia's numeric property id from a hotel name."""


class FacebookAdRequest(TypedDict, total=False):
    """One Meta Ad Library ad with its "See ad details" panel."""

    # The ad's Library id (`ad_archive_id`).
    ad_archive_id: Optional[str]
    # An Ad Library ad link: `facebook.com/ads/library/?id=…`.
    url: Optional[str]
    # The country whose transparency to read: `ALL` or a two-letter code. EU reach answers for EU countries.
    country: str
    # Fetch the 'See ad details' panel (on by default).
    details: bool


class FacebookAdsPageRequest(TypedDict):
    """A Facebook page link -> the page id the Ad Library files its ads under."""

    # A Facebook page link: `facebook.com/<name>` or `facebook.com/profile.php?id=<id>`.
    url: str


class FacebookAdsSearchRequest(TypedDict, total=False):
    """Meta Ad Library search."""

    # An Ad Library URL with its filters, a single-ad link (`/ads/library/?id=…`) or a Facebook page link. Exclusiv…
    url: Optional[str]
    # Keywords to find in ad copy and advertiser names.
    query: Optional[str]
    # An advertiser's numeric Facebook page id: every ad this page ran (the Ad Library's 'all ads from this adverti…
    page_id: Optional[str]
    # With `query`: `keyword_unordered` (any order, the default) or `keyword_exact_phrase`.
    search_type: Optional[Union[Literal["keyword_unordered", "keyword_exact_phrase"], str]]
    # Where the ads were shown: `ALL` (default) or a two-letter ISO code such as `US`, `GB`, `DE`. EU reach and tra…
    country: Optional[str]
    # `active` (Meta's default), `inactive` or `all`.
    active_status: Optional[Union[Literal["active", "inactive", "all"], str]]
    # Ad category; `all` covers every commercial ad.
    ad_type: Optional[Union[Literal["all", "political_and_issue_ads", "housing_ads", "employment_ads", "credit_ads"], str]]
    # Creative media type.
    media_type: Optional[Union[Literal["all", "image", "meme", "image_and_meme", "video", "none"], str]]
    # `relevance` (Meta's own ranking, the default) or `total_impressions` (most impressions first).
    sort: Optional[Union[Literal["relevance", "total_impressions"], str]]
    # Only ads shown on or after this date.
    start_date_min: Optional[str]
    # Only ads shown on or before this date.
    start_date_max: Optional[str]
    # Only ads shown on these platforms.
    publisher_platforms: Optional[List[Union[Literal["facebook", "instagram", "messenger", "audience_network", "threads"], str]]]
    # Only ads whose creative is in these languages (ISO 639-1 codes such as `en`, `es`).
    content_languages: Optional[List[str]]
    # Most ads to return (1-300). Billed by the Ad Library pages read: the first page holds 30 ads, each further pa…
    limit: int
    # Add each ad's 'See ad details' panel: the advertiser card (likes, Instagram followers, verification), payer a…
    details: bool
    # `next_cursor` of a previous answer for the same search: continues exactly where it stopped.
    cursor: Optional[str]


class FacebookEventRequest(TypedDict, total=False):
    """One public Facebook event's detail."""

    # Facebook's numeric event id: `event_id` of a row from `POST /v1/facebook/events`.
    event_id: Optional[str]
    # A Facebook event link instead of `event_id`: `facebook.com/events/<id>` (with or without a venue/title slug b…
    url: Optional[str]


class FacebookEventsListRequest(TypedDict):
    """Public events from one Facebook events listing page."""

    # A public facebook.com events listing page (an explore page or a Page's events page).
    url: str


class FacebookMarketplaceItemRequest(TypedDict, total=False):
    """One Facebook Marketplace listing's detail by id or item URL."""

    # Marketplace listing id from `POST /v1/facebook/marketplace/search`.
    listing_id: Optional[str]
    # A facebook.com/marketplace/item/<id> link instead of `listing_id`.
    url: Optional[str]


class FacebookMarketplaceSearchRequest(TypedDict, total=False):
    """Facebook Marketplace listings for a city, a pasted URL, or a point."""

    # The city's name in its facebook.com/marketplace/<name>/ URL: `nyc`, `la`, `toronto`, `london_ontario`. An unk…
    city: Optional[str]
    # A facebook.com/marketplace URL instead of `city`: a city page, a city category or a city search.
    url: Optional[str]
    # Search words. With a category the category page is searched.
    query: Optional[str]
    # Category from a Marketplace URL, e.g. `vehicles`, `furniture`. Needs a `city` or `url`.
    category: Optional[str]
    # Minimum price.
    min_price: Optional[int]
    # Maximum price.
    max_price: Optional[int]
    # Facebook's own order: suggested, cheapest, most expensive, newest, or nearest first.
    sort: Union[Literal["suggested", "price_ascend", "price_descend", "creation_time_descend", "distance_ascend"], str]
    # Keep available listings, sold ones, or both.
    availability: Union[Literal["available", "sold", "all"], str]
    # Search around this point (with `longitude`, no `city` or `url`).
    latitude: Optional[float]
    # Longitude of the search point.
    longitude: Optional[float]
    # Search radius around the point, km.
    radius_km: int
    # Maximum listings to return (20 at most with `include_details`).
    results_limit: int
    # Also read each listing's own page: description, all photos, attributes, category name, listing date. Up to 20…
    include_details: bool


class _FacebookPagePostsRequestRequired(TypedDict):
    # Facebook Page handle (e.g. 'openai') or full https://www.facebook.com/... URL.
    page: str


class _FacebookPagePostsRequestOptional(TypedDict, total=False):
    # Maximum recent public posts to return (1-50). Facebook shows visitors who are not logged in only the latest p…
    limit: int


class FacebookPagePostsRequest(_FacebookPagePostsRequestRequired, _FacebookPagePostsRequestOptional):
    """Fetch recent public posts and metadata from a Facebook Page."""


class FacebookPageRequest(TypedDict):
    """Fetch public Facebook Page profile metadata (followers, category, bio, avatar)."""

    # Facebook Page handle (e.g. 'openai', 'nasa') or full https://www.facebook.com/... URL.
    page: str


class FdicInstitutionsRequest(TypedDict, total=False):
    """Search official FDIC BankFind US insured banking institutions."""

    # Bank name or keyword search (e.g. `JPMorgan`, `Community Bank`).
    query: Optional[str]
    # 2-letter US state abbreviation (e.g. `NY`, `CA`, `TX`, `FL`).
    state: Optional[str]
    # Exact FDIC Certificate Number (e.g. `628` for JPMorgan Chase Bank).
    cert: Optional[int]
    # When true, return only currently active FDIC-insured banks.
    active_only: bool
    # Zero-based pagination offset.
    offset: int
    # Banks per page (1-100), sorted by total assets descending.
    limit: int


class FederalRegisterDocumentRequest(TypedDict):
    """Read complete US Federal Register regulatory document metadata by document number."""

    # Federal Register document number (e.g. '2026-10779') or federalregister.gov URL.
    document_number: str


class FederalRegisterSearchRequest(TypedDict, total=False):
    """Search US Federal Register rules, proposed rules, notices, and presidential documents."""

    # Keyword search across Federal Register titles, abstracts, and full text.
    query: Optional[str]
    # Optional document type: RULE, PRORULE, NOTICE, or PRESDOCU.
    document_type: Optional[str]
    # Optional agency slug (e.g. 'securities-and-exchange-commission', 'environmental-protection-agency').
    agency: Optional[str]
    # Optional earliest publication date (YYYY-MM-DD).
    published_from: Optional[str]
    # Optional latest publication date (YYYY-MM-DD).
    published_to: Optional[str]
    # 1-based page number (1-100).
    page: int
    # Documents per page (1-100).
    limit: int


class FinanceExchangeRatesRequest(TypedDict, total=False):
    """Live daily FX exchange rates and currency conversion (ECB Frankfurter + 160-currency fallback)."""

    # 3-letter ISO base currency code (e.g. `USD`, `EUR`, `GBP`).
    base: str
    # Optional list of target 3-letter ISO currency codes. Omit for all available currencies.
    targets: Optional[List[str]]
    # Amount in `base` currency to convert.
    amount: float
    # Optional historical date (`YYYY-MM-DD`, ECB currencies only). Omit for latest rates.
    date: Optional[str]


class _FinanceMacroRequestRequired(TypedDict):
    # ISO alpha-2 or alpha-3 country code (e.g. `US`, `GB`, `DE`, `JP`).
    country_code: str


class _FinanceMacroRequestOptional(TypedDict, total=False):
    # Macroeconomic indicator: `inflation`, `gdp_growth`, `gdp_usd`, `unemployment`, or `population`.
    indicator: Union[Literal["inflation", "gdp_growth", "gdp_usd", "unemployment", "population"], str]
    # Number of most recent years to return (1-30).
    years: int


class FinanceMacroRequest(_FinanceMacroRequestRequired, _FinanceMacroRequestOptional):
    """Official World Bank macro indicator series (inflation, GDP, unemployment, population)."""


class FinanceTreasuryYieldsRequest(TypedDict, total=False):
    """Official US Treasury daily par yield curve rates (1M through 30Y)."""

    # Calendar year (defaults to current UTC year).
    year: Optional[int]
    # Maximum recent trading days to return (1-366).
    limit: int


class _FinvizQuoteRequestRequired(TypedDict):
    # US stock or ETF ticker (e.g. 'AAPL', 'MSFT', 'BRK-B') or full Finviz quote URL.
    ticker: str


class _FinvizQuoteRequestOptional(TypedDict, total=False):
    # Maximum recent news headlines to return (0-100).
    news_limit: int


class FinvizQuoteRequest(_FinvizQuoteRequestRequired, _FinvizQuoteRequestOptional):
    """Read Finviz stock quote, 80+ fundamental metrics, peers, and recent financial news."""


class FirefoxAddonsSearchRequest(TypedDict, total=False):
    """Search Mozilla Firefox Add-ons (extensions and themes)."""

    # Extension keyword (e.g. `adblock`, `password`, `vpn`, `ai`).
    query: Optional[str]
    # Add-on type: `extension`, `statictheme`, `dictionary`, or `language`.
    addon_type: Optional[str]
    # Optional AMO category slug (e.g. `privacy-security`, `web-development`, `shopping`).
    category: Optional[str]
    # Sort order: `users`, `relevance`, `rating`, `hotness`, `downloads`, `updated`, or `created`.
    sort: str
    # 1-based page number.
    page: int
    # Add-ons per page (1-50).
    limit: int


class FlightStatsAirportRequest(TypedDict, total=False):
    """Fetch FlightStats airport arrivals or departures board by airport code or URL."""

    # 3- or 4-character IATA/ICAO/FS airport code (e.g. `DPS`, `JFK`, `LHR`). Optional when `url` is supplied.
    airport: Optional[str]
    # Flight board direction: `arrivals` (default) or `departures`.
    board: Union[Literal["arrivals", "departures"], str]
    # Optional flight date in `YYYY-MM-DD` format (defaults to today).
    date: Optional[str]
    # Optional local hour (0-23) selecting the 6-hour FlightStats time window (e.g. `0`, `6`, `12`, `18`).
    hour: Optional[int]
    # Include codeshare marketing flights (default `true`; set `false` for operating carriers only).
    include_codeshares: bool
    # Optional airline code filter (e.g. `GA`, `SQ`, `TNU`, `AA`).
    carrier: Optional[str]
    # Maximum number of flights to return (1-500, default 50).
    limit: int
    # Optional direct FlightStats arrivals/departures URL (e.g. `https://www.flightstats.com/v2/flight-tracker/arri…
    url: Optional[str]


class FlightStatsFlightRequest(TypedDict, total=False):
    """Fetch live FlightStats status for an individual flight by code, carrier+number, or URL."""

    # Combined carrier + flight number (e.g. `AA100`, `TNU5104`, `6E 4549`).
    flight: Optional[str]
    # Airline IATA/ICAO/FS code (e.g. `AA`, `TNU`, `GA`).
    carrier: Optional[str]
    # Flight number digits (e.g. `100`, `5104`).
    flight_number: Optional[str]
    # Optional flight date in `YYYY-MM-DD` format (defaults to today).
    date: Optional[str]
    # Optional FlightStats numeric `flightId` returned by airport or route queries.
    flight_id: Optional[str]
    # Optional direct FlightStats individual flight URL.
    url: Optional[str]


class FlightStatsRouteRequest(TypedDict, total=False):
    """Fetch FlightStats scheduled and live flights between an origin and destination airport."""

    # Origin airport IATA/ICAO/FS code (e.g. `CGK`, `JFK`). Optional when `url` is supplied.
    origin: Optional[str]
    # Destination airport IATA/ICAO/FS code (e.g. `DPS`, `LHR`). Optional when `url` is supplied.
    destination: Optional[str]
    # Optional flight date in `YYYY-MM-DD` format (defaults to today).
    date: Optional[str]
    # Optional local hour (0-23) selecting the FlightStats time window.
    hour: Optional[int]
    # Include codeshare marketing flights (default `true`).
    include_codeshares: bool
    # Optional airline code filter (e.g. `GA`, `6D`, `AA`).
    carrier: Optional[str]
    # Maximum number of flights to return (1-500, default 50).
    limit: int
    # Optional direct FlightStats route URL.
    url: Optional[str]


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


class _FlightsExploreRequestRequired(TypedDict):
    # Origin IATA airport code (`JFK`, `LHR`, `YUL`) or city name (`New York`, `London`).
    origin: str


class _FlightsExploreRequestOptional(TypedDict, total=False):
    # Optional destination region or country to explore (e.g. `Europe`, `Asia`, `Italy`). Google's region page list…
    destination_region: Optional[str]
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Interface language code (e.g. `en`, `fr`, `pt-BR`).
    hl: str
    # Market/country code (ISO 3166-1 alpha-2, e.g. `us`).
    gl: Union["Country", str]
    # Maximum number of stops: `0` (nonstop), `1`, or `2`.
    stops: Optional[int]
    # Optional maximum fare in `currency`.
    max_price: Optional[int]
    # Optional maximum outbound flight duration in minutes.
    max_duration: Optional[int]
    # Sort order for returned destinations.
    sort_by: Union[Literal["price", "duration", "recommended"], str]
    # Maximum destinations to return.
    limit: int


class FlightsExploreRequest(_FlightsExploreRequestRequired, _FlightsExploreRequestOptional):
    """Google Flights Explore ("Fly Anywhere" destination discovery)."""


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


class _FlixBusCitiesRequestRequired(TypedDict):
    # City name to search (e.g. 'Berlin', 'Paris', 'New York').
    query: str


class _FlixBusCitiesRequestOptional(TypedDict, total=False):
    # 2-letter language code.
    lang: str
    # Maximum cities to return (1-30).
    limit: int


class FlixBusCitiesRequest(_FlixBusCitiesRequestRequired, _FlixBusCitiesRequestOptional):
    """Autocomplete FlixBus / FlixTrain cities and retrieve city UUIDs."""


class _FlixBusTripsRequestRequired(TypedDict):
    # Origin city name (e.g. 'Berlin') or FlixBus city UUID.
    from_city: str
    # Destination city name (e.g. 'Munich') or FlixBus city UUID.
    to_city: str
    # Travel date (YYYY-MM-DD).
    departure_date: str


class _FlixBusTripsRequestOptional(TypedDict, total=False):
    # Number of adult passengers (1-9).
    adults: int
    # 3-letter currency code (e.g. 'EUR', 'USD', 'GBP').
    currency: str
    # Maximum trips to return (1-100).
    limit: int


class FlixBusTripsRequest(_FlixBusTripsRequestRequired, _FlixBusTripsRequestOptional):
    """Search live FlixBus and FlixTrain departures and ticket prices between two cities."""


class FloridaBarAttorneyRequest(TypedDict):
    """Look up a specific Florida Bar attorney by Bar number."""

    # Florida Bar number (e.g. '175684').
    bar_number: str


class FloridaBarSearchRequest(TypedDict, total=False):
    """Search Florida Bar licensed attorneys by name, city, state, and eligibility."""

    # Attorney last name.
    last_name: Optional[str]
    # Optional attorney first name.
    first_name: Optional[str]
    # Optional city filter (e.g. 'Miami', 'Orlando', 'Tampa').
    city: Optional[str]
    # Optional 2-letter US state code (e.g. 'FL', 'NY').
    state: Optional[str]
    # Return only attorneys eligible to practice law in Florida.
    eligible_only: bool
    # 1-based page number (1-100).
    page: int
    # Attorneys per page (1-50).
    limit: int


class FloridaSunbizEntityRequest(TypedDict):
    """Read full Florida Sunbiz corporation or LLC details."""

    # Florida Sunbiz document number (e.g. '465121', 'P97000024724') or full Sunbiz detail URL.
    entity: str


class FloridaSunbizSearchRequest(TypedDict, total=False):
    """Search Florida Sunbiz corporations, LLCs, officers, or FEI/EINs."""

    # Entity name, officer/agent name, FEI/EIN, or document number.
    query: Optional[str]
    # Sunbiz index to search.
    search_type: Union[Literal["EntityName", "OfficerRegisteredAgentName", "FEI", "DocumentNumber"], str]
    # Optional next_cursor path from a previous search page.
    cursor: Optional[str]


class FloridaUccFilingRequest(TypedDict):
    """Read full debtors and secured parties for one Florida UCC filing row."""

    # Florida UCC row_number from Florida UCC search results.
    row_number: int


class _FloridaUccSearchRequestRequired(TypedDict):
    # Debtor organization or individual name.
    query: str


class _FloridaUccSearchRequestOptional(TypedDict, total=False):
    # Search organization or individual debtors.
    search_type: Union[Literal["OrganizationDebtorName", "IndividualDebtorName"], str]
    # Lien status and name-matching mode.
    status: Union[Literal["filed", "lapsed", "all", "filed_actual", "lapsed_actual", "all_actual"], str]
    # Optional next_row_number cursor from a previous search page.
    row_number: Optional[int]


class FloridaUccSearchRequest(_FloridaUccSearchRequestRequired, _FloridaUccSearchRequestOptional):
    """Search Florida UCC-1/UCC-3 debtor lien records."""


class FmcsaCarrierRequest(TypedDict, total=False):
    """Fetch full FMCSA SAFER Company Snapshot by USDOT number or MC/MX docket number."""

    # US DOT number (e.g. '2247505'). Provide either usdot_number or mc_number.
    usdot_number: Optional[str]
    # MC, MX, or FF docket number (e.g. 'MC-1515' or '1515'). Provide either usdot_number or mc_number.
    mc_number: Optional[str]


class _FmcsaSearchRequestRequired(TypedDict):
    # Carrier or freight broker legal/DBA name to search.
    query: str


class _FmcsaSearchRequestOptional(TypedDict, total=False):
    # Maximum carriers to return (1-100).
    limit: int


class FmcsaSearchRequest(_FmcsaSearchRequestRequired, _FmcsaSearchRequestOptional):
    """Search US DOT FMCSA SAFER trucking carriers and freight brokers by company name."""


class FotocasaSearchRequest(TypedDict, total=False):
    """Search Spanish homes for sale or rent on Fotocasa."""

    # Spanish city/province (`madrid`, `barcelona`, `valencia`, `malaga`, `alicante`, `sevilla`, `mallorca`, `zarag…
    location: str
    # Transaction type: `buy` or `rent`.
    operation: str
    # Property category: `home`, `commercial`, `office`, `garage`, or `land`.
    property_type: str
    # Optional minimum price in EUR.
    min_price: Optional[int]
    # Optional maximum price in EUR.
    max_price: Optional[int]
    # Optional minimum bedrooms.
    min_rooms: Optional[int]
    # 1-based page number.
    page: int
    # Properties per page (1-30).
    limit: int


class FranceCompaniesCompanyRequest(TypedDict):
    """Read a complete French company profile by SIREN, SIRET, or portal URL."""

    # 9-digit French SIREN, 14-digit SIRET, or annuaire-entreprises.data.gouv.fr URL.
    siren: str


class FranceCompaniesSearchRequest(TypedDict, total=False):
    """Search French companies in INSEE SIRENE & RNE."""

    # Company name, SIREN (9 digits), SIRET (14 digits), or executive name.
    query: Optional[str]
    # Optional 5-digit French postal code (e.g. '75001').
    postal_code: Optional[str]
    # Optional French department code (e.g. '75', '69', '2A').
    department: Optional[str]
    # Optional NAF/APE activity code (e.g. '62.01Z').
    naf_code: Optional[str]
    # Optional administrative status filter ('active' or 'closed').
    status: Optional[Union[Literal["active", "closed"], str]]
    # 1-based page number (1-400).
    page: int
    # Results per page (1-25).
    per_page: int


class FranceRgeSearchRequest(TypedDict, total=False):
    """Search French ADEME RGE certified energy-efficiency contractors."""

    # Contractor name, trade, or keyword.
    query: Optional[str]
    # Optional postal code prefix / department (e.g. `75`).
    department: Optional[str]
    # Maximum contractors to return (1-100).
    limit: int


class _G2ReviewsRequestRequired(TypedDict):
    # G2 product slug, product name, or G2 product URL (e.g. 'slack', 'Mailchimp', or 'https://www.g2.com/products/…
    product: str


class _G2ReviewsRequestOptional(TypedDict, total=False):
    # Review page. Only page 1 (the 25 newest reviews) is available; a later page is a 422.
    page: int
    # Only reviews with this star rating: 5 = 4.5-5 stars, 4 = 3.5-4, 3 = 2.5-3, 2 = 1.5-2, 1 = 0-1. The 25 newest…
    stars: Optional[int]


class G2ReviewsRequest(_G2ReviewsRequestRequired, _G2ReviewsRequestOptional):
    """The 25 newest G2 reviews for a product slug."""


class _GeckoTerminalSearchRequestRequired(TypedDict):
    # Token symbol, name, or contract/pool address (e.g. `BONK`, `PEPE`, `WETH`).
    query: str


class _GeckoTerminalSearchRequestOptional(TypedDict, total=False):
    # Optional chain slug filter (e.g. `solana`, `eth`, `base`, `arbitrum`).
    network: Optional[str]
    # 1-based page number (1-10).
    page: int
    # Pools per page (1-20).
    limit: int


class GeckoTerminalSearchRequest(_GeckoTerminalSearchRequestRequired, _GeckoTerminalSearchRequestOptional):
    """Search on-chain DEX liquidity pools by token symbol, name, or address."""


class GeckoTerminalTrendingRequest(TypedDict, total=False):
    """Fetch trending on-chain DEX pools across all chains or on one network."""

    # Optional GeckoTerminal chain slug (e.g. `solana`, `eth`, `base`, `arbitrum`, `bsc`). Omit for all chains.
    network: Optional[str]
    # 1-based page number (1-10).
    page: int
    # Pools per page (1-20).
    limit: int


class GeniusArtistRequest(TypedDict):
    """Read Genius artist profile, followers, social handles, and bio."""

    # Numeric Genius artist ID (e.g. 1421).
    artist_id: int


class _GeniusSearchRequestRequired(TypedDict):
    # Song title, artist name, or lyric phrase.
    query: str


class _GeniusSearchRequestOptional(TypedDict, total=False):
    # Result section filter.
    section: Union[Literal["song", "artist", "album", "lyric", "all"], str]
    # Maximum hits to return (1-30).
    limit: int


class GeniusSearchRequest(_GeniusSearchRequestRequired, _GeniusSearchRequestOptional):
    """Search Genius songs, artists and albums, or songs whose lyrics match a phrase (lyrics are not returned)."""


class GeniusSongRequest(TypedDict):
    """Read full Genius song metadata, producers, writers, album, and streaming links."""

    # Numeric Genius song ID (e.g. 10359264).
    song_id: int


class GeoAirQualityRequest(TypedDict, total=False):
    """Global live Air Quality Index (US & EU AQI) and pollutants by city or coordinates."""

    # City name (e.g. `London`, `Los Angeles`).
    city: Optional[str]
    # Latitude (optional when `city` is provided).
    latitude: Optional[float]
    # Longitude (optional when `city` is provided).
    longitude: Optional[float]
    # Optional ISO alpha-2 country code.
    country_code: Optional[str]


class GeoAirportsRequest(TypedDict, total=False):
    """Search 70,000+ global airports by IATA, ICAO, city/name, or country."""

    # 3-letter IATA airport code (e.g. `JFK`, `LHR`).
    iata: Optional[str]
    # 4-letter ICAO airport code (e.g. `KJFK`).
    icao: Optional[str]
    # Airport name or city substring.
    query: Optional[str]
    # ISO alpha-2 country filter.
    country_code: Optional[str]
    # Maximum results (1-100).
    limit: int


class GeoIpRequest(TypedDict):
    """IPv4/IPv6 geolocation, timezone, ISP, and ASN lookup."""

    # Public IPv4 or IPv6 address (e.g. `8.8.8.8`).
    ip: str


class GeoTimezoneRequest(TypedDict, total=False):
    """Current local time, UTC offset, and DST status by IANA timezone or city."""

    # IANA timezone identifier (e.g. `America/New_York`, `Asia/Tokyo`).
    timezone_id: Optional[str]
    # City name (resolved automatically to its IANA timezone).
    city: Optional[str]


class GeoWeatherRequest(TypedDict, total=False):
    """Global current weather and up to 16-day forecast by city or coordinates."""

    # City name (e.g. `Tokyo`, `London`, `New York`).
    city: Optional[str]
    # Latitude (optional when `city` is provided).
    latitude: Optional[float]
    # Longitude (optional when `city` is provided).
    longitude: Optional[float]
    # Optional ISO alpha-2 country code to disambiguate city names.
    country_code: Optional[str]
    # Number of forecast days (1-16).
    days: int


class _GeoZipcodeRequestRequired(TypedDict):
    # Postal or ZIP code (e.g. `90210`, `SW1A`, `75001`).
    postal_code: str


class _GeoZipcodeRequestOptional(TypedDict, total=False):
    # ISO 3166-1 alpha-2 country code (defaults to `US`).
    country_code: str


class GeoZipcodeRequest(_GeoZipcodeRequestRequired, _GeoZipcodeRequestOptional):
    """Postal / ZIP code lookup across 60+ countries."""


class GetYourGuideActivitiesRequest(TypedDict, total=False):
    """GetYourGuide activities in one place, 24 a page."""

    # A city, area or landmark: 'Barcelona', 'Eiffel Tower', 'Colosseum'.
    query: Optional[str]
    # A GetYourGuide place link (https://www.getyourguide.com/rome-l33/) or its numeric id ('33').
    location: Optional[str]
    # Result page, 24 activities each.
    page: int
    # ISO currency for prices: USD, EUR, GBP, CAD, AUD ...
    currency: str
    # Language of titles and descriptions: en, de, fr, es, it ...
    language: str


class GetYourGuideActivityRequest(TypedDict, total=False):
    """One GetYourGuide activity, by id or link."""

    # The activity id (activity_id from /v1/getyourguide/activities, or the number after -t in its link).
    activity_id: Optional[str]
    # A GetYourGuide activity link ending in -t<id>/.
    url: Optional[str]
    # ISO currency for the price.
    currency: str


class GetYourGuideReviewsRequest(TypedDict, total=False):
    """The newest reviews of one GetYourGuide activity."""

    # The activity id (activity_id from /v1/getyourguide/activities, or the number after -t in its link).
    activity_id: Optional[str]
    # A GetYourGuide activity link ending in -t<id>/.
    url: Optional[str]
    # ISO currency for the price.
    currency: str
    # Reviews to return (1-50).
    limit: int
    # Skip this many of the newest reviews (GetYourGuide serves the latest ~350).
    offset: int
    # Preferred language code.
    language: str


class GitHubRepoRequest(TypedDict):
    """Read full metadata for one public GitHub repository."""

    # Repository 'owner/repo' (e.g. 'fastapi/fastapi') or github.com repository URL.
    repo: str


class _GitHubSearchRequestRequired(TypedDict):
    # GitHub search query (supports qualifiers like 'language:python stars:>1000').
    query: str


class _GitHubSearchRequestOptional(TypedDict, total=False):
    # Optional sort field ('stars', 'forks', 'updated', or 'help-wanted-issues').
    sort: Optional[Union[Literal["stars", "forks", "updated", "help-wanted-issues"], str]]
    # Sort direction ('desc' or 'asc').
    order: Union[Literal["desc", "asc"], str]
    # 1-based page number (1-34).
    page: int
    # Repositories per page (1-30).
    limit: int


class GitHubSearchRequest(_GitHubSearchRequestRequired, _GitHubSearchRequestOptional):
    """Search public GitHub repositories."""


class GitHubTrendingRequest(TypedDict, total=False):
    """Fetch trending GitHub repositories by language and timeframe."""

    # Optional programming language slug (e.g. 'python', 'typescript', 'rust').
    language: Optional[str]
    # Trending window ('daily', 'weekly', or 'monthly').
    since: Union[Literal["daily", "weekly", "monthly"], str]
    # Optional ISO spoken language code (e.g. 'en', 'zh').
    spoken_language: Optional[str]


class GitHubUserRequest(TypedDict):
    """Read a public GitHub user or organization profile."""

    # GitHub username (e.g. 'tiangolo') or github.com profile URL.
    username: str


class GithubOrgsRequest(TypedDict, total=False):
    """Discover GitHub organizations by keyword and creation date."""

    # Optional organization keyword.
    query: Optional[str]
    # ISO date filter (`YYYY-MM-DD`).
    created_after: Optional[str]
    # Maximum organizations to return (1-50).
    limit: int
    # 1-based page number.
    page: int


class GleifEntityRequest(TypedDict):
    """Read a full GLEIF LEI record by 20-character LEI code or gleif.org URL."""

    # 20-character LEI code (e.g. 'HWUPKR0MPOU8FGXBT394') or search.gleif.org URL.
    lei: str


class _GleifRelationshipsRequestRequired(TypedDict):
    # 20-character LEI code or search.gleif.org URL.
    lei: str


class _GleifRelationshipsRequestOptional(TypedDict, total=False):
    # Maximum direct/ultimate children to return (1-100).
    children_limit: int


class GleifRelationshipsRequest(_GleifRelationshipsRequestRequired, _GleifRelationshipsRequestOptional):
    """Read direct/ultimate parent and subsidiary ownership tree for a GLEIF LEI."""


class GleifSearchRequest(TypedDict, total=False):
    """Search global legal entities in the GLEIF LEI index."""

    # Full-text entity name or keyword.
    query: Optional[str]
    # Optional 2-letter ISO country code (e.g. 'US', 'DE', 'GB').
    country: Optional[str]
    # Optional entity status filter ('ACTIVE' or 'INACTIVE').
    status: Optional[Union[Literal["ACTIVE", "INACTIVE"], str]]
    # Optional SWIFT/BIC code filter.
    bic: Optional[str]
    # Optional 12-character ISIN securities identifier.
    isin: Optional[str]
    # 1-based page number (1-500).
    page: int
    # Results per page (1-100).
    per_page: int


class GoodreadsBookRequest(TypedDict):
    """Fetch complete Goodreads book metadata, ISBN, genres, awards, ratings and description."""

    # Numeric Goodreads book ID (e.g. '44767458') or full https://www.goodreads.com/book/show/... URL.
    book_id_or_url: str


class _GoodreadsSearchRequestRequired(TypedDict):
    # Book title, author name or ISBN (e.g. 'dune', 'Frank Herbert', '9780593099322').
    query: str


class _GoodreadsSearchRequestOptional(TypedDict, total=False):
    # 1-based search page (1-20).
    page: int
    # Books per page (1-40).
    limit: int


class GoodreadsSearchRequest(_GoodreadsSearchRequestRequired, _GoodreadsSearchRequestOptional):
    """Search Goodreads books by title, author or ISBN."""


class _GoogleAdsAdvertisersRequestRequired(TypedDict):
    # Advertiser name or website domain to look up.
    query: str


class _GoogleAdsAdvertisersRequestOptional(TypedDict, total=False):
    # Filter matches to ads shown in this country: `ALL` (default) or a two-letter ISO code such as `US`, `GB`, `DE…
    region: Optional[str]
    # Filter advertisers by their registered billing country (two-letter ISO code such as `US`).
    advertiser_country: Optional[str]
    # Maximum advertiser suggestions to return (1-50).
    limit: int
    # Maximum website domain suggestions to return (0-50).
    domain_limit: int


class GoogleAdsAdvertisersRequest(_GoogleAdsAdvertisersRequestRequired, _GoogleAdsAdvertisersRequestOptional):
    """Look up advertisers and website domains in Google Ads Transparency Center."""


class GoogleAdsCreativeRequest(TypedDict, total=False):
    """Fetch full details for one Google Ads Transparency creative."""

    # Advertiser id (`AR...`) owning the creative, from `/v1/google/ads/search` or `/v1/google/ads/advertisers`.
    advertiser_id: Optional[str]
    # Creative id (`CR...`) from `/v1/google/ads/search`.
    creative_id: Optional[str]
    # A Transparency Center creative link (`adstransparency.google.com/advertiser/AR.../creative/CR...`). Exclusive…
    url: Optional[str]
    # Optional two-letter ISO country code for regional context (e.g. `DE`, `US`).
    region: Optional[str]


class GoogleAdsSearchRequest(TypedDict, total=False):
    """List ad creatives from Google Ads Transparency Center."""

    # Google Ads Transparency advertiser id (`AR...`), from `/v1/google/ads/advertisers` or an advertiser page URL.
    advertiser_id: Optional[str]
    # Website domain shown in the ads (e.g. `nike.com`).
    domain: Optional[str]
    # A pasted `adstransparency.google.com` advertiser or domain URL; any filters in the link are honoured unless o…
    url: Optional[str]
    # Where the ads were shown: `ALL` (default) or a two-letter ISO country code such as `US`, `GB`, `DE`.
    region: Optional[str]
    # Google surface where the ads ran: `play`, `maps`, `search`, `shopping` or `youtube`.
    platform: Optional[Union[Literal["play", "maps", "search", "shopping", "youtube"], str]]
    # Creative format: `text`, `image` or `video`.
    format: Optional[Union[Literal["text", "image", "video"], str]]
    # Only creatives shown on or after this date (YYYY-MM-DD).
    start_date: Optional[str]
    # Only creatives shown on or before this date (YYYY-MM-DD).
    end_date: Optional[str]
    # Maximum creatives to return (1-200). Google returns 40 per page; billed as 2 credits for the first page plus…
    limit: int
    # `next_cursor` from a previous `/v1/google/ads/search` response to continue paging.
    cursor: Optional[str]


class _GoogleAutocompleteRequestRequired(TypedDict):
    # The partial query to complete.
    q: str


class _GoogleAutocompleteRequestOptional(TypedDict, total=False):
    # Which Google suggest client's format to return: `chrome` (type + relevance), `firefox`, `safari`, `toolbar`,…
    client: Union[Literal["chrome", "firefox", "gws-wiz", "psy-ab", "safari", "toolbar", "youtube"], str]
    # Cursor position inside `q` (0 = start). Google completes the word at the cursor; omitted means the end of `q`.
    cp: Optional[int]
    # Country market (Google `gl`). Results are localized to this country.
    gl: Union["Country", str]
    # Interface language (Google `hl`).
    hl: str


class GoogleAutocompleteRequest(_GoogleAutocompleteRequestRequired, _GoogleAutocompleteRequestOptional):
    """Google Autocomplete: the suggestions the search box offers for a partial query."""


class GoogleFinanceRequest(TypedDict):
    """A Google Finance quote for one security or pair."""

    # TICKER:EXCHANGE (TSLA:NASDAQ) or a crypto/currency pair (BTC-USD).
    q: str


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
    # First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in_date`.
    check_in: str
    # Departure date, after `check_in`; at most 30 nights. Also accepted as `check_out_date`.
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
    # Country market (Google `gl`). Results are localized to this country.
    gl: Union["Country", str]
    # Interface language (Google `hl`).
    hl: str
    # City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United States` (The standard SE…
    location: Optional[str]
    # Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for callers that already e…
    uule: Optional[str]
    # Result page, 100 images per page. Later pages take longer.
    page: int
    # SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them, `off` shows them.
    safe: Optional[Union[Literal["active", "blur", "off"], str]]
    # Image size (Google `tbs=isz:*`).
    size: Optional[Union[Literal["large", "medium", "icon"], str]]
    # Dominant color or `black_and_white` / `transparent` (Google `tbs=ic:*`).
    color: Optional[Union["Color14", str]]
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


class _GooglePatentsRequestRequired(TypedDict):
    # Patent search query.
    q: str


class _GooglePatentsRequestOptional(TypedDict, total=False):
    # Result page (0-based).
    page: int


class GooglePatentsRequest(_GooglePatentsRequestRequired, _GooglePatentsRequestOptional):
    """Google Patents search results for a query."""


class _GooglePlayAppRequestRequired(TypedDict):
    # Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL (`play.google.com/store/a…
    app_id: str


class _GooglePlayAppRequestOptional(TypedDict, total=False):
    # Language of the listing text (Play's `hl`), e.g. `en`, `fr`.
    hl: str
    # Storefront country (Play's `gl`): sets the price currency and the country's rating histogram.
    gl: Union["Country", str]


class GooglePlayAppRequest(_GooglePlayAppRequestRequired, _GooglePlayAppRequestOptional):
    """One app's Google Play listing."""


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
    """One page of an app's Google Play reviews."""


class _GooglePlaySearchRequestRequired(TypedDict):
    # Search query, as typed in the Play Store.
    q: str


class _GooglePlaySearchRequestOptional(TypedDict, total=False):
    # Language of the listing text (Play's `hl`), e.g. `en`, `fr`.
    hl: str
    # Storefront country (Play's `gl`): sets the price currency and the country's rating histogram.
    gl: Union["Country", str]


class GooglePlaySearchRequest(_GooglePlaySearchRequestRequired, _GooglePlaySearchRequestOptional):
    """Google Play app search: one page of up to ~30 apps."""


class _GoogleRankRequestRequired(TypedDict):
    # Google search query to check rankings for.
    q: str
    # Target domain or URL to locate in organic results (e.g. `stripe.com`, `https://docs.stripe.com`).
    domain: str


class _GoogleRankRequestOptional(TypedDict, total=False):
    # 1-based Google results page to inspect (1-3, default 1).
    page: int
    # Organic results per page (1-20, default 10).
    num: int
    # 2-letter country code (default `us`).
    gl: str
    # Language code (default `en`).
    hl: str
    # Optional canonical location name (e.g. `Austin,Texas,United States`) to localize SERP rankings.
    location: Optional[str]
    # Optional raw Google UULE location parameter.
    uule: Optional[str]
    # Match subdomains of `domain` such as `docs.stripe.com` (default `true`).
    include_subdomains: bool


class GoogleRankRequest(_GoogleRankRequestRequired, _GoogleRankRequestOptional):
    """Check where a target domain ranks organically in Google search results."""


class _GoogleSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _GoogleSearchRequestOptional(TypedDict, total=False):
    # Country market (Google `gl`). Results are localized to this country.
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


class _GoogleShortsRequestRequired(TypedDict):
    # Shorts search query.
    q: str


class _GoogleShortsRequestOptional(TypedDict, total=False):
    # Opaque cursor from `next_page_token`.
    page_token: Optional[str]
    # Country market.
    gl: str
    # Language.
    hl: str


class GoogleShortsRequest(_GoogleShortsRequestRequired, _GoogleShortsRequestOptional):
    """Short-form video results (Google Shorts) for a query."""


class _GoogleVideosRequestRequired(TypedDict):
    # Video search query (operators such as `site:youtube.com` work).
    q: str


class _GoogleVideosRequestOptional(TypedDict, total=False):
    # Country market (Google `gl`). Results are localized to this country.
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


class _GrantsGovSearchRequestRequired(TypedDict):
    # Search keyword for grant opportunities.
    keyword: str


class _GrantsGovSearchRequestOptional(TypedDict, total=False):
    # Pipe-delimited statuses (`forecasted|posted`).
    opp_statuses: str
    # Maximum opportunities to return (1-50).
    limit: int
    # 0-based offset.
    start_record: int


class GrantsGovSearchRequest(_GrantsGovSearchRequestRequired, _GrantsGovSearchRequestOptional):
    """Search US Federal grant opportunities and RFPs on Grants.gov."""


class _GreeceGemiCompanyRequestRequired(TypedDict):
    # Greek GEMI number (e.g. '000237901000'), 9-digit AFM, or businessportal.gr URL.
    gemi_number: str


class _GreeceGemiCompanyRequestOptional(TypedDict, total=False):
    # Response language ('en' or 'el').
    language: Union[Literal["en", "el"], str]


class GreeceGemiCompanyRequest(_GreeceGemiCompanyRequestRequired, _GreeceGemiCompanyRequestOptional):
    """Read a Greek GEMI company profile by GEMI number, AFM, or URL."""


class _GreeceGemiPersonsRequestRequired(TypedDict):
    # Greek GEMI number (e.g. '000237901000') or businessportal.gr URL.
    gemi_number: str


class _GreeceGemiPersonsRequestOptional(TypedDict, total=False):
    # Return only currently active board members/officers when true.
    active_only: bool
    # Response language ('en' or 'el').
    language: Union[Literal["en", "el"], str]


class GreeceGemiPersonsRequest(_GreeceGemiPersonsRequestRequired, _GreeceGemiPersonsRequestOptional):
    """List board members, officers, and shareholders for a Greek GEMI company."""


class _GreeceGemiSearchRequestRequired(TypedDict):
    # Company name, title, GEMI number, or 9-digit Greek AFM.
    query: str


class _GreeceGemiSearchRequestOptional(TypedDict, total=False):
    # Optional Greek city filter.
    city: Optional[str]
    # Optional postal code filter.
    postcode: Optional[str]
    # Result page (1-based).
    page: int
    # Response language ('en' for English/Latin, 'el' for Greek).
    language: Union[Literal["en", "el"], str]


class GreeceGemiSearchRequest(_GreeceGemiSearchRequestRequired, _GreeceGemiSearchRequestOptional):
    """Search Greek GEMI companies by name, GEMI number, or 9-digit AFM."""


class _HackerNewsItemRequestRequired(TypedDict):
    # Numeric Hacker News item ID (e.g. '8863') or news.ycombinator.com/item URL.
    item_id: str


class _HackerNewsItemRequestOptional(TypedDict, total=False):
    # Maximum flattened comments to return (0-1000).
    max_comments: int


class HackerNewsItemRequest(_HackerNewsItemRequestRequired, _HackerNewsItemRequestOptional):
    """Read a Hacker News story, job, or comment along with its comment tree."""


class HackerNewsSearchRequest(TypedDict, total=False):
    """Search Hacker News stories, comments, Ask HN, Show HN, jobs, or front page."""

    # Full-text search query (omit to list front page or latest by tag).
    query: Optional[str]
    # Content filter tag ('story', 'comment', 'front_page', 'ask_hn', 'show_hn', 'job', 'poll').
    tag: Optional[Union[Literal["story", "comment", "front_page", "ask_hn", "show_hn", "job", "poll"], str]]
    # Sort order ('relevance' or 'date').
    sort: Union[Literal["relevance", "date"], str]
    # Optional Hacker News username filter.
    author: Optional[str]
    # Optional minimum score/points filter.
    min_points: Optional[int]
    # Optional minimum comment count filter.
    min_comments: Optional[int]
    # 1-based page number (1-50).
    page: int
    # Results per page (1-100).
    per_page: int


class HackerNewsUserRequest(TypedDict):
    """Read a Hacker News user profile and karma."""

    # Hacker News username (e.g. 'pg') or news.ycombinator.com/user URL.
    username: str


class HimalayasJobsRequest(TypedDict, total=False):
    """Fetch remote jobs from Himalayas.app (120,000+ listings) with offset pagination."""

    # Optional title, company, or category keyword filter applied to the page.
    query: Optional[str]
    # Optional country/region substring filter on location restrictions (e.g. 'United States', 'Europe').
    location: Optional[str]
    # Optional seniority filter (e.g. 'Senior', 'Mid-level', 'Entry-level').
    seniority: Optional[str]
    # Zero-based offset for pagination (multiples of 20).
    offset: int
    # Maximum jobs to return per page (1-20).
    limit: int


class _HiringCafeJobsRequestRequired(TypedDict):
    # Job title, skill, or keyword to search across 40+ ATS platforms (e.g. 'python', 'machine learning', 'account…
    query: str


class _HiringCafeJobsRequestOptional(TypedDict, total=False):
    # Optional workplace filter: 'remote', 'hybrid', or 'onsite'.
    workplace_type: Optional[str]
    # Maximum job listings to return (1-100).
    limit: int


class HiringCafeJobsRequest(_HiringCafeJobsRequestRequired, _HiringCafeJobsRequestOptional):
    """Search cross-ATS company career-site jobs on Hiring.Cafe."""


class HomeDepotProductRequest(TypedDict, total=False):
    """One Home Depot product, by item id or link."""

    # The 9-digit item id (the number at the end of a product link, or `item_id` from a search).
    item_id: Optional[str]
    # A homedepot.com/p/ product link instead of `item_id`.
    url: Optional[str]
    # Store number for the store price and its shelf stock.
    store_id: Optional[str]
    # US ZIP code for delivery options and dates.
    zip_code: Optional[str]


class HomeDepotReviewsRequest(TypedDict, total=False):
    """One page (10) of a Home Depot product's reviews."""

    # The 9-digit item id (the number at the end of a product link, or `item_id` from a search).
    item_id: Optional[str]
    # A homedepot.com/p/ product link instead of `item_id`.
    url: Optional[str]
    # Review order: newest (default), oldest, highest_rating, lowest_rating, most_helpful, or with_photos (reviews…
    sort: Union[Literal["newest", "oldest", "highest_rating", "lowest_rating", "most_helpful", "with_photos"], str]
    # Review page, 10 reviews a page.
    page: int
    # Only reviews with this star rating (1-5).
    rating: Optional[int]


class HomeDepotSearchRequest(TypedDict, total=False):
    """Home Depot products for a keyword or a category, 24 a page."""

    # What to search for, as typed in Home Depot's search box: 'cordless drill', 'hammer', '2x4 lumber'.
    query: Optional[str]
    # A Home Depot category link (https://www.homedepot.com/b/Appliances-Refrigerators/N-5yc1vZc3pi) or its N- code.
    category: Optional[str]
    # Home Depot store number for store prices (from POST /v1/homedepot/stores), e.g. '6175'.
    store_id: Optional[str]
    # US ZIP code for delivery availability, e.g. '10001'.
    zip_code: Optional[str]
    # Result page.
    page: int
    # Products per page (1-48).
    page_size: int


class _HomeDepotStockRequestRequired(TypedDict):
    # US ZIP code to search stores around.
    zip_code: str


class _HomeDepotStockRequestOptional(TypedDict, total=False):
    # The 9-digit item id.
    item_id: Optional[str]
    # A homedepot.com/p/ product link instead of `item_id`.
    url: Optional[str]
    # Search radius in miles.
    radius: int
    # Nearest stores to check (1-20).
    max_stores: int


class HomeDepotStockRequest(_HomeDepotStockRequestRequired, _HomeDepotStockRequestOptional):
    """One product's price and shelf stock in each store near a ZIP code."""


class _HomeDepotStoresRequestRequired(TypedDict):
    # A US ZIP code or an address, e.g. '10001' or 'Atlanta, GA'.
    place: str


class _HomeDepotStoresRequestOptional(TypedDict, total=False):
    # Search radius in miles.
    radius: int
    # Stores to return, nearest first.
    limit: int


class HomeDepotStoresRequest(_HomeDepotStoresRequestRequired, _HomeDepotStoresRequestOptional):
    """Home Depot stores near a ZIP code or address."""


class _HostelworldRequestRequired(TypedDict):
    # Numeric property id from Hostelworld URL, e.g. `hostelworld.com/pwa/hosteldetails.php/88047/...`.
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


class _HostelworldReviewsRequestRequired(TypedDict):
    # Numeric Hostelworld property id (e.g. `282310`) or full Hostelworld property URL (e.g. `https://www.hostelwor…
    property_id: str


class _HostelworldReviewsRequestOptional(TypedDict, total=False):
    # Page, from 1.
    page: int
    # Reviews per page.
    page_size: int
    # Hostelworld's own sort options.
    sort: Union[Literal["recent", "oldest", "rating_high", "rating_low"], str]
    # Optional ISO language filter (e.g. `en`, `es`, `de`). Omit to return reviews in all languages.
    language: Optional[str]


class HostelworldReviewsRequest(_HostelworldReviewsRequestRequired, _HostelworldReviewsRequestOptional):
    """Hostelworld guest reviews with category sub-ratings and property replies. Ratings are on Hostelworld's 0-10 scale."""


class _HotelNameLookupRequestRequired(TypedDict):
    # Hotel name as a guest would type it. Japanese and Korean sites list most hotels under their local-language na…
    name: str


class _HotelNameLookupRequestOptional(TypedDict, total=False):
    # City or area, used to rank candidates.
    city: str
    # Most candidates returned.
    limit: int


class HotelNameLookupRequest(_HotelNameLookupRequestRequired, _HotelNameLookupRequestOptional):
    """Find a source's own hotel id by hotel name, with its own search box."""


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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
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


class HuggingFaceDatasetsRequest(TypedDict, total=False):
    """Search open-source AI datasets on Hugging Face Hub."""

    # Dataset search keyword (e.g. `fineweb`, `gsm8k`, `code`, `medical`).
    query: Optional[str]
    # Organization or user namespace (e.g. `HuggingFaceFW`, `allenai`).
    author: Optional[str]
    # Sort metric: `downloads`, `likes`, `lastModified`, or `trendingScore`.
    sort: str
    # Maximum datasets to return (1-100).
    limit: int


class HuggingFaceModelsRequest(TypedDict, total=False):
    """Search AI models on Hugging Face Hub."""

    # Search keyword or model family (e.g. `llama`, `qwen`, `whisper`, `flux`).
    query: Optional[str]
    # Task pipeline filter (e.g. `text-generation`, `feature-extraction`, `text-to-image`).
    pipeline_tag: Optional[str]
    # Organization or user namespace (e.g. `meta-llama`, `Qwen`, `openai`).
    author: Optional[str]
    # Sort metric: `downloads`, `likes`, `lastModified`, or `trendingScore`.
    sort: str
    # Maximum models to return (1-100).
    limit: int


class _IdealoOffersRequestRequired(TypedDict):
    # Idealo's numeric product id: `product_id` of a result from `POST /v1/retail/idealo/search`.
    product_id: str


class _IdealoOffersRequestOptional(TypedDict, total=False):
    # Idealo country site. Prices are in that site's currency: EUR on idealo.de/.at/.fr/.it/.es, GBP on idealo.co.u…
    domain: Union[Literal["idealo.at", "idealo.co.uk", "idealo.de", "idealo.es", "idealo.fr", "idealo.it"], str]


class IdealoOffersRequest(_IdealoOffersRequestRequired, _IdealoOffersRequestOptional):
    """Per-merchant offers for one Idealo product."""


class _IdealoSearchRequestRequired(TypedDict):
    # Search terms, as typed into Idealo's search box.
    q: str


class _IdealoSearchRequestOptional(TypedDict, total=False):
    # Idealo country site. Prices are in that site's currency: EUR on idealo.de/.at/.fr/.it/.es, GBP on idealo.co.u…
    domain: Union[Literal["idealo.at", "idealo.co.uk", "idealo.de", "idealo.es", "idealo.fr", "idealo.it"], str]


class IdealoSearchRequest(_IdealoSearchRequestRequired, _IdealoSearchRequestOptional):
    """One page of Idealo price-comparison results."""


class _IkyuRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str
    # Ikyu hotel number (eight digits, `00000065`), or a hotel URL such as `www.ikyu.com/00000065/`.
    hotel_no: str


class _IkyuRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the one room quoted. Totals are for all of them.
    adults: int


class IkyuRequest(_IkyuRequestRequired, _IkyuRequestOptional):
    """Ikyu (一休.com): every room and plan for one stay."""


class ImportYetiHsCodeRequest(TypedDict):
    """US import totals and top trading companies for one HS code."""

    # HS code: 2 digits (chapter), 4 (heading) or 6 (subheading). Dots and spaces are allowed, e.g. 8473.30.
    code: str


class ImportYetiProfileRequest(TypedDict, total=False):
    """One company's or supplier's trade profile."""

    # An ImportYeti company or supplier link, e.g. https://www.importyeti.com/company/apple (the url a search resul…
    url: Optional[str]
    # company (a US importer) or supplier (a foreign shipper). Needed with slug.
    type: Optional[Union[Literal["company", "supplier"], str]]
    # The profile's slug, as in a search result's slug field (e.g. hon-hai-precision-industrial).
    slug: Optional[str]
    # Also return monthly shipments, weight and TEU since the first recorded shipment.
    include_time_series: bool


class _ImportYetiSearchRequestRequired(TypedDict):
    # Company or supplier name, or part of an address when search_by is address. Only the first 50 characters are m…
    q: str


class _ImportYetiSearchRequestOptional(TypedDict, total=False):
    # Match q against names (default) or against registered addresses.
    search_by: Union[Literal["name", "address"], str]
    # Keep only companies (US importers, consignees) or only suppliers (foreign shippers). Both when omitted.
    type: Optional[Union[Literal["company", "supplier"], str]]
    # Results page, 10 per page (1-14).
    page: int


class ImportYetiSearchRequest(_ImportYetiSearchRequestRequired, _ImportYetiSearchRequestOptional):
    """Companies and suppliers in US import records, by name or address."""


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
    """Indeed job search."""


class InstagramCommentsRequest(TypedDict):
    """Comments on one public post."""

    # A post shortcode or post URL.
    post: str


class _InstagramHashtagRequestRequired(TypedDict):
    # A hashtag (`space` or `#space`) or tag URL.
    tag: str


class _InstagramHashtagRequestOptional(TypedDict, total=False):
    # Optional cap on posts returned from this page (1-50).
    limit: Optional[int]


class InstagramHashtagRequest(_InstagramHashtagRequestRequired, _InstagramHashtagRequestOptional):
    """Popular media for one hashtag."""


class InstagramLocationRequest(TypedDict):
    """Media filed under one location."""

    # A numeric location id or location URL.
    location: str


class InstagramPostRequest(TypedDict):
    """One public post by shortcode or link."""

    # A post or reel shortcode, or its link (instagram.com/p/<code>/, /reel/<code>/).
    post: str


class InstagramPostsRequest(TypedDict):
    """One grid page (~12 posts) of a public profile."""

    # An Instagram username or profile URL.
    username: str


class InstagramProfileRequest(TypedDict):
    """One public Instagram profile by username or profile URL."""

    # An Instagram username (`@nasa`), username or profile URL.
    username: str


class _JalanRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str
    # Jalan hotel number (six digits, `yad389255` or `389255`), or a hotel URL such as `jalan.net/yad389255/`.
    hotel_no: str


class _JalanRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the one room quoted. Totals are for all of them.
    adults: int


class JalanRequest(_JalanRequestRequired, _JalanRequestOptional):
    """Jalan (じゃらんnet): every plan and room for one stay."""


class JobicyJobsRequest(TypedDict, total=False):
    """Search remote job listings on Jobicy."""

    # Skill or role keyword tag (e.g. `python`, `react`, `devops`, `marketing`).
    tag: Optional[str]
    # Region slug (e.g. `usa`, `europe`, `uk`, `canada`, `apac`, `latam`, `anywhere`).
    geo: Optional[str]
    # Industry slug (e.g. `dev`, `engineering`, `data-science`, `design`, `marketing`, `finance`).
    industry: Optional[str]
    # Maximum remote jobs to return (1-50).
    limit: int


class _KarrotSearchRequestRequired(TypedDict):
    # Search keywords.
    query: str


class _KarrotSearchRequestOptional(TypedDict, total=False):
    # Karrot region segment, e.g. ca or uk.
    region: str
    # Maximum listings (one search page).
    limit: int


class KarrotSearchRequest(_KarrotSearchRequestRequired, _KarrotSearchRequestOptional):
    """Response model."""


class _KeywordsQuestionsRequestRequired(TypedDict):
    # Seed topic or product.
    query: str


class _KeywordsQuestionsRequestOptional(TypedDict, total=False):
    # 2-letter country code.
    gl: str
    # Language code.
    hl: str


class KeywordsQuestionsRequest(_KeywordsQuestionsRequestRequired, _KeywordsQuestionsRequestOptional):
    """Generate question, comparison, and commercial-intent keyword ideas via Google Autocomplete."""


class _KeywordsSuggestRequestRequired(TypedDict):
    # Seed keyword or phrase.
    query: str


class _KeywordsSuggestRequestOptional(TypedDict, total=False):
    # Autocomplete engine (`google`, `youtube`, `amazon`, `bing`, `duckduckgo`, or `all`).
    source: Union[Literal["google", "youtube", "amazon", "bing", "duckduckgo", "all"], str]
    # 2-letter country code.
    gl: str
    # Language code.
    hl: str
    # Expand with A-Z suffixes for 80-150+ long-tail keyword ideas.
    expand: bool
    # Maximum unique keywords to return (1-300).
    limit: int


class KeywordsSuggestRequest(_KeywordsSuggestRequestRequired, _KeywordsSuggestRequestOptional):
    """Fetch multi-engine keyword autocomplete suggestions (Google, YouTube, Amazon, Bing, DuckDuckGo)."""


class KickChannelRequest(TypedDict):
    """Read a public Kick.com creator channel profile, socials, and live stream status."""

    # Kick.com channel slug (e.g. 'xqc') or full kick.com URL.
    slug: str


class _KickClipsRequestRequired(TypedDict):
    # Kick.com channel slug (e.g. 'xqc') or full kick.com URL.
    slug: str


class _KickClipsRequestOptional(TypedDict, total=False):
    # Sort clips by views or date.
    sort: Union[Literal["view", "date"], str]
    # Time window for top clips.
    time_range: Union[Literal["day", "week", "month", "all"], str]
    # Maximum clips to return (1-50).
    limit: int


class KickClipsRequest(_KickClipsRequestRequired, _KickClipsRequestOptional):
    """Read top or recent clips for one Kick.com channel."""


class KickLivestreamsRequest(TypedDict, total=False):
    """List top live Kick.com streams sorted by live viewer count."""

    # 2-letter ISO language code (e.g. 'en', 'es', 'fr').
    language: str
    # Optional Kick category slug filter (e.g. 'just-chatting').
    category: Optional[str]
    # 1-based page number (1-50).
    page: int
    # Livestreams per page (1-50).
    limit: int


class KickstarterSearchRequest(TypedDict, total=False):
    """Search Kickstarter crowdfunding projects with funding totals, goals, and backer counts."""

    # Optional keyword search (e.g. 'smartwatch', 'coffee', '3d printer').
    query: Optional[str]
    # Sort order: 'magic', 'popularity', 'newest', 'end_date', 'most_funded', or 'most_backed'.
    sort: str
    # Optional campaign state: 'live' or 'successful'.
    state: Optional[str]
    # Optional Kickstarter numeric category ID.
    category_id: Optional[int]
    # Result page number (1-100).
    page: int
    # Maximum campaigns to return per page (1-50).
    limit: int


class _KijijiSearchRequestRequired(TypedDict):
    # A www.kijiji.ca search URL.
    url: str


class _KijijiSearchRequestOptional(TypedDict, total=False):
    # Maximum listings to return.
    limit: int


class KijijiSearchRequest(_KijijiSearchRequestRequired, _KijijiSearchRequestOptional):
    """Response model."""


class _KleinanzeigenSearchRequestRequired(TypedDict):
    # Search keyword in German or English (e.g. `iphone`, `fahrrad`, `bmw`, `wohnung`).
    query: str


class _KleinanzeigenSearchRequestOptional(TypedDict, total=False):
    # Optional minimum price in EUR.
    min_price: Optional[int]
    # Optional maximum price in EUR.
    max_price: Optional[int]
    # 1-based page number.
    page: int
    # Ads per page (1-50).
    limit: int


class KleinanzeigenSearchRequest(_KleinanzeigenSearchRequestRequired, _KleinanzeigenSearchRequestOptional):
    """Search Germany's #1 classifieds marketplace (Kleinanzeigen.de)."""


class KlookActivitiesRequest(TypedDict, total=False):
    """Klook tours and activities by keyword, city name, or city_id."""

    # Free-text keyword such as 'shibuya', 'tokyo', or 'disneyland'.
    query: Optional[str]
    # City name ('Tokyo', 'Singapore'), Klook city URL, or numeric city id.
    city: Optional[str]
    # Numeric Klook city_id from /v1/klook/locations (e.g. 28 for Tokyo).
    city_id: Optional[int]
    # Result page (1-50).
    page: int
    # Activities per page (1-50).
    page_size: int
    # ISO currency for prices: USD, EUR, JPY, SGD ...
    currency: str


class KlookLocationsRequest(TypedDict):
    """Resolve a city or destination name to Klook city IDs."""

    # City or destination name to resolve.
    query: str


class _LastminuteRequestRequired(TypedDict):
    # lastminute.com hotel id, or its page URL (`.../one-aldwych_hid-134218`).
    hotel: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _LastminuteRequestOptional(TypedDict, total=False):
    # The hotel's city code (`TOR-5370` is London). Omit it and it is read from the hotel's page.
    destination: Optional[str]
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the one room quoted.
    adults: int


class LastminuteRequest(_LastminuteRequestRequired, _LastminuteRequestOptional):
    """lastminute.com: one hotel's headline price for one stay."""


class LetterboxdFilmRequest(TypedDict):
    """Read full Letterboxd film metadata, ratings, cast, and IMDb/TMDB links."""

    # Letterboxd film slug (e.g. 'dune-part-two') or full letterboxd.com/film/... URL.
    slug: str


class _LetterboxdSearchRequestRequired(TypedDict):
    # Movie title keyword to search.
    query: str


class _LetterboxdSearchRequestOptional(TypedDict, total=False):
    # 1-based page number (1-50).
    page: int
    # Films per page (1-50).
    limit: int


class LetterboxdSearchRequest(_LetterboxdSearchRequestRequired, _LetterboxdSearchRequestOptional):
    """Search Letterboxd films by title keyword."""


class LinkedInAdsDetailRequest(TypedDict):
    """Read full LinkedIn Ad Library creative and advertiser record by ad ID."""

    # Numeric LinkedIn Ad Library ID (e.g. '1650556243') or detail URL.
    ad_id: str


class LinkedInAdsSearchRequest(TypedDict, total=False):
    """Search public LinkedIn Ad Library creatives by keyword, advertiser, and country."""

    # Keyword matched across LinkedIn ad copy.
    keyword: Optional[str]
    # Optional advertiser or company name filter.
    advertiser: Optional[str]
    # Optional 2-letter ISO country code (e.g. 'US', 'GB', 'DE').
    country: Optional[str]
    # Maximum ads to return (1-50).
    limit: int


class LinkedInCompanyRequest(TypedDict, total=False):
    """One LinkedIn company page, by page link or handle; exactly one."""

    # The company page link: `linkedin.com/company/<handle>` (`/school/` and `/showcase/` pages work too).
    linkedin_url: Optional[str]
    # The `<handle>` part of `linkedin.com/company/<handle>`.
    handle: Optional[str]


class LinkedInEmployeesRequest(TypedDict, total=False):
    """Find public LinkedIn employee profiles for a company."""

    # Company name to search employees for (e.g. `Stripe`). At least one of `company_name`, `domain`, or `linkedin_…
    company_name: Optional[str]
    # Company domain (e.g. `stripe.com`). Used to match employees when `company_name` is omitted.
    domain: Optional[str]
    # Canonical HTTPS LinkedIn company page link (`https://www.linkedin.com/company/<slug>`).
    linkedin_url: Optional[str]
    # Optional job title or role filter (e.g. `Software Engineer`, `Product Manager`).
    title: Optional[str]
    # Optional city, state, or country filter (e.g. `San Francisco`, `Toronto`).
    location: Optional[str]
    # Maximum number of employees to return per page (1-50, default 10).
    limit: int
    # 1-based results page (1-20, default 1).
    page: int


class LinkedInJobRequest(TypedDict, total=False):
    """One LinkedIn posting's detail."""

    # LinkedIn's numeric job id: `job_id` of a card from `POST /v1/linkedin/jobs`.
    job_id: Optional[str]
    # A LinkedIn job link instead of `job_id`: `linkedin.com/jobs/view/<id>` (with or without the title slug) or an…
    url: Optional[str]


class LinkedInJobsRequest(TypedDict, total=False):
    """LinkedIn job search (the public, signed-out job search)."""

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


class LinkedInPostRequest(TypedDict):
    """One public LinkedIn post, by post or feed-update URL."""

    # Public LinkedIn post URL (`https://www.linkedin.com/posts/...` or `https://www.linkedin.com/feed/update/urn:l…
    url: str


class LinkedInProfileRequest(TypedDict, total=False):
    """One LinkedIn member profile, by profile link or handle; exactly one."""

    # The profile link: `linkedin.com/in/<handle>`.
    linkedin_url: Optional[str]
    # The `<handle>` part of `linkedin.com/in/<handle>`.
    handle: Optional[str]


class LinktreeProfileRequest(TypedDict):
    """Read a public Linktree creator profile, links, social accounts, and emails."""

    # Linktree handle (e.g. 'mrbeast', '@mrbeast') or full https://linktr.ee/<handle> URL.
    username: str


class _LiveNationSearchRequestRequired(TypedDict):
    # Site code: au, nz, uk
    site: str


class _LiveNationSearchRequestOptional(TypedDict, total=False):
    # City name (optional), e.g. 'Sydney'
    city: Optional[str]
    # Events on or after this date, YYYY-MM-DD (optional)
    date: Optional[str]
    # Page number (20 events per page)
    page: int


class LiveNationSearchRequest(_LiveNationSearchRequestRequired, _LiveNationSearchRequestOptional):
    """One page (20) of Live Nation AU, NZ or UK events."""


class LumaSearchRequest(TypedDict, total=False):
    """Search Luma tech meetups and community events."""

    # City name or place
    city: Optional[str]
    # Latitude for location search
    latitude: Optional[float]
    # Longitude for location search
    longitude: Optional[float]
    # Event category filter
    category: Optional[str]
    # ISO date for events after this date
    after: Optional[str]
    # Cursor for pagination
    pagination_cursor: Optional[str]
    # Results per page
    limit: int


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


class _MapsLeadsRequestRequired(TypedDict):
    # Business types to search (one Maps search each).
    search_terms: List[str]
    # City or area to search in.
    location: str


class _MapsLeadsRequestOptional(TypedDict, total=False):
    # Places enriched per search term.
    max_results: int
    # MX-check every harvested email domain (tags each address valid / risky-role / invalid). Off, or a DNS lookup…
    verify_emails: bool
    # Return only businesses with at least one harvested email.
    only_with_email: bool
    # Cap on addresses harvested per business site.
    max_emails_per_site: int


class MapsLeadsRequest(_MapsLeadsRequestRequired, _MapsLeadsRequestOptional):
    """Google Maps business leads with MX-checked emails."""


class MapsPhotosRequest(TypedDict, total=False):
    """Fetch high-resolution Google Maps place, Street View, and user review photos."""

    # Place search query (e.g. `Joe's Pizza Greenwich Village New York`). Optional when `place_token` and `name` ar…
    query: Optional[str]
    # Optional Google Maps `0x...:0x...` place token from `/v1/maps/search`.
    place_token: Optional[str]
    # Place name paired with `place_token` from `/v1/maps/search`.
    name: Optional[str]
    # 2-letter country code (default `us`).
    gl: str
    # Language code (default `en`).
    hl: str
    # Maximum photos to return (1-100, default 30).
    limit: int


class MapsReviewsRequest(TypedDict, total=False):
    """Fetch Google Maps place reviews and 1-5 star rating histogram."""

    # Place search query (e.g. `Joe's Pizza Greenwich Village New York`). Optional when `place_token` and `name` ar…
    query: Optional[str]
    # Optional Google Maps `0x...:0x...` place token from `/v1/maps/search`.
    place_token: Optional[str]
    # Place name paired with `place_token` from `/v1/maps/search`.
    name: Optional[str]
    # 2-letter country code (default `us`).
    gl: str
    # Language code (default `en`).
    hl: str
    # Maximum reviews to return (1-50, default 20).
    limit: int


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


class _MaritimeVesselsRequestRequired(TypedDict):
    # Latitude of the point to look up.
    lat: float
    # Longitude of the point to look up.
    lon: float


class _MaritimeVesselsRequestOptional(TypedDict, total=False):
    # Map zoom (1-20). One tile at this zoom answers; lower zooms cover more sea.
    zoom: int


class MaritimeVesselsRequest(_MaritimeVesselsRequestRequired, _MaritimeVesselsRequestOptional):
    """Live vessels in the map tile holding one point."""


class _MeetupSearchRequestRequired(TypedDict):
    # Event topic or keyword (e.g. 'python', 'startup', 'hiking').
    query: str


class _MeetupSearchRequestOptional(TypedDict, total=False):
    # Optional city or location string (e.g. 'us--ny--New York', 'London, GB').
    location: Optional[str]
    # Optional format filter: 'online' or 'inPerson'.
    event_type: Optional[Union[Literal["online", "inPerson"], str]]
    # Maximum events to return (1-50).
    limit: int


class MeetupSearchRequest(_MeetupSearchRequestRequired, _MeetupSearchRequestOptional):
    """Search public Meetup community events by keyword, location, and format."""


class NaukriGulfJobsRequest(TypedDict, total=False):
    """Search Middle East & Gulf jobs on Naukrigulf."""

    # Job role or skill keywords (e.g. `python`, `finance manager`, `civil engineer`).
    keywords: Optional[str]
    # Gulf city or country (e.g. `dubai`, `riyadh`, `abu dhabi`, `doha`, `uae`, `saudi arabia`).
    location: Optional[str]
    # Optional years of experience filter (0-40).
    experience: Optional[int]
    # Zero-based pagination offset.
    offset: int
    # Jobs per page (1-50).
    limit: int


class NaukriJobRequest(TypedDict, total=False):
    """One Naukri posting in full."""

    # Naukri's numeric job id (`job_id` in a search row).
    job_id: Optional[str]
    # A naukri.com job link instead of `job_id`.
    url: Optional[str]


class NaukriJobsRequest(TypedDict, total=False):
    """Naukri.com job search."""

    # Skills, designations or companies, as typed into Naukri's search box.
    keywords: Optional[str]
    # City or area, e.g. `bangalore`, `pune`, `delhi ncr`; several cities comma-separated.
    location: Optional[str]
    # Years of experience: only jobs whose range includes it (Naukri's experience filter).
    experience: Optional[int]
    # Only jobs posted within the last N days.
    freshness_days: Optional[Union[Literal[1, 3, 7, 15, 30], int]]
    # Only office, remote or hybrid jobs.
    work_mode: Optional[Union[Literal["office", "remote", "hybrid"], str]]
    # Result page, 20 jobs each. A page past the last match is an empty page and is not charged.
    page: int


class _NaverBlogRequestRequired(TypedDict):
    # Blog search keyword (Korean or English).
    query: str


class _NaverBlogRequestOptional(TypedDict, total=False):
    # 1-based results page (1-20, default 1).
    page: int
    # Maximum blog posts to return (1-30, default 15).
    limit: int


class NaverBlogRequest(_NaverBlogRequestRequired, _NaverBlogRequestOptional):
    """Search Naver Blog posts by keyword."""


class _NaverNewsRequestRequired(TypedDict):
    # News search keyword (Korean or English).
    query: str


class _NaverNewsRequestOptional(TypedDict, total=False):
    # Article sort order: `relevance` (default), `latest`, or `oldest`.
    sort: Union[Literal["relevance", "latest", "oldest"], str]
    # 1-based results page (1-20, default 1).
    page: int
    # Maximum news articles to return (1-30, default 15).
    limit: int


class NaverNewsRequest(_NaverNewsRequestRequired, _NaverNewsRequestOptional):
    """Search Naver News articles by keyword and sort order."""


class _NaverSearchRequestRequired(TypedDict):
    # Search query (Korean or English, e.g. `서울 호텔`, `python tutorial`).
    query: str


class _NaverSearchRequestOptional(TypedDict, total=False):
    # 1-based results page (1-20, default 1).
    page: int
    # Maximum organic results to return (1-30, default 15).
    limit: int


class NaverSearchRequest(_NaverSearchRequestRequired, _NaverSearchRequestOptional):
    """Search Naver South Korea organic web results."""


class _NhtsaComplaintsRequestRequired(TypedDict):
    # Vehicle make (e.g. 'Tesla', 'Toyota', 'Ford').
    make: str
    # Vehicle model (e.g. 'Model 3', 'Camry', 'F-150').
    model: str
    # 4-digit model year (e.g. 2023).
    model_year: int


class _NhtsaComplaintsRequestOptional(TypedDict, total=False):
    # Maximum complaints to return (1-100).
    limit: int


class NhtsaComplaintsRequest(_NhtsaComplaintsRequestRequired, _NhtsaComplaintsRequestOptional):
    """Fetch NHTSA consumer defect complaints by vehicle make, model, and year."""


class _NhtsaRecallsRequestRequired(TypedDict):
    # Vehicle make (e.g. 'Tesla', 'Toyota', 'Ford').
    make: str
    # Vehicle model (e.g. 'Model 3', 'Camry', 'F-150').
    model: str
    # 4-digit model year (e.g. 2023).
    model_year: int


class _NhtsaRecallsRequestOptional(TypedDict, total=False):
    # Maximum recalls to return (1-100).
    limit: int


class NhtsaRecallsRequest(_NhtsaRecallsRequestRequired, _NhtsaRecallsRequestOptional):
    """Fetch US DOT NHTSA safety recalls by vehicle make, model, and year."""


class _NhtsaVinRequestRequired(TypedDict):
    # 11-17 character VIN (letters/digits, no I/O/Q).
    vin: str


class _NhtsaVinRequestOptional(TypedDict, total=False):
    # Optional model year hint for partial VINs.
    model_year: Optional[int]


class NhtsaVinRequest(_NhtsaVinRequestRequired, _NhtsaVinRequestOptional):
    """Decode a 11-17 character Vehicle Identification Number (VIN) with US DOT NHTSA data."""


class _NominatimReverseRequestRequired(TypedDict):
    # Latitude in decimal degrees (-90 to 90).
    latitude: float
    # Longitude in decimal degrees (-180 to 180).
    longitude: float


class _NominatimReverseRequestOptional(TypedDict, total=False):
    # Address granularity zoom level (3=country, 10=city, 18=building).
    zoom: int
    # Preferred response language.
    language: str


class NominatimReverseRequest(_NominatimReverseRequestRequired, _NominatimReverseRequestOptional):
    """Reverse-geocode latitude and longitude coordinates into a structured OpenStreetMap address."""


class _NominatimSearchRequestRequired(TypedDict):
    # Free-form address, landmark, or city name (e.g. 'Eiffel Tower', '1600 Amphitheatre Pkwy').
    query: str


class _NominatimSearchRequestOptional(TypedDict, total=False):
    # Optional comma-separated 2-letter ISO country codes (e.g. 'us,ca', 'fr').
    country_codes: Optional[str]
    # Preferred response language.
    language: str
    # Maximum places to return (1-40).
    limit: int


class NominatimSearchRequest(_NominatimSearchRequestRequired, _NominatimSearchRequestOptional):
    """Forward-geocode an address, landmark, or place name via OpenStreetMap Nominatim."""


class _NorthDataSearchRequestRequired(TypedDict):
    # Company name, city, or register number to search on North Data (e.g. 'SAP', 'Siemens', 'HRB 719915').
    query: str


class _NorthDataSearchRequestOptional(TypedDict, total=False):
    # Maximum company matches to return (1-50).
    limit: int


class NorthDataSearchRequest(_NorthDataSearchRequestRequired, _NorthDataSearchRequestOptional):
    """Search European companies across Germany, France, Austria, Switzerland, Belgium, UK and more on North Data."""


class NorwayBrregCompanyRequest(TypedDict):
    """Read full Norwegian BRREG company profile by 9-digit organization number or URL."""

    # 9-digit Norwegian organisasjonsnummer (e.g. '923609016') or brreg.no URL.
    org_number: str


class NorwayBrregRolesRequest(TypedDict):
    """Read CEO, board members, and auditors for a Norwegian company."""

    # 9-digit Norwegian organisasjonsnummer (e.g. '923609016') or brreg.no URL.
    org_number: str


class _NorwayBrregSearchRequestRequired(TypedDict):
    # Company or organization name.
    query: str


class _NorwayBrregSearchRequestOptional(TypedDict, total=False):
    # Optional Norwegian organization form code (e.g. 'AS', 'ASA', 'ENK', 'NUF').
    org_form: Optional[str]
    # Optional 4-digit Norwegian municipality code (e.g. '0301' for Oslo).
    municipality: Optional[str]
    # 1-based page number (1-100).
    page: int
    # Companies per page (1-100).
    limit: int


class NorwayBrregSearchRequest(_NorwayBrregSearchRequestRequired, _NorwayBrregSearchRequestOptional):
    """Search Norwegian companies in Brønnøysundregistrene (Enhetsregisteret)."""


class NpiProviderRequest(TypedDict):
    """Look up a single US healthcare provider or organization by 10-digit NPI."""

    # 10-digit US National Provider Identifier (NPI).
    npi: str


class NpiSearchRequest(TypedDict, total=False):
    """Search US physicians, clinicians, and healthcare organizations in the CMS NPI Registry."""

    # Individual clinician first name (supports trailing wildcard '*').
    first_name: Optional[str]
    # Individual clinician last name (supports trailing wildcard '*').
    last_name: Optional[str]
    # Healthcare organization or clinic name.
    organization_name: Optional[str]
    # Medical specialty or taxonomy (e.g. 'Cardiology', 'Dentist', 'Dermatology').
    taxonomy_description: Optional[str]
    # Practice city (e.g. 'Boston', 'Austin').
    city: Optional[str]
    # 2-letter US state code (e.g. 'MA', 'CA', 'NY').
    state: Optional[str]
    # 5-digit ZIP code or prefix (e.g. '02115').
    postal_code: Optional[str]
    # 'NPI-1' for individual clinicians or 'NPI-2' for healthcare organizations.
    enumeration_type: Optional[Union[Literal["NPI-1", "NPI-2"], str]]
    # Providers per page (1-200).
    limit: int
    # Offset for pagination (0-1000).
    skip: int


class NpmPackageRequest(TypedDict):
    """Read npm package metadata, dependencies, maintainers, and last-month downloads."""

    # npm package name (e.g. 'express', '@types/node') or npmjs.com URL.
    package: str


class _NpmSearchRequestRequired(TypedDict):
    # Search keyword, package name, or scope (e.g. 'express', 'react', '@types').
    query: str


class _NpmSearchRequestOptional(TypedDict, total=False):
    # Packages per page (1-100).
    limit: int
    # Result offset for pagination (0-5000).
    offset: int


class NpmSearchRequest(_NpmSearchRequestRequired, _NpmSearchRequestOptional):
    """Search npm Registry packages by keyword, author, or scope."""


class _NuGetSearchRequestRequired(TypedDict):
    # Package ID or keyword (e.g. 'Newtonsoft.Json', 'Serilog', 'Dapper').
    query: str


class _NuGetSearchRequestOptional(TypedDict, total=False):
    # Include prerelease versions in results.
    prerelease: bool
    # Zero-based result offset for pagination (0-5000).
    skip: int
    # Packages per page (1-100).
    limit: int


class NuGetSearchRequest(_NuGetSearchRequestRequired, _NuGetSearchRequestOptional):
    """Search .NET / C# packages on the NuGet gallery."""


class NvdCveRequest(TypedDict):
    """Read full details for a single CVE by ID or URL."""

    # CVE identifier (e.g. 'CVE-2024-3094') or nvd.nist.gov URL.
    cve_id: str


class NvdSearchRequest(TypedDict, total=False):
    """Search NIST NVD CVE 2.0 vulnerabilities."""

    # Keyword search across CVE descriptions (e.g. 'openssl', 'kubernetes').
    query: Optional[str]
    # Optional CVSS v3 severity filter.
    severity: Optional[Union[Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"], str]]
    # Optional CWE weakness ID (e.g. 'CWE-79', 'CWE-89').
    cwe_id: Optional[str]
    # Optional CPE 2.3 product string.
    cpe_name: Optional[str]
    # When true, return only CVEs listed in CISA's Known Exploited Vulnerabilities catalog.
    has_kev: bool
    # CVEs per page (1-100).
    limit: int
    # 0-based offset for pagination (0-10000).
    start_index: int


class NwsForecastRequest(TypedDict):
    """Fetch official NOAA / National Weather Service 7-day forecast for a US coordinate."""

    # US latitude in decimal degrees.
    latitude: float
    # US longitude in decimal degrees.
    longitude: float


class OddsCompareRequest(TypedDict, total=False):
    """Compare odds for one game, or for one question, across sites."""

    # Question mode: words of a prediction-market question, for example 'Fed decision December' or '2028 Republican…
    query: Optional[str]
    # Game mode: the league. Compares the game's moneyline on Polymarket, Kalshi, Pinnacle and FanDuel. Needs teams.
    sport: Optional[Union[Literal["nba", "nfl", "nhl", "mlb", "ncaab", "ncaaf"], str]]
    # Game mode: one or two teams, as a nickname ('Lakers'), a full name ('Los Angeles Lakers') or, for college, th…
    teams: Optional[List[str]]
    # Game mode: the game's US date (YYYY-MM-DD). Without it, the next game between the teams.
    date: Optional[str]
    # Optional subset of sites. Game mode takes polymarket, kalshi, pinnacle and fanduel; question mode takes polym…
    sites: Optional[List[Union[Literal["polymarket", "kalshi", "pinnacle", "fanduel", "predictit", "smarkets"], str]]]
    # Question mode: markets per site (1-10).
    limit: int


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
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Null when omitted.
    market: Optional[Union["Market52", str]]
    # ISO currency for the returned prices. It is part of the request, so it does not depend on where the request i…
    currency: Optional[Union["Currency39", str]]
    # Occupancy. Any value 1-8 works. Children are not supported by the calendar.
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
    # Fetch this many device profiles and merge. Each one is an extra page fetch; 2 is the sensible maximum.
    coverage: int
    # Sources to insist on; retries a thin answer. Defaults to official + Booking + Hotels.com + Expedia + Agoda. P…
    require_sources: Optional[List[str]]
    # Fetch again (up to 3 extra pages) until an offer carries per-room detail. Google omits room detail from about…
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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # Rooms requested.
    rooms: int
    # Children besides `adults`, ages in `children_ages`; 422 if the hotel cannot price children.
    children: int
    # One age (0-17) per child.
    children_ages: List[int]
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Also shop these eligibility-restricted rates where the hotel's engine offers them (Hilton, Marriott, Radisson…
    qualified_rates: List[Union[Literal["aaa", "senior", "government"], str]]
    # Promotional or voucher code for special rates, where the hotel's booking engine takes one. A code in the book…
    promo_code: Optional[str]


class OfficialRequest(_OfficialRequestRequired, _OfficialRequestOptional):
    """One official-site lookup, whichever booking engine the hotel runs."""


class OnTheMarketSearchRequest(TypedDict, total=False):
    """One page (up to 30) of OnTheMarket listings, for sale or to rent."""

    # sale or rent.
    mode: str
    # Minimum price (GBP; per month for rent).
    min_price: Optional[int]
    # Maximum price (GBP; per month for rent).
    max_price: Optional[int]
    # Minimum bedrooms.
    min_bedrooms: Optional[int]
    # Place name, turned into OnTheMarket's slug (St Albans -> st-albans). Ignored when place is supplied.
    location: Optional[str]
    # OnTheMarket place slug from its URLs, e.g. st-albans.
    place: Optional[str]
    # Result page.
    page: int


class OpenAlexAuthorRequest(TypedDict, total=False):
    """One OpenAlex researcher profile with h-index, citation history, and top papers."""

    # OpenAlex author ID (e.g. 'A5108093963').
    author_id: Optional[str]
    # ORCID identifier (e.g. '0000-0002-9322-3515').
    orcid: Optional[str]
    # An openalex.org/A... or orcid.org/... URL.
    url: Optional[str]
    # Include the author's top works alongside their profile.
    include_works: bool
    # Number of top works to include (1-50).
    works_limit: int
    # Sort order for included works: cited_by_count or publication_date.
    works_sort: Union[Literal["cited_by_count", "publication_date"], str]


class _OpenAlexAuthorsRequestRequired(TypedDict):
    # Researcher name to search.
    query: str


class _OpenAlexAuthorsRequestOptional(TypedDict, total=False):
    # Sort order: relevance, cited_by_count, or works_count.
    sort: Union[Literal["relevance", "cited_by_count", "works_count"], str]
    # Result page (1-200).
    page: int
    # Authors per page (1-50).
    page_size: int


class OpenAlexAuthorsRequest(_OpenAlexAuthorsRequestRequired, _OpenAlexAuthorsRequestOptional):
    """Search 100M+ researchers and academics on OpenAlex."""


class OpenAlexWorkRequest(TypedDict, total=False):
    """One OpenAlex academic paper in full by work_id, doi, or url."""

    # OpenAlex work ID (e.g. 'W2626778328') or 'pmid:<num>'.
    work_id: Optional[str]
    # DOI string (e.g. '10.48550/arXiv.1706.03762').
    doi: Optional[str]
    # An openalex.org/W... or doi.org/... URL.
    url: Optional[str]


class OpenAlexWorksRequest(TypedDict, total=False):
    """Search OpenAlex academic papers, preprints, and citation graphs."""

    # Search keywords across titles, abstracts, and full text.
    query: Optional[str]
    # OpenAlex work ID (e.g. 'W2626778328') to list papers citing it.
    cites: Optional[str]
    # OpenAlex author ID (e.g. 'A5108093963') to list their works.
    author_id: Optional[str]
    # Earliest publication year.
    year_from: Optional[int]
    # Latest publication year.
    year_to: Optional[int]
    # Filter to open-access papers only when true.
    open_access: Optional[bool]
    # Optional work type filter: article, preprint, book, dataset, review.
    work_type: Optional[str]
    # Sort order: relevance, cited_by_count, or publication_date.
    sort: Union[Literal["relevance", "cited_by_count", "publication_date"], str]
    # Result page (1-200).
    page: int
    # Works per page (1-50).
    page_size: int


class OpenFoodFactsProductRequest(TypedDict):
    """Look up a single packaged food product by EAN/UPC barcode."""

    # EAN-13, EAN-8, or UPC barcode digits (e.g. `3017620422003`).
    barcode: str


class OpenFoodFactsSearchRequest(TypedDict, total=False):
    """Search packaged food and beverage products on Open Food Facts."""

    # Product keyword search (e.g. `nutella`, `oat milk`, `protein bar`).
    query: Optional[str]
    # Optional category tag filter (e.g. `chocolates`, `beverages`, `cereals`).
    category: Optional[str]
    # Optional brand name filter (e.g. `ferrero`, `nestle`, `danone`).
    brand: Optional[str]
    # 1-based page number.
    page: int
    # Products per page (1-100).
    limit: int


class OpenTableRestaurantRequest(TypedDict, total=False):
    """One OpenTable restaurant profile with menus and diner reviews."""

    # Restaurant slug after /r/ in an OpenTable link (e.g. 'carbone-new-york').
    slug: Optional[str]
    # An opentable.com restaurant profile URL ending in /r/<slug>.
    url: Optional[str]


class _OpenTableSearchRequestRequired(TypedDict):
    # Search term such as 'sushi new york', 'italian chicago', or a restaurant name.
    term: str


class _OpenTableSearchRequestOptional(TypedDict, total=False):
    # Optional OpenTable metroId (e.g. 8 for New York City).
    metro_id: Optional[int]
    # Party size (1-20).
    covers: int
    # Optional ISO local dining time: YYYY-MM-DDTHH:MM.
    date_time: Optional[str]
    # Result page (1-10).
    page: int


class OpenTableSearchRequest(_OpenTableSearchRequestRequired, _OpenTableSearchRequestOptional):
    """OpenTable restaurant search by keyword/location."""


class OpenVcFundRequest(TypedDict):
    """Read full OpenVC investor fund profile and team."""

    # OpenVC fund slug (e.g. 'VentureSouth', '1517 Fund') or full openvc.app/fund/... URL.
    slug: str


class OpenVcSearchRequest(TypedDict, total=False):
    """Search OpenVC venture capital, angel, and family-office investors."""

    # Keyword to search investors (e.g. 'ai', 'fintech', 'saas').
    query: Optional[str]
    # Optional curated OpenVC list slug when query is omitted (e.g. 'venture-capital-firms', 'angel-groups', 'famil…
    investor_list: Optional[str]
    # Maximum investors to return (1-100).
    limit: int


class OrcidProfileRequest(TypedDict):
    """Read a full ORCID researcher profile by ORCID iD or URL."""

    # 16-character ORCID iD (e.g. '0000-0002-1825-0097') or orcid.org URL.
    orcid_id: str


class _OrcidSearchRequestRequired(TypedDict):
    # Researcher name, topic, keyword, or Solr expression.
    query: str


class _OrcidSearchRequestOptional(TypedDict, total=False):
    # Optional university or institution affiliation filter (e.g. 'MIT', 'Stanford').
    affiliation: Optional[str]
    # Researchers per page (1-100).
    limit: int
    # 0-based result offset (0-10000).
    start: int


class OrcidSearchRequest(_OrcidSearchRequestRequired, _OrcidSearchRequestOptional):
    """Search ORCID global researchers by name, topic, or institution."""


class OtodomSearchRequest(TypedDict, total=False):
    """Search Polish real estate listings for sale or rent on Otodom.pl."""

    # Polish city shortcut ('warszawa', 'krakow', 'wroclaw', 'gdansk', 'poznan', 'lodz', 'katowice') or Otodom voiv…
    location: str
    # Listing type: 'buy' (or 'sprzedaz') or 'rent' (or 'wynajem').
    transaction: str
    # Property type: 'apartment', 'house', 'land', 'commercial', or 'room'.
    property_type: str
    # Result page number (1-100).
    page: int
    # Maximum listings to return per page (1-72).
    limit: int
    # Optional minimum price in PLN.
    price_min: Optional[int]
    # Optional maximum price in PLN.
    price_max: Optional[int]
    # Optional minimum area in square meters.
    area_min: Optional[int]
    # Optional maximum area in square meters.
    area_max: Optional[int]


class PackagistPackageRequest(TypedDict):
    """Read full Packagist PHP package metadata, download totals, and GitHub stats."""

    # Composer 'vendor/package' name (e.g. 'laravel/framework') or packagist.org URL.
    package: str


class _PackagistSearchRequestRequired(TypedDict):
    # Package keyword or vendor name (e.g. 'laravel', 'symfony', 'guzzle').
    query: str


class _PackagistSearchRequestOptional(TypedDict, total=False):
    # Optional Packagist tag filter.
    tag: Optional[str]
    # Optional Composer package type (e.g. 'library', 'symfony-bundle', 'wordpress-plugin').
    package_type: Optional[str]
    # 1-based page number (1-100).
    page: int
    # Packages per page (1-100).
    limit: int


class PackagistSearchRequest(_PackagistSearchRequestRequired, _PackagistSearchRequestOptional):
    """Search PHP / Composer packages on Packagist."""


class PeopleSearchRequest(TypedDict, total=False):
    """Search public professional profiles by person name without requiring a company domain."""

    # Person's first name (e.g. `Patrick`). Must be paired with `last_name` unless full `name` is provided.
    first_name: Optional[str]
    # Person's last name (e.g. `Collison`). Must be paired with `first_name` unless full `name` is provided.
    last_name: Optional[str]
    # Person's full name containing at least first and last name (e.g. `Patrick Collison`). Alternative to `first_n…
    name: Optional[str]
    # Optional city, state, or country filter (e.g. `San Francisco`, `London`).
    location: Optional[str]
    # Optional job title or role keyword (e.g. `CEO`, `Software Engineer`).
    title: Optional[str]
    # Optional company name hint (e.g. `Stripe`, `Microsoft`).
    company: Optional[str]
    # Maximum number of candidate profiles to return per page (1-50, default 10).
    limit: int
    # 1-based results page (1-20, default 1).
    page: int


class _PexelsPhotosRequestRequired(TypedDict):
    # Photo search query.
    query: str


class _PexelsPhotosRequestOptional(TypedDict, total=False):
    # Result page (1-based).
    page: int
    # Optional photo orientation.
    orientation: Optional[Union[Literal["landscape", "portrait", "square"], str]]
    # Optional minimum resolution tier.
    size: Optional[Union[Literal["large", "medium", "small"], str]]
    # Optional color name or hex code (e.g. 'blue' or '0044ff').
    color: Optional[str]


class PexelsPhotosRequest(_PexelsPhotosRequestRequired, _PexelsPhotosRequestOptional):
    """Search Pexels free stock photos."""


class _PexelsVideosRequestRequired(TypedDict):
    # Video search query.
    query: str


class _PexelsVideosRequestOptional(TypedDict, total=False):
    # Result page (1-based).
    page: int
    # Optional video orientation.
    orientation: Optional[Union[Literal["landscape", "portrait", "square"], str]]
    # Optional resolution tier.
    size: Optional[Union[Literal["large", "medium", "small"], str]]


class PexelsVideosRequest(_PexelsVideosRequestRequired, _PexelsVideosRequestOptional):
    """Search Pexels free stock videos."""


class PinterestPinRequest(TypedDict):
    """Fetch one Pinterest pin by numeric ID or URL."""

    # Numeric Pinterest pin ID or full pin URL.
    pin: str


class PinterestProfileRequest(TypedDict):
    """Fetch a public Pinterest user profile."""

    # Pinterest username or profile URL.
    username: str


class _PinterestSearchRequestRequired(TypedDict):
    # Search keyword or phrase.
    query: str


class _PinterestSearchRequestOptional(TypedDict, total=False):
    # Cursor bookmark from the previous page.
    bookmark: Optional[str]
    # Pins per page (1-50).
    page_size: int
    # Include promoted/sponsored pins when true.
    include_promoted: bool


class PinterestSearchRequest(_PinterestSearchRequestRequired, _PinterestSearchRequestOptional):
    """Search Pinterest pins by keyword with bookmark cursor paging."""


class _PinterestUserPinsRequestRequired(TypedDict):
    # Pinterest username or profile URL.
    username: str


class _PinterestUserPinsRequestOptional(TypedDict, total=False):
    # Cursor bookmark from the previous page.
    bookmark: Optional[str]
    # Pins per page (1-50).
    page_size: int


class PinterestUserPinsRequest(_PinterestUserPinsRequestRequired, _PinterestUserPinsRequestOptional):
    """List cursor-paginated pins published by a Pinterest user."""


class _PodcastsLookupRequestRequired(TypedDict):
    # Numeric Apple Podcasts show ID (e.g. 1236907421).
    podcast_id: int


class _PodcastsLookupRequestOptional(TypedDict, total=False):
    # 2-letter ISO storefront country code.
    country: str
    # Maximum recent episodes to include (0-50).
    episodes_limit: int


class PodcastsLookupRequest(_PodcastsLookupRequestRequired, _PodcastsLookupRequestOptional):
    """Look up an Apple Podcasts show and its recent episodes by numeric podcast ID."""


class _PodcastsSearchRequestRequired(TypedDict):
    # Podcast title, topic, or host keyword (e.g. 'startup', 'ai', 'finance').
    query: str


class _PodcastsSearchRequestOptional(TypedDict, total=False):
    # 2-letter ISO storefront country code (e.g. 'US', 'GB', 'CA').
    country: str
    # Maximum podcasts to return (1-100).
    limit: int


class PodcastsSearchRequest(_PodcastsSearchRequestRequired, _PodcastsSearchRequestOptional):
    """Search Apple Podcasts shows and retrieve RSS feed URLs and publisher metadata."""


class PortugalCompaniesCompanyRequest(TypedDict):
    """Read a Portuguese company profile by 9-digit NIPC, slug, or URL."""

    # 9-digit Portuguese NIPC/NIF (e.g. '500697256'), Racius slug, or racius.com URL.
    company: str


class _PortugalCompaniesSearchRequestRequired(TypedDict):
    # Portuguese company name or 9-digit NIPC/NIF.
    query: str


class _PortugalCompaniesSearchRequestOptional(TypedDict, total=False):
    # Result page (1-based).
    page: int


class PortugalCompaniesSearchRequest(_PortugalCompaniesSearchRequestRequired, _PortugalCompaniesSearchRequestOptional):
    """Search Portuguese companies by name or 9-digit NIPC/NIF."""


class _PriceChartingSearchRequestRequired(TypedDict):
    # Card or collectible search query.
    query: str


class _PriceChartingSearchRequestOptional(TypedDict, total=False):
    # Maximum products to return (1-50).
    limit: int


class PriceChartingSearchRequest(_PriceChartingSearchRequestRequired, _PriceChartingSearchRequestOptional):
    """Search PriceCharting for trading card, Pokemon, sports card, and retro game prices."""


class ProperatiListingRequest(TypedDict):
    """Read full property details for one Properati listing URL."""

    # Full Properati listing URL (properati.com.{ar,co,ec,pe}/detalle/...).
    url: str


class ProperatiSearchRequest(TypedDict, total=False):
    """Search Properati LATAM real estate listings (AR, CO, EC, PE)."""

    # LATAM country site: ar (Argentina), co (Colombia), ec (Ecuador), or pe (Peru).
    country: Union[Literal["ar", "co", "ec", "pe"], str]
    # Listing transaction type (venta/sale or alquiler/arriendo/rent).
    operation: Union[Literal["venta", "alquiler", "arriendo", "sale", "rent"], str]
    # Optional city or region slug (e.g. 'capital-federal', 'quito', 'lima', 'antioquia-colombia').
    location: Optional[str]
    # Optional property type slug (e.g. 'departamento', 'apartamento', 'casa', 'oficina').
    property_type: Optional[str]
    # Result page (1-based, up to 30 listings per page).
    page: int


class PubMedArticleRequest(TypedDict, total=False):
    """One PubMed record by PMID or article URL."""

    # PubMed id, e.g. `39879231`: the number in a PubMed article URL or `pmid` from `POST /v1/pubmed/search`.
    pmid: Optional[str]
    # A PubMed article link instead of `pmid`: `pubmed.ncbi.nlm.nih.gov/<pmid>/`.
    url: Optional[str]


class _PubMedSearchRequestRequired(TypedDict):
    # PubMed query, in PubMed's own syntax: words, phrases, field tags (`cancer[Title]`, `"cold water"[MeSH]`), and…
    term: str


class _PubMedSearchRequestOptional(TypedDict, total=False):
    # Result page, from 1.
    page: int
    # Records per page; each is a full PubMed record.
    page_size: int
    # Result order.
    sort: Union[Literal["relevance", "pub_date", "author", "journal"], str]
    # Earliest publication date: YYYY, YYYY/MM or YYYY/MM/DD.
    date_from: Optional[str]
    # Latest publication date, same formats as `date_from`.
    date_to: Optional[str]


class PubMedSearchRequest(_PubMedSearchRequestRequired, _PubMedSearchRequestOptional):
    """PubMed search."""


class RacesSearchRequest(TypedDict, total=False):
    """Upcoming RunSignup races by state or ZIP radius."""

    # US state code (e.g., 'NY', 'CA')
    state: Optional[str]
    # City name (with state)
    city: Optional[str]
    # US ZIP code for a radius search
    zipcode: Optional[str]
    # Miles around zipcode
    radius: Optional[int]
    # Races on or after (YYYY-MM-DD); default today
    start_date: Optional[str]
    # Races on or before (YYYY-MM-DD)
    end_date: Optional[str]
    # RunSignup event type, e.g. running_race, triathlon
    event_type: Optional[str]
    # Page number
    page: int
    # Results per page
    per_page: int


class _RakutenRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str
    # Rakuten Travel hotel number, or a hotel URL that carries it: `travel.rakuten.co.jp/HOTEL/74637/` or `hotel.tr…
    hotel_no: str


class _RakutenRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the one room quoted. Totals are for all of them.
    adults: int


class RakutenRequest(_RakutenRequestRequired, _RakutenRequestOptional):
    """Rakuten Travel (楽天トラベル): every room type and plan for one stay."""


class RealtorPropertyRequest(TypedDict, total=False):
    """One Realtor.com (US) property detail by property_id or listing URL."""

    # Numeric Realtor.com property_id (e.g. '8102930727').
    property_id: Optional[str]
    # A realtor.com property detail URL.
    url: Optional[str]


class RealtorSearchRequest(TypedDict, total=False):
    """Realtor.com (US) property search."""

    # US city/state, ZIP code, or neighborhood (e.g. 'Austin, TX', '78701'). Required unless url is given.
    location: Optional[str]
    # A realtor.com search page URL; overrides location.
    url: Optional[str]
    # Listing status: 'for_sale', 'for_rent', or 'sold'.
    status: str
    # Minimum price in USD.
    price_min: Optional[int]
    # Maximum price in USD.
    price_max: Optional[int]
    # Minimum bedrooms.
    beds_min: Optional[int]
    # Maximum bedrooms.
    beds_max: Optional[int]
    # Minimum bathrooms.
    baths_min: Optional[int]
    # Maximum bathrooms.
    baths_max: Optional[int]
    # Minimum square footage.
    sqft_min: Optional[int]
    # Maximum square footage.
    sqft_max: Optional[int]
    # Optional property type filter.
    property_type: Optional[str]
    # Sort order: 'relevant', 'price_asc', 'price_desc', or 'newest'.
    sort: str
    # Maximum listings to return (1..200).
    limit: int
    # Pagination offset (0..10000).
    offset: int


class RecallsSearchRequest(TypedDict, total=False):
    """Search official US product recalls across CPSC, FDA, and NHTSA."""

    # Recall authority (`cpsc`, `fda`, `nhtsa`, or `canada`).
    source: Union[Literal["cpsc", "fda", "nhtsa", "canada"], str]
    # Product keyword (for `cpsc` or `fda`).
    query: Optional[str]
    # Vehicle make (required for `nhtsa`).
    make: Optional[str]
    # Vehicle model (required for `nhtsa`).
    model: Optional[str]
    # Vehicle model year (required for `nhtsa`).
    year: Optional[int]
    # Maximum recalls to return (1-100).
    limit: int


class RedfinPropertyRequest(TypedDict):
    # A redfin.com property detail page URL.
    url: str


class _RedfinSearchRequestRequired(TypedDict):
    # A redfin.com city, zipcode or neighborhood page URL.
    url: str


class _RedfinSearchRequestOptional(TypedDict, total=False):
    # Maximum listings to return (Redfin caps one page at 350).
    limit: int


class RedfinSearchRequest(_RedfinSearchRequestRequired, _RedfinSearchRequestOptional):
    """Response model."""


class ReedJobRequest(TypedDict):
    """Fetch complete details for one UK job posting on Reed.co.uk."""

    # Numeric Reed job ID (e.g. '57612163') or full reed.co.uk job URL.
    job_id_or_url: str


class _ReedJobsRequestRequired(TypedDict):
    # Job title, skill, or keyword to search on Reed.co.uk (e.g. 'python', 'accountant', 'nurse').
    query: str


class _ReedJobsRequestOptional(TypedDict, total=False):
    # Optional UK city, county, or postcode (e.g. 'london', 'manchester', 'edinburgh').
    location: Optional[str]
    # Result page number (1-50).
    page: int
    # Maximum jobs to return per page (1-50).
    limit: int
    # Optional minimum annual salary in GBP.
    salary_from: Optional[int]
    # Optional maximum annual salary in GBP.
    salary_to: Optional[int]
    # When true, filter for work-from-home / remote UK roles.
    remote: bool


class ReedJobsRequest(_ReedJobsRequestRequired, _ReedJobsRequestOptional):
    """Search UK job listings with salaries on Reed.co.uk."""


class ReferenceUniversitiesRequest(TypedDict, total=False):
    """Search 10,000+ global universities by name, country, or domain."""

    # University name substring (e.g. `Stanford`, `Oxford`).
    name: Optional[str]
    # Country name or ISO alpha-2 code (e.g. `US`, `United Kingdom`).
    country: Optional[str]
    # University email/web domain substring (e.g. `mit.edu`).
    domain: Optional[str]
    # Maximum results (1-100).
    limit: int


class RemoteOkJobsRequest(TypedDict, total=False):
    """Search remote tech & startup jobs with USD salaries and tags on RemoteOK."""

    # Optional job title, skill, or company keyword.
    query: Optional[str]
    # Optional RemoteOK skill tag (e.g. 'python', 'devops', 'react', 'ai', 'design').
    tag: Optional[str]
    # Optional company name substring filter.
    company: Optional[str]
    # Optional minimum USD annual salary filter.
    min_salary: Optional[int]
    # Maximum jobs to return (1-100).
    limit: int


class RemotiveJobsRequest(TypedDict, total=False):
    """Search public remote jobs on Remotive by keyword, category, and company."""

    # Optional job title or skill keyword (e.g. 'python', 'react', 'product manager').
    query: Optional[str]
    # Optional Remotive category slug (e.g. 'software-dev', 'product', 'marketing', 'data').
    category: Optional[str]
    # Optional company name filter.
    company_name: Optional[str]
    # Maximum jobs to return (1-100).
    limit: int


class _ResidentAdvisorSearchRequestRequired(TypedDict):
    # RA area ID (e.g., 8 New York, 13 London, 23 Los Angeles, 34 Berlin)
    area_id: int


class _ResidentAdvisorSearchRequestOptional(TypedDict, total=False):
    # Start date (YYYY-MM-DD); defaults to today
    date_from: Optional[str]
    # End date (YYYY-MM-DD)
    date_to: Optional[str]
    # Page number
    page: int
    # Results per page
    page_size: int


class ResidentAdvisorSearchRequest(_ResidentAdvisorSearchRequestRequired, _ResidentAdvisorSearchRequestOptional):
    """Search Resident Advisor club nights and festivals."""


class _ResyAvailabilityRequestRequired(TypedDict):
    # Numeric Resy venue id (from /v1/resy/search or /v1/resy/venue).
    venue_id: int
    # Reservation date (YYYY-MM-DD).
    day: str


class _ResyAvailabilityRequestOptional(TypedDict, total=False):
    # Number of guests (1-20).
    party_size: int
    # Optional latitude.
    latitude: float
    # Optional longitude.
    longitude: float


class ResyAvailabilityRequest(_ResyAvailabilityRequestRequired, _ResyAvailabilityRequestOptional):
    """Fetch real-time Resy reservation time slots for one venue on a date and party size."""


class ResySearchRequest(TypedDict, total=False):
    """Search Resy venues near a geographic point with optional live slot previews."""

    # Search keyword or cuisine (e.g. 'pizza', 'sushi', 'italian').
    query: str
    # Center latitude for venue search.
    latitude: float
    # Center longitude for venue search.
    longitude: float
    # Search radius in meters (default 16100 ~= 10 miles).
    radius_meters: int
    # Optional dining date (YYYY-MM-DD) to include live reservation slots.
    day: Optional[str]
    # Party size when 'day' is supplied.
    party_size: int
    # 1-based results page (1-50).
    page: int
    # Venues per page (max 50).
    per_page: int


class ResyVenueRequest(TypedDict, total=False):
    """Fetch full details for one Resy restaurant by numeric venue_id or url_slug + location."""

    # Numeric Resy venue id (e.g. 6194). Supply either venue_id or url_slug + location.
    venue_id: Optional[int]
    # Resy venue slug (e.g. 'carbone') or full Resy venue URL.
    url_slug: Optional[str]
    # Resy city code (e.g. 'ny', 'chi', 'sf', 'la') when passing url_slug.
    location: Optional[str]


class ReverbListingRequest(TypedDict):
    """Fetch complete details, description, shop info and photos for a Reverb listing."""

    # Numeric Reverb listing ID (e.g. '66395528') or full https://reverb.com/item/... URL.
    url_or_id: str


class _ReverbSearchRequestRequired(TypedDict):
    # Gear search keyword (e.g. 'fender stratocaster', 'moog sub 37', 'neumann u87').
    query: str


class _ReverbSearchRequestOptional(TypedDict, total=False):
    # Optional manufacturer filter (e.g. 'Fender', 'Gibson', 'Roland').
    make: Optional[str]
    # Optional Reverb condition slug.
    condition: Optional[Union[Literal["brand-new", "b-stock", "mint", "excellent", "very-good", "good", "fair", "poor", "non-functioning"], str]]
    # Optional minimum price.
    price_min: Optional[float]
    # Optional maximum price.
    price_max: Optional[float]
    # Optional sort order.
    sort: Optional[Union[Literal["price|asc", "price|desc", "published_at|desc", "published_at|asc"], str]]
    # 1-based results page (1-50).
    page: int
    # Listings per page (1-50).
    limit: int


class ReverbSearchRequest(_ReverbSearchRequestRequired, _ReverbSearchRequestOptional):
    """Search musical instruments, guitars, synths, amps and pro audio gear on Reverb."""


class RightmoveSearchRequest(TypedDict, total=False):
    """One page (24) of Rightmove sale listings."""

    # Place name, resolved via Rightmove's own place search. Ignored when location_identifier is supplied.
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
    # Alternative to `nights`; wins if both are given. The stay cannot exceed 30 nights, the same cap as `nights`.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Number of rooms requested. Prices in the matrix are per room (`search_parameters.price_scope` is `per_room`);…
    rooms: int
    # Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Null when omitted.
    market: Optional[Union["Market52", str]]
    # ISO currency for the returned prices. It is part of the request, so it does not depend on where the request i…
    currency: Optional[Union["Currency39", str]]
    # Occupancy. Any value 1-8 works. Children are not supported by the calendar.
    adults: int
    # Defaults to ['Official site', 'Booking.com', 'Hotels.com', 'Expedia']
    sources: Optional[List[str]]
    # Extra page fetches to try when a page carries no room detail. Google serves a room-less variant of the same p…
    room_attempts: int


class RoomMatrixRequest(_RoomMatrixRequestRequired, _RoomMatrixRequestOptional):
    """Room types by OTA, aligned onto one comparable signature per row."""


class _RyanairOnewayRequestRequired(TypedDict):
    # 3-letter origin airport IATA code (e.g. 'STN', 'DUB', 'MAD').
    origin: str
    # Earliest departure date (YYYY-MM-DD).
    departure_from: str
    # Latest departure date (YYYY-MM-DD).
    departure_to: str


class _RyanairOnewayRequestOptional(TypedDict, total=False):
    # Optional 3-letter destination airport IATA code.
    destination: Optional[str]
    # 3-letter currency code (e.g. 'EUR', 'GBP', 'USD').
    currency: str
    # Optional maximum fare price cap.
    max_price: Optional[int]
    # Maximum fares to return (1-100).
    limit: int


class RyanairOnewayRequest(_RyanairOnewayRequestRequired, _RyanairOnewayRequestOptional):
    """Search lowest Ryanair one-way fares from an origin airport across a date window."""


class _RyanairRoundtripRequestRequired(TypedDict):
    # 3-letter origin airport IATA code (e.g. 'STN', 'DUB').
    origin: str
    # Earliest outbound date (YYYY-MM-DD).
    departure_from: str
    # Latest outbound date (YYYY-MM-DD).
    departure_to: str
    # Earliest return date (YYYY-MM-DD).
    return_from: str
    # Latest return date (YYYY-MM-DD).
    return_to: str


class _RyanairRoundtripRequestOptional(TypedDict, total=False):
    # Optional 3-letter destination airport IATA code.
    destination: Optional[str]
    # 3-letter currency code (e.g. 'EUR', 'GBP').
    currency: str
    # Optional maximum round-trip price cap.
    max_price: Optional[int]
    # Maximum fares to return (1-100).
    limit: int


class RyanairRoundtripRequest(_RyanairRoundtripRequestRequired, _RyanairRoundtripRequestOptional):
    """Search lowest Ryanair round-trip fares across outbound and return date windows."""


class _ScrapeRequestRequired(TypedDict):
    # The page to fetch: an absolute `http://` or `https://` URL on port 80, 443, 8080 or 8443. Private, loopback a…
    url: str


class _ScrapeRequestOptional(TypedDict, total=False):
    # Run the page's JavaScript and return the DOM after `domcontentloaded` and any `wait_for`/`wait_ms`. Needed fo…
    render: bool
    # Use the premium network from the first attempt, for sites that block standard requests. 10 credits (75 with `…
    premium: bool
    # Two-letter country (ISO 3166-1) the request must come from, e.g. `DE`. Only routes verified in that country a…
    country: Optional[Union["CountryMarket", str]]
    # CSS selector to wait for after `domcontentloaded` (attached to the DOM, visible or not), e.g. `#prices .row`.…
    wait_for: Optional[str]
    # A further fixed wait, in milliseconds (0-10000), after the page and any `wait_for`. Needs `render`.
    wait_ms: int
    # Abort image, media and font requests while rendering: faster, and the DOM is the same. Set false, with `rende…
    block_resources: bool
    # `html` (the page as served, or the rendered DOM), `markdown` or `text`. Markdown and text drop scripts, style…
    format: Union[Literal["html", "markdown", "text"], str]
    # Add a PNG screenshot (base64, `screenshot`) of the viewport (1440x900). No extra credits. Needs `render`.
    screenshot: bool
    # Screenshot the whole page instead of the viewport. Needs `screenshot`.
    full_page: bool
    # Headers to send to the target, e.g. `Accept-Language` or a `Cookie` you hold for the site. Hop-by-hop headers…
    headers: Dict[str, str]
    # Seconds the whole request may take, every attempt and redirect included: at most 60, or 90 with `render`. Run…
    timeout_s: int
    # Keep the same IP address across requests that share this id (letters, digits, `_`, `-`; up to 64); ids are sc…
    session_id: Optional[str]


class ScrapeRequest(_ScrapeRequestRequired, _ScrapeRequestOptional):
    """Fetch one public web page as HTML, markdown or text, optionally with JavaScript rendering, the premium network or a chosen country."""


class _ScreenshotRequestRequired(TypedDict):
    # The page to capture: an absolute `http://` or `https://` URL on port 80, 443, 8080 or 8443. Private, loopback…
    url: str


class _ScreenshotRequestOptional(TypedDict, total=False):
    # Image format: `png` (default, lossless), `jpeg` (`jpg` accepted) or `webp`.
    format: Union[Literal["png", "jpeg", "webp"], str]
    # JPEG or WebP quality, 1-100 (default 80). Not for `png`, which is lossless (422).
    quality: Optional[int]
    # Capture the whole scrollable page instead of the viewport. Not with `selector`.
    full_page: bool
    # Viewport width in CSS pixels, 320-3840 (default 1440).
    width: int
    # Viewport height in CSS pixels, 240-2160 (default 900). With `full_page` the image is as tall as the page.
    height: int
    # Device pixel ratio, 1-3: `2` gives a retina image twice the viewport's size in pixels.
    scale: float
    # When the page counts as loaded: `domcontentloaded` (HTML parsed), `load` (default: images and styles in) or `…
    wait_until: Union[Literal["domcontentloaded", "load", "networkidle"], str]
    # CSS selector to wait for before the capture, e.g. `#prices .row`. Never appearing within `timeout_s` is a fre…
    wait_for: Optional[str]
    # A further fixed wait, in milliseconds (0-10000), before the capture.
    wait_ms: int
    # Capture only the first element matching this CSS selector (waited for until it is visible), e.g. `#chart`.
    selector: Optional[str]
    # Use the premium network from the first attempt, for sites that block standard requests. 75 credits instead of…
    premium: bool
    # Two-letter country (ISO 3166-1) the page must be loaded from, e.g. `DE`, for local prices, language and conse…
    country: Optional[Union["CountryMarket", str]]
    # Seconds the whole capture may take, every attempt included: at most 90 (default 45). Running out is a free 50…
    timeout_s: int
    # Keep the same IP address across requests that share this id (letters, digits, `_`, `-`; up to 64); ids are sc…
    session_id: Optional[str]
    # `image` (default): the image itself, with the site's status in `X-Upstream-Status`. `json`: a JSON object wit…
    response_type: Union[Literal["image", "json"], str]
    # Headers to send to the target, e.g. `Accept-Language` or a `Cookie` you hold for the site. Hop-by-hop headers…
    headers: Dict[str, str]


class ScreenshotRequest(_ScreenshotRequestRequired, _ScreenshotRequestOptional):
    """Capture one public web page as a PNG, JPEG or WebP image (POST body: the GET parameters plus `headers`)."""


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


class _SeatGeekSearchRequestRequired(TypedDict):
    # Artist, team, event or venue keyword.
    q: str


class _SeatGeekSearchRequestOptional(TypedDict, total=False):
    # Venue city filter.
    city: Optional[str]
    # Venue state filter.
    state: Optional[str]
    # Venue country code, e.g. US.
    country: Optional[str]
    # One-based result page.
    page: int
    # Maximum events to return.
    per_page: int
    # relevance, date_asc or date_desc.
    sort: str


class SeatGeekSearchRequest(_SeatGeekSearchRequestRequired, _SeatGeekSearchRequestOptional):
    """Response model."""


class _SecCompaniesRequestRequired(TypedDict):
    # Ticker, CIK or name as typed into EDGAR's company search: listed companies, funds, private issuers and people…
    query: str


class _SecCompaniesRequestOptional(TypedDict, total=False):
    # Most filers returned.
    limit: int


class SecCompaniesRequest(_SecCompaniesRequestRequired, _SecCompaniesRequestOptional):
    """Find SEC filers (CIK numbers) by ticker, CIK or name."""


class _SecFilingsRequestRequired(TypedDict):
    # Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without a ticker, a fund or…
    company: str


class _SecFilingsRequestOptional(TypedDict, total=False):
    # Form types to keep (`10-K`, `10-Q`, `8-K`, `4`, `S-1`, `13F-HR`); each also keeps its amendments (`10-K/A`).…
    forms: List[str]
    # Earliest filing date.
    since: Optional[str]
    # Latest filing date.
    until: Optional[str]
    # Most filings returned, newest first.
    limit: int


class SecFilingsRequest(_SecFilingsRequestRequired, _SecFilingsRequestOptional):
    """A filer's profile and its recent filings."""


class _SecFinancialsRequestRequired(TypedDict):
    # Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without a ticker, a fund or…
    company: str


class _SecFinancialsRequestOptional(TypedDict, total=False):
    # `annual` (fiscal years), `quarterly` (three-month periods; balance-sheet values at every quarter end) or `all…
    period: Union[Literal["annual", "quarterly", "all"], str]
    # Most periods per metric, newest first.
    limit: int
    # Extra XBRL concepts to return as filed, such as `AccountsPayableCurrent` or `us-gaap:InventoryNet` (us-gaap w…
    concepts: List[str]


class SecFinancialsRequest(_SecFinancialsRequestRequired, _SecFinancialsRequestOptional):
    """Headline financial figures from a company's XBRL filings."""


class _SecHoldingsRequestRequired(TypedDict):
    # The manager's ticker (`BRK-B`) or CIK (`1350694` is Bridgewater Associates). Find a fund's CIK by name with `…
    company: str


class _SecHoldingsRequestOptional(TypedDict, total=False):
    # Quarter end to read (`2026-06-30`); the latest report when omitted.
    period: Optional[str]
    # Also read the previous quarter's report: each holding gets its share change, and positions sold out are liste…
    compare: bool
    # Most holdings returned, largest value first.
    limit: int


class SecHoldingsRequest(_SecHoldingsRequestRequired, _SecHoldingsRequestOptional):
    """An institutional manager's 13F holdings for one quarter."""


class _SecInsiderTradesRequestRequired(TypedDict):
    # Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without a ticker, a fund or…
    company: str


class _SecInsiderTradesRequestOptional(TypedDict, total=False):
    # Form 4 filings read, newest first.
    limit: int
    # Earliest filing date.
    since: Optional[str]
    # Transaction codes to keep: `P` open-market purchase, `S` sale, `A` grant, `M` option exercise, `F` shares wit…
    codes: List[str]


class SecInsiderTradesRequest(_SecInsiderTradesRequestRequired, _SecInsiderTradesRequestOptional):
    """Insider buys, sales and grants from Form 4 filings."""


class SecPrivatePlacementsRequest(TypedDict, total=False):
    """Private raises (Form D): amount, industry and the people named."""

    # Words the filing must contain: a company, city or person.
    query: Optional[str]
    # Form D industry group, exactly as filed: `Other Technology`, `Computers`, `Telecommunications`, `Business Ser…
    industry: Optional[str]
    # Earliest filing date.
    since: Optional[str]
    # Latest filing date.
    until: Optional[str]
    # Also read Form D/A amendments.
    include_amendments: bool
    # Most filings read, newest first.
    limit: int


class SecSearchRequest(TypedDict, total=False):
    """EDGAR full-text search over filings since 2001."""

    # Words or a "quoted phrase" as in EDGAR full-text search; `OR` and `-word` work.
    query: Optional[str]
    # Form types to search (`10-K`, `8-K`, `S-1`, `D`). Without a query, lists the newest filings of these forms.
    forms: List[str]
    # Earliest filing date.
    since: Optional[str]
    # Latest filing date.
    until: Optional[str]
    # Page of 100 hits.
    page: int


class _SeekJobRequestRequired(TypedDict):
    # Numeric SEEK job ID (e.g. '95908577') or full SEEK job URL.
    job_id: str


class _SeekJobRequestOptional(TypedDict, total=False):
    # SEEK country site when passing a bare job ID (auto-detected from URLs).
    site: Union[Literal["au", "nz"], str]


class SeekJobRequest(_SeekJobRequestRequired, _SeekJobRequestOptional):
    """One SEEK job posting with full description and company profile."""


class SeekJobsRequest(TypedDict, total=False):
    """SEEK Australia and New Zealand job search."""

    # Job title, skills, or keywords to search for.
    keywords: Optional[str]
    # City, suburb, or region (e.g. 'Sydney', 'Melbourne', 'Auckland').
    where: Optional[str]
    # SEEK country site: 'au' (seek.com.au) or 'nz' (seek.co.nz).
    site: Union[Literal["au", "nz"], str]
    # Optional SEEK classification ID (e.g. '6281' for Information & Communication Technology).
    classification: Optional[str]
    # Employment type filter.
    work_type: Optional[Union[Literal["full_time", "part_time", "contract", "casual"], str]]
    # Minimum salary in AUD/NZD.
    salary_min: Optional[int]
    # Maximum salary in AUD/NZD.
    salary_max: Optional[int]
    # Salary period when salary_min or salary_max is set.
    salary_type: Union[Literal["annual", "hourly"], str]
    # Only jobs listed within the last N days (e.g. 1, 3, 7, 14, 31).
    date_range: Optional[int]
    # Result order: relevance or newest first.
    sort_mode: Union[Literal["KeywordRelevance", "ListedDate"], str]
    # Result page (1-based).
    page: int
    # Jobs per page (1-100).
    page_size: int


class SeoDomainRankRequest(TypedDict):
    """Lookup a domain's global Tranco Top-1M rank history and log-scale authority score."""

    # Domain name or URL (e.g. `stripe.com`).
    domain: str


class _SerpCalendarRequestRequired(TypedDict):
    # Google property token, as returned by `/v1/search`.
    property_token: str


class _SerpCalendarRequestOptional(TypedDict, total=False):
    # Nights to price in one call. Max 330.
    days: int
    # First stay date. Defaults to tomorrow.
    start: Optional[str]
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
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
    # First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in`.
    check_in_date: str
    # Departure date, after `check_in_date`; at most 30 nights. Also accepted as `check_out`.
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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
    adults: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Two-letter country for the Google request, the standard SERP API spelling of `market`.
    gl: Union["Country", str]
    # Language for the Google response (e.g. `en`, `fr`, `pt-BR`), the standard SERP API language parameter.
    hl: str
    # Optional. Improves official-site detection when the hotel's own row is labelled with its brand name.
    property_name: str
    # Optional seller allowlist. Names are canonicalized, so `Expedia.com` and `Expedia` are equivalent. Omit for a…
    sources: Optional[List[str]]
    # `full` starts iPhone and desktop fetches in parallel for maximum breadth. `adaptive` starts with iPhone and f…
    source_coverage: Union[Literal["adaptive", "full"], str]


class SerpPropertyRequest(_SerpPropertyRequestRequired, _SerpPropertyRequestOptional):
    """Mirrors the standard SERP API `google_hotels_property` parameters."""


class _ShopifyArticleRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Blog handle.
    blog: str
    # Article handle.
    handle: str


class _ShopifyArticleRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyArticleRequest(_ShopifyArticleRequestRequired, _ShopifyArticleRequestOptional):
    """One article by handle. The byline is the store's, not a commenter."""


class _ShopifyArticlesRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Blog handle.
    blog: str


class _ShopifyArticlesRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyArticlesRequest(_ShopifyArticlesRequestRequired, _ShopifyArticlesRequestOptional):
    """Articles in one blog, from the blog's Atom feed."""


class _ShopifyBatchRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Product handles, at most 50.
    handles: List[str]


class _ShopifyBatchRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyBatchRequest(_ShopifyBatchRequestRequired, _ShopifyBatchRequestOptional):
    """Up to 50 products by handle. Each found product costs 2 credits."""


class _ShopifyBlogsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyBlogsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyBlogsRequest(_ShopifyBlogsRequestRequired, _ShopifyBlogsRequestOptional):
    """Blogs named in the store's sitemap."""


class _ShopifyCatalogStatsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyCatalogStatsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # Catalog pages to scan. Each page costs 9 credits.
    max_pages: int


class ShopifyCatalogStatsRequest(_ShopifyCatalogStatsRequestRequired, _ShopifyCatalogStatsRequestOptional):
    """Counts and price span across a bounded number of catalog pages."""


class _ShopifyCollectionProductsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Collection handle.
    collection: str


class _ShopifyCollectionProductsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # Products on this page. 50 or fewer costs 3 credits; a larger page costs 9.
    limit: int
    # 1-based page, when not using cursor.
    page: int
    # Opaque cursor from a previous page.
    cursor: Optional[str]


class ShopifyCollectionProductsRequest(_ShopifyCollectionProductsRequestRequired, _ShopifyCollectionProductsRequestOptional):
    """One page of products in a collection."""


class _ShopifyCollectionsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyCollectionsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # Collections on this page.
    limit: int
    # 1-based page.
    page: int


class ShopifyCollectionsRequest(_ShopifyCollectionsRequestRequired, _ShopifyCollectionsRequestOptional):
    """One page of published collections."""


class _ShopifyPageRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Page handle.
    handle: str


class _ShopifyPageRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyPageRequest(_ShopifyPageRequestRequired, _ShopifyPageRequestOptional):
    """One published page by handle."""


class _ShopifyPagesRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyPagesRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # Pages to return.
    limit: int
    # 1-based page.
    page: int


class ShopifyPagesRequest(_ShopifyPagesRequestRequired, _ShopifyPagesRequestOptional):
    """Published pages (about, size guide, and the like)."""


class _ShopifyProductRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Product handle, or a product URL on this store.
    handle: str


class _ShopifyProductRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyProductRequest(_ShopifyProductRequestRequired, _ShopifyProductRequestOptional):
    """One product by handle or by a /products/<handle> URL."""


class _ShopifyProductsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyProductsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # Products on this page. 50 or fewer costs 3 credits; a larger page costs 9.
    limit: int
    # 1-based page, when not using cursor.
    page: int
    # Opaque cursor from a previous page.
    cursor: Optional[str]


class ShopifyProductsRequest(_ShopifyProductsRequestRequired, _ShopifyProductsRequestOptional):
    """One page of the public product catalog."""


class _ShopifyProfileRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyProfileRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyProfileRequest(_ShopifyProfileRequestRequired, _ShopifyProfileRequestOptional):
    """Theme, apps, policies, menus and the contacts the store publishes."""


class _ShopifyReviewsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Product handle or a product URL on this store.
    product: str


class _ShopifyReviewsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # How many reviews to return. The first page costs 9 credits and each further page of 20 costs 2. Default 50 ho…
    max_reviews: int
    # Keep reviews at or above this rating.
    min_rating: Optional[float]
    # Keep reviews at or below this rating.
    max_rating: Optional[float]
    # Opaque cursor from a previous page.
    cursor: Optional[str]


class ShopifyReviewsRequest(_ShopifyReviewsRequestRequired, _ShopifyReviewsRequestOptional):
    """Reviews from Judge.me, the store's own review markup, or schema.org."""


class _ShopifySearchRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Search words.
    q: str


class _ShopifySearchRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]
    # full and suggest both read the suggest feed. An empty result is free.
    mode: str


class ShopifySearchRequest(_ShopifySearchRequestRequired, _ShopifySearchRequestOptional):
    """Product search. Both modes read the suggest feed and cost 2 credits."""


class _ShopifySitemapRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifySitemapRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifySitemapRequest(_ShopifySitemapRequestRequired, _ShopifySitemapRequestOptional):
    """The store's sitemap index. One document; there is no cursor."""


class _ShopifyStoreCheckRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyStoreCheckRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyStoreCheckRequest(_ShopifyStoreCheckRequestRequired, _ShopifyStoreCheckRequestOptional):
    """Whether an address is a public Shopify catalog."""


class _ShopifyStoreRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str


class _ShopifyStoreRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifyStoreRequest(_ShopifyStoreRequestRequired, _ShopifyStoreRequestOptional):
    """A store's published identity: name, domain, currency and counts."""


class _ShopifyStoresLookupRequestRequired(TypedDict):
    # Handles, merchant-page URLs, or domains. At most 50. An unknown handle is a per-row 404 and is not billed.
    stores: List[str]


class _ShopifyStoresLookupRequestOptional(TypedDict, total=False):
    # off, missing_email, or all. Costs 14 credits only when the merchant's site adds an email or phone.
    enrich_website: str
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]


class ShopifyStoresLookupRequest(_ShopifyStoresLookupRequestRequired, _ShopifyStoresLookupRequestOptional):
    """Merchant records for handles, merchant URLs, or domains."""


class ShopifyStoresSearchRequest(TypedDict, total=False):
    """Find Shopify merchants by what they sell."""

    # Words a shopper would type. Required unless category is set.
    query: Optional[str]
    # Top-level category name or id: women, men, accessories, beauty, home, electronics, luggage, toys, pet, fitnes…
    category: Optional[str]
    # ISO country the product ships to.
    ships_to: Optional[str]
    # Prefer merchants that ship from ships_to.
    ships_from: bool
    # Keep merchants whose published address is in this country. Merchants with no published country are left out.
    store_country: Optional[str]
    # Minimum sample-product price.
    price_min: Optional[float]
    # Maximum sample-product price.
    price_max: Optional[float]
    # Only products the merchant marks on sale.
    on_sale: bool
    # Only products the merchant marks in stock.
    in_stock: bool
    # Minimum average product rating.
    min_rating: Optional[float]
    # Keep merchants that publish an email.
    has_email: bool
    # Keep merchants that publish a phone.
    has_phone: bool
    # full reads each merchant's contacts. light returns the search card only and costs 1 credit per store instead…
    detail: str
    # off, missing_email, or all. Visits the merchant's own site for more contacts and costs 14 credits only when a…
    enrich_website: str
    # Handles to skip on this call. At most 10000 handles, each at most 200 characters. A saved list name is not av…
    skip_seen_list: Optional[Union[List[str], str]]
    # Merchants to return.
    limit: int
    # Opaque cursor from a previous page.
    cursor: Optional[str]
    # Discovery pages to scan. A one-store result is charged 5 credits, which covers 5 pages, or 3 when each store'…
    max_pages_scanned: int
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]


class _ShopifySuggestionsRequestRequired(TypedDict):
    # Public store address, a domain or an https URL (allbirds.com).
    store: str
    # Search words.
    q: str


class _ShopifySuggestionsRequestOptional(TypedDict, total=False):
    # Market code echoed on the answer. It does not change the currency the store publishes.
    market: Optional[str]
    # Locale path prefix the store publishes, such as en or en-ca.
    locale: Optional[str]


class ShopifySuggestionsRequest(_ShopifySuggestionsRequestRequired, _ShopifySuggestionsRequestOptional):
    """Search suggestions for a query."""


class SimilarwebWebsiteRequest(TypedDict):
    """A website's public Similarweb overview, by domain."""

    # Domain or URL, e.g. `github.com` or `https://www.github.com/features`.
    domain: str


class _SingaporeAcraCompanyRequestRequired(TypedDict):
    # Singapore Unique Entity Number (UEN), e.g. '200809332W'.
    uen: str


class _SingaporeAcraCompanyRequestOptional(TypedDict, total=False):
    # Optional starting letter of the company name for 1-call direct shard lookup (scans all shards when omitted).
    letter: Optional[str]


class SingaporeAcraCompanyRequest(_SingaporeAcraCompanyRequestRequired, _SingaporeAcraCompanyRequestOptional):
    """Look up a Singapore ACRA company record by UEN."""


class _SingaporeAcraSearchRequestRequired(TypedDict):
    # Company name keyword or UEN to search.
    query: str


class _SingaporeAcraSearchRequestOptional(TypedDict, total=False):
    # Optional A-Z or 'OTHERS' dataset shard override (auto-inferred from query's first character when omitted).
    letter: Optional[str]
    # Companies to return per page (1-100).
    limit: int
    # Pagination offset (0-10000).
    offset: int


class SingaporeAcraSearchRequest(_SingaporeAcraSearchRequestRequired, _SingaporeAcraSearchRequestOptional):
    """Search Singapore ACRA registered corporate entities by name."""


class _SixtRequestRequired(TypedDict):
    # Pick-up date and local time, `YYYY-MM-DDTHH:MM`.
    pickup: str
    # Drop-off date and local time, `YYYY-MM-DDTHH:MM`; same place as pick-up.
    dropoff: str


class _SixtRequestOptional(TypedDict, total=False):
    # Currency of every price.
    currency: str
    # Offers to return, cheapest first.
    limit: int
    # Airport code, city or address, looked up with Sixt's own search box. Ignored with branch_id.
    location: Optional[str]
    # Sixt branch id (`BRANCH:40352` is Los Angeles airport): `branch_id` of a result from `POST /v1/cars/sixt/loca…
    branch_id: Optional[str]


class SixtRequest(_SixtRequestRequired, _SixtRequestOptional):
    """Every Sixt offer at one branch for one rental window."""


class _SkyscannerPricesRequestRequired(TypedDict):
    # Origin airport or city IATA code.
    departure: str
    # Destination airport or city IATA code.
    arrival: str


class _SkyscannerPricesRequestOptional(TypedDict, total=False):
    # `YYYY-MM` or `YYYY-MM-DD`. Leave out for monthly prices.
    departure_date: Optional[str]
    # `YYYY-MM` or `YYYY-MM-DD`; asks for a return fare.
    return_date: Optional[str]
    # Only non-stop fares. Needs `departure_date`.
    direct_only: bool
    # Skyscanner market/region code.
    market: str
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # BCP-47 locale.
    locale: str


class SkyscannerPricesRequest(_SkyscannerPricesRequestRequired, _SkyscannerPricesRequestOptional):
    """Skyscanner's indicative fares for a route, with no itinerary detail."""


class SnapchatProfileRequest(TypedDict):
    """Fetch a public Snapchat creator or brand profile by username or URL."""

    # Snapchat public username (e.g. 'mrbeast') or https://www.snapchat.com/add/... URL.
    username: str


class _SnapchatSpotlightRequestRequired(TypedDict):
    # Snapchat public username or profile URL.
    username: str


class _SnapchatSpotlightRequestOptional(TypedDict, total=False):
    # Maximum Spotlight highlights to return (1-50).
    limit: int


class SnapchatSpotlightRequest(_SnapchatSpotlightRequestRequired, _SnapchatSpotlightRequestOptional):
    """Fetch public Snapchat Spotlight video highlights for a creator."""


class SongkickSearchRequest(TypedDict, total=False):
    """Upcoming Songkick concerts for one metro area or venue."""

    # Songkick metro id-slug, e.g. 27396-canada-toronto or 11104-us-nashville
    metro_area: Optional[str]
    # Songkick venue id-slug from songkick.com/venues/<id-slug>
    venue_id: Optional[str]


class SoundCloudTrackRequest(TypedDict):
    """Fetch SoundCloud track metadata and playback/like/repost/comment counts."""

    # Full https://soundcloud.com/<artist>/<track> URL or '<artist>/<track>' path.
    track_url: str


class SoundCloudUserRequest(TypedDict):
    """Fetch a SoundCloud artist or creator profile by handle or URL."""

    # SoundCloud username (e.g. 'billieeilish') or https://soundcloud.com/... URL.
    username_or_url: str


class _SportsScheduleRequestRequired(TypedDict):
    # League code: nfl, nba, mlb, nhl, epl, mls, laliga, bundesliga, seriea, ligue1
    league: str


class _SportsScheduleRequestOptional(TypedDict, total=False):
    # Optional team name filter (substring, e.g. 'Lions')
    team: Optional[str]
    # Optional venue name filter (substring)
    venue: Optional[str]
    # The day, YYYY-MM-DD (default: today)
    date_start: Optional[str]


class SportsScheduleRequest(_SportsScheduleRequestRequired, _SportsScheduleRequestOptional):
    """One league-day of games: teams, start time, venue and attendance."""


class SpotifyAlbumRequest(TypedDict):
    """Fetch Spotify album metadata, release date and complete tracklist."""

    # Spotify 22-char album ID, spotify:album:... URI or open.spotify.com/album/... URL.
    album: str


class SpotifyArtistRequest(TypedDict):
    """Fetch Spotify artist metadata and top 10 tracks by artist ID, URI or URL."""

    # Spotify 22-char artist ID (e.g. '06HL4z0CvFAxyc27GXpf02'), spotify:artist:... URI or open.spotify.com/artist/…
    artist: str


class _SpotifyPlaylistRequestRequired(TypedDict):
    # Spotify 22-char playlist ID, spotify:playlist:... URI or open.spotify.com/playlist/... URL.
    playlist: str


class _SpotifyPlaylistRequestOptional(TypedDict, total=False):
    # Maximum tracks to return (1-100).
    limit: int


class SpotifyPlaylistRequest(_SpotifyPlaylistRequestRequired, _SpotifyPlaylistRequestOptional):
    """Fetch Spotify playlist metadata, curator and tracks."""


class SpotifyTrackRequest(TypedDict):
    """Fetch Spotify track metadata, artists, release date, duration and preview URL."""

    # Spotify 22-char track ID, spotify:track:... URI or open.spotify.com/track/... URL.
    track: str


class _StackExchangeQuestionRequestRequired(TypedDict):
    # Numeric Stack Exchange question ID (e.g. 11227809).
    question_id: int


class _StackExchangeQuestionRequestOptional(TypedDict, total=False):
    # Stack Exchange site slug.
    site: str
    # Maximum top-voted answers to include (0-30).
    answers_limit: int


class StackExchangeQuestionRequest(_StackExchangeQuestionRequestRequired, _StackExchangeQuestionRequestOptional):
    """Read a Stack Overflow / Stack Exchange question and its top-voted answers."""


class StackExchangeSearchRequest(TypedDict, total=False):
    """Search questions on Stack Overflow or any Stack Exchange site."""

    # Free-text search query (e.g. 'python asyncio').
    query: Optional[str]
    # Stack Exchange site slug (e.g. 'stackoverflow', 'serverfault', 'superuser', 'stats').
    site: str
    # Optional semicolon-separated tags (e.g. 'python;asyncio').
    tagged: Optional[str]
    # Sort order.
    sort: Union[Literal["relevance", "votes", "activity", "creation"], str]
    # Optional filter for questions with an accepted answer.
    accepted: Optional[bool]
    # 1-based page number (1-25).
    page: int
    # Questions per page (1-50).
    limit: int


class _StackExchangeUserRequestRequired(TypedDict):
    # Numeric Stack Exchange user ID (e.g. 22656).
    user_id: int


class _StackExchangeUserRequestOptional(TypedDict, total=False):
    # Stack Exchange site slug.
    site: str


class StackExchangeUserRequest(_StackExchangeUserRequestRequired, _StackExchangeUserRequestOptional):
    """Read a public Stack Overflow / Stack Exchange user profile."""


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
    # ISO currency for the returned prices. It is part of the request, so it does not depend on where the request i…
    currency: Optional[Union["Currency39", str]]
    # Occupancy. Any value 1-8 works. Children are not supported by the calendar.
    adults: int
    # Which basis the summary price uses. Omit to take the market convention; pass the property's own setting to ov…
    rates_include_tax: Optional[bool]
    # Hostels are priced per bed rather than per room, so occupancy changes the rate differently. Set this and the…
    is_hostel: bool


class StayRequest(_StayRequestRequired, _StayRequestOptional):
    """One explicit check-in/check-out window."""


class _SteamAppRequestRequired(TypedDict):
    # Numeric Steam App ID (e.g. '1145360') or store.steampowered.com/app URL.
    app_id: str


class _SteamAppRequestOptional(TypedDict, total=False):
    # 2-letter ISO store country code for regional pricing.
    country: str
    # Steam store language.
    language: str
    # Include live concurrent Steam player count when true.
    include_players: bool


class SteamAppRequest(_SteamAppRequestRequired, _SteamAppRequestOptional):
    """Read full Steam game metadata, pricing, Metacritic, and live player count."""


class _SteamReviewsRequestRequired(TypedDict):
    # Numeric Steam App ID (e.g. '1145360') or store.steampowered.com/app URL.
    app_id: str


class _SteamReviewsRequestOptional(TypedDict, total=False):
    # Review sort order ('helpful', 'recent', or 'funny').
    sort: Union[Literal["helpful", "recent", "funny"], str]
    # Review language (e.g. 'english', 'all').
    language: str
    # 1-based page number (1-100).
    page: int
    # Reviews per page (1-20).
    per_page: int


class SteamReviewsRequest(_SteamReviewsRequestRequired, _SteamReviewsRequestOptional):
    """Read Steam Community user reviews for a game."""


class _SteamSearchRequestRequired(TypedDict):
    # Game title, publisher, or keyword.
    query: str


class _SteamSearchRequestOptional(TypedDict, total=False):
    # Sort order.
    sort: Union[Literal["relevance", "reviews", "released", "price_asc", "price_desc", "name"], str]
    # 2-letter ISO store country code for regional pricing (e.g. 'US', 'GB', 'DE').
    country: str
    # Steam store language (e.g. 'english', 'french', 'german').
    language: str
    # 1-based page number (1-200).
    page: int
    # Results per page (1-50).
    per_page: int


class SteamSearchRequest(_SteamSearchRequestRequired, _SteamSearchRequestOptional):
    """Search Steam games and software with pricing, discounts, and review scores."""


class StepStoneJobRequest(TypedDict, total=False):
    """One StepStone job posting in full."""

    # StepStone's numeric listing id: `job_id` of a row from `POST /v1/stepstone/jobs`.
    job_id: Optional[str]
    # A StepStone posting link instead of `job_id` (`…--<id>-inline.html` on stepstone.de/.at/.be/.nl); its site se…
    url: Optional[str]
    # StepStone site of `job_id` (default `de`). With `url` it must match the link's site, or be left out.
    country: Optional[Union[Literal["de", "at", "be", "nl"], str]]


class StepStoneJobsRequest(TypedDict, total=False):
    """StepStone job search: one page of up to 25 jobs."""

    # Job title, skill or company, as typed into StepStone's search.
    keywords: Optional[str]
    # City, region or postcode (StepStone's "where").
    location: Optional[str]
    # StepStone site: `de` stepstone.de, `at` stepstone.at, `be` stepstone.be, `nl` stepstone.nl.
    country: Union[Literal["de", "at", "be", "nl"], str]
    # Search radius around `location` in km (StepStone's default is 30; 100 is the largest it accepts). Ignored wit…
    radius: Optional[int]
    # Only jobs posted within the last 24 hours, 3 days or 7 days.
    date_posted: Optional[Union[Literal["24h", "3d", "7d"], str]]
    # Home office: `full` = home office only, `partial` = partly home office.
    remote: Optional[Union[Literal["full", "partial"], str]]
    # StepStone's relevance order, or newest first (`date`).
    sort: Union[Literal["relevance", "date"], str]
    # Result page, 25 jobs each.
    page: int


class StreetEasyAgentRequest(TypedDict):
    """One StreetEasy agent's published profile."""

    # A StreetEasy agent profile link (/profile/<id>) or the bare profile id.
    url: str


class StreetEasyBuildingRequest(TypedDict):
    """One StreetEasy building's full record."""

    # A StreetEasy building link (/building/<building>), as in a listing's building.
    url: str


class StreetEasyListingRequest(TypedDict):
    """One StreetEasy listing's full record."""

    # A StreetEasy listing link, as in a search result's url.
    url: str


class StreetEasySearchRequest(TypedDict, total=False):
    """One page of StreetEasy rentals or sales in one area."""

    # 'rent' for rentals, 'sale' for homes for sale.
    mode: Union[Literal["rent", "sale"], str]
    # An area slug (brooklyn, park-slope) or a StreetEasy search link. NYC only.
    area: str
    # Results page (StreetEasy caps at 100). Leave this at 1 when max_results is set: that collection always starts…
    page: int
    # open (live) listings, or closed.
    status: Union[Literal["open", "closed"], str]
    # StreetEasy sort name, e.g. price_desc.
    sort: Optional[str]
    # Collect this many listings from page 1 onward (one upstream page per fetch: about 14 rentals or 38 sales). Do…
    max_results: Optional[int]


class StubHubSearchRequest(TypedDict, total=False):
    # Artist, team, event or venue keyword. Needed unless url is given.
    q: Optional[str]
    # A stubhub.com search URL; overrides q.
    url: Optional[str]
    # Maximum events to return (one page).
    limit: int


class SubitoSearchRequest(TypedDict, total=False):
    """Search Italy's #1 classifieds, cars & real estate marketplace (Subito.it)."""

    # Search keywords (e.g. `iphone`, `fiat 500`, `vespa`, `appartamento`).
    query: Optional[str]
    # Optional category (`cars`, `motorcycles`, `real_estate`, `phones`, `computers`, `electronics`, `furniture`, `…
    category: Optional[str]
    # Listing type: `s` (for sale), `u` (for rent), `k` (wanted), `h` (rent wanted).
    ad_type: str
    # Optional minimum price in EUR.
    min_price: Optional[int]
    # Optional maximum price in EUR.
    max_price: Optional[int]
    # Zero-based pagination offset.
    offset: int
    # Ads per page (1-35).
    limit: int


class _SubstackCommentsRequestRequired(TypedDict):
    # Publication handle or custom domain.
    publication: str
    # Numeric Substack post ID (returned by /v1/substack/posts or /v1/substack/post).
    post_id: int


class _SubstackCommentsRequestOptional(TypedDict, total=False):
    # Comment sort order.
    sort: Union[Literal["best_first", "newest_first"], str]
    # Include nested reply threads when true.
    all_comments: bool


class SubstackCommentsRequest(_SubstackCommentsRequestRequired, _SubstackCommentsRequestOptional):
    """Discussion comments on a Substack post."""


class SubstackPostRequest(TypedDict, total=False):
    """One Substack article in full (HTML and plain text)."""

    # Full Substack post URL (works on *.substack.com and custom domains).
    url: Optional[str]
    # Publication handle or custom domain when passing a bare slug.
    publication: Optional[str]
    # Post slug (the segment after /p/) when url is omitted.
    slug: Optional[str]


class _SubstackPostsRequestRequired(TypedDict):
    # Substack handle (e.g. 'lenny'), subdomain, or custom domain (e.g. 'lennysnewsletter.com').
    publication: str


class _SubstackPostsRequestOptional(TypedDict, total=False):
    # Archive order: 'new' (newest first) or 'top' (most popular).
    sort: Union[Literal["new", "top"], str]
    # Optional keyword filter within this publication's archive.
    search: Optional[str]
    # Pagination cursor returned as next_cursor from the previous page.
    cursor: Optional[str]
    # Posts per page (1-50).
    limit: int


class SubstackPostsRequest(_SubstackPostsRequestRequired, _SubstackPostsRequestOptional):
    """List archive posts from a Substack handle or custom domain."""


class _SubstackSearchRequestRequired(TypedDict):
    # Keyword or topic to search Substack publications.
    query: str


class _SubstackSearchRequestOptional(TypedDict, total=False):
    # Zero-based page index.
    page: int


class SubstackSearchRequest(_SubstackSearchRequestRequired, _SubstackSearchRequestOptional):
    """Search Substack publications by keyword."""


class SwitzerlandZefixCompanyRequest(TypedDict):
    """Read full Swiss ZEFIX company profile by numeric EHRAID or CHE UID."""

    # ZEFIX numeric EHRAID (e.g. '372098') or Swiss UID (e.g. 'CHE-103.867.266').
    identifier: str


class _SwitzerlandZefixSearchRequestRequired(TypedDict):
    # Swiss company name or UID to search.
    query: str


class _SwitzerlandZefixSearchRequestOptional(TypedDict, total=False):
    # Only return currently active entities (set false to include dissolved/deleted companies).
    active_only: bool
    # Companies per page (1-100).
    limit: int
    # Pagination offset (0-5000).
    offset: int


class SwitzerlandZefixSearchRequest(_SwitzerlandZefixSearchRequestRequired, _SwitzerlandZefixSearchRequestOptional):
    """Search Swiss companies in ZEFIX by name or UID."""


class TCGplayerProductRequest(TypedDict):
    """One TCGplayer product's market price per printing."""

    # TCGplayer's numeric product id: `product_id` of a result from `POST /v1/retail/tcgplayer/search`, or the numb…
    product_id: str


class _TCGplayerSearchRequestRequired(TypedDict):
    # Product name to search for (cards, sealed boxes, packs), across every game TCGplayer lists.
    q: str


class _TCGplayerSearchRequestOptional(TypedDict, total=False):
    # Results on the page, 1-24.
    size: int


class TCGplayerSearchRequest(_TCGplayerSearchRequestRequired, _TCGplayerSearchRequestOptional):
    """One page of TCGplayer marketplace results."""


class _TargetProductRequestRequired(TypedDict):
    # Target's numeric item id (TCIN): `tcin` of a result from `POST /v1/retail/target/search`, or the number after…
    tcin: str


class _TargetProductRequestOptional(TypedDict, total=False):
    # US ZIP code the price is quoted for (Target prices by store). Default 10001, New York.
    zip_code: str
    # Target store id the price is quoted for; pair it with its ZIP (`store_id` and `zip_code` of a store from `POS…
    store_id: str


class TargetProductRequest(_TargetProductRequestRequired, _TargetProductRequestOptional):
    """One Target product priced at one store."""


class _TargetSearchRequestRequired(TypedDict):
    # Search terms, as typed into target.com.
    q: str


class _TargetSearchRequestOptional(TypedDict, total=False):
    # US ZIP code the price is quoted for (Target prices by store). Default 10001, New York.
    zip_code: str
    # Target store id the price is quoted for; pair it with its ZIP (`store_id` and `zip_code` of a store from `POS…
    store_id: str


class TargetSearchRequest(_TargetSearchRequestRequired, _TargetSearchRequestOptional):
    """One page of Target search results priced at one store."""


class TargetStoresRequest(TypedDict, total=False):
    """Target stores near a US ZIP or a place: the store ids prices use."""

    # US ZIP code to search around.
    zip_code: Optional[str]
    # A place instead of a ZIP, e.g. `Chicago, IL`.
    query: Optional[str]
    # Most stores returned, nearest first.
    limit: int
    # Search radius in miles.
    within_miles: int


class TaxVatRatesRequest(TypedDict, total=False):
    """Standard and reduced VAT / GST tax rates across 53 major economies."""

    # ISO alpha-2 country code (e.g. `DE`, `GB`, `FR`, `JP`, `AU`). Omit to return all 53 countries.
    country_code: Optional[str]


class _TaxVatValidateRequestRequired(TypedDict):
    # EU VAT number with or without the 2-letter country prefix (e.g. `IE6388047V` or `6388047V`).
    vat_number: str


class _TaxVatValidateRequestOptional(TypedDict, total=False):
    # Optional 2-letter EU country code (e.g. `IE`, `DE`, `FR`, `EL`). Extracted automatically when prefixed on `va…
    country_code: Optional[str]


class TaxVatValidateRequest(_TaxVatValidateRequestRequired, _TaxVatValidateRequestOptional):
    """Live EU VAT number validation via the official European Commission VIES API."""


class _TechStackAnalyzeRequestRequired(TypedDict):
    # Domain name (e.g. 'stripe.com') or full website URL (e.g. 'https://stripe.com').
    url_or_domain: str


class _TechStackAnalyzeRequestOptional(TypedDict, total=False):
    # When true, also query authoritative WHOIS/RDAP domain registration data.
    include_rdap: bool


class TechStackAnalyzeRequest(_TechStackAnalyzeRequestRequired, _TechStackAnalyzeRequestOptional):
    """Detect website technologies (60+ signatures), DNS verifications and optional RDAP registration."""


class TechStackRdapRequest(TypedDict):
    """Look up authoritative WHOIS/RDAP domain registration data via rdap.org."""

    # Domain name or URL to look up in RDAP (e.g. 'openai.com').
    domain: str


class _TelecomPhoneRequestRequired(TypedDict):
    # Phone number in international or local format (e.g. `+1 (415) 555-2671`).
    phone: str


class _TelecomPhoneRequestOptional(TypedDict, total=False):
    # Optional default ITU country calling code (e.g. `1`, `44`) when `phone` has no `+` prefix.
    default_country_dial: Optional[str]


class TelecomPhoneRequest(_TelecomPhoneRequestRequired, _TelecomPhoneRequestOptional):
    """ITU-T E.164 phone number validation, country detection, and line-type classification."""


class _TelegramChannelRequestRequired(TypedDict):
    # Telegram channel handle (e.g. 'durov' or '@durov') or public URL (e.g. 'https://t.me/durov').
    channel: str


class _TelegramChannelRequestOptional(TypedDict, total=False):
    # Return posts older than this message ID (pass next_before from the previous page).
    before: Optional[int]
    # Return posts newer than this message ID.
    after: Optional[int]
    # Optional keyword to filter messages inside this channel.
    query: Optional[str]


class TelegramChannelRequest(_TelegramChannelRequestRequired, _TelegramChannelRequestOptional):
    """Public Telegram channel metadata and one page of up to 20 posts."""


class TelegramPostRequest(TypedDict, total=False):
    """One public Telegram channel post by URL/ref or channel + post_id."""

    # Public Telegram post URL (e.g. 'https://t.me/durov/575') or '<channel>/<id>' reference.
    url: Optional[str]
    # Telegram channel handle when url is omitted.
    channel: Optional[str]
    # Numeric message ID when url is omitted.
    post_id: Optional[int]


class TenTimesEventRequest(TypedDict):
    """One 10times event by URL or slug."""

    # Full https://10times.com/{slug} URL or a slug such as spiel
    url: str


class TenTimesSearchRequest(TypedDict, total=False):
    """Trade shows, conferences and expos from 10times, one listing page."""

    # Native slug (nashville-us, lasvegas-us) or a plain city name when it is unambiguous
    city: Optional[str]
    # Native slug (usa, unitedkingdom, germany) or a country name
    country: Optional[str]
    # Industry slug, e.g. technology or medical-pharma
    industry: Optional[str]
    # tradeshows or conferences
    event_type: Optional[str]
    # 10times month token: today, tomorrow, weekend, this week, next week, next months, or a month name
    month: Optional[str]
    # Filter returned rows on or after this date, YYYY-MM-DD
    start_date: Optional[str]
    # Filter returned rows on or before this date, YYYY-MM-DD
    end_date: Optional[str]
    # Page number (reserved; the public list is one page)
    page: int


class ThomasNetProfileRequest(TypedDict, total=False):
    """One ThomasNet supplier's full company profile."""

    # A ThomasNet company profile link, as in a search result's profileUrl. Give this, slug, or tgrams_id.
    url: Optional[str]
    # The profile slug, e.g. siemens-corporation-10035100.
    slug: Optional[str]
    # The supplier's ThomasNet id (tgramsId), as in a search result.
    tgrams_id: Optional[str]
    # Also visit the supplier's own website (home, contact and about pages) and return the emails published there,…
    include_emails: bool
    # Include families, the supplier's product family capability list.
    include_families: bool


class _ThomasNetSearchRequestRequired(TypedDict):
    # Product, service or company-name search term.
    query: str


class _ThomasNetSearchRequestOptional(TypedDict, total=False):
    # 'all' = products/services; 'name' = company names.
    mode: Union[Literal["all", "name"], str]
    # Coverage-area code: NA = all of North America, or a region code (NT, GT, CN, CS, DN, UN, NO, SO, EP, WP, IL,…
    area: str
    # Results page, 32 per page (with max_results, ignored). ThomasNet walls page 2 and later behind registration,…
    page: int
    # Collect this many suppliers. Past the first 32 a collection renders each coverage area's first page (one rend…
    max_results: Optional[int]
    # tgramsId values to skip (max_results only).
    exclude_ids: List[str]


class ThomasNetSearchRequest(_ThomasNetSearchRequestRequired, _ThomasNetSearchRequestOptional):
    """ThomasNet suppliers by product/service or by company name."""


class _ThreadsPostRequestRequired(TypedDict):
    # Full Meta Threads post URL (https://www.threads.com/@user/post/<code>).
    post_url: str


class _ThreadsPostRequestOptional(TypedDict, total=False):
    # Maximum visible replies to return (1-50).
    replies_limit: int


class ThreadsPostRequest(_ThreadsPostRequestRequired, _ThreadsPostRequestOptional):
    """Fetch a public Meta Threads post and its visible replies."""


class _ThreadsProfileRequestRequired(TypedDict):
    # Meta Threads username (e.g. 'zuck', '@openai') or full https://www.threads.com/@... URL.
    username: str


class _ThreadsProfileRequestOptional(TypedDict, total=False):
    # Maximum recent posts to include (1-50).
    posts_limit: int


class ThreadsProfileRequest(_ThreadsProfileRequestRequired, _ThreadsProfileRequestOptional):
    """Fetch a public Meta Threads profile and recent posts."""


class TicketmasterSearchRequest(TypedDict, total=False):
    # Artist, team, event or venue keyword. Needed unless url is given.
    q: Optional[str]
    # A ticketmaster.com search URL; overrides q.
    url: Optional[str]
    # Zero-based result page.
    page: int
    # Maximum events to return (one page).
    limit: int


class _TikTokCommentsRequestRequired(TypedDict):
    # A TikTok video URL or its numeric id.
    url: str


class _TikTokCommentsRequestOptional(TypedDict, total=False):
    # Pagination offset from a previous response's `cursor`.
    cursor: int
    # Comments per page (1-50, default 20).
    count: int


class TikTokCommentsRequest(_TikTokCommentsRequestRequired, _TikTokCommentsRequestOptional):
    """A video's comment list."""


class _TikTokHashtagRequestRequired(TypedDict):
    # Hashtag name, with or without `#`.
    name: str


class _TikTokHashtagRequestOptional(TypedDict, total=False):
    # Optional cap on videos returned from this page (1-50).
    limit: Optional[int]


class TikTokHashtagRequest(_TikTokHashtagRequestRequired, _TikTokHashtagRequestOptional):
    """One hashtag's header and recent videos."""


class TikTokLocationRequest(TypedDict):
    """Posts filed under one place."""

    # A place tag (`newyork`) or a TikTok tag URL with `?location=true`.
    place: str


class TikTokMusicRequest(TypedDict):
    """Posts using one TikTok sound."""

    # A TikTok music/sound URL or its numeric id.
    url: str


class TikTokProfileRequest(TypedDict):
    """A TikTok profile and its recent video metadata."""

    # A TikTok handle, with or without `@`.
    handle: str


class TikTokSearchRequest(TypedDict):
    """TikTok search: videos and users for a query."""

    # Search query, as typed in TikTok's box.
    q: str


class _TikTokUsersRequestRequired(TypedDict):
    # A TikTok handle, with or without `@`.
    handle: str


class _TikTokUsersRequestOptional(TypedDict, total=False):
    # Which list to read.
    kind: Union[Literal["followers", "following"], str]


class TikTokUsersRequest(_TikTokUsersRequestRequired, _TikTokUsersRequestOptional):
    """One page of a profile's followers or following."""


class TikTokVideoRequest(TypedDict):
    """One TikTok video's metadata, from its public video page."""

    # A TikTok video URL or its numeric id.
    url: str


class _TiqetsActivityRequestRequired(TypedDict):
    # Full Tiqets activity or venue URL (e.g. `https://www.tiqets.com/en/disneyland-paris-tickets-l133192/`).
    url: str


class _TiqetsActivityRequestOptional(TypedDict, total=False):
    # 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`).
    currency: str


class TiqetsActivityRequest(_TiqetsActivityRequestRequired, _TiqetsActivityRequestOptional):
    """Fetch full details, pricing, rating, and featured reviews for one Tiqets activity/venue URL."""


class TiqetsSearchRequest(TypedDict, total=False):
    """Search Tiqets tours, museum tickets, and attractions by keyword/city or listing URL."""

    # City, attraction, or keyword (e.g. `paris`, `rome`, `louvre`).
    query: Optional[str]
    # Optional Tiqets city/search listing URL (overrides `query`).
    url: Optional[str]
    # 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`).
    currency: str
    # 2-letter language code (e.g. `en`, `fr`, `de`, `es`, `it`).
    language: str
    # Result page (1-20).
    page: int


class _TradeShowsSearchRequestRequired(TypedDict):
    # Country as EventsEye spells it, e.g. germany, canada, united-kingdom
    country: str


class _TradeShowsSearchRequestOptional(TypedDict, total=False):
    # Only fairs in this city (as listed, e.g. Munich)
    city: Optional[str]
    # Only fairs starting in this year
    year: Optional[int]


class TradeShowsSearchRequest(_TradeShowsSearchRequestRequired, _TradeShowsSearchRequestOptional):
    """Upcoming trade fairs and expos in one country (EventsEye)."""


class TransfermarktPlayerRequest(TypedDict):
    """Fetch full football player profile, club, contract, and market value from Transfermarkt."""

    # Numeric Transfermarkt player ID (e.g. '418560') or full transfermarkt.com player profile URL.
    player_id_or_url: str


class _TransfermarktSearchRequestRequired(TypedDict):
    # Player name to search on Transfermarkt (e.g. 'Haaland', 'Messi', 'Mbappe').
    query: str


class _TransfermarktSearchRequestOptional(TypedDict, total=False):
    # Maximum player matches to return (1-50).
    limit: int


class TransfermarktSearchRequest(_TransfermarktSearchRequestRequired, _TransfermarktSearchRequestOptional):
    """Search football players and market valuations on Transfermarkt."""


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


class TrendsTrendingRequest(TypedDict, total=False):
    """Google Trends: the searches trending now in a country or region."""

    # A two-letter country (`US`) or a subdivision (`US-CA`).
    geo: str
    # Language for the linked news (`en`, `fr`).
    hl: Optional[str]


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
    # Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per bed. Any value 1-8 w…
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
    # Strongly recommended. Sent with the name to Tripadvisor's search and used to rank same-name places in other c…
    city: str
    # Maximum candidates to return, best match first.
    limit: int
    # Kinds of place to search: any of `hotel`, `restaurant`, `attraction` (default hotels only).
    types: List[Union[Literal["hotel", "restaurant", "attraction"], str]]


class TripadvisorSearchRequest(_TripadvisorSearchRequestRequired, _TripadvisorSearchRequestOptional):
    """Find Tripadvisor's locationId from a hotel, restaurant or attraction name."""


class _TripcomHotelsRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _TripcomHotelsRequestOptional(TypedDict, total=False):
    # City name (e.g. `Chicago`, `Paris`, `Tokyo`). Resolved to Trip.com's numeric city id when `city_id` is omitte…
    city: Optional[str]
    # Trip.com numeric city id (e.g. `549` for Chicago, `192` for Paris).
    city_id: Optional[str]
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room.
    adults: int
    # Children in the room.
    children: int
    # Number of rooms.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]
    # Maximum hotels to return.
    limit: int


class TripcomHotelsRequest(_TripcomHotelsRequestRequired, _TripcomHotelsRequestOptional):
    """Trip.com city hotel listings with live nightly/total prices and breakdowns."""


class _TripcomRatesRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _TripcomRatesRequestOptional(TypedDict, total=False):
    # Trip.com numeric hotel id from `POST /v1/ota/tripcom/search` or a Trip.com hotel URL.
    hotel_id: Optional[str]
    # A Trip.com hotel URL, e.g. `https://www.trip.com/hotels/detail/?hotelId=2138139`.
    url: Optional[str]
    # Optional Trip.com numeric city id (from `POST /v1/ota/tripcom/search`); resolved automatically when omitted.
    city_id: Optional[str]
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the room.
    adults: int
    # Children in the room.
    children: int
    # Number of rooms.
    rooms: int
    # ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF, CNY, EUR, GBP, HKD,…
    currency: Union["Currency39", str]


class TripcomRatesRequest(_TripcomRatesRequestRequired, _TripcomRatesRequestOptional):
    """Live Trip.com stay rate and itemized tax/fee breakdown for one hotel."""


class _TripcomReviewsRequestRequired(TypedDict):
    # Trip.com hotel id from `POST /v1/ota/tripcom/search` or the digits after `hotel-detail-` in a Trip.com URL.
    property_id: str


class _TripcomReviewsRequestOptional(TypedDict, total=False):
    # Page, from 1.
    page: int
    # Reviews per page.
    page_size: int
    # Trip.com's own sort options.
    sort: Union[Literal["recent", "relevant", "rating_high", "rating_low"], str]


class TripcomReviewsRequest(_TripcomReviewsRequestRequired, _TripcomReviewsRequestOptional):
    """Trip.com guest reviews with the hotel's replies. Ratings 0-10; rows written on Ctrip (Trip.com's sister site) carry `provider: "ctrip"`."""


class _TrivagoRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _TrivagoRequestOptional(TypedDict, total=False):
    # Trivago hotel id: the number after `100-` in a Trivago URL's `search=` (`12715` is The Savoy, London).
    hotel_id: Optional[str]
    # A Trivago hotel page on any Trivago domain, carrying `search=100-<id>`.
    url: Optional[str]
    # Hotel name, looked up in Trivago's own search suggestions; the first hotel is used and `resolved` lists it wi…
    name: Optional[str]
    # With `name`: the city, sent with it.
    city: str
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in all rooms, spread over them (1 to 4 per room). Totals cover all.
    adults: int
    # Rooms requested.
    rooms: int
    # Trivago market (ISO country; `GB` is trivago.co.uk): language, partners and price display (US before taxes, E…
    market: Union["Market52V2", str]
    # Currency of every price; omit for the market's own.
    currency: Optional[Union["Currency36", str]]


class TrivagoRequest(_TrivagoRequestRequired, _TrivagoRequestOptional):
    """Trivago metasearch: every partner's deal for one hotel and stay."""


class _TrustpilotReviewsRequestRequired(TypedDict):
    # Company domain, website URL, or Trustpilot review URL (e.g. 'www.spotify.com' or 'https://www.trustpilot.com/…
    domain: str


class _TrustpilotReviewsRequestOptional(TypedDict, total=False):
    # Review page.
    page: int


class TrustpilotReviewsRequest(_TrustpilotReviewsRequestRequired, _TrustpilotReviewsRequestOptional):
    """One page (20) of Trustpilot reviews for a company domain."""


class TruthSocialPostRequest(TypedDict):
    """Fetch a single public Truth Social post by numeric ID or URL."""

    # Numeric Truth Social post ID or https://truthsocial.com/@user/posts/<id> URL.
    post_id_or_url: str


class _TruthSocialPostsRequestRequired(TypedDict):
    # Truth Social username or profile URL.
    username: str


class _TruthSocialPostsRequestOptional(TypedDict, total=False):
    # Posts per page (1-40).
    limit: int
    # Optional pagination cursor (next_max_id from previous page).
    max_id: Optional[str]
    # When true, omit reply posts.
    exclude_replies: bool


class TruthSocialPostsRequest(_TruthSocialPostsRequestRequired, _TruthSocialPostsRequestOptional):
    """Fetch public posts (Truths) from a Truth Social user timeline with cursor pagination."""


class TruthSocialProfileRequest(TypedDict):
    """Fetch a public Truth Social user profile by handle or URL."""

    # Truth Social username (e.g. 'realDonaldTrump') or profile URL.
    username: str


class TwitchChannelRequest(TypedDict):
    """Fetch a Twitch channel profile and live status."""

    # Twitch channel login (e.g. 'shroud') or twitch.tv URL.
    channel: str


class _TwitchClipsRequestRequired(TypedDict):
    # Twitch channel login or URL.
    channel: str


class _TwitchClipsRequestOptional(TypedDict, total=False):
    # Clip time range.
    period: Union[Literal["LAST_DAY", "LAST_WEEK", "LAST_MONTH", "ALL_TIME"], str]
    # Clips to return (1-100).
    limit: int


class TwitchClipsRequest(_TwitchClipsRequestRequired, _TwitchClipsRequestOptional):
    """List top clips for a Twitch channel."""


class TwitchGamesRequest(TypedDict, total=False):
    """List top live games and categories on Twitch."""

    # Games per page (1-100).
    limit: int
    # Pagination cursor from the previous page.
    cursor: Optional[str]


class TwitchStreamsRequest(TypedDict, total=False):
    """List live Twitch streams globally or for one game/category."""

    # Optional exact Twitch game or category name (e.g. 'Just Chatting').
    game: Optional[str]
    # Optional ISO language code (e.g. 'EN', 'ES', 'JP').
    language: Optional[str]
    # Streams per page (1-100).
    limit: int
    # Pagination cursor from the previous page.
    cursor: Optional[str]


class _UberEatsSearchRequestRequired(TypedDict):
    # Uber Eats city slug (e.g. 'chicago-il', 'toronto-on', 'london').
    city_slug: str


class _UberEatsSearchRequestOptional(TypedDict, total=False):
    # Optional cuisine/category slug (e.g. 'pizza', 'sushi', 'burgers').
    category: Optional[str]
    # Optional 2-letter country path prefix for non-US cities (e.g. 'ca', 'gb', 'au').
    country: Optional[str]
    # Maximum stores to return (1-100).
    limit: int


class UberEatsSearchRequest(_UberEatsSearchRequestRequired, _UberEatsSearchRequestOptional):
    """Fetch Uber Eats restaurant and store listings for a city slug and optional category."""


class UkCharitiesCharityRequest(TypedDict):
    """Read full UK Charity Commission overview, financials, trustees, and contact info."""

    # UK Charity Commission organisation number (e.g. '5024327'), charity number (e.g. '1147420'), or detail URL.
    identifier: str


class _UkCharitiesSearchRequestRequired(TypedDict):
    # Charity name, keyword, or charity number.
    query: str


class _UkCharitiesSearchRequestOptional(TypedDict, total=False):
    # 1-based page number (1-100).
    page: int
    # Charities per page (1-50).
    limit: int


class UkCharitiesSearchRequest(_UkCharitiesSearchRequestRequired, _UkCharitiesSearchRequestOptional):
    """Search registered charities in England & Wales via the UK Charity Commission."""


class UkContractsNoticeRequest(TypedDict):
    """Read a full UK Contracts Finder OCDS notice by UUID or URL."""

    # Notice UUID (e.g. '63fe71d2-7766-4567-9e62-058c7379cf54') or contractsfinder.service.gov.uk URL.
    notice_id: str


class UkContractsSearchRequest(TypedDict, total=False):
    """Search published UK Contracts Finder OCDS procurement notices."""

    # Optional keyword filter applied to title, description, buyer, and CPV description.
    query: Optional[str]
    # Optional OCDS procurement stage ('planning', 'tender', or 'award').
    stage: Optional[Union[Literal["planning", "tender", "award"], str]]
    # Optional earliest publication date (YYYY-MM-DD or ISO timestamp).
    published_from: Optional[str]
    # Optional latest publication date (YYYY-MM-DD or ISO timestamp).
    published_to: Optional[str]
    # Pagination cursor returned as next_cursor from a previous call.
    cursor: Optional[str]
    # Notices per page (1-100).
    limit: int


class UniversityCalendarRequest(TypedDict):
    """Key dates of one school's academic year from its registrar."""

    # Institution id: ut-austin, ohio-state
    institution_id: str
    # Academic year start (2026 = 2026-27)
    academic_year: int


class UpworkJobRequest(TypedDict, total=False):
    """One Upwork job's detail."""

    # Upwork's job ciphertext: `ciphertext` of a row from `POST /v1/upwork/jobs`.
    ciphertext: Optional[str]
    # An Upwork job link instead of `ciphertext`: the signed-out `/freelance-jobs/apply/…~02…` page, or `/jobs/~02……
    url: Optional[str]


class UpworkJobsRequest(TypedDict, total=False):
    """Upwork job search (the signed-out search page)."""

    # Job keywords, as typed into Upwork search.
    query: Optional[str]
    # An Upwork jobs search URL instead of `query` (`upwork.com/nx/search/jobs/?…`); its own filters take priority.
    url: Optional[str]
    # Upwork's sort: newest first (`recency`) or Upwork's relevance order.
    sort: Union[Literal["recency", "relevance"], str]
    # Result page, 10 jobs each (Upwork's `page`).
    page: int
    # Payment type. One value rides Upwork's `t` filter; both values filter the fetched page.
    job_types: List[Union[Literal["fixed", "hourly"], str]]
    # Contractor tier. One value rides Upwork's `contractor_tier` filter; several filter the fetched page.
    experience_levels: List[Union[Literal["entry", "intermediate", "expert"], str]]
    # Only fixed-price jobs with a budget of at least this many USD. Filters the fetched page.
    min_fixed_budget: Optional[float]
    # Only jobs published within the last N days. Filters the fetched page.
    max_age_days: Optional[int]


class _UsAttorneysSearchRequestRequired(TypedDict):
    # Two-letter US state code: CA, FL, NY, TX, PA, OH, NC, or CO.
    state: Union[Literal["CA", "FL", "NY", "TX", "PA", "OH", "NC", "CO"], str]


class _UsAttorneysSearchRequestOptional(TypedDict, total=False):
    # Attorney last name.
    last_name: Optional[str]
    # Attorney first name.
    first_name: Optional[str]
    # Practice city.
    city: Optional[str]
    # Law firm or employer name (NY).
    firm: Optional[str]
    # State bar / registration number.
    bar_number: Optional[str]
    # Maximum attorneys to return (1-200).
    limit: int
    # Pagination offset (NY, FL, PA).
    offset: int


class UsAttorneysSearchRequest(_UsAttorneysSearchRequestRequired, _UsAttorneysSearchRequestOptional):
    """Search US licensed attorneys across official state bar registries (CA, FL, NY, TX, PA)."""


class UsCongressDisclosuresRequest(TypedDict, total=False):
    """Search official US House financial disclosure filings and stock trade (PTR) reports."""

    # Filing year (2014-present). Defaults to the current calendar year.
    year: Optional[int]
    # Optional member name substring filter (first or last name, case-insensitive).
    query: Optional[str]
    # Optional 2-letter US state code (e.g. 'CA', 'TX') or full district code (e.g. 'CA11', 'MO04').
    state: Optional[str]
    # Optional filing type code: 'P' (Periodic Transaction Report / stock trades), 'O' (Annual), 'A' (Amendment), '…
    filing_type: Optional[str]
    # Maximum filings to return (1-250).
    limit: int


class UsEntitiesSearchRequest(TypedDict, total=False):
    """Search US Secretary of State business entity registries (CO SOS, NY DOS)."""

    # US state registry (`CO` or `NY`).
    state: Union[Literal["CO", "NY"], str]
    # Company name or keyword.
    query: Optional[str]
    # Exact state entity/DOS ID.
    entity_id: Optional[str]
    # Maximum entities to return (1-100).
    limit: int


class UsLicensesSearchRequest(TypedDict, total=False):
    """Search US state & city contractor & professional license registries (TX, WA, CO, CT, NYC, CHI)."""

    # US registry (`TX`, `WA`, `CO`, `CT`, `NYC`, or `CHI`).
    state: Union[Literal["TX", "WA", "CO", "CT", "NYC", "CHI"], str]
    # Business name, license type, or keyword.
    query: Optional[str]
    # Exact license number.
    license_number: Optional[str]
    # Optional city filter.
    city: Optional[str]
    # Maximum licenses to return (1-100).
    limit: int


class UsNonprofitsOrgRequest(TypedDict):
    """Read full US nonprofit profile and multi-year IRS Form 990 financial filings by EIN."""

    # 9-digit US EIN (e.g. '53-0196605' or '530196605') or ProPublica organization URL.
    ein: str


class UsNonprofitsSearchRequest(TypedDict, total=False):
    """Search US IRS 501(c) tax-exempt nonprofits by name, state, NTEE category, or subsection code."""

    # Nonprofit name, keyword, or EIN.
    query: Optional[str]
    # Optional 2-letter US state code (e.g. 'CA', 'NY', 'DC').
    state: Optional[str]
    # Optional NTEE major group code (1-10).
    ntee_id: Optional[int]
    # Optional IRS 501(c) subsection code (e.g. 3 for 501(c)(3)).
    subsection_code: Optional[int]
    # 0-based page number (0-100).
    page: int


class UsPermitsSearchRequest(TypedDict, total=False):
    """Search official US municipal building permits across NYC, Chicago, Austin, Seattle, and San Francisco."""

    # US city (`NYC`, `CHI`, `AUS`, `SEA`, or `SF`).
    city: Union[Literal["NYC", "CHI", "AUS", "SEA", "SF"], str]
    # Work description, street, or contractor keyword.
    query: Optional[str]
    # Maximum permits to return (1-100).
    limit: int


class _UsRealEstateAgentsSearchRequestRequired(TypedDict):
    # Two-letter US state code: NY, CO, CA, CT, TX, DE, or PA.
    state: Union[Literal["NY", "CO", "CA", "CT", "TX", "DE", "PA"], str]


class _UsRealEstateAgentsSearchRequestOptional(TypedDict, total=False):
    # Licensee name or last name.
    name: Optional[str]
    # Business or mailing city.
    city: Optional[str]
    # Brokerage or company name (NY, CO, CT).
    brokerage: Optional[str]
    # State real estate license number.
    license_number: Optional[str]
    # Maximum licensees to return (1-200).
    limit: int
    # Pagination offset (NY, CO, CT).
    offset: int


class UsRealEstateAgentsSearchRequest(_UsRealEstateAgentsSearchRequestRequired, _UsRealEstateAgentsSearchRequestOptional):
    """Search US licensed real estate agents and brokers across official state registries (NY, CO, CA, CT)."""


class UsTreasuryAuctionsRequest(TypedDict, total=False):
    """Fetch US Treasury securities auction results (Bills, Notes, Bonds, TIPS, FRNs)."""

    # Optional Treasury security type.
    security_type: Optional[Union[Literal["Bill", "Note", "Bond", "CMB", "FRN", "TIPS"], str]]
    # Optional maturity term (e.g. '10-Year', '2-Year', '13-Week', '30-Year').
    security_term: Optional[str]
    # Optional 9-character Treasury CUSIP (e.g. '91282CRQ6').
    cusip: Optional[str]
    # Optional start issue_date (YYYY-MM-DD).
    start_date: Optional[str]
    # Optional end issue_date (YYYY-MM-DD).
    end_date: Optional[str]
    # 1-based page number (1-100).
    page: int
    # Auctions per page (1-100).
    limit: int


class UsTreasuryDebtRequest(TypedDict, total=False):
    """Fetch daily US National Debt to the Penny from the US Treasury."""

    # Optional start record_date (YYYY-MM-DD).
    start_date: Optional[str]
    # Optional end record_date (YYYY-MM-DD).
    end_date: Optional[str]
    # 1-based page number (1-100).
    page: int
    # Records per page (1-100).
    limit: int


class UsTreasuryExchangeRatesRequest(TypedDict, total=False):
    """Fetch US Treasury Reporting Rates of Exchange (units of foreign currency per 1 USD)."""

    # Optional exact country name as listed by US Treasury (e.g. 'Canada', 'Japan', 'United Kingdom', 'Euro Zone').
    country: Optional[str]
    # Optional exact currency name (e.g. 'Dollar', 'Euro', 'Yen', 'Pound').
    currency: Optional[str]
    # Optional start record_date (YYYY-MM-DD).
    start_date: Optional[str]
    # Optional end record_date (YYYY-MM-DD).
    end_date: Optional[str]
    # 1-based page number (1-100).
    page: int
    # Rates per page (1-100).
    limit: int


class _UsaSpendingAwardsRequestRequired(TypedDict):
    # Search keyword for federal contract/grant awards.
    keyword: str


class _UsaSpendingAwardsRequestOptional(TypedDict, total=False):
    # Award type codes (default `['A','B','C','D']` for contracts).
    award_types: Optional[List[str]]
    # Maximum awards per page (1-50).
    limit: int
    # 1-based page number.
    page: int


class UsaSpendingAwardsRequest(_UsaSpendingAwardsRequestRequired, _UsaSpendingAwardsRequestOptional):
    """Search US Federal contract and grant awards via USASpending API v2."""


class ViatorActivitiesRequest(TypedDict, total=False):
    """Viator tours and activities by query or destination, 24 a page."""

    # Free-text search query: 'Colosseum', 'Paris food tour', 'Grand Canyon'.
    query: Optional[str]
    # A Viator destination link (https://www.viator.com/Paris/d479-ttd) or destination id ('479' or 'd479').
    location: Optional[str]
    # Result page, 24 activities each.
    page: int
    # ISO currency for prices: USD, EUR, GBP, CAD, AUD ...
    currency: str


class ViatorActivityRequest(TypedDict, total=False):
    """One Viator tour or activity in full, by product_code or link."""

    # Viator product code (product_code from /v1/viator/activities or after - in /d<dest>-<code>).
    product_code: Optional[str]
    # A Viator tour link ending in /d<dest>-<code>.
    url: Optional[str]
    # ISO currency for the price.
    currency: str


class ViatorReviewsRequest(TypedDict, total=False):
    """Featured reviews and AI summary of one Viator tour."""

    # Viator product code (e.g. 15932P15).
    product_code: Optional[str]
    # A Viator tour link ending in /d<dest>-<code>.
    url: Optional[str]
    # Reviews to return (1-30).
    limit: int


class _VintedItemRequestRequired(TypedDict):
    # Full Vinted item URL (https://www.vinted.com/items/...) or numeric item ID.
    url_or_id: str


class _VintedItemRequestOptional(TypedDict, total=False):
    # Storefront country code when passing a bare numeric ID.
    country: Union[Literal["us", "uk", "fr", "de", "es", "it", "nl", "pl"], str]


class VintedItemRequest(_VintedItemRequestRequired, _VintedItemRequestOptional):
    """Fetch complete details for a Vinted fashion item by URL or numeric item ID."""


class _VintedSearchRequestRequired(TypedDict):
    # Fashion keyword or brand (e.g. 'nike', 'patagonia fleece', 'carhartt jacket').
    query: str


class _VintedSearchRequestOptional(TypedDict, total=False):
    # Vinted storefront country code.
    country: Union[Literal["us", "uk", "fr", "de", "es", "it", "nl", "pl"], str]
    # Optional minimum listing price.
    price_from: Optional[float]
    # Optional maximum listing price.
    price_to: Optional[float]
    # Optional sort order.
    order: Optional[Union[Literal["relevance", "newest_first", "price_low_to_high", "price_high_to_low"], str]]
    # 1-based results page (1-50).
    page: int
    # Listings per page (1-60).
    limit: int


class VintedSearchRequest(_VintedSearchRequestRequired, _VintedSearchRequestOptional):
    """Search secondhand fashion listings on Vinted across US and Europe."""


class VrboCalendarRequest(TypedDict, total=False):
    """Per-date availability and stay rules for one Vrbo or regional brand rental."""

    # Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not the id in the Vrbo URL.
    property_id: Optional[str]
    # The listing id in a Vrbo / regional brand URL, e.g. `20218736ha` or `9210340`. Resolved to `property_id` with…
    listing_id: Optional[str]
    # A Vrbo, Stayz, Abritel, FeWo-direkt or Bookabach listing URL, e.g. `https://www.vrbo.com/20218736ha` or `http…
    url: Optional[str]
    # First date of the calendar (default today). Not in the past.
    start_date: Optional[str]
    # Months of dates from `start_date` (default 12, at most 24: Vrbo's calendar reaches about 730 days ahead). Mor…
    months: int
    # Add Vrbo's date-picker nightly price to each date. These are indicative, not quotes: they do not match the st…
    include_prices: bool
    # Vrbo / regional point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when omitted.
    market: Union[Literal["AU", "DE", "FR", "NZ", "US"], str]


class _VrboRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _VrboRequestOptional(TypedDict, total=False):
    # Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not the id in the Vrbo URL.
    property_id: Optional[str]
    # The listing id in a Vrbo / regional brand URL, e.g. `20218736ha`, `9210340`, `11952963a`. Resolved to `proper…
    listing_id: Optional[str]
    # A Vrbo, Stayz (`stayz.com.au`), Abritel (`abritel.fr`), FeWo-direkt (`fewo-direkt.de`) or Bookabach (`bookaba…
    url: Optional[str]
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Guests (adults).
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # Vrbo / regional point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when omitted.
    market: Union[Literal["AU", "DE", "FR", "NZ", "US"], str]
    # When the source answers `availability: min_stay`, price that minimum stay once more and return it as `propert…
    retry_min_stay: bool


class VrboRequest(_VrboRequestRequired, _VrboRequestOptional):
    """A Vrbo / Stayz / Abritel / FeWo-direkt / Bookabach stay quote."""


class VrboReviewsRequest(TypedDict, total=False):
    """Vrbo / Stayz / Abritel / FeWo-direkt / Bookabach guest reviews with the owner's replies (dated). Ratings 0-10."""

    # Numeric id from `POST /v1/ota/vrbo/search`.
    property_id: Optional[str]
    # The listing id in a Vrbo / regional URL, e.g. `20218736ha` or `9210340`.
    listing_id: Optional[str]
    # A Vrbo, Stayz, Abritel, FeWo-direkt or Bookabach listing URL.
    url: Optional[str]
    # Reviews per page.
    size: int
    # Row to start from; page by `start_index += size`.
    start_index: int
    # Point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when omitted.
    market: Union[Literal["AU", "DE", "FR", "NZ", "US"], str]


class _VrboSearchRequestRequired(TypedDict):
    # Place as a guest would type it, e.g. `South Lake Tahoe, California`. Vrbo resolves it to a region.
    destination: str
    # First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in_date`.
    check_in: str


class _VrboSearchRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins. Also accepted as `check_out_date`.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Guests (adults).
    adults: int
    # One age (0-17) per child.
    children_ages: List[int]
    # Maximum listings to return, in Vrbo's recommended order.
    limit: int
    # Listings to skip, for paging past the first 50: `limit=50, offset=50` is the second page. Each page is its ow…
    offset: int
    # Vrbo / Expedia Group vacation-rental point-of-sale: `US` (vrbo.com, USD), `AU` (stayz.com.au, AUD), `FR` (abr…
    market: Union[Literal["AU", "DE", "FR", "NZ", "US"], str]


class VrboSearchRequest(_VrboSearchRequestRequired, _VrboSearchRequestOptional):
    """Vrbo vacation-rental listings for a destination and stay window."""


class VsCodeMarketplaceExtRequest(TypedDict):
    """Read full VS Code Marketplace extension metadata by publisher.name ID."""

    # Extension ID 'publisher.name' (e.g. 'ms-python.python') or Marketplace URL.
    extension_id: str


class VsCodeMarketplaceSearchRequest(TypedDict, total=False):
    """Search Visual Studio Code Marketplace extensions by keyword, category, and sort order."""

    # Search keyword (e.g. 'python', 'copilot', 'linter').
    query: Optional[str]
    # Optional category (e.g. 'Programming Languages', 'AI', 'Themes', 'Debuggers').
    category: Optional[str]
    # Sort order.
    sort_by: Union[Literal["relevance", "installs", "rating", "updated", "published", "trending"], str]
    # 1-based page number (1-100).
    page: int
    # Extensions per page (1-100).
    limit: int


class WalmartProductRequest(TypedDict, total=False):
    """One Walmart product, by item id or link."""

    # Walmart's item id: the number at the end of a walmart.com/ip/ link, or `item_id` from `POST /v1/walmart/searc…
    item_id: Optional[str]
    # A walmart.com/ip/ product link instead of `item_id`.
    url: Optional[str]


class _WalmartReviewsRequestRequired(TypedDict):
    # Numeric item id returned by `POST /v1/walmart/search`.
    item_id: str


class _WalmartReviewsRequestOptional(TypedDict, total=False):
    # Review page.
    page: int
    # Walmart's own review sort.
    sort: Union[Literal["relevancy", "most-helpful", "most-recent", "highest-rating", "lowest-rating"], str]


class WalmartReviewsRequest(_WalmartReviewsRequestRequired, _WalmartReviewsRequestOptional):
    """One page (10) of Walmart reviews for an item."""


class _WalmartSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _WalmartSearchRequestOptional(TypedDict, total=False):
    # Result page.
    page: int
    # Walmart's own `sort=` value; omit for Walmart's default.
    sort: Optional[Union[Literal["best_match", "price_low", "price_high", "rating", "best_seller", "new"], str]]


class WalmartSearchRequest(_WalmartSearchRequestRequired, _WalmartSearchRequestOptional):
    """Walmart product search."""


class WalmartSellersRequest(TypedDict, total=False):
    """Every seller's offer for one Walmart product."""

    # Walmart's item id: the number at the end of a walmart.com/ip/ link, or `item_id` from `POST /v1/walmart/searc…
    item_id: Optional[str]
    # A walmart.com/ip/ product link instead of `item_id`.
    url: Optional[str]


class _WebsiteContactsRequestRequired(TypedDict):
    # Public website URL or domain (e.g. 'https://www.python.org' or 'stripe.com').
    url: str


class _WebsiteContactsRequestOptional(TypedDict, total=False):
    # Check that each email's domain accepts mail (a DNS MX lookup).
    verify_emails: bool
    # Maximum emails to return (1-50).
    max_emails: int
    # Maximum phone numbers to return (1-30).
    max_phones: int


class WebsiteContactsRequest(_WebsiteContactsRequestRequired, _WebsiteContactsRequestOptional):
    """Find the emails, phone numbers and social profile links a business publishes on its website."""


class WellfoundJobsRequest(TypedDict, total=False):
    """Search startup jobs, salaries, equity, and company metadata on Wellfound."""

    # Wellfound role name or slug (e.g. 'software-engineer', 'product-manager', 'data-scientist').
    role: str
    # Optional city or region name/slug (e.g. 'san-francisco', 'new-york', 'london'). Omit for remote/global listin…
    location: Optional[str]
    # Result page number (1-50).
    page: int
    # Maximum jobs to return per page (1-100).
    limit: int


class _WikipediaArticleRequestRequired(TypedDict):
    # Wikipedia page title (e.g. 'Python (programming language)') or full wikipedia.org URL.
    page: str


class _WikipediaArticleRequestOptional(TypedDict, total=False):
    # Wikipedia language subdomain (ignored when a full URL is provided).
    language: str


class WikipediaArticleRequest(_WikipediaArticleRequestRequired, _WikipediaArticleRequestOptional):
    """Read a Wikipedia article summary, Wikidata QID, coordinates, and canonical URL."""


class _WikipediaSearchRequestRequired(TypedDict):
    # Search keyword or topic (e.g. 'artificial intelligence', 'Marie Curie').
    query: str


class _WikipediaSearchRequestOptional(TypedDict, total=False):
    # Wikipedia language subdomain (e.g. 'en', 'de', 'fr', 'es', 'ja').
    language: str
    # Zero-based offset for pagination (0-5000).
    offset: int
    # Articles per page (1-50).
    limit: int


class WikipediaSearchRequest(_WikipediaSearchRequestRequired, _WikipediaSearchRequestOptional):
    """Search Wikipedia articles in any language edition."""


class WordPressPluginsRequest(TypedDict, total=False):
    """Search or browse the official WordPress.org Plugin Directory."""

    # Plugin search keyword (e.g. `woocommerce`, `seo`, `analytics`).
    query: Optional[str]
    # Browse feed when `query`/`tag` omitted: `popular`, `featured`, `new`, `updated`, `top-rated`.
    browse: Optional[str]
    # WordPress.org plugin tag slug (e.g. `ecommerce`, `ai`, `security`).
    tag: Optional[str]
    # 1-based page number.
    page: int
    # Plugins per page (1-100).
    limit: int


class WorldBankCountriesRequest(TypedDict, total=False):
    """List World Bank countries and regions with income classifications."""

    # Optional World Bank region code (e.g. 'ECS', 'NAC', 'EAS', 'LCN', 'SSF').
    region: Optional[str]
    # Optional income group code ('HIC', 'UMC', 'LMC', 'LIC').
    income_level: Optional[str]
    # 1-based page number (1-50).
    page: int
    # Countries per page (1-300).
    limit: int


class _WorldBankDataRequestRequired(TypedDict):
    # ISO2/ISO3 country code, semicolon list (e.g. 'US;GB;DE'), or 'all'.
    country: str
    # World Bank indicator code (e.g. 'NY.GDP.MKTP.CD' GDP, 'SP.POP.TOTL' population).
    indicator: str


class _WorldBankDataRequestOptional(TypedDict, total=False):
    # Optional single year ('2024') or range ('2015:2025').
    date_range: Optional[str]
    # 1-based page number (1-500).
    page: int
    # Observations per page (1-500).
    limit: int


class WorldBankDataRequest(_WorldBankDataRequestRequired, _WorldBankDataRequestOptional):
    """Fetch World Bank macroeconomic time-series observations for countries and an indicator."""


class WorldBankIndicatorsRequest(TypedDict, total=False):
    """List or search World Bank Open Data indicators."""

    # Optional keyword filter matching indicator ID, name, or source note.
    query: Optional[str]
    # Optional World Bank topic ID (e.g. 3 Economy & Growth, 8 Health, 19 Climate Change).
    topic_id: Optional[int]
    # 1-based page number (1-1000).
    page: int
    # Indicators per page (1-200).
    limit: int


class WttjJobsRequest(TypedDict, total=False):
    """Search startup & tech job listings on Welcome to the Jungle."""

    # Job title, skill, or company keyword (e.g. `python`, `product manager`, `data engineer`).
    query: Optional[str]
    # Optional 2-letter ISO country code (e.g. `FR`, `US`, `GB`, `DE`, `ES`).
    country_code: Optional[str]
    # Optional contract filter: `full_time`, `part_time`, `internship`, `apprenticeship`, `freelance`, `temporary`.
    contract_type: Optional[str]
    # Optional remote policy filter: `fulltime`, `partial`, `punctual`, `no`.
    remote: Optional[str]
    # Index locale: `en`, `fr`, `es`, `cs`, or `sk`.
    language: str
    # 1-based page number.
    page: int
    # Jobs per page (1-50).
    limit: int


class _XTweetsRequestRequired(TypedDict):
    # An X handle (`@NASA`), handle or profile URL.
    handle: str


class _XTweetsRequestOptional(TypedDict, total=False):
    # Tweets per page (1-100).
    count: int
    # `next_cursor` from a previous answer of this route.
    cursor: Optional[str]


class XTweetsRequest(_XTweetsRequestRequired, _XTweetsRequestOptional):
    """One page of a public account's tweets, newest first."""


class XUserRequest(TypedDict):
    """One public X profile by handle or profile URL."""

    # An X handle (`@NASA`), handle or profile URL.
    handle: str


class _XingJobsRequestRequired(TypedDict):
    # Job title, skill, or keyword to search on Xing (e.g. 'python', 'devops', 'product manager').
    keywords: str


class _XingJobsRequestOptional(TypedDict, total=False):
    # Optional DACH city or region (e.g. 'Berlin', 'München', 'Zürich', 'Wien').
    location: Optional[str]
    # Result page number (1-50).
    page: int
    # Maximum jobs to return per page (1-50).
    limit: int


class XingJobsRequest(_XingJobsRequestRequired, _XingJobsRequestOptional):
    """Search German, Austrian, and Swiss job listings with salary estimates on Xing."""


class YCombinatorCompaniesRequest(TypedDict, total=False):
    """Search Y Combinator startups by keyword, batch, industry, hiring status, and stage."""

    # Optional search keyword (e.g. 'ai', 'fintech', 'developer tools').
    query: Optional[str]
    # Optional YC batch filter (e.g. 'Fall 2026', 'Summer 2025', 'W24', 'S23').
    batch: Optional[str]
    # Optional YC industry facet (e.g. 'B2B', 'Fintech', 'Healthcare', 'Consumer').
    industry: Optional[str]
    # Filter to YC startups currently hiring (true/false).
    is_hiring: Optional[bool]
    # Filter to YC Top Companies (true/false).
    top_company: Optional[bool]
    # Optional company status ('Active', 'Public', 'Acquired', 'Inactive').
    status: Optional[str]
    # Result page number (1-100).
    page: int
    # Maximum YC companies to return per page (1-100).
    limit: int


class _YahooFinanceQuoteRequestRequired(TypedDict):
    # Stock/ETF/index ticker symbol (e.g. `AAPL`, `^GSPC`).
    symbol: str


class _YahooFinanceQuoteRequestOptional(TypedDict, total=False):
    # Bar interval.
    interval: Union[Literal["1m", "5m", "15m", "1h", "1d", "1wk", "1mo"], str]
    # Lookback range.
    range: Union[Literal["1d", "5d", "1mo", "3mo", "6mo", "1y", "5y", "max"], str]


class YahooFinanceQuoteRequest(_YahooFinanceQuoteRequestRequired, _YahooFinanceQuoteRequestOptional):
    """Fetch live stock quote and OHLCV chart history from Yahoo Finance."""


class _YahooSearchRequestRequired(TypedDict):
    # Search query.
    q: str


class _YahooSearchRequestOptional(TypedDict, total=False):
    # Yahoo country site (two-letter code, default 'us'): results in that country's language and index.
    region: Optional[Union["Region", str]]
    # Only pages from the past day (d), week (w) or month (m).
    time: Optional[Union[Literal["d", "w", "m"], str]]
    # Result page (7 results a page).
    page: int


class YahooSearchRequest(_YahooSearchRequestRequired, _YahooSearchRequestOptional):
    """Yahoo organic web results, 7 a page."""


class _YahooTravelRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str
    # Hotel number (eight digits, `00000065`), or a hotel URL such as `travel.yahoo.co.jp/00000065/`.
    hotel_no: str


class _YahooTravelRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the one room quoted. Totals are for all of them.
    adults: int


class YahooTravelRequest(_YahooTravelRequestRequired, _YahooTravelRequestOptional):
    """Yahoo! Travel (Yahoo!トラベル): every room and plan for one stay."""


class _YanoljaRequestRequired(TypedDict):
    # NOL stay id, or its page URL (`nol.yanolja.com/stay/domestic/3000998`).
    stay: str
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _YanoljaRequestOptional(TypedDict, total=False):
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in the one room quoted.
    adults: int


class YanoljaRequest(_YanoljaRequestRequired, _YanoljaRequestOptional):
    """NOL (Yanolja): every room type and rate plan at one Korean stay."""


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


class _YouTubeChannelsRequestRequired(TypedDict):
    # Search query, as typed in YouTube's box.
    q: str


class _YouTubeChannelsRequestOptional(TypedDict, total=False):
    # `next_page_token` from the previous answer of this route. It carries the query and the filters/sort, so send…
    page_token: Optional[str]
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # Content country (`gl`), two letters.
    gl: str


class YouTubeChannelsRequest(_YouTubeChannelsRequestRequired, _YouTubeChannelsRequestOptional):
    """Channels matching a keyword (search with the channel type)."""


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


class YouTubePlaylistRequest(TypedDict, total=False):
    """One playlist's header and videos, one page at a time."""

    # A playlist id or any playlist URL (`playlist?list=…`). Required unless `page_token` is given.
    playlist: Optional[str]
    # `next_page_token` from the previous answer of this route. It carries the query and the filters/sort, so send…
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


class YouTubeTrendingRequest(TypedDict, total=False):
    """Trending videos for one country, in YouTube's order."""

    # Content country (`gl`), two letters.
    gl: str
    # Interface language YouTube localizes texts in (`hl`): relative dates, view-count wording, caption track names…
    hl: str
    # `next_page_token` from the previous answer of this route. It carries the query and the filters/sort, so send…
    page_token: Optional[str]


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


class _ZalandoSearchRequestRequired(TypedDict):
    # Search terms, as typed into Zalando.
    q: str


class _ZalandoSearchRequestOptional(TypedDict, total=False):
    # Which Zalando site: GB (zalando.co.uk), DE, FR, IT, NL, ES, PL or SE. Prices are in that site's currency.
    market: str
    # Result page.
    page: int


class ZalandoSearchRequest(_ZalandoSearchRequestRequired, _ZalandoSearchRequestOptional):
    """One page (24) of Zalando search results."""


class ZaloOaRequest(TypedDict):
    """One public Zalo Official Account by URL, OA id or slug."""

    # A zalo.me OA URL (https://zalo.me/<slug-or-id>), a numeric Official Account id (10-24 digits) or an OA slug.…
    target: str


class _ZenHotelsRequestRequired(TypedDict):
    # First night of the stay, `YYYY-MM-DD`.
    check_in: str


class _ZenHotelsRequestOptional(TypedDict, total=False):
    # A ZenHotels hotel page (`.../mid7801627/<slug>/`).
    url: Optional[str]
    # The hotel's slug, the last part of its URL.
    hotel: Optional[str]
    # Hotel name, looked up in ZenHotels' own search box; the first hotel is used and `resolved` lists it with the…
    name: Optional[str]
    # With `name`: the city, sent with it.
    city: str
    # Departure date. An alternative to `nights` — if both are given, this wins.
    check_out: Optional[str]
    # Length of stay. Ignored when `check_out` is supplied.
    nights: int
    # Adults in all rooms, spread over them (1 to 6 per room). Totals cover all.
    adults: int
    # Rooms requested.
    rooms: int
    # Currency of the totals (a code ZenHotels does not sell in is a 422).
    currency: str


class ZenHotelsRequest(_ZenHotelsRequestRequired, _ZenHotelsRequestOptional):
    """ZenHotels: every room and rate at one hotel for one stay."""


class ZillowPropertyRequest(TypedDict):
    # A zillow.com property detail page URL.
    url: str


class ZillowSearchRequest(TypedDict, total=False):
    # US location name, e.g. 'Chicago, IL'. Needed unless url is given.
    location: Optional[str]
    # A zillow.com search page URL; overrides location.
    url: Optional[str]
    # Maximum listings to return.
    limit: int


class ZooplaSearchRequest(TypedDict, total=False):
    """One page (25) of Zoopla listings, for sale or to rent."""

    # sale or rent.
    mode: str
    # Minimum price (GBP; per month for rent).
    min_price: Optional[int]
    # Maximum price (GBP; per month for rent).
    max_price: Optional[int]
    # Minimum bedrooms.
    min_bedrooms: Optional[int]
    # Place name or postcode, resolved via Zoopla's own search box. Ignored when area is supplied.
    location: Optional[str]
    # Zoopla area slug from its URLs, e.g. bristol or london/islington.
    area: Optional[str]
    # Result page.
    page: int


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
    egress_geo_locked_ok: bool
    price_insights_market_verified: bool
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
    # `price_mode: after_promotions` (the default): the calendar's price before promotions, whole currency units.
    standard_price: Optional[float]
    # `after_promotions`: the crossed-out price Booking.com shows, when there is one. Null for a discount shown wit…
    original_price: Optional[float]
    # `after_promotions`: the night is discounted (a crossed-out price, or `price` more than 1% below `standard_pri…
    on_promotion: bool
    # `after_promotions`: the discount in percent of the pre-promotion price; null when none.
    discount_percent: Optional[float]
    # `after_promotions`: Booking.com's deal labels for the night, for example `Late Escape Deal`.
    deal_badges: List[str]
    # `after_promotions`: where `price` came from: `search` (the hotel's listing, after promotions), `rooms` (the r…
    price_source: Optional[Optional[Literal["search", "rooms", "calendar"]]]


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


class _BookingCalendarResponseMetaRequired(TypedDict):
    source: Literal["booking"]
    collection_id: str
    observed_at: str
    calls: int
    elapsed_s: float
    dates: int
    priced: int


class _BookingCalendarResponseMetaOptional(TypedDict, total=False):
    # Present with `price_mode: after_promotions` (the default).
    after_promotions: "BookingCalendarResponseMetaAfterPromotions"


class BookingCalendarResponseMeta(_BookingCalendarResponseMetaRequired, _BookingCalendarResponseMetaOptional):
    """Response model."""


class BookingCalendarResponseMetaAfterPromotions(TypedDict):
    """Present with `price_mode: after_promotions` (the default)."""

    nights_checked: int
    priced_from_search: int
    on_promotion: int
    calendar_fallback: int
    failed_calls: int


class BookingRoomDiscount(TypedDict, total=False):
    """One structured discount applied to a Booking.com rate plan."""

    # Booking.com discount category (for example `Targeted Rates`, `Genius` or `Deal`), when stated.
    type: Optional[str]
    # Booking.com discount subtype (for example `mobile-discount`), when stated.
    subtype: Optional[str]
    # Human-readable discount label shown on the page (for example `Mobile-only price`), when stated.
    name: Optional[str]
    # Discount amount in the plan's `currency`, when stated.
    amount: Optional[float]
    # Discount as a percentage of `original_price`, rounded to 1 decimal place, when derivable.
    percent: Optional[float]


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
    # True only when Booking.com explicitly labels the plan with a mobile-only discount (for example `Mobile-only p…
    mobile_rate: bool
    # Structured discounts applied to this rate plan, normalized from Booking.com's discount data (empty array when…
    discounts: List["BookingRoomDiscount"]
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
    # Taxes and fees not included in `price`, in `currency`, when stated. Add to `price` for the payable total. `de…
    taxes_and_fees: Optional[float]
    # ISO 4217 currency of `taxes_and_fees`, when stated.
    taxes_and_fees_currency: str
    # Itemized excluded taxes and fees when Booking.com lists them on `device: "desktop"`. Omitted on `device: "mob…
    taxes_and_fees_breakdown: List["BookingRoomRatePlanTaxesAndFeesBreakdownItem"]
    # Crossed-out pre-discount price, when shown.
    original_price: Optional[float]
    # `POST /v1/ota/booking/rooms/calendar`: the plan is discounted.
    on_promotion: bool
    # `POST /v1/ota/booking/rooms/calendar`: the discount in percent of the pre-promotion price; null when none.
    discount_percent: Optional[float]
    # Where `price` was read: `page_json` (the desktop page's price data), `grid` (desktop room table, hotel curren…
    price_source: Optional[Optional[Literal["page_json", "grid", "mobile_html", "partner_display", "grid_unverified"]]]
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


class BookingRoomRatePlanTaxesAndFeesBreakdownItem(TypedDict):
    # Charge label from Booking.com.
    name: str
    # Charge amount in `currency`.
    amount: float
    # ISO 4217 code, per plan.
    currency: str


class _BookingRoomsResponseRequired(TypedDict):
    pagename: str
    # Empty string when the room catalogue was unavailable.
    hotel_id: str
    property_name: str
    check_in: str
    check_out: str
    nights: int
    # Browser profile used for the Booking.com page (`desktop` or `mobile`).
    device: Literal["desktop", "mobile"]
    # The requested currency.
    currency: str
    # ISO 4217 code you asked for.
    requested_currency: str
    # `available` (a plan is priced), `sold_out` (Booking.com marks the property sold out) or `error` (see `availab…
    availability: Literal["available", "sold_out", "error"]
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
    # False when the page came back without a populated room grid or mobile room cards.
    rendered: bool
    # Whether room size / occupancy enrichment was available.
    catalogue_from_graphql: bool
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


class _BookingRoomsCalendarDateRequired(TypedDict):
    check_in: str
    available: bool
    # `available`, `sold_out`, `no_single_room` (`single_room` is true and no room seats the party) or `error`.
    availability: str
    currency: str
    rooms: List["BookingRoomsCalendarDateRoomsItem"]


class _BookingRoomsCalendarDateOptional(TypedDict, total=False):
    check_out: str
    nights: int
    # Lowest payable price after promotions among plans that seat the party.
    cheapest_rate: Optional[float]
    # The crossed-out price of that plan, when shown.
    cheapest_original_price: Optional[float]
    # The calendar's price before promotions for that night, when the pre-check ran (`nights` 1, `days` over 3).
    standard_price: Optional[float]
    on_promotion: bool
    discount_percent: Optional[float]
    # How `cheapest_rate` was chosen.
    cheapest_rate_basis: str
    room_count: int


class BookingRoomsCalendarDate(_BookingRoomsCalendarDateRequired, _BookingRoomsCalendarDateOptional):
    """Response model."""


class _BookingRoomsCalendarDateRoomsItemRequired(TypedDict):
    name: str
    room_id: str
    beds: str
    rate_plans: List["BookingRoomRatePlan"]


class _BookingRoomsCalendarDateRoomsItemOptional(TypedDict, total=False):
    room_size: Optional[float]
    max_persons: Optional[int]
    # Lowest price in this room that seats the party.
    cheapest_rate: Optional[float]
    cheapest_rate_any_occupancy: Optional[float]


class BookingRoomsCalendarDateRoomsItem(_BookingRoomsCalendarDateRoomsItemRequired, _BookingRoomsCalendarDateRoomsItemOptional):
    """Response model."""


class BookingRoomsCalendarResponse(TypedDict):
    """Response of `POST /v1/ota/booking/rooms/calendar`."""

    search_parameters: "BookingRoomsCalendarResponseSearchParameters"
    property: "BookingRoomsCalendarResponseProperty"
    dates: List["BookingRoomsCalendarDate"]
    unavailable_dates: List[str]
    meta: "BookingRoomsCalendarResponseMeta"


class _BookingRoomsCalendarResponseSearchParametersRequired(TypedDict):
    pagename: str
    country: str
    start_date: str
    days: int
    nights: int
    currency: str
    adults: int
    rooms: int
    single_room: bool


class _BookingRoomsCalendarResponseSearchParametersOptional(TypedDict, total=False):
    country_market: Optional[str]


class BookingRoomsCalendarResponseSearchParameters(_BookingRoomsCalendarResponseSearchParametersRequired, _BookingRoomsCalendarResponseSearchParametersOptional):
    """Response model."""


class _BookingRoomsCalendarResponsePropertyRequired(TypedDict):
    pagename: str


class _BookingRoomsCalendarResponsePropertyOptional(TypedDict, total=False):
    hotel_id: Optional[str]
    name: Optional[str]


class BookingRoomsCalendarResponseProperty(_BookingRoomsCalendarResponsePropertyRequired, _BookingRoomsCalendarResponsePropertyOptional):
    """Response model."""


class BookingRoomsCalendarResponseMeta(TypedDict):
    source: Literal["booking"]
    collection_id: str
    observed_at: str
    calls: int
    elapsed_s: float
    # Dates in the range.
    dates: int
    # Dates whose rooms were read: the ones billed.
    fetched_dates: int
    priced_dates: int
    on_promotion_dates: int
    failed_dates: int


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


class _TrivagoOfferRequired(TypedDict):
    # The partner selling the deal (Booking.com, Expedia, the hotel ...).
    provider: str
    currency: str
    pay_at_property: bool
    # Trivago's deal terms in the market's language, e.g. `Breakfast included`, `Free cancellation`.
    attributes: List[str]
    # Trivago's own deal flags, e.g. `GLOBAL_OTA`, `CHAMPION_DEAL`.
    flags: List[str]
    rate_category: str
    provenance: "RateProvenance"


class _TrivagoOfferOptional(TypedDict, total=False):
    # Trivago's id for the partner.
    provider_id: Optional[int]
    # The partner's room and rate name.
    room_name: Optional[str]
    # Trivago's room category, e.g. `standard`, `deluxe`, `suite`.
    room_category: Optional[str]
    # The stay for every room as Trivago shows it in the market: before taxes in the US, all-in in Europe. Whole un…
    price: Optional[int]
    # The stay for every room with taxes and fees, as the partner reported them to Trivago.
    total: Optional[int]
    price_per_night: Optional[int]
    total_per_night: Optional[int]
    # The crossed-out price, when Trivago shows one.
    strikethrough_price: Optional[int]
    # ISO timestamp, when the deal states one.
    free_cancellation_until: Optional[str]
    # Trivago's forwarding link to the partner's page.
    link: Optional[str]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class TrivagoOffer(_TrivagoOfferRequired, _TrivagoOfferOptional):
    """Response model."""


class _TrivagoResponseRequired(TypedDict):
    search_parameters: "TrivagoResponseSearchParameters"
    property: "TrivagoResponseProperty"
    offers: List["TrivagoOffer"]
    meta: "TrivagoResponseMeta"


class _TrivagoResponseOptional(TypedDict, total=False):
    # Present when the hotel was named: the Trivago hotel used.
    resolved: "TrivagoResponseResolved"


class TrivagoResponse(_TrivagoResponseRequired, _TrivagoResponseOptional):
    """Response of `POST /v1/ota/trivago`."""


class TrivagoResponseSearchParameters(TypedDict):
    engine: Literal["trivago_property"]
    hotel_id: int
    check_in_date: str
    check_out_date: str
    nights: int
    adults: int
    rooms: int
    market: str
    currency: str


class _TrivagoResponsePropertyRequired(TypedDict):
    hotel_id: int
    name: str
    currency: str
    # False when Trivago was still searching after the wait.
    complete: bool
    availability: Literal["available", "sold_out", "error"]


class _TrivagoResponsePropertyOptional(TypedDict, total=False):
    location: Optional[str]
    stars: Optional[int]
    # The hotel's Trivago page.
    url: Optional[str]
    # Cheapest offer's `total_per_night`.
    price_per_night: Optional[int]
    # Cheapest offer's all-in `total`.
    total: Optional[int]
    # That offer's `price`, as the market shows it.
    lead_price: Optional[int]
    # That offer's partner.
    provider: Optional[str]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class TrivagoResponseProperty(_TrivagoResponsePropertyRequired, _TrivagoResponsePropertyOptional):
    """Response model."""


class _TrivagoResponseResolvedRequired(TypedDict):
    matched_from: Literal["name"]
    hotel_id: int
    candidates: List["TrivagoResponseResolvedCandidatesItem"]


class _TrivagoResponseResolvedOptional(TypedDict, total=False):
    name: Optional[str]
    location: Optional[str]


class TrivagoResponseResolved(_TrivagoResponseResolvedRequired, _TrivagoResponseResolvedOptional):
    """Present when the hotel was named: the Trivago hotel used."""


class _TrivagoResponseResolvedCandidatesItemRequired(TypedDict):
    hotel_id: int


class _TrivagoResponseResolvedCandidatesItemOptional(TypedDict, total=False):
    name: Optional[str]
    location: Optional[str]


class TrivagoResponseResolvedCandidatesItem(_TrivagoResponseResolvedCandidatesItemRequired, _TrivagoResponseResolvedCandidatesItemOptional):
    """Response model."""


class TrivagoResponseMeta(TypedDict):
    source: Literal["trivago"]
    collection_id: str
    observed_at: str
    nights: int
    elapsed_s: float
    offers: int
    # Distinct partners among the offers.
    providers: int
    polls: int
    notes: str


class _ZenHotelsRatePlanRequired(TypedDict):
    # ZenHotels' rate hash; it changes on every search.
    rate_id: str
    room_code: str
    # Room and bedding, as the site names it.
    name: str
    currency: str
    # Taxes inside `total`.
    taxes_included: List["ZenHotelsRatePlanTaxesIncludedItem"]
    # Taxes paid at the hotel, not in `total`; sometimes in the hotel's own currency.
    taxes_at_hotel: List["ZenHotelsRatePlanTaxesAtHotelItem"]
    # ZenHotels' meal codes, e.g. `nomeal`, `breakfast`.
    meal: List[str]
    pay_at_hotel: bool
    rate_category: str
    provenance: "RateProvenance"


class _ZenHotelsRatePlanOptional(TypedDict, total=False):
    # Nightly average of `total`.
    price: Optional[float]
    # The stay for every room, with the taxes in `taxes_included`.
    total: Optional[float]
    # `total` plus `taxes_at_hotel`, when all are in the stay's currency; else null.
    total_with_hotel_taxes: Optional[float]
    # ISO timestamp, when free cancellation is offered.
    free_cancellation_before: Optional[str]
    # Rooms left, when the site says.
    remaining: Optional[int]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class ZenHotelsRatePlan(_ZenHotelsRatePlanRequired, _ZenHotelsRatePlanOptional):
    """Response model."""


class _ZenHotelsRatePlanTaxesIncludedItemRequired(TypedDict):
    # e.g. `vat`, `city_tax`, `resort_fee`.
    name: str
    currency: str


class _ZenHotelsRatePlanTaxesIncludedItemOptional(TypedDict, total=False):
    amount: Optional[float]


class ZenHotelsRatePlanTaxesIncludedItem(_ZenHotelsRatePlanTaxesIncludedItemRequired, _ZenHotelsRatePlanTaxesIncludedItemOptional):
    """Response model."""


class _ZenHotelsRatePlanTaxesAtHotelItemRequired(TypedDict):
    # e.g. `vat`, `city_tax`, `resort_fee`.
    name: str
    currency: str


class _ZenHotelsRatePlanTaxesAtHotelItemOptional(TypedDict, total=False):
    amount: Optional[float]


class ZenHotelsRatePlanTaxesAtHotelItem(_ZenHotelsRatePlanTaxesAtHotelItemRequired, _ZenHotelsRatePlanTaxesAtHotelItemOptional):
    """Response model."""


class _ZenHotelsRoomRequired(TypedDict):
    name: str
    room_code: str
    available: bool
    rate_plans: List["ZenHotelsRatePlan"]


class _ZenHotelsRoomOptional(TypedDict, total=False):
    cheapest_price: Optional[float]


class ZenHotelsRoom(_ZenHotelsRoomRequired, _ZenHotelsRoomOptional):
    """Response model."""


class ZenHotelsResponse(TypedDict):
    """Response of `POST /v1/ota/zenhotels`."""

    search_parameters: "ZenHotelsResponseSearchParameters"
    property: "ZenHotelsResponseProperty"
    # Present when the hotel was named: the ZenHotels hotel used.
    resolved: "ZenHotelsResponseResolved"
    meta: "ZenHotelsResponseMeta"


class ZenHotelsResponseSearchParameters(TypedDict):
    engine: Literal["zenhotels_property"]
    # The hotel slug.
    hotel: str
    check_in_date: str
    check_out_date: str
    nights: int
    adults: int
    rooms: int
    currency: str


class _ZenHotelsResponsePropertyRequired(TypedDict):
    # The hotel slug.
    property_id: str
    taxes_at_hotel: List["ZenHotelsResponsePropertyTaxesAtHotelItem"]
    currency: str
    sold_out: bool
    availability: Literal["available", "sold_out"]
    rooms: List["ZenHotelsRoom"]


class _ZenHotelsResponsePropertyOptional(TypedDict, total=False):
    master_id: Optional[int]
    # Set when the hotel was named.
    name: Optional[str]
    # The hotel's ZenHotels page.
    url: Optional[str]
    # Cheapest rate's nightly average.
    price_per_night: Optional[float]
    # Cheapest rate's `total`.
    total: Optional[float]
    total_with_hotel_taxes: Optional[float]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class ZenHotelsResponseProperty(_ZenHotelsResponsePropertyRequired, _ZenHotelsResponsePropertyOptional):
    """Response model."""


class _ZenHotelsResponsePropertyTaxesAtHotelItemRequired(TypedDict):
    # e.g. `vat`, `city_tax`, `resort_fee`.
    name: str
    currency: str


class _ZenHotelsResponsePropertyTaxesAtHotelItemOptional(TypedDict, total=False):
    amount: Optional[float]


class ZenHotelsResponsePropertyTaxesAtHotelItem(_ZenHotelsResponsePropertyTaxesAtHotelItemRequired, _ZenHotelsResponsePropertyTaxesAtHotelItemOptional):
    """Response model."""


class _ZenHotelsResponseResolvedRequired(TypedDict):
    matched_from: Literal["name"]
    slug: str
    candidates: List["ZenHotelsResponseResolvedCandidatesItem"]


class _ZenHotelsResponseResolvedOptional(TypedDict, total=False):
    master_id: Optional[int]
    name: Optional[str]
    city: Optional[str]
    country_code: Optional[str]
    address: Optional[str]
    place: Optional[str]


class ZenHotelsResponseResolved(_ZenHotelsResponseResolvedRequired, _ZenHotelsResponseResolvedOptional):
    """Present when the hotel was named: the ZenHotels hotel used."""


class _ZenHotelsResponseResolvedCandidatesItemRequired(TypedDict):
    slug: str


class _ZenHotelsResponseResolvedCandidatesItemOptional(TypedDict, total=False):
    master_id: Optional[int]
    name: Optional[str]
    city: Optional[str]
    country_code: Optional[str]
    address: Optional[str]
    place: Optional[str]


class ZenHotelsResponseResolvedCandidatesItem(_ZenHotelsResponseResolvedCandidatesItemRequired, _ZenHotelsResponseResolvedCandidatesItemOptional):
    """Response model."""


class ZenHotelsResponseMeta(TypedDict):
    source: Literal["zenhotels"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    elapsed_s: float
    total_rate_plans: int
    notes: str


class _YanoljaRatePlanRequired(TypedDict):
    plan_id: str
    room_code: str
    # Room type and plan name, in Korean.
    name: str
    use_type: Literal["overnight", "day_use"]
    currency: Literal["KRW"]
    bookable: bool
    member_only: bool
    rate_category: str
    provenance: "RateProvenance"


class _YanoljaRatePlanOptional(TypedDict, total=False):
    # Nightly average of `total`.
    price: Optional[float]
    # KRW for one room and the whole stay, before coupons and points; null when not bookable.
    total: Optional[int]
    # Before NOL's own discount.
    list_total: Optional[int]
    # NOL's reason when not bookable, e.g. `NOT_SERVICED_INVENTORY` (sold out), `MAX_CAPACITY_EXCEEDED`.
    unavailable_reason: Optional[str]
    # NOL's cancellation wording, in Korean.
    cancel_policy: Optional[str]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class YanoljaRatePlan(_YanoljaRatePlanRequired, _YanoljaRatePlanOptional):
    """Response model."""


class _YanoljaRoomRequired(TypedDict):
    name: str
    room_code: str
    available: bool
    rate_plans: List["YanoljaRatePlan"]


class _YanoljaRoomOptional(TypedDict, total=False):
    standard_capacity: Optional[int]
    max_capacity: Optional[int]
    cheapest_price: Optional[float]


class YanoljaRoom(_YanoljaRoomRequired, _YanoljaRoomOptional):
    """Response model."""


class YanoljaResponse(TypedDict):
    """Response of `POST /v1/ota/yanolja`."""

    search_parameters: "YanoljaResponseSearchParameters"
    property: "YanoljaResponseProperty"
    meta: "YanoljaResponseMeta"


class YanoljaResponseSearchParameters(TypedDict):
    engine: Literal["yanolja_property"]
    stay_id: str
    check_in_date: str
    check_out_date: str
    nights: int
    adults: int


class _YanoljaResponsePropertyRequired(TypedDict):
    # The NOL stay id.
    property_id: str
    url: str
    currency: Literal["KRW"]
    sold_out: bool
    availability: Literal["available", "sold_out"]
    rooms: List["YanoljaRoom"]


class _YanoljaResponsePropertyOptional(TypedDict, total=False):
    name: Optional[str]
    # e.g. `HOTEL`, `PENSION`.
    category: Optional[str]
    # Cheapest bookable overnight plan's nightly average.
    price_per_night: Optional[float]
    # That plan's `total`.
    total: Optional[int]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class YanoljaResponseProperty(_YanoljaResponsePropertyRequired, _YanoljaResponsePropertyOptional):
    """Response model."""


class YanoljaResponseMeta(TypedDict):
    source: Literal["yanolja"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    elapsed_s: float
    total_rate_plans: int
    notes: str


class LastminuteResponse(TypedDict):
    """Response of `POST /v1/ota/lastminute`."""

    search_parameters: "LastminuteResponseSearchParameters"
    property: "LastminuteResponseProperty"
    meta: "LastminuteResponseMeta"


class LastminuteResponseSearchParameters(TypedDict):
    engine: Literal["lastminute_property"]
    hotel_id: str
    # The hotel's city code, e.g. `TOR-5370`.
    destination: str
    check_in_date: str
    check_out_date: str
    nights: int
    adults: int


class _LastminuteResponsePropertyRequired(TypedDict):
    # The lastminute.com hotel id.
    property_id: str
    destination: str
    currency: Literal["GBP"]
    free_cancellation: bool
    pay_later: bool
    sold_out: bool
    rate_category: str
    availability: Literal["available", "sold_out"]


class _LastminuteResponsePropertyOptional(TypedDict, total=False):
    name: Optional[str]
    city: Optional[str]
    country_code: Optional[str]
    stars: Optional[int]
    url: Optional[str]
    # `total` divided by the nights.
    price_per_night: Optional[float]
    # The stay for one room as the deal card shows it; null when sold out.
    total: Optional[float]
    # The crossed-out price.
    strikethrough_total: Optional[float]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class LastminuteResponseProperty(_LastminuteResponsePropertyRequired, _LastminuteResponsePropertyOptional):
    """Response model."""


class LastminuteResponseMeta(TypedDict):
    source: Literal["lastminute"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    polls: int
    elapsed_s: float
    notes: str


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


class _RakutenRatePlanRequired(TypedDict):
    plan_id: str
    room_code: str
    # Plan name, in Japanese.
    name: str
    currency: Literal["JPY"]
    rate_category: str
    provenance: "RateProvenance"


class _RakutenRatePlanOptional(TypedDict, total=False):
    # The stay before consumption tax, when shown.
    total_before_tax: Optional[int]
    # Member nightly price, when the plan has one.
    member_price: Optional[float]
    # Payment terms, in Japanese.
    payment: Optional[str]
    # Rooms left, when the site says.
    remaining: Optional[int]
    # Cancellation terms, in Japanese.
    cancellation: Optional[str]
    # Nightly average of `total_tax_included`.
    price: Optional[float]
    # The whole stay for one room, JPY, consumption tax included.
    total_tax_included: Optional[int]
    # The site's own meal wording.
    meal: Optional[str]
    # Points the plan earns.
    points: Optional[int]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class RakutenRatePlan(_RakutenRatePlanRequired, _RakutenRatePlanOptional):
    """Response model."""


class _RakutenRoomRequired(TypedDict):
    name: str
    room_code: str
    available: bool
    rate_plans: List["RakutenRatePlan"]


class _RakutenRoomOptional(TypedDict, total=False):
    # Room category, in Japanese.
    category: Optional[str]
    # Size and occupancy as the site states them.
    size_capacity: Optional[str]
    cheapest_price: Optional[float]


class RakutenRoom(_RakutenRoomRequired, _RakutenRoomOptional):
    """Response model."""


class RakutenResponse(TypedDict):
    """Response of `POST /v1/ota/rakuten`."""

    search_parameters: "RakutenResponseSearchParameters"
    property: "RakutenResponseProperty"
    meta: "RakutenResponseMeta"


class RakutenResponseSearchParameters(TypedDict):
    engine: Literal["rakuten_property"]
    hotel_no: str
    check_in_date: str
    check_out_date: str
    adults: int


class _RakutenResponsePropertyRequired(TypedDict):
    # The hotel number.
    property_id: str
    currency: Literal["JPY"]
    sold_out: bool
    availability: Literal["available", "sold_out"]
    rooms: List["RakutenRoom"]


class _RakutenResponsePropertyOptional(TypedDict, total=False):
    name: Optional[str]
    # Cheapest plan's nightly average.
    price_per_night: Optional[float]
    # Cheapest plan's whole stay.
    total_tax_included: Optional[int]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class RakutenResponseProperty(_RakutenResponsePropertyRequired, _RakutenResponsePropertyOptional):
    """Response model."""


class RakutenResponseMeta(TypedDict):
    source: Literal["rakuten"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    elapsed_s: float
    total_rate_plans: int
    # Always false.
    comparable_across_markets: bool
    notes: str


class _JalanRatePlanRequired(TypedDict):
    plan_code: str
    room_code: str
    # The site's plan badges, in Japanese.
    labels: List[str]
    # Plan name, in Japanese.
    name: str
    currency: Literal["JPY"]
    rate_category: str
    provenance: "RateProvenance"


class _JalanRatePlanOptional(TypedDict, total=False):
    # The struck-through total during a sale.
    regular_total: Optional[int]
    # The cheapest night per adult.
    price_per_adult: Optional[int]
    # Rooms left, when the site says.
    remaining: Optional[int]
    # Nightly average of `total_tax_included`.
    price: Optional[float]
    # The whole stay for one room, JPY, consumption tax and service charge included.
    total_tax_included: Optional[int]
    # The site's own meal wording.
    meal: Optional[str]
    # Points the plan earns.
    points: Optional[int]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class JalanRatePlan(_JalanRatePlanRequired, _JalanRatePlanOptional):
    """Response model."""


class _JalanRoomRequired(TypedDict):
    name: str
    room_code: str
    available: bool
    rate_plans: List["JalanRatePlan"]


class _JalanRoomOptional(TypedDict, total=False):
    # Room type, in Japanese.
    room_type: Optional[str]
    cheapest_price: Optional[float]


class JalanRoom(_JalanRoomRequired, _JalanRoomOptional):
    """Response model."""


class JalanResponse(TypedDict):
    """Response of `POST /v1/ota/jalan`."""

    search_parameters: "JalanResponseSearchParameters"
    property: "JalanResponseProperty"
    meta: "JalanResponseMeta"


class JalanResponseSearchParameters(TypedDict):
    engine: Literal["jalan_property"]
    hotel_no: str
    check_in_date: str
    check_out_date: str
    adults: int


class _JalanResponsePropertyRequired(TypedDict):
    # The hotel number.
    property_id: str
    currency: Literal["JPY"]
    sold_out: bool
    availability: Literal["available", "sold_out"]
    rooms: List["JalanRoom"]


class _JalanResponsePropertyOptional(TypedDict, total=False):
    name: Optional[str]
    # Cheapest plan's nightly average.
    price_per_night: Optional[float]
    # Cheapest plan's whole stay.
    total_tax_included: Optional[int]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class JalanResponseProperty(_JalanResponsePropertyRequired, _JalanResponsePropertyOptional):
    """Response model."""


class JalanResponseMeta(TypedDict):
    source: Literal["jalan"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    elapsed_s: float
    total_rate_plans: int
    # Always false.
    comparable_across_markets: bool
    notes: str


class _IkyuRatePlanRequired(TypedDict):
    plan_id: str
    room_code: str
    # Plan name, in Japanese.
    name: str
    currency: Literal["JPY"]
    rate_category: str
    provenance: "RateProvenance"


class _IkyuRatePlanOptional(TypedDict, total=False):
    # The same stay without the booking's points.
    total_without_points: Optional[int]
    # The stay before the site's own discount.
    list_total: Optional[int]
    # Rooms left, when the site says.
    remaining: Optional[int]
    # Points as a percentage of the stay.
    point_rate: Optional[int]
    # Set on plans limited to a member rank.
    member_rank: Optional[str]
    # Nightly average of `total_tax_included`.
    price: Optional[float]
    # The whole stay for one room, JPY, consumption tax included, the booking's points used at once.
    total_tax_included: Optional[int]
    # The site's own meal wording.
    meal: Optional[str]
    # Points the plan earns.
    points: Optional[int]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class IkyuRatePlan(_IkyuRatePlanRequired, _IkyuRatePlanOptional):
    """Response model."""


class _IkyuRoomRequired(TypedDict):
    name: str
    room_code: str
    available: bool
    rate_plans: List["IkyuRatePlan"]


class _IkyuRoomOptional(TypedDict, total=False):
    # Room type, in Japanese.
    room_type: Optional[str]
    # Guests the room takes, e.g. `1-2`.
    capacity: Optional[str]
    # Room size in square metres.
    size_m2: Optional[int]
    cheapest_price: Optional[float]


class IkyuRoom(_IkyuRoomRequired, _IkyuRoomOptional):
    """Response model."""


class IkyuResponse(TypedDict):
    """Response of `POST /v1/ota/ikyu`."""

    search_parameters: "IkyuResponseSearchParameters"
    property: "IkyuResponseProperty"
    meta: "IkyuResponseMeta"


class IkyuResponseSearchParameters(TypedDict):
    engine: Literal["ikyu_property"]
    hotel_no: str
    check_in_date: str
    check_out_date: str
    adults: int


class _IkyuResponsePropertyRequired(TypedDict):
    # The hotel number.
    property_id: str
    currency: Literal["JPY"]
    sold_out: bool
    availability: Literal["available", "sold_out"]
    rooms: List["IkyuRoom"]


class _IkyuResponsePropertyOptional(TypedDict, total=False):
    name: Optional[str]
    # Cheapest plan's nightly average.
    price_per_night: Optional[float]
    # Cheapest plan's whole stay.
    total_tax_included: Optional[int]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class IkyuResponseProperty(_IkyuResponsePropertyRequired, _IkyuResponsePropertyOptional):
    """Response model."""


class IkyuResponseMeta(TypedDict):
    source: Literal["ikyu"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    elapsed_s: float
    total_rate_plans: int
    # Always false.
    comparable_across_markets: bool
    notes: str


class _YahooTravelRatePlanRequired(TypedDict):
    plan_id: str
    room_code: str
    # Plan name, in Japanese.
    name: str
    currency: Literal["JPY"]
    rate_category: str
    provenance: "RateProvenance"


class _YahooTravelRatePlanOptional(TypedDict, total=False):
    # The same stay without the booking's points.
    total_without_points: Optional[int]
    # The stay before the site's own discount.
    list_total: Optional[int]
    # Rooms left, when the site says.
    remaining: Optional[int]
    # Points as a percentage of the stay.
    point_rate: Optional[int]
    # Set on plans limited to a member rank.
    member_rank: Optional[str]
    # Nightly average of `total_tax_included`.
    price: Optional[float]
    # The whole stay for one room, JPY, consumption tax included, the booking's points used at once.
    total_tax_included: Optional[int]
    # The site's own meal wording.
    meal: Optional[str]
    # Points the plan earns.
    points: Optional[int]
    rate_code: Optional[str]
    rate_category_source: Optional[str]
    refundable: Optional[bool]
    meal_plan: Optional[str]
    rate_code_scope: Optional[str]


class YahooTravelRatePlan(_YahooTravelRatePlanRequired, _YahooTravelRatePlanOptional):
    """Response model."""


class _YahooTravelRoomRequired(TypedDict):
    name: str
    room_code: str
    available: bool
    rate_plans: List["YahooTravelRatePlan"]


class _YahooTravelRoomOptional(TypedDict, total=False):
    # Room type, in Japanese.
    room_type: Optional[str]
    # Guests the room takes, e.g. `1-2`.
    capacity: Optional[str]
    # Room size in square metres.
    size_m2: Optional[int]
    cheapest_price: Optional[float]


class YahooTravelRoom(_YahooTravelRoomRequired, _YahooTravelRoomOptional):
    """Response model."""


class YahooTravelResponse(TypedDict):
    """Response of `POST /v1/ota/yahoo_travel`."""

    search_parameters: "YahooTravelResponseSearchParameters"
    property: "YahooTravelResponseProperty"
    meta: "YahooTravelResponseMeta"


class YahooTravelResponseSearchParameters(TypedDict):
    engine: Literal["yahoo_travel_property"]
    hotel_no: str
    check_in_date: str
    check_out_date: str
    adults: int


class _YahooTravelResponsePropertyRequired(TypedDict):
    # The hotel number.
    property_id: str
    currency: Literal["JPY"]
    sold_out: bool
    availability: Literal["available", "sold_out"]
    rooms: List["YahooTravelRoom"]


class _YahooTravelResponsePropertyOptional(TypedDict, total=False):
    name: Optional[str]
    # Cheapest plan's nightly average.
    price_per_night: Optional[float]
    # Cheapest plan's whole stay.
    total_tax_included: Optional[int]
    is_soldout: Optional[bool]
    availability_reason: Optional[str]
    min_length_of_stay: Optional[int]
    # Provenance of the cheapest priced row; null when nothing priced.
    provenance: Optional["RateProvenance"]


class YahooTravelResponseProperty(_YahooTravelResponsePropertyRequired, _YahooTravelResponsePropertyOptional):
    """Response model."""


class YahooTravelResponseMeta(TypedDict):
    source: Literal["yahoo_travel"]
    collection_id: str
    observed_at: str
    nights: int
    adults: int
    elapsed_s: float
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
    rakuten: "OtaSourceCapability"
    jalan: "OtaSourceCapability"
    ikyu: "OtaSourceCapability"
    yahoo_travel: "OtaSourceCapability"
    trivago: "OtaSourceCapability"
    zenhotels: "OtaSourceCapability"
    yanolja: "OtaSourceCapability"
    lastminute: "OtaSourceCapability"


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
    source_url: str
    booking_url: str
    collection_id: str
    observed_at: str
    # The booking page's own property id (may be empty).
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
    # The route that answered: `/v1/official`.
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


class _CompanyDomainAlternativeRequired(TypedDict):
    # Candidate apex domain (e.g. `stripes.co`).
    domain: str
    # Canonical HTTPS website URL for the candidate domain.
    website: str
    # Matched company name for this candidate.
    company_name: str
    # Match confidence score between 0.0 and 1.0.
    confidence: float


class _CompanyDomainAlternativeOptional(TypedDict, total=False):
    # Optional company logo URL.
    logo: Optional[str]


class CompanyDomainAlternative(_CompanyDomainAlternativeRequired, _CompanyDomainAlternativeOptional):
    """One alternative candidate domain returned alongside the primary match."""


class _CompanyDomainResponseRequired(TypedDict):
    search_parameters: "CompanyDomainResponseSearchParameters"
    # Resolved canonical apex domain (e.g. `stripe.com`).
    domain: str
    # Canonical HTTPS website URL (e.g. `https://stripe.com`).
    website: str
    # Matched canonical company name.
    company_name: str
    # Match confidence score between 0.0 and 1.0.
    confidence: float
    # Ranked alternative candidate domains, up to `limit`.
    alternatives: List["CompanyDomainAlternative"]


class _CompanyDomainResponseOptional(TypedDict, total=False):
    # Optional company logo URL.
    logo: Optional[str]


class CompanyDomainResponse(_CompanyDomainResponseRequired, _CompanyDomainResponseOptional):
    """Response of `POST /v1/company/domain`."""


class _CompanyDomainResponseSearchParametersRequired(TypedDict):
    # Public route path (`/v1/company/domain`).
    engine: str
    # Requested company name.
    company_name: str
    # Maximum number of alternative candidates requested.
    limit: int


class _CompanyDomainResponseSearchParametersOptional(TypedDict, total=False):
    # Optional two-letter ISO country hint.
    country: Optional[str]


class CompanyDomainResponseSearchParameters(_CompanyDomainResponseSearchParametersRequired, _CompanyDomainResponseSearchParametersOptional):
    """Response model."""


class LinkedInPostAuthor(TypedDict, total=False):
    """Author metadata extracted from a public LinkedIn post."""

    # Author display name (person or organization).
    name: Optional[str]
    # Author headline or follower count line.
    headline: Optional[str]
    # Canonical LinkedIn profile or company URL.
    url: Optional[str]
    # Author avatar or company logo URL.
    profile_picture: Optional[str]
    # Author entity type (`person` or `company`).
    type: Optional[Optional[Literal["person", "company"]]]


class _LinkedInPostMediaRequired(TypedDict):
    # Attachment kind.
    type: Literal["image", "video", "article", "document"]


class _LinkedInPostMediaOptional(TypedDict, total=False):
    # Media, article, or document URL.
    url: Optional[str]
    # Media title, alt text, or article headline.
    title: Optional[str]
    # Preview thumbnail image URL when present.
    thumbnail: Optional[str]


class LinkedInPostMedia(_LinkedInPostMediaRequired, _LinkedInPostMediaOptional):
    """One media attachment on a LinkedIn post."""


class LinkedInPostComment(TypedDict, total=False):
    """One visible sample comment on a public LinkedIn post."""

    # Commenter display name.
    author_name: Optional[str]
    # Commenter LinkedIn profile URL.
    author_url: Optional[str]
    # Comment body text.
    text: Optional[str]
    # ISO-8601 timestamp or relative publication date.
    published_at: Optional[str]


class _LinkedInPostRequired(TypedDict):
    # Canonical LinkedIn post URL.
    url: str
    author: "LinkedInPostAuthor"
    # Attached images, videos, shared articles or documents.
    media: List["LinkedInPostMedia"]
    # Hashtags referenced in the post.
    hashtags: List[str]
    # Visible sample comments returned with the public post.
    comments: List["LinkedInPostComment"]


class _LinkedInPostOptional(TypedDict, total=False):
    # Canonical LinkedIn post URN (e.g. `urn:li:activity:...`).
    urn: Optional[str]
    # Full post commentary text.
    text: Optional[str]
    # ISO-8601 publication timestamp when available.
    published_at: Optional[str]
    # Total reaction count shown on the post.
    reactions_count: Optional[int]
    # Total comment count shown on the post.
    comments_count: Optional[int]
    # Total repost count shown on the post.
    reposts_count: Optional[int]


class LinkedInPost(_LinkedInPostRequired, _LinkedInPostOptional):
    """Normalized public LinkedIn post."""


class LinkedInPostResponse(TypedDict):
    """Response of `POST /v1/linkedin/post`."""

    search_parameters: "LinkedInPostResponseSearchParameters"
    post: "LinkedInPost"


class LinkedInPostResponseSearchParameters(TypedDict):
    # Public route path (`/v1/linkedin/post`).
    engine: str
    # Requested LinkedIn post URL.
    url: str


class _LinkedInEmployeeRequired(TypedDict):
    # Employee display name.
    name: str
    # Canonical LinkedIn member profile URL (`https://www.linkedin.com/in/<handle>`).
    linkedin_url: str


class _LinkedInEmployeeOptional(TypedDict, total=False):
    # Parsed job title or role.
    title: Optional[str]
    # Matched company name.
    company: Optional[str]
    # Reported city, region, or country.
    location: Optional[str]
    # Profile headline text.
    headline: Optional[str]
    # Indexed profile snippet text.
    snippet: Optional[str]


class LinkedInEmployee(_LinkedInEmployeeRequired, _LinkedInEmployeeOptional):
    """One public LinkedIn employee profile record."""


class LinkedInEmployeesResponse(TypedDict):
    """Response of `POST /v1/linkedin/employees`."""

    search_parameters: "LinkedInEmployeesResponseSearchParameters"
    # Deduplicated public employee profiles matching the company.
    employees: List["LinkedInEmployee"]
    # Number of employee records returned on this page.
    count: int
    # 1-based page number returned.
    page: int
    # True when more matching employee profiles are likely available on later pages.
    has_more: bool
    meta: "LinkedInEmployeesResponseMeta"


class _LinkedInEmployeesResponseSearchParametersRequired(TypedDict):
    # Public route path (`/v1/linkedin/employees`).
    engine: str
    # Requested maximum employees per page (1-50).
    limit: int
    # Requested 1-based results page (1-20).
    page: int


class _LinkedInEmployeesResponseSearchParametersOptional(TypedDict, total=False):
    # Company name filter.
    company_name: Optional[str]
    # Company domain filter.
    domain: Optional[str]
    # LinkedIn company page URL filter.
    linkedin_url: Optional[str]
    # Optional job title filter.
    title: Optional[str]
    # Optional location filter.
    location: Optional[str]


class LinkedInEmployeesResponseSearchParameters(_LinkedInEmployeesResponseSearchParametersRequired, _LinkedInEmployeesResponseSearchParametersOptional):
    """Response model."""


class LinkedInEmployeesResponseMeta(TypedDict):
    source: str
    # Result pages fetched to assemble this page.
    pages_fetched: int
    # Elapsed time in seconds.
    elapsed_s: float


class _PeopleSearchCandidateRequired(TypedDict):
    # Candidate display name.
    full_name: str
    # Public profile handle from the canonical profile URL.
    public_identifier: str
    # Canonical public professional profile URL (`https://www.linkedin.com/in/<handle>`).
    profile_url: str
    # Canonical LinkedIn profile URL (`https://www.linkedin.com/in/<handle>`).
    linkedin_url: str


class _PeopleSearchCandidateOptional(TypedDict, total=False):
    # Parsed given name.
    first_name: Optional[str]
    # Parsed family name.
    last_name: Optional[str]
    # Profile headline text.
    headline: Optional[str]
    # Parsed job title or role.
    title: Optional[str]
    # Parsed company name.
    company: Optional[str]
    # Parsed company name (alias of `company`).
    company_name: Optional[str]
    # Reported city, region, or country.
    location: Optional[str]
    # Short bio or about excerpt when derivable from the snippet.
    about: Optional[str]
    # Indexed profile snippet text.
    snippet: Optional[str]


class PeopleSearchCandidate(_PeopleSearchCandidateRequired, _PeopleSearchCandidateOptional):
    """One candidate public professional profile returned by people search."""


class PeopleSearchResponse(TypedDict):
    """Response of `POST /v1/people/search`."""

    search_parameters: "PeopleSearchResponseSearchParameters"
    # Deduplicated public professional profile candidates matching the requested name.
    people: List["PeopleSearchCandidate"]
    # Number of candidate profiles returned on this page.
    count: int
    # 1-based page number returned.
    page: int
    # True when more matching candidate profiles are likely available on later pages.
    has_more: bool
    meta: "PeopleSearchResponseMeta"


class _PeopleSearchResponseSearchParametersRequired(TypedDict):
    # Public route path (`/v1/people/search`).
    engine: str
    # Requested maximum candidate profiles per page (1-50).
    limit: int
    # Requested 1-based results page (1-20).
    page: int


class _PeopleSearchResponseSearchParametersOptional(TypedDict, total=False):
    # Requested full name.
    name: Optional[str]
    # Requested first name.
    first_name: Optional[str]
    # Requested last name.
    last_name: Optional[str]
    # Optional location filter.
    location: Optional[str]
    # Optional job title or role filter.
    title: Optional[str]
    # Optional company name hint.
    company: Optional[str]


class PeopleSearchResponseSearchParameters(_PeopleSearchResponseSearchParametersRequired, _PeopleSearchResponseSearchParametersOptional):
    """Response model."""


class PeopleSearchResponseMeta(TypedDict):
    source: str
    # Result pages fetched to assemble this page.
    pages_fetched: int
    # Elapsed time in seconds.
    elapsed_s: float


class FlightStatsAirportInfo(TypedDict, total=False):
    """Airport metadata returned by FlightStats."""

    # FlightStats airport code.
    code: Optional[str]
    # 3-letter IATA airport code.
    iata: Optional[str]
    # 4-letter ICAO airport code.
    icao: Optional[str]
    # Full airport name.
    name: Optional[str]
    # City served by the airport.
    city: Optional[str]
    # State or province code when applicable.
    state: Optional[str]
    # 2-letter ISO country code.
    country: Optional[str]
    # IANA timezone name.
    timezone: Optional[str]
    # Whether the airport is active.
    active: Optional[bool]


class _FlightStatsBoardFlightRequired(TypedDict):
    # True when marketed as a codeshare flight.
    is_codeshare: bool


class _FlightStatsBoardFlightOptional(TypedDict, total=False):
    # FlightStats numeric flight id.
    flight_id: Optional[int]
    # Airline IATA/ICAO/FS code.
    carrier_code: Optional[str]
    # Airline display name.
    carrier_name: Optional[str]
    # Flight number.
    flight_number: Optional[str]
    # Combined carrier code and flight number.
    flight_code: Optional[str]
    # Operating carrier note for codeshare flights.
    operated_by: Optional[str]
    # UTC sort timestamp in ISO-8601 format.
    sort_time_utc: Optional[str]
    # Scheduled local departure time in 24-hour format.
    departure_time_24: Optional[str]
    # Scheduled local departure time in 12-hour AM/PM format.
    departure_time_ampm: Optional[str]
    # Scheduled local arrival time in 24-hour format.
    arrival_time_24: Optional[str]
    # Scheduled local arrival time in 12-hour AM/PM format.
    arrival_time_ampm: Optional[str]
    # Origin (on arrivals) or destination (on departures) airport code.
    other_airport_code: Optional[str]
    # Origin or destination city name.
    other_airport_city: Optional[str]
    # Origin airport code (present on arrivals boards).
    origin_airport_code: Optional[str]
    # Origin city (present on arrivals boards).
    origin_city: Optional[str]
    # Destination airport code (present on departures boards).
    destination_airport_code: Optional[str]
    # Destination city (present on departures boards).
    destination_city: Optional[str]
    # FlightStats flight tracker detail URL.
    url: Optional[str]


class FlightStatsBoardFlight(_FlightStatsBoardFlightRequired, _FlightStatsBoardFlightOptional):
    """One flight entry on a FlightStats airport board or route schedule."""


class _FlightStatsAirportResponseRequired(TypedDict):
    search_parameters: "FlightStatsAirportResponseSearchParameters"
    # FlightStats board URL queried.
    source_url: str
    # Total matching flights in the window before applying `limit`.
    total_flights: int
    # Number of flights returned.
    count: int
    # Flights on the airport board.
    flights: List["FlightStatsBoardFlight"]


class _FlightStatsAirportResponseOptional(TypedDict, total=False):
    # Board heading title.
    title: Optional[str]
    # Display date label for the board.
    date_label: Optional[str]
    airport: Optional["FlightStatsAirportInfo"]


class FlightStatsAirportResponse(_FlightStatsAirportResponseRequired, _FlightStatsAirportResponseOptional):
    """Response of `POST /v1/flightstats/airport`."""


class _FlightStatsAirportResponseSearchParametersRequired(TypedDict):
    engine: str
    # Board direction (`arrivals` or `departures`).
    board: str
    # Normalized airport code.
    airport: str
    include_codeshares: bool
    limit: int


class _FlightStatsAirportResponseSearchParametersOptional(TypedDict, total=False):
    date: Optional[str]
    hour: Optional[int]
    carrier: Optional[str]


class FlightStatsAirportResponseSearchParameters(_FlightStatsAirportResponseSearchParametersRequired, _FlightStatsAirportResponseSearchParametersOptional):
    """Response model."""


class _FlightStatsRouteResponseRequired(TypedDict):
    search_parameters: "FlightStatsRouteResponseSearchParameters"
    # FlightStats route URL queried.
    source_url: str
    # Total matching flights on the route before applying `limit`.
    total_flights: int
    # Number of flights returned.
    count: int
    # Flights operating on the route.
    flights: List["FlightStatsBoardFlight"]


class _FlightStatsRouteResponseOptional(TypedDict, total=False):
    # Route heading title.
    title: Optional[str]
    # Display date label.
    date_label: Optional[str]
    departure_airport: Optional["FlightStatsAirportInfo"]
    arrival_airport: Optional["FlightStatsAirportInfo"]


class FlightStatsRouteResponse(_FlightStatsRouteResponseRequired, _FlightStatsRouteResponseOptional):
    """Response of `POST /v1/flightstats/route`."""


class _FlightStatsRouteResponseSearchParametersRequired(TypedDict):
    engine: str
    origin: str
    destination: str
    include_codeshares: bool
    limit: int


class _FlightStatsRouteResponseSearchParametersOptional(TypedDict, total=False):
    date: Optional[str]
    hour: Optional[int]
    carrier: Optional[str]


class FlightStatsRouteResponseSearchParameters(_FlightStatsRouteResponseSearchParametersRequired, _FlightStatsRouteResponseSearchParametersOptional):
    """Response model."""


class FlightStatsLeg(TypedDict, total=False):
    """Departure or arrival leg details for a single flight."""

    airport_code: Optional[str]
    iata: Optional[str]
    name: Optional[str]
    city: Optional[str]
    state: Optional[str]
    country: Optional[str]
    timezone: Optional[str]
    terminal: Optional[str]
    gate: Optional[str]
    # Baggage carousel when published (arrival leg).
    baggage: Optional[str]
    scheduled_local: Optional[str]
    scheduled_utc: Optional[str]
    estimated_actual_local: Optional[str]
    estimated_actual_utc: Optional[str]
    # `Estimated` or `Actual`.
    estimated_actual_label: Optional[str]
    scheduled_time_24: Optional[str]
    estimated_actual_time_24: Optional[str]
    timezone_abbr: Optional[str]


class FlightStatsCodeshare(TypedDict, total=False):
    """Marketing codeshare flight entry."""

    carrier_code: Optional[str]
    carrier_name: Optional[str]
    flight_number: Optional[str]
    flight_code: Optional[str]


class _FlightStatsFlightDetailRequired(TypedDict):
    url: str


class _FlightStatsFlightDetailOptional(TypedDict, total=False):
    flight_id: Optional[int]
    carrier_code: Optional[str]
    carrier_name: Optional[str]
    flight_number: Optional[str]
    flight_code: Optional[str]
    operated_by: Optional[str]
    # Flight status label (e.g. `Scheduled`, `En Route`, `Arrived`).
    status: Optional[str]
    # Single-letter FlightStats status code (`S`, `A`, `L`, `C`, `D`).
    status_code: Optional[str]
    # Human-readable status or delay summary (e.g. `On time`, `Delayed by 3h 3m`).
    status_description: Optional[str]
    phase: Optional[str]
    flight_state: Optional[str]
    note_message: Optional[str]
    is_scheduled: bool
    is_tracking: bool
    is_landed: bool
    is_canceled: bool
    is_diverted: bool
    departure_delay_minutes: Optional[int]
    arrival_delay_minutes: Optional[int]
    delay_wording: Optional[str]
    last_updated_text: Optional[str]
    flight_duration: Optional[str]
    equipment_iata: Optional[str]
    equipment_name: Optional[str]
    tail_number: Optional[str]
    sort_time_utc: Optional[str]
    departure: Optional["FlightStatsLeg"]
    arrival: Optional["FlightStatsLeg"]
    diverted_airport: Optional["FlightStatsAirportInfo"]
    codeshares: List["FlightStatsCodeshare"]
    positions_count: int
    latest_position: Optional[Dict[str, Any]]


class FlightStatsFlightDetail(_FlightStatsFlightDetailRequired, _FlightStatsFlightDetailOptional):
    """Live flight status record returned by FlightStats."""


class FlightStatsFlightResponse(TypedDict):
    """Response of `POST /v1/flightstats/flight`."""

    search_parameters: "FlightStatsFlightResponseSearchParameters"
    flight: "FlightStatsFlightDetail"


class _FlightStatsFlightResponseSearchParametersRequired(TypedDict):
    engine: str
    carrier: str
    flight_number: str


class _FlightStatsFlightResponseSearchParametersOptional(TypedDict, total=False):
    date: Optional[str]
    flight_id: Optional[str]


class FlightStatsFlightResponseSearchParameters(_FlightStatsFlightResponseSearchParametersRequired, _FlightStatsFlightResponseSearchParametersOptional):
    """Response model."""


class NaverSitelink(TypedDict):
    title: str
    url: str


class _NaverWebResultRequired(TypedDict):
    position: int
    title: str
    url: str


class _NaverWebResultOptional(TypedDict, total=False):
    domain: Optional[str]
    site_name: Optional[str]
    display_url: Optional[str]
    snippet: Optional[str]
    sitelinks: List["NaverSitelink"]


class NaverWebResult(_NaverWebResultRequired, _NaverWebResultOptional):
    """Response model."""


class NaverSearchResponse(TypedDict):
    """Response of `POST /v1/naver/search`."""

    search_parameters: "NaverSearchResponseSearchParameters"
    count: int
    results: List["NaverWebResult"]


class NaverSearchResponseSearchParameters(TypedDict):
    engine: str
    query: str
    page: int
    start: int
    limit: int


class _NaverNewsArticleRequired(TypedDict):
    position: int
    title: str
    url: str


class _NaverNewsArticleOptional(TypedDict, total=False):
    domain: Optional[str]
    naver_news_url: Optional[str]
    publisher: Optional[str]
    snippet: Optional[str]
    thumbnail: Optional[str]


class NaverNewsArticle(_NaverNewsArticleRequired, _NaverNewsArticleOptional):
    """Response model."""


class NaverNewsResponse(TypedDict):
    """Response of `POST /v1/naver/news`."""

    search_parameters: "NaverNewsResponseSearchParameters"
    count: int
    articles: List["NaverNewsArticle"]


class NaverNewsResponseSearchParameters(TypedDict):
    engine: str
    query: str
    sort: str
    page: int
    start: int
    limit: int


class _NaverBlogPostRequired(TypedDict):
    position: int
    title: str
    url: str


class _NaverBlogPostOptional(TypedDict, total=False):
    domain: Optional[str]
    author: Optional[str]
    snippet: Optional[str]
    thumbnail: Optional[str]


class NaverBlogPost(_NaverBlogPostRequired, _NaverBlogPostOptional):
    """Response model."""


class _ClinicalTrialsSearchResponseRequired(TypedDict):
    search_parameters: "ClinicalTrialsSearchResponseSearchParameters"
    studies: List["ClinicalTrialsSearchResponseStudiesItem"]


class _ClinicalTrialsSearchResponseOptional(TypedDict, total=False):
    total_count: Optional[int]
    next_page_token: Optional[str]
    has_more: Optional[bool]
    count: Optional[int]


class ClinicalTrialsSearchResponse(_ClinicalTrialsSearchResponseRequired, _ClinicalTrialsSearchResponseOptional):
    """Response of `POST /v1/clinicaltrials/search`."""


class ClinicalTrialsSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    condition: Optional[str]
    status: Optional[str]
    limit: Optional[int]


class _ClinicalTrialsSearchResponseStudiesItemRequired(TypedDict):
    phases: List[Optional[str]]
    conditions: List[Optional[str]]
    interventions: List["ClinicalTrialsSearchResponseStudiesItemInterventionsItem"]
    countries: List[Optional[str]]


class _ClinicalTrialsSearchResponseStudiesItemOptional(TypedDict, total=False):
    nct_id: Optional[str]
    brief_title: Optional[str]
    official_title: Optional[str]
    status: Optional[str]
    start_date: Optional[str]
    primary_completion_date: Optional[str]
    completion_date: Optional[str]
    last_update_date: Optional[str]
    sponsor: Optional[str]
    sponsor_class: Optional[str]
    study_type: Optional[str]
    enrollment_count: Optional[int]
    enrollment_type: Optional[str]
    location_count: Optional[int]
    url: Optional[str]


class ClinicalTrialsSearchResponseStudiesItem(_ClinicalTrialsSearchResponseStudiesItemRequired, _ClinicalTrialsSearchResponseStudiesItemOptional):
    """Response model."""


class ClinicalTrialsSearchResponseStudiesItemInterventionsItem(TypedDict, total=False):
    type: Optional[str]
    name: Optional[str]


class ClinicalTrialsStudyResponse(TypedDict):
    """Response of `POST /v1/clinicaltrials/study`."""

    search_parameters: "ClinicalTrialsStudyResponseSearchParameters"
    study: "ClinicalTrialsStudyResponseStudy"


class ClinicalTrialsStudyResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    nct_id: Optional[str]


class _ClinicalTrialsStudyResponseStudyRequired(TypedDict):
    phases: List[Optional[str]]
    conditions: List[Optional[str]]
    interventions: List["ClinicalTrialsStudyResponseStudyInterventionsItem"]
    countries: List[Optional[str]]


class _ClinicalTrialsStudyResponseStudyOptional(TypedDict, total=False):
    nct_id: Optional[str]
    brief_title: Optional[str]
    official_title: Optional[str]
    status: Optional[str]
    start_date: Optional[str]
    primary_completion_date: Optional[str]
    completion_date: Optional[str]
    last_update_date: Optional[str]
    sponsor: Optional[str]
    sponsor_class: Optional[str]
    study_type: Optional[str]
    enrollment_count: Optional[int]
    enrollment_type: Optional[str]
    location_count: Optional[int]
    url: Optional[str]
    brief_summary: Optional[str]
    eligibility_sex: Optional[str]
    minimum_age: Optional[str]
    maximum_age: Optional[str]


class ClinicalTrialsStudyResponseStudy(_ClinicalTrialsStudyResponseStudyRequired, _ClinicalTrialsStudyResponseStudyOptional):
    """Response model."""


class ClinicalTrialsStudyResponseStudyInterventionsItem(TypedDict, total=False):
    type: Optional[str]
    name: Optional[str]


class _CmsHospitalsSearchResponseRequired(TypedDict):
    search_parameters: "CmsHospitalsSearchResponseSearchParameters"
    hospitals: List["CmsHospitalsSearchResponseHospitalsItem"]


class _CmsHospitalsSearchResponseOptional(TypedDict, total=False):
    total_hospitals: Optional[int]
    offset: Optional[int]
    next_offset: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class CmsHospitalsSearchResponse(_CmsHospitalsSearchResponseRequired, _CmsHospitalsSearchResponseOptional):
    """Response of `POST /v1/cms_hospitals/search`."""


class CmsHospitalsSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    state: Optional[str]
    offset: Optional[int]
    limit: Optional[int]


class CmsHospitalsSearchResponseHospitalsItem(TypedDict, total=False):
    facility_id: Optional[str]
    name: Optional[str]
    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    zip_code: Optional[str]
    county: Optional[str]
    phone: Optional[str]
    hospital_type: Optional[str]
    ownership: Optional[str]
    emergency_services: Optional[bool]
    birthing_friendly: Optional[bool]
    overall_rating: Optional[int]
    mortality_better: Optional[int]
    mortality_worse: Optional[int]
    safety_better: Optional[int]
    safety_worse: Optional[int]
    readmission_better: Optional[int]
    readmission_worse: Optional[int]
    medicare_url: Optional[str]


class _CoinPaprikaTickersResponseRequired(TypedDict):
    search_parameters: "CoinPaprikaTickersResponseSearchParameters"
    tickers: List["CoinPaprikaTickersResponseTickersItem"]


class _CoinPaprikaTickersResponseOptional(TypedDict, total=False):
    count: Optional[int]


class CoinPaprikaTickersResponse(_CoinPaprikaTickersResponseRequired, _CoinPaprikaTickersResponseOptional):
    """Response of `POST /v1/coinpaprika/tickers`."""


class CoinPaprikaTickersResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    quotes: Optional[str]
    limit: Optional[int]


class CoinPaprikaTickersResponseTickersItem(TypedDict, total=False):
    id: Optional[str]
    name: Optional[str]
    symbol: Optional[str]
    rank: Optional[int]
    total_supply: Optional[int]
    max_supply: Optional[int]
    beta_value: Optional[float]
    first_data_at: Optional[str]
    last_updated: Optional[str]
    quote_currency: Optional[str]
    price: Optional[float]
    volume_24h: Optional[float]
    market_cap: Optional[float]
    percent_change_1h: Optional[float]
    percent_change_24h: Optional[float]
    percent_change_7d: Optional[float]
    percent_change_30d: Optional[float]
    ath_price: Optional[float]
    ath_date: Optional[str]
    percent_from_price_ath: Optional[float]


class _CoinPaprikaSearchResponseRequired(TypedDict):
    search_parameters: "CoinPaprikaSearchResponseSearchParameters"
    coins: List["CoinPaprikaSearchResponseCoinsItem"]
    exchanges: List["CoinPaprikaSearchResponseExchangesItem"]


class _CoinPaprikaSearchResponseOptional(TypedDict, total=False):
    count: Optional[int]


class CoinPaprikaSearchResponse(_CoinPaprikaSearchResponseRequired, _CoinPaprikaSearchResponseOptional):
    """Response of `POST /v1/coinpaprika/search`."""


class CoinPaprikaSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    limit: Optional[int]


class CoinPaprikaSearchResponseCoinsItem(TypedDict, total=False):
    id: Optional[str]
    name: Optional[str]
    symbol: Optional[str]
    rank: Optional[int]
    is_active: Optional[bool]
    type: Optional[str]


class CoinPaprikaSearchResponseExchangesItem(TypedDict, total=False):
    id: Optional[str]
    name: Optional[str]
    rank: Optional[int]


class _CrossRefSearchResponseRequired(TypedDict):
    search_parameters: "CrossRefSearchResponseSearchParameters"
    works: List["CrossRefSearchResponseWorksItem"]


class _CrossRefSearchResponseOptional(TypedDict, total=False):
    total_results: Optional[int]
    offset: Optional[int]
    next_offset: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class CrossRefSearchResponse(_CrossRefSearchResponseRequired, _CrossRefSearchResponseOptional):
    """Response of `POST /v1/crossref/search`."""


class CrossRefSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    work_type: Optional[str]
    from_year: Optional[int]
    sort: Optional[str]
    offset: Optional[int]
    limit: Optional[int]


class _CrossRefSearchResponseWorksItemRequired(TypedDict):
    authors: List[Optional[str]]
    issn: List[Optional[str]]
    isbn: List[str]
    funders: List[Optional[str]]
    license_urls: List[Optional[str]]


class _CrossRefSearchResponseWorksItemOptional(TypedDict, total=False):
    doi: Optional[str]
    title: Optional[str]
    publisher: Optional[str]
    journal: Optional[str]
    work_type: Optional[str]
    published_year: Optional[int]
    cited_by_count: Optional[int]
    references_count: Optional[int]
    url: Optional[str]


class CrossRefSearchResponseWorksItem(_CrossRefSearchResponseWorksItemRequired, _CrossRefSearchResponseWorksItemOptional):
    """Response model."""


class CrossRefDoiResponse(TypedDict):
    """Response of `POST /v1/crossref/doi`."""

    search_parameters: "CrossRefDoiResponseSearchParameters"
    work: "CrossRefDoiResponseWork"


class CrossRefDoiResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    doi: Optional[str]


class _CrossRefDoiResponseWorkRequired(TypedDict):
    authors: List[Optional[str]]
    issn: List[Optional[str]]
    isbn: List[str]
    funders: List[Optional[str]]
    license_urls: List[Optional[str]]


class _CrossRefDoiResponseWorkOptional(TypedDict, total=False):
    doi: Optional[str]
    title: Optional[str]
    publisher: Optional[str]
    journal: Optional[str]
    work_type: Optional[str]
    published_year: Optional[int]
    cited_by_count: Optional[int]
    references_count: Optional[int]
    url: Optional[str]


class CrossRefDoiResponseWork(_CrossRefDoiResponseWorkRequired, _CrossRefDoiResponseWorkOptional):
    """Response model."""


class _EspnScoreboardResponseRequired(TypedDict):
    search_parameters: "EspnScoreboardResponseSearchParameters"
    events: List["EspnScoreboardResponseEventsItem"]


class _EspnScoreboardResponseOptional(TypedDict, total=False):
    league_name: Optional[str]
    season: Optional[int]
    count: Optional[int]


class EspnScoreboardResponse(_EspnScoreboardResponseRequired, _EspnScoreboardResponseOptional):
    """Response of `POST /v1/espn/scoreboard`."""


class EspnScoreboardResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    sport: Optional[str]
    league: Optional[str]
    limit: Optional[int]


class _EspnScoreboardResponseEventsItemRequired(TypedDict):
    competitors: List["EspnScoreboardResponseEventsItemCompetitorsItem"]
    odds: "EspnScoreboardResponseEventsItemOdds"


class _EspnScoreboardResponseEventsItemOptional(TypedDict, total=False):
    event_id: Optional[str]
    name: Optional[str]
    short_name: Optional[str]
    date: Optional[str]
    status: Optional[str]
    state: Optional[str]
    completed: Optional[bool]
    venue: Optional[str]
    attendance: Optional[int]


class EspnScoreboardResponseEventsItem(_EspnScoreboardResponseEventsItemRequired, _EspnScoreboardResponseEventsItemOptional):
    """Response model."""


class _EspnScoreboardResponseEventsItemCompetitorsItemRequired(TypedDict):
    records: List[Optional[str]]
    linescores: List[str]


class _EspnScoreboardResponseEventsItemCompetitorsItemOptional(TypedDict, total=False):
    id: Optional[str]
    name: Optional[str]
    abbreviation: Optional[str]
    home_away: Optional[str]
    score: Optional[str]
    winner: Optional[bool]


class EspnScoreboardResponseEventsItemCompetitorsItem(_EspnScoreboardResponseEventsItemCompetitorsItemRequired, _EspnScoreboardResponseEventsItemCompetitorsItemOptional):
    """Response model."""


class EspnScoreboardResponseEventsItemOdds(TypedDict, total=False):
    details: Optional[str]
    over_under: Optional[float]
    provider: Optional[str]


class _EspnStandingsResponseRequired(TypedDict):
    search_parameters: "EspnStandingsResponseSearchParameters"
    groups: List["EspnStandingsResponseGroupsItem"]


class _EspnStandingsResponseOptional(TypedDict, total=False):
    league_name: Optional[str]
    count: Optional[int]


class EspnStandingsResponse(_EspnStandingsResponseRequired, _EspnStandingsResponseOptional):
    """Response of `POST /v1/espn/standings`."""


class EspnStandingsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    sport: Optional[str]
    league: Optional[str]


class _EspnStandingsResponseGroupsItemRequired(TypedDict):
    entries: List["EspnStandingsResponseGroupsItemEntriesItem"]


class _EspnStandingsResponseGroupsItemOptional(TypedDict, total=False):
    group: Optional[str]


class EspnStandingsResponseGroupsItem(_EspnStandingsResponseGroupsItemRequired, _EspnStandingsResponseGroupsItemOptional):
    """Response model."""


class EspnStandingsResponseGroupsItemEntriesItem(TypedDict, total=False):
    team_id: Optional[str]
    team_name: Optional[str]
    abbreviation: Optional[str]
    rank: Optional[str]
    wins: Optional[str]
    losses: Optional[str]
    ties: Optional[str]
    points: Optional[str]
    games_played: Optional[str]
    point_differential: Optional[str]
    record: Optional[str]


class _EspnNewsResponseRequired(TypedDict):
    search_parameters: "EspnNewsResponseSearchParameters"
    articles: List["EspnNewsResponseArticlesItem"]


class _EspnNewsResponseOptional(TypedDict, total=False):
    count: Optional[int]


class EspnNewsResponse(_EspnNewsResponseRequired, _EspnNewsResponseOptional):
    """Response of `POST /v1/espn/news`."""


class EspnNewsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    sport: Optional[str]
    league: Optional[str]
    limit: Optional[int]


class EspnNewsResponseArticlesItem(TypedDict, total=False):
    id: Optional[str]
    headline: Optional[str]
    description: Optional[str]
    published: Optional[str]
    last_modified: Optional[str]
    byline: Optional[str]
    image_url: Optional[str]
    url: Optional[str]


class _FdicInstitutionsResponseRequired(TypedDict):
    search_parameters: "FdicInstitutionsResponseSearchParameters"
    institutions: List["FdicInstitutionsResponseInstitutionsItem"]


class _FdicInstitutionsResponseOptional(TypedDict, total=False):
    total_institutions: Optional[int]
    offset: Optional[int]
    next_offset: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class FdicInstitutionsResponse(_FdicInstitutionsResponseRequired, _FdicInstitutionsResponseOptional):
    """Response of `POST /v1/fdic/institutions`."""


class FdicInstitutionsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    state: Optional[str]
    active_only: Optional[bool]
    offset: Optional[int]
    limit: Optional[int]


class FdicInstitutionsResponseInstitutionsItem(TypedDict, total=False):
    cert: Optional[int]
    name: Optional[str]
    city: Optional[str]
    state: Optional[str]
    state_name: Optional[str]
    zip: Optional[str]
    active: Optional[bool]
    assets_thousands_usd: Optional[int]
    deposits_thousands_usd: Optional[int]
    net_income_thousands_usd: Optional[int]
    roa: Optional[float]
    roe: Optional[float]
    domestic_offices: Optional[int]
    charter_class: Optional[str]
    regulator: Optional[str]
    website: Optional[str]
    established_date: Optional[str]
    updated_date: Optional[str]
    fdic_url: Optional[str]


class _FirefoxAddonsSearchResponseRequired(TypedDict):
    search_parameters: "FirefoxAddonsSearchResponseSearchParameters"
    addons: List["FirefoxAddonsSearchResponseAddonsItem"]


class _FirefoxAddonsSearchResponseOptional(TypedDict, total=False):
    total_results: Optional[int]
    total_pages: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class FirefoxAddonsSearchResponse(_FirefoxAddonsSearchResponseRequired, _FirefoxAddonsSearchResponseOptional):
    """Response of `POST /v1/firefox_addons/search`."""


class FirefoxAddonsSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    addon_type: Optional[str]
    sort: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _FirefoxAddonsSearchResponseAddonsItemRequired(TypedDict):
    authors: List["FirefoxAddonsSearchResponseAddonsItemAuthorsItem"]
    categories: List[Optional[str]]


class _FirefoxAddonsSearchResponseAddonsItemOptional(TypedDict, total=False):
    addon_id: Optional[int]
    slug: Optional[str]
    name: Optional[str]
    summary: Optional[str]
    addon_type: Optional[str]
    version: Optional[str]
    average_daily_users: Optional[int]
    weekly_downloads: Optional[int]
    rating_average: Optional[float]
    rating_count: Optional[int]
    homepage_url: Optional[str]
    support_url: Optional[str]
    is_recommended: Optional[bool]
    created_at: Optional[str]
    last_updated: Optional[str]
    url: Optional[str]


class FirefoxAddonsSearchResponseAddonsItem(_FirefoxAddonsSearchResponseAddonsItemRequired, _FirefoxAddonsSearchResponseAddonsItemOptional):
    """Response model."""


class FirefoxAddonsSearchResponseAddonsItemAuthorsItem(TypedDict, total=False):
    name: Optional[str]
    username: Optional[str]
    url: Optional[str]


class _FotocasaSearchResponseRequired(TypedDict):
    search_parameters: "FotocasaSearchResponseSearchParameters"
    properties: List["FotocasaSearchResponsePropertiesItem"]


class _FotocasaSearchResponseOptional(TypedDict, total=False):
    total_results: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class FotocasaSearchResponse(_FotocasaSearchResponseRequired, _FotocasaSearchResponseOptional):
    """Response of `POST /v1/fotocasa/search`."""


class FotocasaSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    location: Optional[str]
    operation: Optional[str]
    property_type: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _FotocasaSearchResponsePropertiesItemRequired(TypedDict):
    photos: List[Optional[str]]


class _FotocasaSearchResponsePropertiesItemOptional(TypedDict, total=False):
    property_id: Optional[int]
    price_eur: Optional[int]
    surface_sqm: Optional[int]
    rooms: Optional[int]
    bathrooms: Optional[int]
    floor: Optional[int]
    has_elevator: Optional[bool]
    has_air_conditioner: Optional[bool]
    province: Optional[str]
    city: Optional[str]
    district: Optional[str]
    neighborhood: Optional[str]
    zip_code: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]
    agency_name: Optional[str]
    agency_phone: Optional[str]
    is_new_construction: Optional[bool]
    published_at: Optional[str]
    description: Optional[str]
    url: Optional[str]


class FotocasaSearchResponsePropertiesItem(_FotocasaSearchResponsePropertiesItemRequired, _FotocasaSearchResponsePropertiesItemOptional):
    """Response model."""


class _GeckoTerminalTrendingResponseRequired(TypedDict):
    search_parameters: "GeckoTerminalTrendingResponseSearchParameters"
    pools: List["GeckoTerminalTrendingResponsePoolsItem"]


class _GeckoTerminalTrendingResponseOptional(TypedDict, total=False):
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class GeckoTerminalTrendingResponse(_GeckoTerminalTrendingResponseRequired, _GeckoTerminalTrendingResponseOptional):
    """Response of `POST /v1/geckoterminal/trending`."""


class GeckoTerminalTrendingResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    network: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class GeckoTerminalTrendingResponsePoolsItem(TypedDict, total=False):
    pool_id: Optional[str]
    network: Optional[str]
    dex: Optional[str]
    address: Optional[str]
    name: Optional[str]
    base_token_id: Optional[str]
    quote_token_id: Optional[str]
    base_token_price_usd: Optional[float]
    quote_token_price_usd: Optional[float]
    fdv_usd: Optional[float]
    market_cap_usd: Optional[float]
    reserve_usd: Optional[float]
    volume_24h_usd: Optional[float]
    volume_1h_usd: Optional[float]
    price_change_1h_pct: Optional[float]
    price_change_6h_pct: Optional[float]
    price_change_24h_pct: Optional[float]
    txns_24h_buys: Optional[int]
    txns_24h_sells: Optional[int]
    pool_created_at: Optional[str]
    url: Optional[str]


class _GeckoTerminalSearchResponseRequired(TypedDict):
    search_parameters: "GeckoTerminalSearchResponseSearchParameters"
    pools: List["GeckoTerminalSearchResponsePoolsItem"]


class _GeckoTerminalSearchResponseOptional(TypedDict, total=False):
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class GeckoTerminalSearchResponse(_GeckoTerminalSearchResponseRequired, _GeckoTerminalSearchResponseOptional):
    """Response of `POST /v1/geckoterminal/search`."""


class GeckoTerminalSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    network: Optional[str]
    query: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class GeckoTerminalSearchResponsePoolsItem(TypedDict, total=False):
    pool_id: Optional[str]
    network: Optional[str]
    dex: Optional[str]
    address: Optional[str]
    name: Optional[str]
    base_token_id: Optional[str]
    quote_token_id: Optional[str]
    base_token_price_usd: Optional[float]
    quote_token_price_usd: Optional[float]
    fdv_usd: Optional[float]
    market_cap_usd: Optional[float]
    reserve_usd: Optional[float]
    volume_24h_usd: Optional[float]
    volume_1h_usd: Optional[float]
    price_change_1h_pct: Optional[float]
    price_change_6h_pct: Optional[float]
    price_change_24h_pct: Optional[float]
    txns_24h_buys: Optional[int]
    txns_24h_sells: Optional[int]
    pool_created_at: Optional[str]
    url: Optional[str]


class _HimalayasJobsResponseRequired(TypedDict):
    search_parameters: "HimalayasJobsResponseSearchParameters"
    jobs: List["HimalayasJobsResponseJobsItem"]


class _HimalayasJobsResponseOptional(TypedDict, total=False):
    total_jobs: Optional[int]
    offset: Optional[int]
    next_offset: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class HimalayasJobsResponse(_HimalayasJobsResponseRequired, _HimalayasJobsResponseOptional):
    """Response of `POST /v1/himalayas/jobs`."""


class HimalayasJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    offset: Optional[int]
    limit: Optional[int]


class _HimalayasJobsResponseJobsItemRequired(TypedDict):
    seniority: List[Optional[str]]
    categories: List[Optional[str]]
    parent_categories: List[Optional[str]]
    location_restrictions: List[Optional[str]]
    timezone_restrictions: List[Optional[int]]


class _HimalayasJobsResponseJobsItemOptional(TypedDict, total=False):
    guid: Optional[str]
    title: Optional[str]
    company_name: Optional[str]
    company_slug: Optional[str]
    company_logo: Optional[str]
    employment_type: Optional[str]
    salary_min: Optional[int]
    salary_max: Optional[int]
    salary_currency: Optional[str]
    salary_period: Optional[str]
    published_at: Optional[str]
    expires_at: Optional[str]
    excerpt: Optional[str]
    url: Optional[str]


class HimalayasJobsResponseJobsItem(_HimalayasJobsResponseJobsItemRequired, _HimalayasJobsResponseJobsItemOptional):
    """Response model."""


class _HiringCafeJobsResponseRequired(TypedDict):
    search_parameters: "HiringCafeJobsResponseSearchParameters"
    jobs: List["HiringCafeJobsResponseJobsItem"]


class _HiringCafeJobsResponseOptional(TypedDict, total=False):
    source_url: Optional[str]
    total_jobs: Optional[int]
    total_companies: Optional[int]
    count: Optional[int]


class HiringCafeJobsResponse(_HiringCafeJobsResponseRequired, _HiringCafeJobsResponseOptional):
    """Response of `POST /v1/hiring_cafe/jobs`."""


class HiringCafeJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    limit: Optional[int]


class _HiringCafeJobsResponseJobsItemRequired(TypedDict):
    commitment: List[Optional[str]]
    company_industries: List[Optional[str]]
    company_investors: List[Optional[str]]


class _HiringCafeJobsResponseJobsItemOptional(TypedDict, total=False):
    job_id: Optional[str]
    title: Optional[str]
    ats_source: Optional[str]
    apply_host: Optional[str]
    apply_url: Optional[str]
    location: Optional[str]
    workplace_type: Optional[str]
    seniority_level: Optional[str]
    salary_min_yearly: Optional[int]
    salary_max_yearly: Optional[int]
    salary_currency: Optional[str]
    published_at: Optional[str]
    company_name: Optional[str]
    company_website: Optional[str]
    company_tagline: Optional[str]
    company_hq_country: Optional[str]
    company_employees: Optional[int]
    company_year_founded: Optional[int]
    company_latest_funding: Optional[str]
    company_latest_funding_type: Optional[str]


class HiringCafeJobsResponseJobsItem(_HiringCafeJobsResponseJobsItemRequired, _HiringCafeJobsResponseJobsItemOptional):
    """Response model."""


class _HuggingFaceModelsResponseRequired(TypedDict):
    search_parameters: "HuggingFaceModelsResponseSearchParameters"
    models: List["HuggingFaceModelsResponseModelsItem"]


class _HuggingFaceModelsResponseOptional(TypedDict, total=False):
    count: Optional[int]


class HuggingFaceModelsResponse(_HuggingFaceModelsResponseRequired, _HuggingFaceModelsResponseOptional):
    """Response of `POST /v1/huggingface/models`."""


class HuggingFaceModelsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    pipeline_tag: Optional[str]
    sort: Optional[str]
    limit: Optional[int]


class _HuggingFaceModelsResponseModelsItemRequired(TypedDict):
    tags: List[Optional[str]]


class _HuggingFaceModelsResponseModelsItemOptional(TypedDict, total=False):
    model_id: Optional[str]
    author: Optional[str]
    pipeline_tag: Optional[str]
    library_name: Optional[str]
    downloads: Optional[int]
    likes: Optional[int]
    trending_score: Optional[int]
    private: Optional[bool]
    gated: Optional[str]
    created_at: Optional[str]
    url: Optional[str]


class HuggingFaceModelsResponseModelsItem(_HuggingFaceModelsResponseModelsItemRequired, _HuggingFaceModelsResponseModelsItemOptional):
    """Response model."""


class _HuggingFaceDatasetsResponseRequired(TypedDict):
    search_parameters: "HuggingFaceDatasetsResponseSearchParameters"
    datasets: List["HuggingFaceDatasetsResponseDatasetsItem"]


class _HuggingFaceDatasetsResponseOptional(TypedDict, total=False):
    count: Optional[int]


class HuggingFaceDatasetsResponse(_HuggingFaceDatasetsResponseRequired, _HuggingFaceDatasetsResponseOptional):
    """Response of `POST /v1/huggingface/datasets`."""


class HuggingFaceDatasetsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    sort: Optional[str]
    limit: Optional[int]


class _HuggingFaceDatasetsResponseDatasetsItemRequired(TypedDict):
    tags: List[Optional[str]]


class _HuggingFaceDatasetsResponseDatasetsItemOptional(TypedDict, total=False):
    dataset_id: Optional[str]
    author: Optional[str]
    downloads: Optional[int]
    likes: Optional[int]
    trending_score: Optional[int]
    private: Optional[bool]
    gated: Optional[bool]
    created_at: Optional[str]
    last_modified: Optional[str]
    url: Optional[str]


class HuggingFaceDatasetsResponseDatasetsItem(_HuggingFaceDatasetsResponseDatasetsItemRequired, _HuggingFaceDatasetsResponseDatasetsItemOptional):
    """Response model."""


class _JobicyJobsResponseRequired(TypedDict):
    search_parameters: "JobicyJobsResponseSearchParameters"
    jobs: List["JobicyJobsResponseJobsItem"]


class _JobicyJobsResponseOptional(TypedDict, total=False):
    total_jobs: Optional[int]
    count: Optional[int]


class JobicyJobsResponse(_JobicyJobsResponseRequired, _JobicyJobsResponseOptional):
    """Response of `POST /v1/jobicy/jobs`."""


class JobicyJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    tag: Optional[str]
    geo: Optional[str]
    limit: Optional[int]


class _JobicyJobsResponseJobsItemRequired(TypedDict):
    industry: List[Optional[str]]
    job_type: List[Optional[str]]


class _JobicyJobsResponseJobsItemOptional(TypedDict, total=False):
    job_id: Optional[int]
    title: Optional[str]
    company_name: Optional[str]
    company_logo: Optional[str]
    geo: Optional[str]
    level: Optional[str]
    salary_min: Optional[int]
    salary_max: Optional[int]
    salary_currency: Optional[str]
    salary_period: Optional[str]
    published_at: Optional[str]
    expires_at: Optional[str]
    excerpt: Optional[str]
    url: Optional[str]


class JobicyJobsResponseJobsItem(_JobicyJobsResponseJobsItemRequired, _JobicyJobsResponseJobsItemOptional):
    """Response model."""


class _KickstarterSearchResponseRequired(TypedDict):
    search_parameters: "KickstarterSearchResponseSearchParameters"
    projects: List["KickstarterSearchResponseProjectsItem"]


class _KickstarterSearchResponseOptional(TypedDict, total=False):
    total_hits: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class KickstarterSearchResponse(_KickstarterSearchResponseRequired, _KickstarterSearchResponseOptional):
    """Response of `POST /v1/kickstarter/search`."""


class KickstarterSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    sort: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class KickstarterSearchResponseProjectsItem(TypedDict, total=False):
    project_id: Optional[int]
    name: Optional[str]
    blurb: Optional[str]
    state: Optional[str]
    goal: Optional[float]
    pledged: Optional[float]
    currency: Optional[str]
    usd_pledged: Optional[float]
    percent_funded: Optional[float]
    backers_count: Optional[int]
    staff_pick: Optional[bool]
    spotlight: Optional[bool]
    category: Optional[str]
    parent_category: Optional[str]
    creator_name: Optional[str]
    location: Optional[str]
    country: Optional[str]
    launched_at: Optional[str]
    deadline: Optional[str]
    image_url: Optional[str]
    url: Optional[str]


class _KleinanzeigenSearchResponseRequired(TypedDict):
    search_parameters: "KleinanzeigenSearchResponseSearchParameters"
    ads: List["KleinanzeigenSearchResponseAdsItem"]


class _KleinanzeigenSearchResponseOptional(TypedDict, total=False):
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class KleinanzeigenSearchResponse(_KleinanzeigenSearchResponseRequired, _KleinanzeigenSearchResponseOptional):
    """Response of `POST /v1/kleinanzeigen/search`."""


class KleinanzeigenSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    min_price: Optional[int]
    max_price: Optional[int]
    page: Optional[int]
    limit: Optional[int]


class KleinanzeigenSearchResponseAdsItem(TypedDict, total=False):
    ad_id: Optional[str]
    title: Optional[str]
    price_eur: Optional[float]
    price_text: Optional[str]
    negotiable: Optional[bool]
    shipping_available: Optional[bool]
    postal_code: Optional[str]
    city: Optional[str]
    location: Optional[str]
    posted_at: Optional[str]
    description: Optional[str]
    image_url: Optional[str]
    url: Optional[str]


class _NaukriGulfJobsResponseRequired(TypedDict):
    search_parameters: "NaukriGulfJobsResponseSearchParameters"
    jobs: List["NaukriGulfJobsResponseJobsItem"]


class _NaukriGulfJobsResponseOptional(TypedDict, total=False):
    total_jobs: Optional[int]
    offset: Optional[int]
    next_offset: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class NaukriGulfJobsResponse(_NaukriGulfJobsResponseRequired, _NaukriGulfJobsResponseOptional):
    """Response of `POST /v1/naukrigulf/jobs`."""


class NaukriGulfJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    keywords: Optional[str]
    location: Optional[str]
    offset: Optional[int]
    limit: Optional[int]


class NaukriGulfJobsResponseJobsItem(TypedDict, total=False):
    job_id: Optional[str]
    title: Optional[str]
    company_name: Optional[str]
    company_id: Optional[str]
    company_logo: Optional[str]
    location: Optional[str]
    experience_min_years: Optional[int]
    experience_max_years: Optional[int]
    vacancies: Optional[int]
    is_top_employer: Optional[bool]
    is_featured_employer: Optional[bool]
    is_premium: Optional[bool]
    description_snippet: Optional[str]
    keywords: Optional[str]
    posted_at: Optional[str]
    url: Optional[str]


class _NorthDataSearchResponseRequired(TypedDict):
    search_parameters: "NorthDataSearchResponseSearchParameters"
    companies: List["NorthDataSearchResponseCompaniesItem"]


class _NorthDataSearchResponseOptional(TypedDict, total=False):
    count: Optional[int]


class NorthDataSearchResponse(_NorthDataSearchResponseRequired, _NorthDataSearchResponseOptional):
    """Response of `POST /v1/northdata/search`."""


class NorthDataSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    limit: Optional[int]


class NorthDataSearchResponseCompaniesItem(TypedDict, total=False):
    name: Optional[str]
    display_title: Optional[str]
    location: Optional[str]
    register_id: Optional[str]
    url: Optional[str]


class _OpenFoodFactsSearchResponseRequired(TypedDict):
    search_parameters: "OpenFoodFactsSearchResponseSearchParameters"
    products: List["OpenFoodFactsSearchResponseProductsItem"]


class _OpenFoodFactsSearchResponseOptional(TypedDict, total=False):
    total_results: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class OpenFoodFactsSearchResponse(_OpenFoodFactsSearchResponseRequired, _OpenFoodFactsSearchResponseOptional):
    """Response of `POST /v1/openfoodfacts/search`."""


class OpenFoodFactsSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _OpenFoodFactsSearchResponseProductsItemRequired(TypedDict):
    categories: List[Optional[str]]
    allergens: List[Optional[str]]
    nutrition_per_100g: "OpenFoodFactsSearchResponseProductsItemNutritionPer100g"


class _OpenFoodFactsSearchResponseProductsItemOptional(TypedDict, total=False):
    barcode: Optional[str]
    name: Optional[str]
    brands: Optional[str]
    quantity: Optional[str]
    countries: Optional[str]
    stores: Optional[str]
    packaging: Optional[str]
    nutriscore_grade: Optional[str]
    nova_group: Optional[int]
    ecoscore_grade: Optional[str]
    ingredients_text: Optional[str]
    image_url: Optional[str]
    url: Optional[str]


class OpenFoodFactsSearchResponseProductsItem(_OpenFoodFactsSearchResponseProductsItemRequired, _OpenFoodFactsSearchResponseProductsItemOptional):
    """Response model."""


class OpenFoodFactsSearchResponseProductsItemNutritionPer100g(TypedDict, total=False):
    energy_kcal: Optional[float]
    fat_g: Optional[float]
    saturated_fat_g: Optional[float]
    carbohydrates_g: Optional[float]
    sugars_g: Optional[float]
    fiber_g: Optional[float]
    proteins_g: Optional[float]
    salt_g: Optional[float]


class OpenFoodFactsProductResponse(TypedDict):
    """Response of `POST /v1/openfoodfacts/product`."""

    search_parameters: "OpenFoodFactsProductResponseSearchParameters"
    product: "OpenFoodFactsProductResponseProduct"


class OpenFoodFactsProductResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    barcode: Optional[str]


class _OpenFoodFactsProductResponseProductRequired(TypedDict):
    categories: List[Optional[str]]
    allergens: List[Optional[str]]
    nutrition_per_100g: "OpenFoodFactsProductResponseProductNutritionPer100g"


class _OpenFoodFactsProductResponseProductOptional(TypedDict, total=False):
    barcode: Optional[str]
    name: Optional[str]
    brands: Optional[str]
    quantity: Optional[str]
    countries: Optional[str]
    stores: Optional[str]
    packaging: Optional[str]
    nutriscore_grade: Optional[str]
    nova_group: Optional[int]
    ecoscore_grade: Optional[str]
    ingredients_text: Optional[str]
    image_url: Optional[str]
    url: Optional[str]


class OpenFoodFactsProductResponseProduct(_OpenFoodFactsProductResponseProductRequired, _OpenFoodFactsProductResponseProductOptional):
    """Response model."""


class OpenFoodFactsProductResponseProductNutritionPer100g(TypedDict, total=False):
    energy_kcal: Optional[float]
    fat_g: Optional[float]
    saturated_fat_g: Optional[float]
    carbohydrates_g: Optional[float]
    sugars_g: Optional[float]
    fiber_g: Optional[float]
    proteins_g: Optional[float]
    salt_g: Optional[float]


class _OtodomSearchResponseRequired(TypedDict):
    search_parameters: "OtodomSearchResponseSearchParameters"
    listings: List["OtodomSearchResponseListingsItem"]


class _OtodomSearchResponseOptional(TypedDict, total=False):
    source_url: Optional[str]
    total_items: Optional[int]
    total_pages: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class OtodomSearchResponse(_OtodomSearchResponseRequired, _OtodomSearchResponseOptional):
    """Response of `POST /v1/otodom/search`."""


class OtodomSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    transaction: Optional[str]
    property_type: Optional[str]
    location: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _OtodomSearchResponseListingsItemRequired(TypedDict):
    images: List[Optional[str]]


class _OtodomSearchResponseListingsItemOptional(TypedDict, total=False):
    listing_id: Optional[int]
    title: Optional[str]
    estate: Optional[str]
    transaction: Optional[str]
    price: Optional[int]
    currency: Optional[str]
    price_per_sqm: Optional[float]
    area_sqm: Optional[float]
    rooms: Optional[str]
    floor: Optional[str]
    street: Optional[str]
    district: Optional[str]
    city: Optional[str]
    voivodeship: Optional[str]
    agency_name: Optional[str]
    is_private_owner: Optional[bool]
    is_promoted: Optional[bool]
    date_created: Optional[str]
    url: Optional[str]


class OtodomSearchResponseListingsItem(_OtodomSearchResponseListingsItemRequired, _OtodomSearchResponseListingsItemOptional):
    """Response model."""


class _ReedJobsResponseRequired(TypedDict):
    search_parameters: "ReedJobsResponseSearchParameters"
    jobs: List["ReedJobsResponseJobsItem"]


class _ReedJobsResponseOptional(TypedDict, total=False):
    source_url: Optional[str]
    total_jobs: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class ReedJobsResponse(_ReedJobsResponseRequired, _ReedJobsResponseOptional):
    """Response of `POST /v1/reed/jobs`."""


class ReedJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    location: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class ReedJobsResponseJobsItem(TypedDict, total=False):
    job_id: Optional[int]
    title: Optional[str]
    employer_name: Optional[str]
    employer_id: Optional[int]
    location: Optional[str]
    county: Optional[str]
    salary_description: Optional[str]
    salary_from: Optional[int]
    salary_to: Optional[int]
    full_time: Optional[bool]
    part_time: Optional[bool]
    working_option: Optional[str]
    easy_apply: Optional[bool]
    uk_only: Optional[bool]
    date_created: Optional[str]
    date_updated: Optional[str]
    expiry_date: Optional[str]
    snippet: Optional[str]
    url: Optional[str]


class ReedJobResponse(TypedDict):
    """Response of `POST /v1/reed/job`."""

    search_parameters: "ReedJobResponseSearchParameters"
    job: "ReedJobResponseJob"


class ReedJobResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    job_id: Optional[str]


class _ReedJobResponseJobRequired(TypedDict):
    breadcrumbs: List[Optional[str]]


class _ReedJobResponseJobOptional(TypedDict, total=False):
    job_id: Optional[int]
    title: Optional[str]
    employer_name: Optional[str]
    employer_id: Optional[int]
    location: Optional[str]
    region: Optional[str]
    county: Optional[str]
    postcode: Optional[str]
    country: Optional[str]
    remote: Optional[bool]
    working_option: Optional[str]
    salary_display: Optional[str]
    salary_from: Optional[int]
    salary_to: Optional[int]
    salary_from_per_annum: Optional[int]
    salary_to_per_annum: Optional[int]
    contract_type: Optional[str]
    full_time: Optional[bool]
    part_time: Optional[bool]
    permanent: Optional[bool]
    contract: Optional[bool]
    temp: Optional[bool]
    easy_apply: Optional[bool]
    sponsorship_requirement: Optional[str]
    sector: Optional[str]
    parent_sector: Optional[str]
    created_date: Optional[str]
    updated_date: Optional[str]
    expiry_date: Optional[str]
    is_live: Optional[bool]
    description: Optional[str]
    url: Optional[str]


class ReedJobResponseJob(_ReedJobResponseJobRequired, _ReedJobResponseJobOptional):
    """Response model."""


class _RemoteOkJobsResponseRequired(TypedDict):
    search_parameters: "RemoteOkJobsResponseSearchParameters"
    jobs: List["RemoteOkJobsResponseJobsItem"]


class _RemoteOkJobsResponseOptional(TypedDict, total=False):
    total_matched: Optional[int]
    count: Optional[int]


class RemoteOkJobsResponse(_RemoteOkJobsResponseRequired, _RemoteOkJobsResponseOptional):
    """Response of `POST /v1/remoteok/jobs`."""


class RemoteOkJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    limit: Optional[int]


class _RemoteOkJobsResponseJobsItemRequired(TypedDict):
    tags: List[Optional[str]]


class _RemoteOkJobsResponseJobsItemOptional(TypedDict, total=False):
    job_id: Optional[str]
    title: Optional[str]
    company_name: Optional[str]
    company_logo: Optional[str]
    location: Optional[str]
    salary_min: Optional[int]
    salary_max: Optional[int]
    verified: Optional[bool]
    posted_at: Optional[str]
    url: Optional[str]
    apply_url: Optional[str]
    description_snippet: Optional[str]


class RemoteOkJobsResponseJobsItem(_RemoteOkJobsResponseJobsItemRequired, _RemoteOkJobsResponseJobsItemOptional):
    """Response model."""


class _SubitoSearchResponseRequired(TypedDict):
    search_parameters: "SubitoSearchResponseSearchParameters"
    ads: List["SubitoSearchResponseAdsItem"]


class _SubitoSearchResponseOptional(TypedDict, total=False):
    total_results: Optional[int]
    offset: Optional[int]
    next_offset: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class SubitoSearchResponse(_SubitoSearchResponseRequired, _SubitoSearchResponseOptional):
    """Response of `POST /v1/subito/search`."""


class SubitoSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    category: Optional[str]
    ad_type: Optional[str]
    offset: Optional[int]
    limit: Optional[int]


class _SubitoSearchResponseAdsItemRequired(TypedDict):
    images: List[Optional[str]]


class _SubitoSearchResponseAdsItemOptional(TypedDict, total=False):
    ad_id: Optional[str]
    title: Optional[str]
    price_eur: Optional[float]
    category: Optional[str]
    category_id: Optional[str]
    condition: Optional[str]
    shippable: Optional[bool]
    region: Optional[str]
    province: Optional[str]
    town: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]
    seller_name: Optional[str]
    is_company: Optional[bool]
    published_at: Optional[str]
    description: Optional[str]
    url: Optional[str]


class SubitoSearchResponseAdsItem(_SubitoSearchResponseAdsItemRequired, _SubitoSearchResponseAdsItemOptional):
    """Response model."""


class _TransfermarktSearchResponseRequired(TypedDict):
    search_parameters: "TransfermarktSearchResponseSearchParameters"
    players: List["TransfermarktSearchResponsePlayersItem"]


class _TransfermarktSearchResponseOptional(TypedDict, total=False):
    total_hits: Optional[int]
    count: Optional[int]


class TransfermarktSearchResponse(_TransfermarktSearchResponseRequired, _TransfermarktSearchResponseOptional):
    """Response of `POST /v1/transfermarkt/search`."""


class TransfermarktSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    limit: Optional[int]


class _TransfermarktSearchResponsePlayersItemRequired(TypedDict):
    nationalities: List[Optional[str]]


class _TransfermarktSearchResponsePlayersItemOptional(TypedDict, total=False):
    player_id: Optional[str]
    name: Optional[str]
    position: Optional[str]
    club: Optional[str]
    club_id: Optional[str]
    age: Optional[int]
    market_value: Optional[str]
    agent: Optional[str]
    portrait_url: Optional[str]
    url: Optional[str]


class TransfermarktSearchResponsePlayersItem(_TransfermarktSearchResponsePlayersItemRequired, _TransfermarktSearchResponsePlayersItemOptional):
    """Response model."""


class TransfermarktPlayerResponse(TypedDict):
    """Response of `POST /v1/transfermarkt/player`."""

    search_parameters: "TransfermarktPlayerResponseSearchParameters"
    player: "TransfermarktPlayerResponsePlayer"


class TransfermarktPlayerResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    player_id: Optional[str]


class _TransfermarktPlayerResponsePlayerRequired(TypedDict):
    citizenship: List[Optional[str]]


class _TransfermarktPlayerResponsePlayerOptional(TypedDict, total=False):
    player_id: Optional[str]
    name: Optional[str]
    full_name: Optional[str]
    shirt_number: Optional[str]
    market_value: Optional[str]
    date_of_birth_age: Optional[str]
    age: Optional[int]
    place_of_birth: Optional[str]
    height: Optional[str]
    position: Optional[str]
    foot: Optional[str]
    agent: Optional[str]
    current_club: Optional[str]
    joined: Optional[str]
    contract_expires: Optional[str]
    outfitter: Optional[str]
    portrait_url: Optional[str]
    url: Optional[str]


class TransfermarktPlayerResponsePlayer(_TransfermarktPlayerResponsePlayerRequired, _TransfermarktPlayerResponsePlayerOptional):
    """Response model."""


class _UsCongressDisclosuresResponseRequired(TypedDict):
    search_parameters: "UsCongressDisclosuresResponseSearchParameters"
    disclosures: List["UsCongressDisclosuresResponseDisclosuresItem"]


class _UsCongressDisclosuresResponseOptional(TypedDict, total=False):
    total_matched: Optional[int]
    count: Optional[int]


class UsCongressDisclosuresResponse(_UsCongressDisclosuresResponseRequired, _UsCongressDisclosuresResponseOptional):
    """Response of `POST /v1/us_congress/disclosures`."""


class UsCongressDisclosuresResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    year: Optional[int]
    state: Optional[str]
    filing_type: Optional[str]
    limit: Optional[int]


class UsCongressDisclosuresResponseDisclosuresItem(TypedDict, total=False):
    doc_id: Optional[str]
    member_name: Optional[str]
    prefix: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    filing_type: Optional[str]
    filing_type_label: Optional[str]
    state: Optional[str]
    district: Optional[str]
    state_district: Optional[str]
    year: Optional[int]
    filing_date: Optional[str]
    pdf_url: Optional[str]


class _WellfoundJobsResponseRequired(TypedDict):
    search_parameters: "WellfoundJobsResponseSearchParameters"
    jobs: List["WellfoundJobsResponseJobsItem"]


class _WellfoundJobsResponseOptional(TypedDict, total=False):
    source_url: Optional[str]
    total_jobs: Optional[int]
    total_startups: Optional[int]
    page: Optional[int]
    page_count: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class WellfoundJobsResponse(_WellfoundJobsResponseRequired, _WellfoundJobsResponseOptional):
    """Response of `POST /v1/wellfound/jobs`."""


class WellfoundJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    role: Optional[str]
    location: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _WellfoundJobsResponseJobsItemRequired(TypedDict):
    locations: List[Optional[str]]
    accepted_remote_locations: List[str]
    company_badges: List[Optional[str]]


class _WellfoundJobsResponseJobsItemOptional(TypedDict, total=False):
    job_id: Optional[str]
    title: Optional[str]
    primary_role: Optional[str]
    compensation: Optional[str]
    job_type: Optional[str]
    remote: Optional[bool]
    remote_kind: Optional[str]
    years_experience_min: Optional[int]
    years_experience_max: Optional[int]
    ats_source: Optional[str]
    posted_at: Optional[str]
    url: Optional[str]
    company_id: Optional[str]
    company_name: Optional[str]
    company_slug: Optional[str]
    company_url: Optional[str]
    company_size: Optional[str]
    company_high_concept: Optional[str]
    company_logo_url: Optional[str]


class WellfoundJobsResponseJobsItem(_WellfoundJobsResponseJobsItemRequired, _WellfoundJobsResponseJobsItemOptional):
    """Response model."""


class _WordPressPluginsResponseRequired(TypedDict):
    search_parameters: "WordPressPluginsResponseSearchParameters"
    plugins: List["WordPressPluginsResponsePluginsItem"]


class _WordPressPluginsResponseOptional(TypedDict, total=False):
    total_results: Optional[int]
    total_pages: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class WordPressPluginsResponse(_WordPressPluginsResponseRequired, _WordPressPluginsResponseOptional):
    """Response of `POST /v1/wordpress/plugins`."""


class WordPressPluginsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _WordPressPluginsResponsePluginsItemRequired(TypedDict):
    tags: List[Optional[str]]


class _WordPressPluginsResponsePluginsItemOptional(TypedDict, total=False):
    slug: Optional[str]
    name: Optional[str]
    version: Optional[str]
    author: Optional[str]
    author_profile: Optional[str]
    homepage: Optional[str]
    active_installs: Optional[int]
    downloaded: Optional[int]
    rating_percent: Optional[int]
    rating_stars: Optional[float]
    num_ratings: Optional[int]
    support_threads: Optional[int]
    support_threads_resolved: Optional[int]
    requires_wp: Optional[str]
    tested_wp: Optional[str]
    requires_php: Optional[str]
    added: Optional[str]
    last_updated: Optional[str]
    short_description: Optional[str]
    download_link: Optional[str]
    url: Optional[str]


class WordPressPluginsResponsePluginsItem(_WordPressPluginsResponsePluginsItemRequired, _WordPressPluginsResponsePluginsItemOptional):
    """Response model."""


class _WttjJobsResponseRequired(TypedDict):
    search_parameters: "WttjJobsResponseSearchParameters"
    jobs: List["WttjJobsResponseJobsItem"]


class _WttjJobsResponseOptional(TypedDict, total=False):
    total_jobs: Optional[int]
    total_pages: Optional[int]
    page: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class WttjJobsResponse(_WttjJobsResponseRequired, _WttjJobsResponseOptional):
    """Response of `POST /v1/wttj/jobs`."""


class WttjJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    country_code: Optional[str]
    language: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _WttjJobsResponseJobsItemRequired(TypedDict):
    offices: List["WttjJobsResponseJobsItemOfficesItem"]
    sectors: List[Optional[str]]


class _WttjJobsResponseJobsItemOptional(TypedDict, total=False):
    job_id: Optional[str]
    title: Optional[str]
    slug: Optional[str]
    company_name: Optional[str]
    company_slug: Optional[str]
    company_employees: Optional[int]
    company_creation_year: Optional[int]
    company_summary: Optional[str]
    company_logo: Optional[str]
    contract_type: Optional[str]
    remote: Optional[str]
    salary_min: Optional[int]
    salary_max: Optional[int]
    salary_currency: Optional[str]
    salary_period: Optional[str]
    experience_min_years: Optional[float]
    education_level: Optional[str]
    language: Optional[str]
    summary: Optional[str]
    published_at: Optional[str]
    url: Optional[str]


class WttjJobsResponseJobsItem(_WttjJobsResponseJobsItemRequired, _WttjJobsResponseJobsItemOptional):
    """Response model."""


class WttjJobsResponseJobsItemOfficesItem(TypedDict, total=False):
    city: Optional[str]
    state: Optional[str]
    country: Optional[str]
    country_code: Optional[str]


class _XingJobsResponseRequired(TypedDict):
    search_parameters: "XingJobsResponseSearchParameters"
    jobs: List["XingJobsResponseJobsItem"]


class _XingJobsResponseOptional(TypedDict, total=False):
    source_url: Optional[str]
    page: Optional[int]
    count: Optional[int]


class XingJobsResponse(_XingJobsResponseRequired, _XingJobsResponseOptional):
    """Response of `POST /v1/xing/jobs`."""


class XingJobsResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    keywords: Optional[str]
    location: Optional[str]
    page: Optional[int]
    limit: Optional[int]


class _XingJobsResponseJobsItemRequired(TypedDict):
    locations: List[Optional[str]]


class _XingJobsResponseJobsItemOptional(TypedDict, total=False):
    job_id: Optional[str]
    slug: Optional[str]
    title: Optional[str]
    company_name: Optional[str]
    company_logo: Optional[str]
    city: Optional[str]
    employment_type: Optional[str]
    salary_currency: Optional[str]
    salary_min: Optional[int]
    salary_max: Optional[int]
    salary_median: Optional[int]
    refreshed_at: Optional[str]
    active_until: Optional[str]
    top_job: Optional[bool]
    url: Optional[str]


class XingJobsResponseJobsItem(_XingJobsResponseJobsItemRequired, _XingJobsResponseJobsItemOptional):
    """Response model."""


class _YCombinatorCompaniesResponseRequired(TypedDict):
    search_parameters: "YCombinatorCompaniesResponseSearchParameters"
    companies: List["YCombinatorCompaniesResponseCompaniesItem"]


class _YCombinatorCompaniesResponseOptional(TypedDict, total=False):
    total_companies: Optional[int]
    page: Optional[int]
    total_pages: Optional[int]
    has_more: Optional[bool]
    count: Optional[int]


class YCombinatorCompaniesResponse(_YCombinatorCompaniesResponseRequired, _YCombinatorCompaniesResponseOptional):
    """Response of `POST /v1/ycombinator/companies`."""


class YCombinatorCompaniesResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    query: Optional[str]
    is_hiring: Optional[bool]
    page: Optional[int]
    limit: Optional[int]


class _YCombinatorCompaniesResponseCompaniesItemRequired(TypedDict):
    industries: List[Optional[str]]
    tags: List[Optional[str]]
    regions: List[Optional[str]]


class _YCombinatorCompaniesResponseCompaniesItemOptional(TypedDict, total=False):
    id: Optional[int]
    name: Optional[str]
    slug: Optional[str]
    url: Optional[str]
    website: Optional[str]
    one_liner: Optional[str]
    long_description: Optional[str]
    batch: Optional[str]
    status: Optional[str]
    stage: Optional[str]
    industry: Optional[str]
    subindustry: Optional[str]
    team_size: Optional[int]
    locations: Optional[str]
    is_hiring: Optional[bool]
    top_company: Optional[bool]
    nonprofit: Optional[bool]
    logo_url: Optional[str]


class YCombinatorCompaniesResponseCompaniesItem(_YCombinatorCompaniesResponseCompaniesItemRequired, _YCombinatorCompaniesResponseCompaniesItemOptional):
    """Response model."""


class _UsAttorneysSearchResponseRequired(TypedDict):
    search_parameters: "UsAttorneysSearchResponseSearchParameters"
    supported_states: List[Optional[str]]
    attorneys: List["UsAttorneysSearchResponseAttorneysItem"]


class _UsAttorneysSearchResponseOptional(TypedDict, total=False):
    state: Optional[str]
    count: Optional[int]


class UsAttorneysSearchResponse(_UsAttorneysSearchResponseRequired, _UsAttorneysSearchResponseOptional):
    """Response of `POST /v1/us_attorneys/search`."""


class UsAttorneysSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    state: Optional[str]
    last_name: Optional[str]
    limit: Optional[int]


class UsAttorneysSearchResponseAttorneysItem(TypedDict, total=False):
    state_registry: Optional[str]
    bar_number: Optional[str]
    name: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    status: Optional[str]
    firm: Optional[str]
    city: Optional[str]
    state: Optional[str]
    postal_code: Optional[str]
    phone: Optional[str]
    year_admitted: Optional[str]
    law_school: Optional[str]


class _UsRealEstateAgentsSearchResponseRequired(TypedDict):
    search_parameters: "UsRealEstateAgentsSearchResponseSearchParameters"
    supported_states: List[Optional[str]]
    agents: List["UsRealEstateAgentsSearchResponseAgentsItem"]


class _UsRealEstateAgentsSearchResponseOptional(TypedDict, total=False):
    state: Optional[str]
    count: Optional[int]


class UsRealEstateAgentsSearchResponse(_UsRealEstateAgentsSearchResponseRequired, _UsRealEstateAgentsSearchResponseOptional):
    """Response of `POST /v1/us_real_estate_agents/search`."""


class UsRealEstateAgentsSearchResponseSearchParameters(TypedDict, total=False):
    engine: Optional[str]
    state: Optional[str]
    name: Optional[str]
    limit: Optional[int]


class UsRealEstateAgentsSearchResponseAgentsItem(TypedDict, total=False):
    state_registry: Optional[str]
    license_number: Optional[str]
    license_type: Optional[str]
    status: Optional[str]
    name: Optional[str]
    brokerage: Optional[str]
    city: Optional[str]
    state: Optional[str]
    postal_code: Optional[str]
    expiration_date: Optional[str]


class NaverBlogResponse(TypedDict):
    """Response of `POST /v1/naver/blog`."""

    search_parameters: "NaverBlogResponseSearchParameters"
    count: int
    posts: List["NaverBlogPost"]


class NaverBlogResponseSearchParameters(TypedDict):
    engine: str
    query: str
    page: int
    start: int
    limit: int


class _MapsPlaceSummaryRequired(TypedDict):
    place_token: str


class _MapsPlaceSummaryOptional(TypedDict, total=False):
    name: Optional[str]
    place_id: Optional[str]
    address: Optional[str]
    category: Optional[str]
    rating: Optional[float]
    total_reviews: Optional[int]
    link: Optional[str]


class MapsPlaceSummary(_MapsPlaceSummaryRequired, _MapsPlaceSummaryOptional):
    """Response model."""


class _MapsReviewPhotoRequired(TypedDict):
    url: str


class _MapsReviewPhotoOptional(TypedDict, total=False):
    photo_id: Optional[str]
    width: Optional[int]
    height: Optional[int]


class MapsReviewPhoto(_MapsReviewPhotoRequired, _MapsReviewPhotoOptional):
    """Response model."""


class _MapsOwnerReplyRequired(TypedDict):
    text: str


class _MapsOwnerReplyOptional(TypedDict, total=False):
    date_relative: Optional[str]


class MapsOwnerReply(_MapsOwnerReplyRequired, _MapsOwnerReplyOptional):
    """Response model."""


class _MapsPlaceReviewRequired(TypedDict):
    is_local_guide: bool
    likes: int
    photos: List["MapsReviewPhoto"]


class _MapsPlaceReviewOptional(TypedDict, total=False):
    review_id: Optional[str]
    author: Optional[str]
    author_id: Optional[str]
    author_url: Optional[str]
    author_avatar: Optional[str]
    author_reviews_count: Optional[int]
    author_photos_count: Optional[int]
    rating: Optional[float]
    date_relative: Optional[str]
    published_at: Optional[str]
    updated_at: Optional[str]
    text: Optional[str]
    language: Optional[str]
    owner_reply: Optional["MapsOwnerReply"]


class MapsPlaceReview(_MapsPlaceReviewRequired, _MapsPlaceReviewOptional):
    """Response model."""


class _MapsReviewsResponseRequired(TypedDict):
    search_parameters: "MapsReviewsResponseSearchParameters"
    place: "MapsPlaceSummary"
    count: int
    reviews: List["MapsPlaceReview"]


class _MapsReviewsResponseOptional(TypedDict, total=False):
    rating_histogram: Optional[Dict[str, int]]


class MapsReviewsResponse(_MapsReviewsResponseRequired, _MapsReviewsResponseOptional):
    """Response of `POST /v1/maps/reviews`."""


class _MapsReviewsResponseSearchParametersRequired(TypedDict):
    engine: str
    place_token: str
    gl: str
    hl: str
    limit: int


class _MapsReviewsResponseSearchParametersOptional(TypedDict, total=False):
    query: Optional[str]
    name: Optional[str]


class MapsReviewsResponseSearchParameters(_MapsReviewsResponseSearchParametersRequired, _MapsReviewsResponseSearchParametersOptional):
    """Response model."""


class _MapsPlacePhotoRequired(TypedDict):
    url: str
    # `place`, `streetview`, or `review`.
    source: str


class _MapsPlacePhotoOptional(TypedDict, total=False):
    photo_id: Optional[str]
    width: Optional[int]
    height: Optional[int]
    author: Optional[str]


class MapsPlacePhoto(_MapsPlacePhotoRequired, _MapsPlacePhotoOptional):
    """Response model."""


class MapsPhotosResponse(TypedDict):
    """Response of `POST /v1/maps/photos`."""

    search_parameters: "MapsPhotosResponseSearchParameters"
    place: "MapsPlaceSummary"
    count: int
    photos: List["MapsPlacePhoto"]


class _MapsPhotosResponseSearchParametersRequired(TypedDict):
    engine: str
    place_token: str
    gl: str
    hl: str
    limit: int


class _MapsPhotosResponseSearchParametersOptional(TypedDict, total=False):
    query: Optional[str]
    name: Optional[str]


class MapsPhotosResponseSearchParameters(_MapsPhotosResponseSearchParametersRequired, _MapsPhotosResponseSearchParametersOptional):
    """Response model."""


class _GoogleRankEntryRequired(TypedDict):
    rank: int


class _GoogleRankEntryOptional(TypedDict, total=False):
    domain: Optional[str]
    title: Optional[str]
    url: Optional[str]
    displayed_link: Optional[str]
    snippet: Optional[str]


class GoogleRankEntry(_GoogleRankEntryRequired, _GoogleRankEntryOptional):
    """Response model."""


class _GoogleRankResponseRequired(TypedDict):
    search_parameters: "GoogleRankResponseSearchParameters"
    found: bool
    page: int
    matches_count: int
    matches: List["GoogleRankEntry"]
    total_results_checked: int
    top_results: List["GoogleRankEntry"]


class _GoogleRankResponseOptional(TypedDict, total=False):
    rank: Optional[int]
    matched_url: Optional[str]
    title: Optional[str]
    snippet: Optional[str]


class GoogleRankResponse(_GoogleRankResponseRequired, _GoogleRankResponseOptional):
    """Response of `POST /v1/google/rank`."""


class _GoogleRankResponseSearchParametersRequired(TypedDict):
    engine: str
    q: str
    domain: str
    page: int
    num: int
    hl: str
    gl: str
    include_subdomains: bool


class _GoogleRankResponseSearchParametersOptional(TypedDict, total=False):
    location: Optional[str]


class GoogleRankResponseSearchParameters(_GoogleRankResponseSearchParametersRequired, _GoogleRankResponseSearchParametersOptional):
    """Response model."""


class _EmailVerifyResultRequired(TypedDict):
    # Submitted email address.
    email: str
    # Overall verdict: `valid`, `risky`, or `invalid`.
    status: Literal["valid", "risky", "invalid"]
    # Machine-readable reason for `status` (e.g. `mx_verified`, `mailbox_verified`, `mailbox_not_found`, `accept_al…
    reason: str
    # Deliverability score from 0 to 100.
    deliverability_score: int
    # True when the domain publishes DNS MX records.
    has_mx: bool
    # Mailbox reachability verdict: `safe`, `risky`, `invalid`, or `unknown` (populated when `check_mailbox` is tru…
    is_reachable: Literal["safe", "risky", "invalid", "unknown"]
    # Raw mailbox check outcome: `valid`, `invalid`, `accept_all`, `unknown`, or `skipped` when `check_mailbox` is…
    mailbox_status: Literal["valid", "invalid", "accept_all", "unknown", "skipped"]
    # True when a live mailbox-level deliverability check completed for this address.
    smtp_checked: bool


class _EmailVerifyResultOptional(TypedDict, total=False):
    # Trimmed, lowercased email address.
    normalized: str
    # True when the address passes RFC syntax validation.
    syntax_valid: bool
    # Domain portion of the address.
    domain: Optional[str]
    # Local part before `@`.
    local_part: Optional[str]
    # Up to 5 MX hostnames sorted by priority.
    mx_hosts: List[str]
    # Detected mail provider (e.g. `google_workspace`, `microsoft_365`, `gmail`, `custom_mx`).
    provider: Optional[str]
    # True when the domain is a known disposable email provider.
    is_disposable: bool
    # True when the local part is a shared role prefix (e.g. `info`, `support`).
    is_role_account: bool
    # True when the domain is a consumer webmail provider.
    is_free_provider: bool
    # True when the domain publishes an SPF TXT record.
    has_spf: bool
    # True when the domain publishes a DMARC TXT record.
    has_dmarc: bool
    # Suggested spelling correction for common domain typos.
    did_you_mean: Optional[str]


class EmailVerifyResult(_EmailVerifyResultRequired, _EmailVerifyResultOptional):
    """Verification result for one email address."""


class EmailVerifyResponse(TypedDict):
    """Response of `POST /v1/email/verify`."""

    search_parameters: "EmailVerifyResponseSearchParameters"
    result: "EmailVerifyResult"


class EmailVerifyResponseSearchParameters(TypedDict):
    # Submitted email address.
    email: str
    # Whether live mailbox verification was requested.
    check_mailbox: bool


class EmailVerifyBatchSummary(TypedDict):
    """Aggregate status counts across the batch."""

    # Total addresses checked.
    total: int
    # Count with `status: "valid"`.
    valid: int
    # Count with `status: "risky"`.
    risky: int
    # Count with `status: "invalid"`.
    invalid: int


class EmailVerifyBatchResponse(TypedDict):
    """Response of `POST /v1/email/verify_batch`."""

    search_parameters: "EmailVerifyBatchResponseSearchParameters"
    # Number of verification results returned.
    count: int
    summary: "EmailVerifyBatchSummary"
    # Per-address verification results in submission order.
    results: List["EmailVerifyResult"]


class EmailVerifyBatchResponseSearchParameters(TypedDict):
    # Number of email addresses submitted.
    count: int
    # Whether live mailbox verification was requested.
    check_mailbox: bool


class LinkedInProfileExperience(TypedDict, total=False):
    """One work experience entry on a LinkedIn member profile."""

    company: Optional[str]
    title: Optional[str]
    description: Optional[str]
    location: Optional[str]
    date_range: Optional[str]
    # Start date (`YYYY-MM` or `YYYY`).
    start_date: Optional[str]
    # End date (`YYYY-MM` or `YYYY`), null if current.
    end_date: Optional[str]
    current: bool
    duration: Optional[str]
    company_url: Optional[str]
    company_id: Optional[str]
    company_logo: Optional[str]


class LinkedInProfileEducation(TypedDict, total=False):
    """One education entry on a LinkedIn member profile."""

    school: Optional[str]
    degree: Optional[str]
    field_of_study: Optional[str]
    date_range: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    description: Optional[str]
    school_url: Optional[str]


class LinkedInProfileActivity(TypedDict, total=False):
    """One recent activity item on a LinkedIn member profile."""

    # Activity title or article headline.
    title: Optional[str]
    # Post commentary or activity text.
    text: Optional[str]
    # Link to the post or activity.
    link: Optional[str]
    # Interaction label (e.g. `Posted by ...`, `Liked by ...`).
    interaction: Optional[str]
    # Publication timestamp or date string.
    published_at: Optional[Union[str, float]]
    # Reaction/like count.
    likes: Optional[int]
    # Comment count.
    comments: Optional[int]


class LinkedInProfileRelatedPerson(TypedDict, total=False):
    """One profile listed in a member's People Also Viewed section."""

    name: Optional[str]
    headline: Optional[str]
    linkedin_url: Optional[str]
    location: Optional[str]
    profile_picture: Optional[str]


class _LinkedInProfileRequired(TypedDict):
    # Canonical profile link.
    linkedin_url: str


class _LinkedInProfileOptional(TypedDict, total=False):
    full_name: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    headline: Optional[str]
    location: Optional[str]
    followers: Optional[int]
    connections: Optional[int]
    about: Optional[str]
    # Current employer name derived from profile summary or active experience.
    current_company: Optional[str]
    # Current job title derived from profile summary or active experience.
    current_role: Optional[str]
    public_identifier: Optional[str]
    profile_id: Optional[str]
    profile_picture: Optional[str]
    cover_image: Optional[str]
    country_code: Optional[str]
    country: Optional[str]
    job_title: Optional[str]
    company_name: Optional[str]
    company_linkedin_url: Optional[str]
    verified: Optional[bool]
    is_creator: Optional[bool]
    is_influencer: Optional[bool]
    open_to_work: Optional[bool]
    is_hiring: Optional[bool]
    website: Optional[str]
    # Timestamp indicating when the profile snapshot was last updated.
    last_updated: Optional[Union[str, float]]
    # Work history entries when present.
    experiences: List["LinkedInProfileExperience"]
    # Education entries when present.
    educations: List["LinkedInProfileEducation"]
    # Recent public activities and posts when present.
    activities: List["LinkedInProfileActivity"]
    # Profiles in the People Also Viewed section when present.
    people_also_viewed: List["LinkedInProfileRelatedPerson"]
    # Skills listed on the profile when present.
    skills: List[Any]
    # Languages listed on the profile when present.
    languages: List[Any]
    # Certifications listed on the profile when present.
    certifications: List[Any]
    # Projects listed on the profile when present.
    projects: List[Any]
    # Publications listed on the profile when present.
    publications: List[Any]
    # Honors and awards listed on the profile when present.
    honors_awards: List[Any]
    # Volunteering entries listed on the profile when present.
    volunteering: List[Any]


class LinkedInProfile(_LinkedInProfileRequired, _LinkedInProfileOptional):
    """LinkedIn member profile. Optional sections are omitted when not present on the profile."""


class LinkedInProfileResponse(TypedDict):
    """Response of `POST /v1/linkedin/profile`."""

    search_parameters: "LinkedInProfileResponseSearchParameters"
    profile: "LinkedInProfile"
    # Credits settled for this call (10 to 20).
    credits: int


class _LinkedInProfileResponseSearchParametersRequired(TypedDict):
    # Public route path (`/v1/linkedin/profile`).
    engine: str


class _LinkedInProfileResponseSearchParametersOptional(TypedDict, total=False):
    linkedin_url: Optional[str]
    handle: Optional[str]


class LinkedInProfileResponseSearchParameters(_LinkedInProfileResponseSearchParametersRequired, _LinkedInProfileResponseSearchParametersOptional):
    """Response model."""


class LinkedInCompanyLocation(TypedDict, total=False):
    """Structured office or headquarters address."""

    street: Optional[str]
    street2: Optional[str]
    city: Optional[str]
    region: Optional[str]
    postal_code: Optional[str]
    country: Optional[str]
    headquarters: Optional[bool]


class LinkedInFeaturedEmployee(TypedDict, total=False):
    """One featured or affiliated employee shown on a LinkedIn company page."""

    name: Optional[str]
    title: Optional[str]
    linkedin_url: Optional[str]
    profile_picture: Optional[str]


class LinkedInCompanyUpdate(TypedDict, total=False):
    """One recent company page update."""

    # Update commentary text.
    text: Optional[str]
    # Post URL.
    url: Optional[str]
    # Publication timestamp or date string.
    published_at: Optional[Union[str, float]]
    likes: Optional[int]
    comments: Optional[int]
    reposts: Optional[int]
    # Attached image URL when present.
    image: Optional[str]


class LinkedInRelatedCompany(TypedDict, total=False):
    """One similar or affiliated company listed on a LinkedIn company page."""

    name: Optional[str]
    linkedin_url: Optional[str]
    industry: Optional[str]
    location: Optional[str]
    logo: Optional[str]


class _LinkedInCompanyRequired(TypedDict):
    name: str
    # Canonical company page link.
    linkedin_url: str


class _LinkedInCompanyOptional(TypedDict, total=False):
    description: Optional[str]
    website: Optional[str]
    followers: Optional[int]
    # Displayed employee count range (e.g. `10,001+ employees`).
    employees: Optional[str]
    location: Optional[str]
    company_id: Optional[str]
    universal_name: Optional[str]
    domain: Optional[str]
    industry: Optional[str]
    employee_count: Optional[int]
    employee_range: "LinkedInCompanyEmployeeRange"
    headquarters: "LinkedInCompanyLocation"
    # Office locations listed on the company page.
    locations: List["LinkedInCompanyLocation"]
    logo: Optional[str]
    cover_image: Optional[str]
    tagline: Optional[str]
    founded: Optional[Union[int, str]]
    company_type: Optional[str]
    specialties: List[str]
    # Featured employees shown on the company page when present.
    featured_employees: List["LinkedInFeaturedEmployee"]
    # Recent updates posted by the company when present.
    updates: List["LinkedInCompanyUpdate"]
    # Similar companies listed on the company page when present.
    similar_companies: List["LinkedInRelatedCompany"]
    # Affiliated pages and subsidiaries listed on the company page when present.
    affiliated_companies: List["LinkedInRelatedCompany"]
    # Timestamp indicating when the company snapshot was last updated.
    last_updated: Optional[Union[str, float]]


class LinkedInCompany(_LinkedInCompanyRequired, _LinkedInCompanyOptional):
    """LinkedIn company page. Optional sections are omitted when not present on the page."""


class LinkedInCompanyEmployeeRange(TypedDict, total=False):
    start: Optional[int]
    end: Optional[int]


class LinkedInCompanyResponse(TypedDict):
    """Response of `POST /v1/linkedin/company`."""

    search_parameters: "LinkedInCompanyResponseSearchParameters"
    company: "LinkedInCompany"
    # Credits settled for this call (10 to 20).
    credits: int


class _LinkedInCompanyResponseSearchParametersRequired(TypedDict):
    # Public route path (`/v1/linkedin/company`).
    engine: str


class _LinkedInCompanyResponseSearchParametersOptional(TypedDict, total=False):
    linkedin_url: Optional[str]
    handle: Optional[str]


class LinkedInCompanyResponseSearchParameters(_LinkedInCompanyResponseSearchParametersRequired, _LinkedInCompanyResponseSearchParametersOptional):
    """Response model."""


__all__ = [
    "Currency",
    "CountryMarket",
    "Currency51",
    "AirbnbDomain",
    "Country",
    "Country14",
    "MinRating",
    "Currency39",
    "Market52",
    "Sport",
    "Color",
    "Source",
    "Color14",
    "Currency30",
    "Market52V2",
    "Currency36",
    "Region",
    "AgodaRequest",
    "AgodaReviewsRequest",
    "AgodaSearchRequest",
    "AirbnbAvailabilityCalendarRequest",
    "AirbnbCalendarRequest",
    "AirbnbReviewsRequest",
    "AirbnbSearchRequest",
    "AircraftRequest",
    "AircraftSearchRequest",
    "Alibaba1688ProductRequest",
    "Alibaba1688SearchRequest",
    "AllEventsSearchRequest",
    "AmadeusCheapestDatesRequest",
    "AmadeusFlightOffersRequest",
    "AmadeusPriceMetricsRequest",
    "AmazonBestsellersRequest",
    "AmazonReviewsRequest",
    "AmazonSearchRequest",
    "AniListMediaRequest",
    "AniListSearchRequest",
    "ApartmentsPropertyRequest",
    "ApartmentsSearchRequest",
    "AppStoreAppRequest",
    "AppStoreReviewsRequest",
    "AppStoreSearchRequest",
    "AppstoreChartsRequest",
    "ArbeitnowJobsRequest",
    "ArchiveItemRequest",
    "ArchiveSearchRequest",
    "ArchiveWaybackRequest",
    "ArxivPaperRequest",
    "ArxivSearchRequest",
    "AsyncDestinationRequest",
    "AsyncJobCallback",
    "AsyncJobItem",
    "AsyncJobRequest",
    "AsyncScheduleRequest",
    "AttractionCalendarRequest",
    "AutoScoutDetailRequest",
    "AutoScoutSearchRequest",
    "AutoTraderSearchRequest",
    "BandsintownSearchRequest",
    "BankingBinRequest",
    "BankingHolidaysRequest",
    "BankingIbanRequest",
    "BankingRoutingRequest",
    "BankingSwiftRequest",
    "BaytJobRequest",
    "BaytJobsRequest",
    "BbbBusinessRequest",
    "BbbReviewsRequest",
    "BbbSearchRequest",
    "BilibiliCommentsRequest",
    "BilibiliPopularRequest",
    "BilibiliSearchRequest",
    "BilibiliUserRequest",
    "BilibiliVideoRequest",
    "BingImagesRequest",
    "BingNewsRequest",
    "BingSearchRequest",
    "BingShoppingRequest",
    "BingVideosRequest",
    "BlueskyPostsRequest",
    "BlueskyProfileRequest",
    "BlueskyThreadRequest",
    "BlueskyUsersRequest",
    "BookingHotelsRequest",
    "BookingRequest",
    "BookingReviewsRequest",
    "BookingRoomsCalendarRequest",
    "BookingRoomsRequest",
    "BookingSearchRequest",
    "BrazilCnpjLookupRequest",
    "CalendarJobItem",
    "CalendarJobRequest",
    "CalendarRequest",
    "CaliforniaBarAttorneyRequest",
    "CaliforniaBarSearchRequest",
    "CapterraReviewsRequest",
    "CapterraSearchRequest",
    "CarGurusListingRequest",
    "CarGurusSearchRequest",
    "CarLocationsRequest",
    "CareersDetectRequest",
    "CareersJobsRequest",
    "CfpbComplaintRequest",
    "CfpbSearchRequest",
    "ClinicalTrialsSearchRequest",
    "ClinicalTrialsStudyRequest",
    "ClutchCompanyRequest",
    "ClutchDirectoryRequest",
    "ClutchReviewsRequest",
    "ClutchSearchRequest",
    "CmsHospitalsSearchRequest",
    "CodeViolationsSearchRequest",
    "CoinGeckoCoinRequest",
    "CoinGeckoMarketsRequest",
    "CoinGeckoSearchRequest",
    "CoinPaprikaSearchRequest",
    "CoinPaprikaTickersRequest",
    "ComexStatMetadataRequest",
    "ComexStatTradeRequest",
    "CompaniesHouseCompanyRequest",
    "CompaniesHouseFilingsRequest",
    "CompaniesHouseOfficersRequest",
    "CompaniesHouseSearchRequest",
    "CompanyDomainRequest",
    "CompareRequest",
    "ComplianceSanctionsRequest",
    "CorporateLayoffsRequest",
    "CorporateNaicsRequest",
    "CraigslistSearchRequest",
    "CrexiBounds",
    "CrexiPropertyRequest",
    "CrexiSearchRequest",
    "CrossRefDoiRequest",
    "CrossRefSearchRequest",
    "CruisePortRequest",
    "CruisePositionsRequest",
    "CruiseSearchRequest",
    "CruiseShipRequest",
    "CryptoPerpsFundingRequest",
    "CryptoPerpsMarketsRequest",
    "DefiLlamaChainsRequest",
    "DefiLlamaProtocolRequest",
    "DefiLlamaProtocolsRequest",
    "DexScreenerPairRequest",
    "DexScreenerSearchRequest",
    "DexScreenerTokenRequest",
    "DiceJobRequest",
    "DiceJobsRequest",
    "DiceSearchRequest",
    "DiscoverCarsRequest",
    "DockerHubRepositoryRequest",
    "DockerHubSearchRequest",
    "DomainLocationsRequest",
    "DomainSearchRequest",
    "DomainsIntelRequest",
    "DomainsLogoRequest",
    "DraftKingsContestsRequest",
    "DraftKingsSalariesRequest",
    "DraftKingsSlatesRequest",
    "DribbbleDesignersRequest",
    "DribbbleProfileRequest",
    "DuckDuckGoImagesRequest",
    "DuckDuckGoNewsRequest",
    "DuckDuckGoSearchRequest",
    "EarningsCalendarRequest",
    "EbaySearchRequest",
    "EmailDisposableRequest",
    "EmailVerifyBatchRequest",
    "EmailVerifyRequest",
    "EmpireFlippersRequest",
    "EpaEchoFacilitiesRequest",
    "EpaEchoFacilityRequest",
    "EspnNewsRequest",
    "EspnScoreboardRequest",
    "EspnStandingsRequest",
    "EstoniaCompaniesCompanyRequest",
    "EstoniaCompaniesSearchRequest",
    "EtsySearchRequest",
    "EuTedNoticeRequest",
    "EuTedSearchRequest",
    "EventbriteEventRequest",
    "EventbriteSearchRequest",
    "EventimSearchRequest",
    "EventsSearchRequest",
    "ExpediaRequest",
    "ExpediaReviewsRequest",
    "ExpediaSearchRequest",
    "FacebookAdRequest",
    "FacebookAdsPageRequest",
    "FacebookAdsSearchRequest",
    "FacebookEventRequest",
    "FacebookEventsListRequest",
    "FacebookMarketplaceItemRequest",
    "FacebookMarketplaceSearchRequest",
    "FacebookPagePostsRequest",
    "FacebookPageRequest",
    "FdicInstitutionsRequest",
    "FederalRegisterDocumentRequest",
    "FederalRegisterSearchRequest",
    "FinanceExchangeRatesRequest",
    "FinanceMacroRequest",
    "FinanceTreasuryYieldsRequest",
    "FinvizQuoteRequest",
    "FirefoxAddonsSearchRequest",
    "FlightStatsAirportRequest",
    "FlightStatsFlightRequest",
    "FlightStatsRouteRequest",
    "FlightsBookingRequest",
    "FlightsCalendarRequest",
    "FlightsExploreRequest",
    "FlightsLegSpec",
    "FlightsLocationSearchRequest",
    "FlightsReturnRequest",
    "FlightsSearchRequest",
    "FlixBusCitiesRequest",
    "FlixBusTripsRequest",
    "FloridaBarAttorneyRequest",
    "FloridaBarSearchRequest",
    "FloridaSunbizEntityRequest",
    "FloridaSunbizSearchRequest",
    "FloridaUccFilingRequest",
    "FloridaUccSearchRequest",
    "FmcsaCarrierRequest",
    "FmcsaSearchRequest",
    "FotocasaSearchRequest",
    "FranceCompaniesCompanyRequest",
    "FranceCompaniesSearchRequest",
    "FranceRgeSearchRequest",
    "G2ReviewsRequest",
    "GeckoTerminalSearchRequest",
    "GeckoTerminalTrendingRequest",
    "GeniusArtistRequest",
    "GeniusSearchRequest",
    "GeniusSongRequest",
    "GeoAirQualityRequest",
    "GeoAirportsRequest",
    "GeoIpRequest",
    "GeoTimezoneRequest",
    "GeoWeatherRequest",
    "GeoZipcodeRequest",
    "GetYourGuideActivitiesRequest",
    "GetYourGuideActivityRequest",
    "GetYourGuideReviewsRequest",
    "GitHubRepoRequest",
    "GitHubSearchRequest",
    "GitHubTrendingRequest",
    "GitHubUserRequest",
    "GithubOrgsRequest",
    "GleifEntityRequest",
    "GleifRelationshipsRequest",
    "GleifSearchRequest",
    "GoodreadsBookRequest",
    "GoodreadsSearchRequest",
    "GoogleAdsAdvertisersRequest",
    "GoogleAdsCreativeRequest",
    "GoogleAdsSearchRequest",
    "GoogleAutocompleteRequest",
    "GoogleFinanceRequest",
    "GoogleHotelsPropertyRequest",
    "GoogleHotelsResolveRequest",
    "GoogleHotelsReviewsRequest",
    "GoogleHotelsSearchRequest",
    "GoogleImagesRequest",
    "GoogleJobsRequest",
    "GoogleNewsRequest",
    "GooglePatentsRequest",
    "GooglePlayAppRequest",
    "GooglePlayReviewsRequest",
    "GooglePlaySearchRequest",
    "GoogleRankRequest",
    "GoogleSearchRequest",
    "GoogleShoppingRequest",
    "GoogleShortsRequest",
    "GoogleVideosRequest",
    "GrantsGovSearchRequest",
    "GreeceGemiCompanyRequest",
    "GreeceGemiPersonsRequest",
    "GreeceGemiSearchRequest",
    "HackerNewsItemRequest",
    "HackerNewsSearchRequest",
    "HackerNewsUserRequest",
    "HimalayasJobsRequest",
    "HiringCafeJobsRequest",
    "HomeDepotProductRequest",
    "HomeDepotReviewsRequest",
    "HomeDepotSearchRequest",
    "HomeDepotStockRequest",
    "HomeDepotStoresRequest",
    "HostelworldRequest",
    "HostelworldReviewsRequest",
    "HotelNameLookupRequest",
    "HotelsRequest",
    "HotelsReviewsRequest",
    "HotelsRoomsRequest",
    "HotelsSearchRequest",
    "HuggingFaceDatasetsRequest",
    "HuggingFaceModelsRequest",
    "IdealoOffersRequest",
    "IdealoSearchRequest",
    "IkyuRequest",
    "ImportYetiHsCodeRequest",
    "ImportYetiProfileRequest",
    "ImportYetiSearchRequest",
    "IndeedJobsRequest",
    "InstagramCommentsRequest",
    "InstagramHashtagRequest",
    "InstagramLocationRequest",
    "InstagramPostRequest",
    "InstagramPostsRequest",
    "InstagramProfileRequest",
    "JalanRequest",
    "JobicyJobsRequest",
    "KarrotSearchRequest",
    "KeywordsQuestionsRequest",
    "KeywordsSuggestRequest",
    "KickChannelRequest",
    "KickClipsRequest",
    "KickLivestreamsRequest",
    "KickstarterSearchRequest",
    "KijijiSearchRequest",
    "KleinanzeigenSearchRequest",
    "KlookActivitiesRequest",
    "KlookLocationsRequest",
    "LastminuteRequest",
    "LetterboxdFilmRequest",
    "LetterboxdSearchRequest",
    "LinkedInAdsDetailRequest",
    "LinkedInAdsSearchRequest",
    "LinkedInCompanyRequest",
    "LinkedInEmployeesRequest",
    "LinkedInJobRequest",
    "LinkedInJobsRequest",
    "LinkedInPostRequest",
    "LinkedInProfileRequest",
    "LinktreeProfileRequest",
    "LiveNationSearchRequest",
    "LumaSearchRequest",
    "MapsDetailRequest",
    "MapsLeadsRequest",
    "MapsPhotosRequest",
    "MapsReviewsRequest",
    "MapsSearchRequest",
    "MaritimeVesselsRequest",
    "MeetupSearchRequest",
    "NaukriGulfJobsRequest",
    "NaukriJobRequest",
    "NaukriJobsRequest",
    "NaverBlogRequest",
    "NaverNewsRequest",
    "NaverSearchRequest",
    "NhtsaComplaintsRequest",
    "NhtsaRecallsRequest",
    "NhtsaVinRequest",
    "NominatimReverseRequest",
    "NominatimSearchRequest",
    "NorthDataSearchRequest",
    "NorwayBrregCompanyRequest",
    "NorwayBrregRolesRequest",
    "NorwayBrregSearchRequest",
    "NpiProviderRequest",
    "NpiSearchRequest",
    "NpmPackageRequest",
    "NpmSearchRequest",
    "NuGetSearchRequest",
    "NvdCveRequest",
    "NvdSearchRequest",
    "NwsForecastRequest",
    "OddsCompareRequest",
    "OffersRequest",
    "OfficialRequest",
    "OnTheMarketSearchRequest",
    "OpenAlexAuthorRequest",
    "OpenAlexAuthorsRequest",
    "OpenAlexWorkRequest",
    "OpenAlexWorksRequest",
    "OpenFoodFactsProductRequest",
    "OpenFoodFactsSearchRequest",
    "OpenTableRestaurantRequest",
    "OpenTableSearchRequest",
    "OpenVcFundRequest",
    "OpenVcSearchRequest",
    "OrcidProfileRequest",
    "OrcidSearchRequest",
    "OtodomSearchRequest",
    "PackagistPackageRequest",
    "PackagistSearchRequest",
    "PeopleSearchRequest",
    "PexelsPhotosRequest",
    "PexelsVideosRequest",
    "PinterestPinRequest",
    "PinterestProfileRequest",
    "PinterestSearchRequest",
    "PinterestUserPinsRequest",
    "PodcastsLookupRequest",
    "PodcastsSearchRequest",
    "PortugalCompaniesCompanyRequest",
    "PortugalCompaniesSearchRequest",
    "PriceChartingSearchRequest",
    "ProperatiListingRequest",
    "ProperatiSearchRequest",
    "PubMedArticleRequest",
    "PubMedSearchRequest",
    "RacesSearchRequest",
    "RakutenRequest",
    "RealtorPropertyRequest",
    "RealtorSearchRequest",
    "RecallsSearchRequest",
    "RedfinPropertyRequest",
    "RedfinSearchRequest",
    "ReedJobRequest",
    "ReedJobsRequest",
    "ReferenceUniversitiesRequest",
    "RemoteOkJobsRequest",
    "RemotiveJobsRequest",
    "ResidentAdvisorSearchRequest",
    "ResyAvailabilityRequest",
    "ResySearchRequest",
    "ResyVenueRequest",
    "ReverbListingRequest",
    "ReverbSearchRequest",
    "RightmoveSearchRequest",
    "RoomMatrixRequest",
    "RyanairOnewayRequest",
    "RyanairRoundtripRequest",
    "ScrapeRequest",
    "ScreenshotRequest",
    "SearchRequest",
    "SeatGeekSearchRequest",
    "SecCompaniesRequest",
    "SecFilingsRequest",
    "SecFinancialsRequest",
    "SecHoldingsRequest",
    "SecInsiderTradesRequest",
    "SecPrivatePlacementsRequest",
    "SecSearchRequest",
    "SeekJobRequest",
    "SeekJobsRequest",
    "SeoDomainRankRequest",
    "SerpCalendarRequest",
    "SerpGoogleHotelsRequest",
    "SerpPropertyRequest",
    "ShopifyArticleRequest",
    "ShopifyArticlesRequest",
    "ShopifyBatchRequest",
    "ShopifyBlogsRequest",
    "ShopifyCatalogStatsRequest",
    "ShopifyCollectionProductsRequest",
    "ShopifyCollectionsRequest",
    "ShopifyPageRequest",
    "ShopifyPagesRequest",
    "ShopifyProductRequest",
    "ShopifyProductsRequest",
    "ShopifyProfileRequest",
    "ShopifyReviewsRequest",
    "ShopifySearchRequest",
    "ShopifySitemapRequest",
    "ShopifyStoreCheckRequest",
    "ShopifyStoreRequest",
    "ShopifyStoresLookupRequest",
    "ShopifyStoresSearchRequest",
    "ShopifySuggestionsRequest",
    "SimilarwebWebsiteRequest",
    "SingaporeAcraCompanyRequest",
    "SingaporeAcraSearchRequest",
    "SixtRequest",
    "SkyscannerPricesRequest",
    "SnapchatProfileRequest",
    "SnapchatSpotlightRequest",
    "SongkickSearchRequest",
    "SoundCloudTrackRequest",
    "SoundCloudUserRequest",
    "SportsScheduleRequest",
    "SpotifyAlbumRequest",
    "SpotifyArtistRequest",
    "SpotifyPlaylistRequest",
    "SpotifyTrackRequest",
    "StackExchangeQuestionRequest",
    "StackExchangeSearchRequest",
    "StackExchangeUserRequest",
    "StayRequest",
    "SteamAppRequest",
    "SteamReviewsRequest",
    "SteamSearchRequest",
    "StepStoneJobRequest",
    "StepStoneJobsRequest",
    "StreetEasyAgentRequest",
    "StreetEasyBuildingRequest",
    "StreetEasyListingRequest",
    "StreetEasySearchRequest",
    "StubHubSearchRequest",
    "SubitoSearchRequest",
    "SubstackCommentsRequest",
    "SubstackPostRequest",
    "SubstackPostsRequest",
    "SubstackSearchRequest",
    "SwitzerlandZefixCompanyRequest",
    "SwitzerlandZefixSearchRequest",
    "TCGplayerProductRequest",
    "TCGplayerSearchRequest",
    "TargetProductRequest",
    "TargetSearchRequest",
    "TargetStoresRequest",
    "TaxVatRatesRequest",
    "TaxVatValidateRequest",
    "TechStackAnalyzeRequest",
    "TechStackRdapRequest",
    "TelecomPhoneRequest",
    "TelegramChannelRequest",
    "TelegramPostRequest",
    "TenTimesEventRequest",
    "TenTimesSearchRequest",
    "ThomasNetProfileRequest",
    "ThomasNetSearchRequest",
    "ThreadsPostRequest",
    "ThreadsProfileRequest",
    "TicketmasterSearchRequest",
    "TikTokCommentsRequest",
    "TikTokHashtagRequest",
    "TikTokLocationRequest",
    "TikTokMusicRequest",
    "TikTokProfileRequest",
    "TikTokSearchRequest",
    "TikTokUsersRequest",
    "TikTokVideoRequest",
    "TiqetsActivityRequest",
    "TiqetsSearchRequest",
    "TradeShowsSearchRequest",
    "TransfermarktPlayerRequest",
    "TransfermarktSearchRequest",
    "TrendsInterestRequest",
    "TrendsRelatedRequest",
    "TrendsTrendingRequest",
    "TripadvisorDetailsRequest",
    "TripadvisorRequest",
    "TripadvisorReviewsRequest",
    "TripadvisorSearchRequest",
    "TripcomHotelsRequest",
    "TripcomRatesRequest",
    "TripcomReviewsRequest",
    "TrivagoRequest",
    "TrustpilotReviewsRequest",
    "TruthSocialPostRequest",
    "TruthSocialPostsRequest",
    "TruthSocialProfileRequest",
    "TwitchChannelRequest",
    "TwitchClipsRequest",
    "TwitchGamesRequest",
    "TwitchStreamsRequest",
    "UberEatsSearchRequest",
    "UkCharitiesCharityRequest",
    "UkCharitiesSearchRequest",
    "UkContractsNoticeRequest",
    "UkContractsSearchRequest",
    "UniversityCalendarRequest",
    "UpworkJobRequest",
    "UpworkJobsRequest",
    "UsAttorneysSearchRequest",
    "UsCongressDisclosuresRequest",
    "UsEntitiesSearchRequest",
    "UsLicensesSearchRequest",
    "UsNonprofitsOrgRequest",
    "UsNonprofitsSearchRequest",
    "UsPermitsSearchRequest",
    "UsRealEstateAgentsSearchRequest",
    "UsTreasuryAuctionsRequest",
    "UsTreasuryDebtRequest",
    "UsTreasuryExchangeRatesRequest",
    "UsaSpendingAwardsRequest",
    "ViatorActivitiesRequest",
    "ViatorActivityRequest",
    "ViatorReviewsRequest",
    "VintedItemRequest",
    "VintedSearchRequest",
    "VrboCalendarRequest",
    "VrboRequest",
    "VrboReviewsRequest",
    "VrboSearchRequest",
    "VsCodeMarketplaceExtRequest",
    "VsCodeMarketplaceSearchRequest",
    "WalmartProductRequest",
    "WalmartReviewsRequest",
    "WalmartSearchRequest",
    "WalmartSellersRequest",
    "WebsiteContactsRequest",
    "WellfoundJobsRequest",
    "WikipediaArticleRequest",
    "WikipediaSearchRequest",
    "WordPressPluginsRequest",
    "WorldBankCountriesRequest",
    "WorldBankDataRequest",
    "WorldBankIndicatorsRequest",
    "WttjJobsRequest",
    "XTweetsRequest",
    "XUserRequest",
    "XingJobsRequest",
    "YCombinatorCompaniesRequest",
    "YahooFinanceQuoteRequest",
    "YahooSearchRequest",
    "YahooTravelRequest",
    "YanoljaRequest",
    "YouTubeChannelRequest",
    "YouTubeChannelsRequest",
    "YouTubeCommentsRequest",
    "YouTubePlaylistRequest",
    "YouTubeSearchRequest",
    "YouTubeTranscriptRequest",
    "YouTubeTrendingRequest",
    "YouTubeVideoRequest",
    "ZalandoSearchRequest",
    "ZaloOaRequest",
    "ZenHotelsRequest",
    "ZillowPropertyRequest",
    "ZillowSearchRequest",
    "ZooplaSearchRequest",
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
    "BookingCalendarResponseMetaAfterPromotions",
    "BookingRoomDiscount",
    "BookingRoomRatePlan",
    "BookingRoomRatePlanTaxesAndFeesBreakdownItem",
    "BookingRoomsResponse",
    "BookingRoomsResponseRoomsItem",
    "BookingRoomsCalendarDate",
    "BookingRoomsCalendarDateRoomsItem",
    "BookingRoomsCalendarResponse",
    "BookingRoomsCalendarResponseSearchParameters",
    "BookingRoomsCalendarResponseProperty",
    "BookingRoomsCalendarResponseMeta",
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
    "TrivagoOffer",
    "TrivagoResponse",
    "TrivagoResponseSearchParameters",
    "TrivagoResponseProperty",
    "TrivagoResponseResolved",
    "TrivagoResponseResolvedCandidatesItem",
    "TrivagoResponseMeta",
    "ZenHotelsRatePlan",
    "ZenHotelsRatePlanTaxesIncludedItem",
    "ZenHotelsRatePlanTaxesAtHotelItem",
    "ZenHotelsRoom",
    "ZenHotelsResponse",
    "ZenHotelsResponseSearchParameters",
    "ZenHotelsResponseProperty",
    "ZenHotelsResponsePropertyTaxesAtHotelItem",
    "ZenHotelsResponseResolved",
    "ZenHotelsResponseResolvedCandidatesItem",
    "ZenHotelsResponseMeta",
    "YanoljaRatePlan",
    "YanoljaRoom",
    "YanoljaResponse",
    "YanoljaResponseSearchParameters",
    "YanoljaResponseProperty",
    "YanoljaResponseMeta",
    "LastminuteResponse",
    "LastminuteResponseSearchParameters",
    "LastminuteResponseProperty",
    "LastminuteResponseMeta",
    "HostelworldRatePlan",
    "HostelworldRatePlanPromotions",
    "HostelworldRoom",
    "HostelworldResponse",
    "HostelworldResponseSearchParameters",
    "HostelworldResponseProperty",
    "HostelworldResponseMeta",
    "RakutenRatePlan",
    "RakutenRoom",
    "RakutenResponse",
    "RakutenResponseSearchParameters",
    "RakutenResponseProperty",
    "RakutenResponseMeta",
    "JalanRatePlan",
    "JalanRoom",
    "JalanResponse",
    "JalanResponseSearchParameters",
    "JalanResponseProperty",
    "JalanResponseMeta",
    "IkyuRatePlan",
    "IkyuRoom",
    "IkyuResponse",
    "IkyuResponseSearchParameters",
    "IkyuResponseProperty",
    "IkyuResponseMeta",
    "YahooTravelRatePlan",
    "YahooTravelRoom",
    "YahooTravelResponse",
    "YahooTravelResponseSearchParameters",
    "YahooTravelResponseProperty",
    "YahooTravelResponseMeta",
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
    "CompanyDomainAlternative",
    "CompanyDomainResponse",
    "CompanyDomainResponseSearchParameters",
    "LinkedInPostAuthor",
    "LinkedInPostMedia",
    "LinkedInPostComment",
    "LinkedInPost",
    "LinkedInPostResponse",
    "LinkedInPostResponseSearchParameters",
    "LinkedInEmployee",
    "LinkedInEmployeesResponse",
    "LinkedInEmployeesResponseSearchParameters",
    "LinkedInEmployeesResponseMeta",
    "PeopleSearchCandidate",
    "PeopleSearchResponse",
    "PeopleSearchResponseSearchParameters",
    "PeopleSearchResponseMeta",
    "FlightStatsAirportInfo",
    "FlightStatsBoardFlight",
    "FlightStatsAirportResponse",
    "FlightStatsAirportResponseSearchParameters",
    "FlightStatsRouteResponse",
    "FlightStatsRouteResponseSearchParameters",
    "FlightStatsLeg",
    "FlightStatsCodeshare",
    "FlightStatsFlightDetail",
    "FlightStatsFlightResponse",
    "FlightStatsFlightResponseSearchParameters",
    "NaverSitelink",
    "NaverWebResult",
    "NaverSearchResponse",
    "NaverSearchResponseSearchParameters",
    "NaverNewsArticle",
    "NaverNewsResponse",
    "NaverNewsResponseSearchParameters",
    "NaverBlogPost",
    "ClinicalTrialsSearchResponse",
    "ClinicalTrialsSearchResponseSearchParameters",
    "ClinicalTrialsSearchResponseStudiesItem",
    "ClinicalTrialsSearchResponseStudiesItemInterventionsItem",
    "ClinicalTrialsStudyResponse",
    "ClinicalTrialsStudyResponseSearchParameters",
    "ClinicalTrialsStudyResponseStudy",
    "ClinicalTrialsStudyResponseStudyInterventionsItem",
    "CmsHospitalsSearchResponse",
    "CmsHospitalsSearchResponseSearchParameters",
    "CmsHospitalsSearchResponseHospitalsItem",
    "CoinPaprikaTickersResponse",
    "CoinPaprikaTickersResponseSearchParameters",
    "CoinPaprikaTickersResponseTickersItem",
    "CoinPaprikaSearchResponse",
    "CoinPaprikaSearchResponseSearchParameters",
    "CoinPaprikaSearchResponseCoinsItem",
    "CoinPaprikaSearchResponseExchangesItem",
    "CrossRefSearchResponse",
    "CrossRefSearchResponseSearchParameters",
    "CrossRefSearchResponseWorksItem",
    "CrossRefDoiResponse",
    "CrossRefDoiResponseSearchParameters",
    "CrossRefDoiResponseWork",
    "EspnScoreboardResponse",
    "EspnScoreboardResponseSearchParameters",
    "EspnScoreboardResponseEventsItem",
    "EspnScoreboardResponseEventsItemCompetitorsItem",
    "EspnScoreboardResponseEventsItemOdds",
    "EspnStandingsResponse",
    "EspnStandingsResponseSearchParameters",
    "EspnStandingsResponseGroupsItem",
    "EspnStandingsResponseGroupsItemEntriesItem",
    "EspnNewsResponse",
    "EspnNewsResponseSearchParameters",
    "EspnNewsResponseArticlesItem",
    "FdicInstitutionsResponse",
    "FdicInstitutionsResponseSearchParameters",
    "FdicInstitutionsResponseInstitutionsItem",
    "FirefoxAddonsSearchResponse",
    "FirefoxAddonsSearchResponseSearchParameters",
    "FirefoxAddonsSearchResponseAddonsItem",
    "FirefoxAddonsSearchResponseAddonsItemAuthorsItem",
    "FotocasaSearchResponse",
    "FotocasaSearchResponseSearchParameters",
    "FotocasaSearchResponsePropertiesItem",
    "GeckoTerminalTrendingResponse",
    "GeckoTerminalTrendingResponseSearchParameters",
    "GeckoTerminalTrendingResponsePoolsItem",
    "GeckoTerminalSearchResponse",
    "GeckoTerminalSearchResponseSearchParameters",
    "GeckoTerminalSearchResponsePoolsItem",
    "HimalayasJobsResponse",
    "HimalayasJobsResponseSearchParameters",
    "HimalayasJobsResponseJobsItem",
    "HiringCafeJobsResponse",
    "HiringCafeJobsResponseSearchParameters",
    "HiringCafeJobsResponseJobsItem",
    "HuggingFaceModelsResponse",
    "HuggingFaceModelsResponseSearchParameters",
    "HuggingFaceModelsResponseModelsItem",
    "HuggingFaceDatasetsResponse",
    "HuggingFaceDatasetsResponseSearchParameters",
    "HuggingFaceDatasetsResponseDatasetsItem",
    "JobicyJobsResponse",
    "JobicyJobsResponseSearchParameters",
    "JobicyJobsResponseJobsItem",
    "KickstarterSearchResponse",
    "KickstarterSearchResponseSearchParameters",
    "KickstarterSearchResponseProjectsItem",
    "KleinanzeigenSearchResponse",
    "KleinanzeigenSearchResponseSearchParameters",
    "KleinanzeigenSearchResponseAdsItem",
    "NaukriGulfJobsResponse",
    "NaukriGulfJobsResponseSearchParameters",
    "NaukriGulfJobsResponseJobsItem",
    "NorthDataSearchResponse",
    "NorthDataSearchResponseSearchParameters",
    "NorthDataSearchResponseCompaniesItem",
    "OpenFoodFactsSearchResponse",
    "OpenFoodFactsSearchResponseSearchParameters",
    "OpenFoodFactsSearchResponseProductsItem",
    "OpenFoodFactsSearchResponseProductsItemNutritionPer100g",
    "OpenFoodFactsProductResponse",
    "OpenFoodFactsProductResponseSearchParameters",
    "OpenFoodFactsProductResponseProduct",
    "OpenFoodFactsProductResponseProductNutritionPer100g",
    "OtodomSearchResponse",
    "OtodomSearchResponseSearchParameters",
    "OtodomSearchResponseListingsItem",
    "ReedJobsResponse",
    "ReedJobsResponseSearchParameters",
    "ReedJobsResponseJobsItem",
    "ReedJobResponse",
    "ReedJobResponseSearchParameters",
    "ReedJobResponseJob",
    "RemoteOkJobsResponse",
    "RemoteOkJobsResponseSearchParameters",
    "RemoteOkJobsResponseJobsItem",
    "SubitoSearchResponse",
    "SubitoSearchResponseSearchParameters",
    "SubitoSearchResponseAdsItem",
    "TransfermarktSearchResponse",
    "TransfermarktSearchResponseSearchParameters",
    "TransfermarktSearchResponsePlayersItem",
    "TransfermarktPlayerResponse",
    "TransfermarktPlayerResponseSearchParameters",
    "TransfermarktPlayerResponsePlayer",
    "UsCongressDisclosuresResponse",
    "UsCongressDisclosuresResponseSearchParameters",
    "UsCongressDisclosuresResponseDisclosuresItem",
    "WellfoundJobsResponse",
    "WellfoundJobsResponseSearchParameters",
    "WellfoundJobsResponseJobsItem",
    "WordPressPluginsResponse",
    "WordPressPluginsResponseSearchParameters",
    "WordPressPluginsResponsePluginsItem",
    "WttjJobsResponse",
    "WttjJobsResponseSearchParameters",
    "WttjJobsResponseJobsItem",
    "WttjJobsResponseJobsItemOfficesItem",
    "XingJobsResponse",
    "XingJobsResponseSearchParameters",
    "XingJobsResponseJobsItem",
    "YCombinatorCompaniesResponse",
    "YCombinatorCompaniesResponseSearchParameters",
    "YCombinatorCompaniesResponseCompaniesItem",
    "UsAttorneysSearchResponse",
    "UsAttorneysSearchResponseSearchParameters",
    "UsAttorneysSearchResponseAttorneysItem",
    "UsRealEstateAgentsSearchResponse",
    "UsRealEstateAgentsSearchResponseSearchParameters",
    "UsRealEstateAgentsSearchResponseAgentsItem",
    "NaverBlogResponse",
    "NaverBlogResponseSearchParameters",
    "MapsPlaceSummary",
    "MapsReviewPhoto",
    "MapsOwnerReply",
    "MapsPlaceReview",
    "MapsReviewsResponse",
    "MapsReviewsResponseSearchParameters",
    "MapsPlacePhoto",
    "MapsPhotosResponse",
    "MapsPhotosResponseSearchParameters",
    "GoogleRankEntry",
    "GoogleRankResponse",
    "GoogleRankResponseSearchParameters",
    "EmailVerifyResult",
    "EmailVerifyResponse",
    "EmailVerifyResponseSearchParameters",
    "EmailVerifyBatchSummary",
    "EmailVerifyBatchResponse",
    "EmailVerifyBatchResponseSearchParameters",
    "LinkedInProfileExperience",
    "LinkedInProfileEducation",
    "LinkedInProfileActivity",
    "LinkedInProfileRelatedPerson",
    "LinkedInProfile",
    "LinkedInProfileResponse",
    "LinkedInProfileResponseSearchParameters",
    "LinkedInCompanyLocation",
    "LinkedInFeaturedEmployee",
    "LinkedInCompanyUpdate",
    "LinkedInRelatedCompany",
    "LinkedInCompany",
    "LinkedInCompanyEmployeeRange",
    "LinkedInCompanyResponse",
    "LinkedInCompanyResponseSearchParameters",
]
