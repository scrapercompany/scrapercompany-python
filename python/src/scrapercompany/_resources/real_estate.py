"""Real estate resource classes.

AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand.
"""


# ruff: noqa
# fmt: off


from __future__ import annotations


from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union


from .. import types as t
from .._transport import AsyncTransport, SyncTransport
from .._utils import _drop_none, _new_idempotency_key, _quote


if TYPE_CHECKING:
    from .._response import ApiResponse


class Zillow:
    """Zillow: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: Optional[str] = None,
        url: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Zillow for-sale homes by location.

        One Zillow search page (~40 listings).

        Each listing carries price, address, beds/baths, size, status, coordinates, photo and
        the detail URL. Pass a location name or a Zillow search URL.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zillow-search

        Args:
            location: US location name, e.g. 'Chicago, IL'. Needed unless url is given.
            url: A zillow.com search page URL; overrides location.
            limit: Maximum listings to return. (default 40, 1..200)
        """
        body = {
            "location": location,
            "url": url,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/zillow/search", json=_drop_none(body))

    def property(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Zillow property's facts, description and photos.

        One Zillow listing: price, status, facts, description, HOA and photos. Can take several
        seconds.

        Credits: 2 (a listing with no price or address, a removed listing and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/zillow-property

        Args:
            url: A zillow.com property detail page URL.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/zillow/property", json=_drop_none(body))


class Redfin:
    """Redfin: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        url: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Redfin for-sale homes by city, ZIP or neighborhood.

        One page of active Redfin listings (up to 350).

        Pass a city, zipcode or neighborhood page. Each listing carries price, address,
        beds/baths, size, year built, property type, coordinates, status, MLS id and the Redfin
        detail URL.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/redfin-search

        Args:
            url: A redfin.com city, zipcode or neighborhood page URL.
            limit: Maximum listings to return (Redfin caps one page at 350). (default 40, 1..350)
        """
        body = {
            "url": url,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/redfin/search", json=_drop_none(body))

    def property(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Redfin property's facts, remarks and photos.

        One Redfin listing: price, status, facts, MLS id, description, agents and photos. Can
        take several seconds.

        Credits: 5 (a listing with no price or address, a removed listing and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/redfin-property

        Args:
            url: A redfin.com property detail page URL.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/redfin/property", json=_drop_none(body))


class Realtor:
    """Realtor.com: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: Optional[str] = None,
        url: Optional[str] = None,
        status: Optional[str] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        beds_min: Optional[int] = None,
        beds_max: Optional[int] = None,
        baths_min: Optional[int] = None,
        baths_max: Optional[int] = None,
        sqft_min: Optional[int] = None,
        sqft_max: Optional[int] = None,
        property_type: Optional[str] = None,
        sort: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Realtor.com (US) listings by city, ZIP or URL.

        Search Realtor.com (US) homes for sale, for rent, or recently sold.

        Supports city/state, ZIP code, or a realtor.com search URL, with price, beds, baths,
        sqft, property-type, sort, and offset pagination filters.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/realtor-search

        Args:
            location: US city/state, ZIP code, or neighborhood (e.g. 'Austin, TX', '78701'). Required unless
                url is given.
            url: A realtor.com search page URL; overrides location.
            status: Listing status: 'for_sale', 'for_rent', or 'sold'. (default 'for_sale')
            price_min: Minimum price in USD.
            price_max: Maximum price in USD.
            beds_min: Minimum bedrooms.
            beds_max: Maximum bedrooms.
            baths_min: Minimum bathrooms.
            baths_max: Maximum bathrooms.
            sqft_min: Minimum square footage.
            sqft_max: Maximum square footage.
            property_type: Optional property type filter.
            sort: Sort order: 'relevant', 'price_asc', 'price_desc', or 'newest'. (default 'relevant')
            limit: Maximum listings to return (1..200). (default 20, 1..200)
            offset: Pagination offset (0..10000). (default 0, 0..10000)
        """
        body = {
            "location": location,
            "url": url,
            "status": status,
            "price_min": price_min,
            "price_max": price_max,
            "beds_min": beds_min,
            "beds_max": beds_max,
            "baths_min": baths_min,
            "baths_max": baths_max,
            "sqft_min": sqft_min,
            "sqft_max": sqft_max,
            "property_type": property_type,
            "sort": sort,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/realtor/search", json=_drop_none(body))

    def property(
        self,
        *,
        property_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Realtor.com (US) property's full record.

        One Realtor.com (US) property by property_id or listing URL.

        Returns pricing, HOA fee, address, coordinates, description, categorized details,
        photos, advertisers, tax history, property history, and nearby schools. An unknown
        property is a free 404.

        Credits: 2 (an unknown property and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/realtor-property

        Args:
            property_id: Numeric Realtor.com property_id (e.g. '8102930727').
            url: A realtor.com property detail URL.
        """
        body = {
            "property_id": property_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/realtor/property", json=_drop_none(body))


class Crexi:
    """Crexi: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        mode: Optional[Union[Literal["sale", "lease"], str]] = None,
        location: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        zip_code: Optional[str] = None,
        property_types: Optional[List[str]] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        min_cap_rate: Optional[float] = None,
        max_cap_rate: Optional[float] = None,
        min_sqft: Optional[int] = None,
        max_sqft: Optional[int] = None,
        bounds: Optional[t.CrexiBounds] = None,
        include_unpriced: Optional[bool] = None,
        sort: Optional[Union[Literal["rank", "price", "newest", "updated", "sqft", "cap_rate", "rate"], str]] = None,
        sort_direction: Optional[Union[Literal["desc", "asc"], str]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Crexi commercial real-estate search (for sale or for lease).

        Search Crexi commercial listings (for sale or for lease).

        Supports filtering by location (city, state, ZIP, or bounding box), property types
        (Retail, Office, Industrial, Multifamily, Land, Hospitality, etc.), price/rate, cap
        rate, square footage, sort order and pagination. Empty results are free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crexi-search

        Args:
            mode: Listing transaction type: 'sale' or 'lease'. (default 'sale')
            location: Free-text US location: 'Austin, TX', 'TX', 'Texas', or '78701'.
            city: City filter (overrides city in location).
            state: US state code or name, e.g. 'TX'.
            zip_code: 5-digit US ZIP code.
            property_types: Commercial property types: Retail, Office, Industrial, Multifamily, Land, Hospitality,
                Mixed Use, etc.
            min_price: Minimum asking price (sale) or rate (lease).
            max_price: Maximum asking price (sale) or rate (lease).
            min_cap_rate: Minimum cap rate (%) for sale listings.
            max_cap_rate: Maximum cap rate (%) for sale listings.
            min_sqft: Minimum square footage.
            max_sqft: Maximum square footage.
            bounds: Optional map bounding box.
            include_unpriced: Include unpriced / undisclosed-rate listings. (default true)
            sort: Sort order. (default 'rank')
            sort_direction: Sort direction. (default 'desc')
            limit: Maximum listings to return (1-100). (default 20, 1..100)
            offset: Pagination offset. (default 0, 0..10000)
        """
        body = {
            "mode": mode,
            "location": location,
            "city": city,
            "state": state,
            "zip_code": zip_code,
            "property_types": property_types,
            "min_price": min_price,
            "max_price": max_price,
            "min_cap_rate": min_cap_rate,
            "max_cap_rate": max_cap_rate,
            "min_sqft": min_sqft,
            "max_sqft": max_sqft,
            "bounds": bounds,
            "include_unpriced": include_unpriced,
            "sort": sort,
            "sort_direction": sort_direction,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/crexi/search", json=_drop_none(body))

    def property(
        self,
        *,
        url: Optional[str] = None,
        property_id: Optional[int] = None,
        mode: Optional[Union[Literal["sale", "lease"], str]] = None,
        include_brokers: Optional[bool] = None,
        include_gallery: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Crexi commercial property's facts, highlights, brokers and photos.

        Fetch one Crexi commercial listing by URL or property_id.

        Returns asking price or lease rate, cap rate, NOI, square footage, lot size, property
        types/subtypes, investment highlights, marketing description, brokers, broker of record,
        spaces (for lease) and gallery photos.

        Credits: 2 (an unknown property and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crexi-property

        Args:
            url: A crexi.com property URL (/properties/<id> or /lease/properties/<id>).
            property_id: Crexi numeric asset id (from /v1/crexi/search).
            mode: Transaction mode ('sale' or 'lease'). Inferred from url when omitted; defaults to 'sale'
                with property_id.
            include_brokers: Fetch listing broker contacts. (default true)
            include_gallery: Fetch full property photo gallery. (default true)
        """
        body = {
            "url": url,
            "property_id": property_id,
            "mode": mode,
            "include_brokers": include_brokers,
            "include_gallery": include_gallery,
        }
        return self._client.request("POST", "/v1/crexi/property", json=_drop_none(body))


class Streeteasy:
    """StreetEasy: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        mode: Optional[Union[Literal["rent", "sale"], str]] = None,
        area: Optional[str] = None,
        page: Optional[int] = None,
        status: Optional[Union[Literal["open", "closed"], str]] = None,
        sort: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """StreetEasy NYC rentals or sales in one area.

        `mode` is `rent` or `sale` (default `rent`). `area` is an area slug such as `brooklyn` or `park-slope`, or a StreetEasy search link, and is New York City only (default `brooklyn`). `status` is `open` or `closed` (default `open`). `sort` is a StreetEasy sort name such as `price_desc`. `page` is 1 to 100 (default 1); StreetEasy caps search at 100 pages. One upstream page is about 14 rentals or about 38 sales.

        `max_results` (1 to 200) collects that many listings from page 1 onward in one call. It reserves 2 credits for each page it may have to fetch and charges only the pages it fetches. Set `page` to 1, or leave it unset, when `max_results` is set: any other page is HTTP 422. A walk that runs out of time, or is blocked after the first page, returns the rows so far with `truncated: true` and bills `pages_fetched`.

        An empty page is HTTP 200 and is not charged. A page past the last one is HTTP 404 and
        is not charged. A block before any page is fetched is HTTP 503 with `Retry-After` and is
        not charged.

        One page of StreetEasy listings in a New York City area.

        Each listing carries rent (or price) and net-effective rent, beds,
        baths, size, full address with coordinates, status, availability,
        photos and the listing link to pass to /v1/streeteasy/listing.
        `living_area_sqft` is null when StreetEasy does not state the size.
        `no_fee` is always null here: the search page does not say whether a
        rental charges a broker fee.
        StreetEasy caps search at 100 pages (about 1,400 rentals or 3,800 sales); page through
        with `page`, narrow with `area`, `status` or `sort`, or set
        `max_results` to collect from page 1 (do not also set `page`).
        An empty page is not charged. A page past the last one is a 404
        and is not charged. A block before any page is a 503 and is not
        charged. A `max_results` walk that runs out of time, or is blocked
        after the first page, returns the rows it has (`truncated`) and
        is charged only for the pages fetched.

        Credits: 2 per page fetched (an empty page and a page past the last one are free). A
        block before any page is fetched is free. A mid-walk block returns the rows so far with
        `truncated: true` and bills `pages_fetched`. max_results reserves 2 per page it may
        fetch and charges only the pages fetched

        Reference: https://scrapercompany.com/docs/reference/streeteasy-search

        Args:
            mode: 'rent' for rentals, 'sale' for homes for sale. (default 'rent')
            area: An area slug (brooklyn, park-slope) or a StreetEasy search link. NYC only. (default
                'brooklyn')
            page: Results page (StreetEasy caps at 100). Leave this at 1 when max_results is set: that
                collection always starts at page 1. (default 1, 1..100)
            status: open (live) listings, or closed. (default 'open')
            sort: StreetEasy sort name, e.g. price_desc.
            max_results: Collect this many listings from page 1 onward (one upstream page per fetch: about 14
                rentals or 38 sales). Do not also set page.
        """
        body = {
            "mode": mode,
            "area": area,
            "page": page,
            "status": status,
            "sort": sort,
            "max_results": max_results,
        }
        return self._client.request("POST", "/v1/streeteasy/search", json=_drop_none(body))

    def building(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StreetEasy building's full record.

        `url` is one building link, `/building/<slug>` (for example `/building/solace`), as on a listing's `building`. An unknown building is HTTP 404 and is not charged. A block is HTTP 503 with `Retry-After` and is not charged.

        Everything StreetEasy publishes about one building.

        Address and area, year built, floors and unit count, description, amenities, policies
        (including pets), rental and sale availability by bedroom count, and nearby schools. An
        unknown building is a 404 and is not charged.

        Credits: 2 (an unknown building and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/streeteasy-building

        Args:
            url: A StreetEasy building link (/building/<building>), as in a listing's building.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/streeteasy/building", json=_drop_none(body))

    def agent(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StreetEasy agent's published profile.

        `url` is an agent profile link (`/profile/<id>`) or the bare profile id. The anonymous profile has no email, phone or licence number, and this response does not add them. An unknown profile is HTTP 404 and is not charged. A block is HTTP 503 with `Retry-After` and is not charged.

        What an agent's StreetEasy profile publishes anonymously.

        Name, licence display type, brokerage, bio and verified past sales/rental counts. Email,
        phone and licence number are not on the anonymous profile page (they sit behind its
        contact form), so they are not returned. An unknown profile is a 404 and is not charged.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/streeteasy-agent

        Args:
            url: A StreetEasy agent profile link (/profile/<id>) or the bare profile id.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/streeteasy/agent", json=_drop_none(body))

    def listing(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StreetEasy listing's full record.

        `url` is one listing link. A unit listing is `/building/<slug>/<unit>` (for example `/building/solace/ph16`). A house or townhouse is `/building/<slug>/sale/<id>` or `/building/<slug>/rental/<id>`. Pass the `url` from a search row. An unknown listing is HTTP 404 and is not charged. A block is HTTP 503 with `Retry-After` and is not charged.

        Everything StreetEasy publishes about one listing.

        Price (with net-effective rent, or taxes, common charges and the estimated monthly
        payment for a sale), the full description, rooms, amenities and features, photos, status
        and price history, days on market, the building and the listing office as published. An
        unknown listing is a 404 and is not charged.

        Credits: 2 (an unknown listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/streeteasy-listing

        Args:
            url: A StreetEasy listing link, as in a search result's url.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/streeteasy/listing", json=_drop_none(body))


class Apartments:
    """Apartments.com: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: str,
        min_beds: Optional[int] = None,
        max_beds: Optional[int] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        pet_friendly: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Apartments.com US rental search.

        Search Apartments.com rental properties in a US city/state.

        Returns up to 40 properties per page with listing id, name, address, rent range,
        bedrooms, specials, amenities, phone, image, and URL. Empty pages, unmatched locations
        (404), and 503 refusals are not billed.

        Credits: 5 per page (an empty page, an unknown location and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/apartments-search

        Args:
            location: US city and state ('Austin, TX', 'austin-tx') or Apartments.com city URL.
            min_beds: Minimum bedrooms (0 for studio).
            max_beds: Maximum bedrooms.
            min_price: Minimum monthly rent in USD.
            max_price: Maximum monthly rent in USD.
            pet_friendly: Optional pet filter: 'dogs', 'cats', or 'both'.
            page: Result page (1-28). (default 1, 1..28)
        """
        body = {
            "location": location,
            "min_beds": min_beds,
            "max_beds": max_beds,
            "min_price": min_price,
            "max_price": max_price,
            "pet_friendly": pet_friendly,
            "page": page,
        }
        return self._client.request("POST", "/v1/apartments/search", json=_drop_none(body))

    def property(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Apartments.com property with floor plans and units.

        Full details and floor plans for one Apartments.com property by `url`.

        Includes name, description, phone, address, coordinates, rent min/max,
        rent specials flag, every floor plan/unit (`beds`, `baths`, `rent_min`,
        `rent_max`, `sqft_min`, `sqft_max`, `available_date`), and photos.
        Unknown properties return 404 and are not billed.

        Credits: 5 (an unknown property and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/apartments-property

        Args:
            url: An apartments.com property URL matching https://www.apartments.com/<slug>/<listing_id>/.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/apartments/property", json=_drop_none(body))


class Domain:
    """Domain: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def locations(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find Domain location slugs by place name.

        Domain.com.au suburbs, areas and regions for a place name, from the site's own search
        box, with the `slug` `POST /v1/domain/search` takes as `location`. A trailing state or
        postcode narrows the match (`Surry Hills NSW`); a bare postcode lists its suburbs. No
        match is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domain-locations

        Args:
            query: Suburb, area, region or postcode, e.g. `Bondi Beach`, `Surry Hills NSW`, `3000`.
            limit: Most results returned. (default 10, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/domain/locations", json=_drop_none(body))

    def search(
        self,
        *,
        location: str,
        mode: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Domain.com.au listings.

        One page of Domain listings.

        `location` is a Domain slug or a place name (`Bondi Beach`), which is
        resolved with `POST /v1/domain/locations` first. This call can take
        several seconds. Prices stay as Domain's
        display text — ranges and slogans are never parsed into a number.

        Credits: 3 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domain-search

        Args:
            location: Domain location slug (`sydney-nsw-2000`, `eastern-suburbs-nsw`) or a place name (`Bondi
                Beach`, `Surry Hills NSW`), resolved to the first match of `POST /v1/domain/locations`.
            mode: sale or rent. (default 'sale')
            page: Result page. (default 1, 1..200)
        """
        body = {
            "location": location,
            "mode": mode,
            "page": page,
        }
        return self._client.request("POST", "/v1/domain/search", json=_drop_none(body))


class Fotocasa:
    """Fotocasa Spain: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: Optional[str] = None,
        operation: Optional[str] = None,
        property_type: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_rooms: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.FotocasaSearchResponse]":
        """Search 500,000+ Spanish homes for sale & rent on Fotocasa with agency phones, prices and sqm.

        Search Spanish real estate listings on Fotocasa by city/province, buy/rent, price, and
        rooms.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fotocasa-search

        Args:
            location: Spanish city/province (`madrid`, `barcelona`, `valencia`, `malaga`, `alicante`,
                `sevilla`, `mallorca`, `zaragoza`, `spain`) or 9-part Fotocasa `combinedLocationIds`.
                (default 'madrid')
            operation: Transaction type: `buy` or `rent`. (default 'buy')
            property_type: Property category: `home`, `commercial`, `office`, `garage`, or `land`. (default 'home')
            min_price: Optional minimum price in EUR.
            max_price: Optional maximum price in EUR.
            min_rooms: Optional minimum bedrooms.
            page: 1-based page number. (default 1, 1..100)
            limit: Properties per page (1-30). (default 30, 1..30)
        """
        body = {
            "location": location,
            "operation": operation,
            "property_type": property_type,
            "min_price": min_price,
            "max_price": max_price,
            "min_rooms": min_rooms,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/fotocasa/search", json=_drop_none(body))


class Onthemarket:
    """OnTheMarket: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        mode: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_bedrooms: Optional[int] = None,
        location: Optional[str] = None,
        place: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """OnTheMarket sale or rent listings.

        One page (up to 30) of OnTheMarket listings, for sale or to rent.

        `location` is turned into OnTheMarket's place slug (`St Albans` ->
        `st-albans`), or pass `place`. Prices are OnTheMarket's display text;
        `price` is its number when the text is one amount (with `price_period`
        for rents). An unknown place is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/onthemarket-search

        Args:
            mode: sale or rent. (default 'sale')
            min_price: Minimum price (GBP; per month for rent).
            max_price: Maximum price (GBP; per month for rent).
            min_bedrooms: Minimum bedrooms.
            location: Place name, turned into OnTheMarket's slug (St Albans -> st-albans). Ignored when place
                is supplied.
            place: OnTheMarket place slug from its URLs, e.g. st-albans.
            page: Result page. (default 1, 1..50)
        """
        body = {
            "mode": mode,
            "min_price": min_price,
            "max_price": max_price,
            "min_bedrooms": min_bedrooms,
            "location": location,
            "place": place,
            "page": page,
        }
        return self._client.request("POST", "/v1/onthemarket/search", json=_drop_none(body))


class Otodom:
    """Otodom Poland Property: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: Optional[str] = None,
        transaction: Optional[str] = None,
        property_type: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        area_min: Optional[int] = None,
        area_max: Optional[int] = None,
    ) -> "ApiResponse[t.OtodomSearchResponse]":
        """Search Polish real estate listings for sale or rent on Otodom.pl.

        Search apartments, houses, land, and commercial properties in Poland on Otodom.pl.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/otodom-search

        Args:
            location: Polish city shortcut ('warszawa', 'krakow', 'wroclaw', 'gdansk', 'poznan', 'lodz',
                'katowice') or Otodom voivodeship/city path (e.g. 'mazowieckie/warszawa'). (default
                'warszawa')
            transaction: Listing type: 'buy' (or 'sprzedaz') or 'rent' (or 'wynajem'). (default 'buy')
            property_type: Property type: 'apartment', 'house', 'land', 'commercial', or 'room'. (default
                'apartment')
            page: Result page number (1-100). (default 1, 1..100)
            limit: Maximum listings to return per page (1-72). (default 36, 1..72)
            price_min: Optional minimum price in PLN.
            price_max: Optional maximum price in PLN.
            area_min: Optional minimum area in square meters.
            area_max: Optional maximum area in square meters.
        """
        body = {
            "location": location,
            "transaction": transaction,
            "property_type": property_type,
            "page": page,
            "limit": limit,
            "price_min": price_min,
            "price_max": price_max,
            "area_min": area_min,
            "area_max": area_max,
        }
        return self._client.request("POST", "/v1/otodom/search", json=_drop_none(body))


class Properati:
    """Properati: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        country: Optional[Union[Literal["ar", "co", "ec", "pe"], str]] = None,
        operation: Optional[Union[Literal["venta", "alquiler", "arriendo", "sale", "rent"], str]] = None,
        location: Optional[str] = None,
        property_type: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Properati LATAM real estate listings.

        Search Properati properties for sale or rent across Argentina, Colombia, Ecuador, and
        Peru.

        Credits: 2 per page of up to 30 listings (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/properati-search

        Args:
            country: LATAM country site: ar (Argentina), co (Colombia), ec (Ecuador), or pe (Peru). (default
                'ar')
            operation: Listing transaction type (venta/sale or alquiler/arriendo/rent). (default 'venta')
            location: Optional city or region slug (e.g. 'capital-federal', 'quito', 'lima', 'antioquia-
                colombia').
            property_type: Optional property type slug (e.g. 'departamento', 'apartamento', 'casa', 'oficina').
            page: Result page (1-based, up to 30 listings per page). (default 1, 1..100)
        """
        body = {
            "country": country,
            "operation": operation,
            "location": location,
            "property_type": property_type,
            "page": page,
        }
        return self._client.request("POST", "/v1/properati/search", json=_drop_none(body))

    def listing(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full details for one Properati property listing.

        Fetch full property details, description, price, features, agency, and photos from a
        Properati listing URL.

        Credits: 2 (an unknown or removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/properati-listing

        Args:
            url: Full Properati listing URL (properati.com.{ar,co,ec,pe}/detalle/...).
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/properati/listing", json=_drop_none(body))


class Rightmove:
    """Rightmove: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: Optional[str] = None,
        location_identifier: Optional[str] = None,
        page: Optional[int] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_bedrooms: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Rightmove sale listings.

        One page (24) of Rightmove sale listings.

        `location` resolves through Rightmove's own typeahead, or pass a
        ready `location_identifier`. Each listing carries the asking price
        with its display text, address, bedrooms, type and coordinates.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rightmove-search

        Args:
            location: Place name, resolved via Rightmove's own place search. Ignored when location_identifier
                is supplied.
            location_identifier: Rightmove TYPE^id identifier, e.g. REGION^87490.
            page: Result page. (default 1, 1..100)
            min_price: Minimum price (GBP).
            max_price: Maximum price (GBP).
            min_bedrooms: Minimum bedrooms.
        """
        body = {
            "location": location,
            "location_identifier": location_identifier,
            "page": page,
            "min_price": min_price,
            "max_price": max_price,
            "min_bedrooms": min_bedrooms,
        }
        return self._client.request("POST", "/v1/rightmove/search", json=_drop_none(body))


class UsRealEstateAgents:
    """US Real Estate Agents: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        state: Union[Literal["NY", "CO", "CA", "CT", "TX", "DE", "PA"], str],
        name: Optional[str] = None,
        city: Optional[str] = None,
        brokerage: Optional[str] = None,
        license_number: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[t.UsRealEstateAgentsSearchResponse]":
        """Search US licensed real estate agents and brokers across NY, CO, CA, CT, TX, DE, and PA.

        Search official US state real estate licensing registries by state, name, city,
        brokerage, or license number.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-real-estate-agents-search

        Args:
            state: Two-letter US state code: NY, CO, CA, CT, TX, DE, or PA.
            name: Licensee name or last name.
            city: Business or mailing city.
            brokerage: Brokerage or company name (NY, CO, CT).
            license_number: State real estate license number.
            limit: Maximum licensees to return (1-200). (default 25, 1..200)
            offset: Pagination offset (NY, CO, CT). (default 0, 0..10000)
        """
        body = {
            "state": state,
            "name": name,
            "city": city,
            "brokerage": brokerage,
            "license_number": license_number,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request(
            "POST",
            "/v1/us_real_estate_agents/search",
            json=_drop_none(body),
        )


class Zoopla:
    """Zoopla: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        mode: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_bedrooms: Optional[int] = None,
        location: Optional[str] = None,
        area: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Zoopla sale or rent listings.

        One page (25) of Zoopla listings, for sale or to rent.

        `location` resolves through Zoopla's own search box, or pass the `area`
        slug from a Zoopla URL. Each listing carries the price as a number and
        as Zoopla's text, address, bedrooms, bathrooms, type, floor area when
        known, coordinates, agent and listing date; `total_results` is the
        count for the whole search.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zoopla-search

        Args:
            mode: sale or rent. (default 'sale')
            min_price: Minimum price (GBP; per month for rent).
            max_price: Maximum price (GBP; per month for rent).
            min_bedrooms: Minimum bedrooms.
            location: Place name or postcode, resolved via Zoopla's own search box. Ignored when area is
                supplied.
            area: Zoopla area slug from its URLs, e.g. bristol or london/islington.
            page: Result page. (default 1, 1..40)
        """
        body = {
            "mode": mode,
            "min_price": min_price,
            "max_price": max_price,
            "min_bedrooms": min_bedrooms,
            "location": location,
            "area": area,
            "page": page,
        }
        return self._client.request("POST", "/v1/zoopla/search", json=_drop_none(body))


class AsyncZillow:
    """Zillow: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: Optional[str] = None,
        url: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Zillow for-sale homes by location.

        One Zillow search page (~40 listings).

        Each listing carries price, address, beds/baths, size, status, coordinates, photo and
        the detail URL. Pass a location name or a Zillow search URL.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zillow-search

        Args:
            location: US location name, e.g. 'Chicago, IL'. Needed unless url is given.
            url: A zillow.com search page URL; overrides location.
            limit: Maximum listings to return. (default 40, 1..200)
        """
        body = {
            "location": location,
            "url": url,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/zillow/search", json=_drop_none(body))

    async def property(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Zillow property's facts, description and photos.

        One Zillow listing: price, status, facts, description, HOA and photos. Can take several
        seconds.

        Credits: 2 (a listing with no price or address, a removed listing and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/zillow-property

        Args:
            url: A zillow.com property detail page URL.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/zillow/property", json=_drop_none(body))


class AsyncRedfin:
    """Redfin: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        url: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Redfin for-sale homes by city, ZIP or neighborhood.

        One page of active Redfin listings (up to 350).

        Pass a city, zipcode or neighborhood page. Each listing carries price, address,
        beds/baths, size, year built, property type, coordinates, status, MLS id and the Redfin
        detail URL.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/redfin-search

        Args:
            url: A redfin.com city, zipcode or neighborhood page URL.
            limit: Maximum listings to return (Redfin caps one page at 350). (default 40, 1..350)
        """
        body = {
            "url": url,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/redfin/search", json=_drop_none(body))

    async def property(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Redfin property's facts, remarks and photos.

        One Redfin listing: price, status, facts, MLS id, description, agents and photos. Can
        take several seconds.

        Credits: 5 (a listing with no price or address, a removed listing and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/redfin-property

        Args:
            url: A redfin.com property detail page URL.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/redfin/property", json=_drop_none(body))


class AsyncRealtor:
    """Realtor.com: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: Optional[str] = None,
        url: Optional[str] = None,
        status: Optional[str] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        beds_min: Optional[int] = None,
        beds_max: Optional[int] = None,
        baths_min: Optional[int] = None,
        baths_max: Optional[int] = None,
        sqft_min: Optional[int] = None,
        sqft_max: Optional[int] = None,
        property_type: Optional[str] = None,
        sort: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Realtor.com (US) listings by city, ZIP or URL.

        Search Realtor.com (US) homes for sale, for rent, or recently sold.

        Supports city/state, ZIP code, or a realtor.com search URL, with price, beds, baths,
        sqft, property-type, sort, and offset pagination filters.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/realtor-search

        Args:
            location: US city/state, ZIP code, or neighborhood (e.g. 'Austin, TX', '78701'). Required unless
                url is given.
            url: A realtor.com search page URL; overrides location.
            status: Listing status: 'for_sale', 'for_rent', or 'sold'. (default 'for_sale')
            price_min: Minimum price in USD.
            price_max: Maximum price in USD.
            beds_min: Minimum bedrooms.
            beds_max: Maximum bedrooms.
            baths_min: Minimum bathrooms.
            baths_max: Maximum bathrooms.
            sqft_min: Minimum square footage.
            sqft_max: Maximum square footage.
            property_type: Optional property type filter.
            sort: Sort order: 'relevant', 'price_asc', 'price_desc', or 'newest'. (default 'relevant')
            limit: Maximum listings to return (1..200). (default 20, 1..200)
            offset: Pagination offset (0..10000). (default 0, 0..10000)
        """
        body = {
            "location": location,
            "url": url,
            "status": status,
            "price_min": price_min,
            "price_max": price_max,
            "beds_min": beds_min,
            "beds_max": beds_max,
            "baths_min": baths_min,
            "baths_max": baths_max,
            "sqft_min": sqft_min,
            "sqft_max": sqft_max,
            "property_type": property_type,
            "sort": sort,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/realtor/search", json=_drop_none(body))

    async def property(
        self,
        *,
        property_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Realtor.com (US) property's full record.

        One Realtor.com (US) property by property_id or listing URL.

        Returns pricing, HOA fee, address, coordinates, description, categorized details,
        photos, advertisers, tax history, property history, and nearby schools. An unknown
        property is a free 404.

        Credits: 2 (an unknown property and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/realtor-property

        Args:
            property_id: Numeric Realtor.com property_id (e.g. '8102930727').
            url: A realtor.com property detail URL.
        """
        body = {
            "property_id": property_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/realtor/property", json=_drop_none(body))


class AsyncCrexi:
    """Crexi: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        mode: Optional[Union[Literal["sale", "lease"], str]] = None,
        location: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        zip_code: Optional[str] = None,
        property_types: Optional[List[str]] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        min_cap_rate: Optional[float] = None,
        max_cap_rate: Optional[float] = None,
        min_sqft: Optional[int] = None,
        max_sqft: Optional[int] = None,
        bounds: Optional[t.CrexiBounds] = None,
        include_unpriced: Optional[bool] = None,
        sort: Optional[Union[Literal["rank", "price", "newest", "updated", "sqft", "cap_rate", "rate"], str]] = None,
        sort_direction: Optional[Union[Literal["desc", "asc"], str]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Crexi commercial real-estate search (for sale or for lease).

        Search Crexi commercial listings (for sale or for lease).

        Supports filtering by location (city, state, ZIP, or bounding box), property types
        (Retail, Office, Industrial, Multifamily, Land, Hospitality, etc.), price/rate, cap
        rate, square footage, sort order and pagination. Empty results are free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crexi-search

        Args:
            mode: Listing transaction type: 'sale' or 'lease'. (default 'sale')
            location: Free-text US location: 'Austin, TX', 'TX', 'Texas', or '78701'.
            city: City filter (overrides city in location).
            state: US state code or name, e.g. 'TX'.
            zip_code: 5-digit US ZIP code.
            property_types: Commercial property types: Retail, Office, Industrial, Multifamily, Land, Hospitality,
                Mixed Use, etc.
            min_price: Minimum asking price (sale) or rate (lease).
            max_price: Maximum asking price (sale) or rate (lease).
            min_cap_rate: Minimum cap rate (%) for sale listings.
            max_cap_rate: Maximum cap rate (%) for sale listings.
            min_sqft: Minimum square footage.
            max_sqft: Maximum square footage.
            bounds: Optional map bounding box.
            include_unpriced: Include unpriced / undisclosed-rate listings. (default true)
            sort: Sort order. (default 'rank')
            sort_direction: Sort direction. (default 'desc')
            limit: Maximum listings to return (1-100). (default 20, 1..100)
            offset: Pagination offset. (default 0, 0..10000)
        """
        body = {
            "mode": mode,
            "location": location,
            "city": city,
            "state": state,
            "zip_code": zip_code,
            "property_types": property_types,
            "min_price": min_price,
            "max_price": max_price,
            "min_cap_rate": min_cap_rate,
            "max_cap_rate": max_cap_rate,
            "min_sqft": min_sqft,
            "max_sqft": max_sqft,
            "bounds": bounds,
            "include_unpriced": include_unpriced,
            "sort": sort,
            "sort_direction": sort_direction,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/crexi/search", json=_drop_none(body))

    async def property(
        self,
        *,
        url: Optional[str] = None,
        property_id: Optional[int] = None,
        mode: Optional[Union[Literal["sale", "lease"], str]] = None,
        include_brokers: Optional[bool] = None,
        include_gallery: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Crexi commercial property's facts, highlights, brokers and photos.

        Fetch one Crexi commercial listing by URL or property_id.

        Returns asking price or lease rate, cap rate, NOI, square footage, lot size, property
        types/subtypes, investment highlights, marketing description, brokers, broker of record,
        spaces (for lease) and gallery photos.

        Credits: 2 (an unknown property and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crexi-property

        Args:
            url: A crexi.com property URL (/properties/<id> or /lease/properties/<id>).
            property_id: Crexi numeric asset id (from /v1/crexi/search).
            mode: Transaction mode ('sale' or 'lease'). Inferred from url when omitted; defaults to 'sale'
                with property_id.
            include_brokers: Fetch listing broker contacts. (default true)
            include_gallery: Fetch full property photo gallery. (default true)
        """
        body = {
            "url": url,
            "property_id": property_id,
            "mode": mode,
            "include_brokers": include_brokers,
            "include_gallery": include_gallery,
        }
        return await self._client.request("POST", "/v1/crexi/property", json=_drop_none(body))


class AsyncStreeteasy:
    """StreetEasy: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        mode: Optional[Union[Literal["rent", "sale"], str]] = None,
        area: Optional[str] = None,
        page: Optional[int] = None,
        status: Optional[Union[Literal["open", "closed"], str]] = None,
        sort: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """StreetEasy NYC rentals or sales in one area.

        `mode` is `rent` or `sale` (default `rent`). `area` is an area slug such as `brooklyn` or `park-slope`, or a StreetEasy search link, and is New York City only (default `brooklyn`). `status` is `open` or `closed` (default `open`). `sort` is a StreetEasy sort name such as `price_desc`. `page` is 1 to 100 (default 1); StreetEasy caps search at 100 pages. One upstream page is about 14 rentals or about 38 sales.

        `max_results` (1 to 200) collects that many listings from page 1 onward in one call. It reserves 2 credits for each page it may have to fetch and charges only the pages it fetches. Set `page` to 1, or leave it unset, when `max_results` is set: any other page is HTTP 422. A walk that runs out of time, or is blocked after the first page, returns the rows so far with `truncated: true` and bills `pages_fetched`.

        An empty page is HTTP 200 and is not charged. A page past the last one is HTTP 404 and
        is not charged. A block before any page is fetched is HTTP 503 with `Retry-After` and is
        not charged.

        One page of StreetEasy listings in a New York City area.

        Each listing carries rent (or price) and net-effective rent, beds,
        baths, size, full address with coordinates, status, availability,
        photos and the listing link to pass to /v1/streeteasy/listing.
        `living_area_sqft` is null when StreetEasy does not state the size.
        `no_fee` is always null here: the search page does not say whether a
        rental charges a broker fee.
        StreetEasy caps search at 100 pages (about 1,400 rentals or 3,800 sales); page through
        with `page`, narrow with `area`, `status` or `sort`, or set
        `max_results` to collect from page 1 (do not also set `page`).
        An empty page is not charged. A page past the last one is a 404
        and is not charged. A block before any page is a 503 and is not
        charged. A `max_results` walk that runs out of time, or is blocked
        after the first page, returns the rows it has (`truncated`) and
        is charged only for the pages fetched.

        Credits: 2 per page fetched (an empty page and a page past the last one are free). A
        block before any page is fetched is free. A mid-walk block returns the rows so far with
        `truncated: true` and bills `pages_fetched`. max_results reserves 2 per page it may
        fetch and charges only the pages fetched

        Reference: https://scrapercompany.com/docs/reference/streeteasy-search

        Args:
            mode: 'rent' for rentals, 'sale' for homes for sale. (default 'rent')
            area: An area slug (brooklyn, park-slope) or a StreetEasy search link. NYC only. (default
                'brooklyn')
            page: Results page (StreetEasy caps at 100). Leave this at 1 when max_results is set: that
                collection always starts at page 1. (default 1, 1..100)
            status: open (live) listings, or closed. (default 'open')
            sort: StreetEasy sort name, e.g. price_desc.
            max_results: Collect this many listings from page 1 onward (one upstream page per fetch: about 14
                rentals or 38 sales). Do not also set page.
        """
        body = {
            "mode": mode,
            "area": area,
            "page": page,
            "status": status,
            "sort": sort,
            "max_results": max_results,
        }
        return await self._client.request("POST", "/v1/streeteasy/search", json=_drop_none(body))

    async def building(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StreetEasy building's full record.

        `url` is one building link, `/building/<slug>` (for example `/building/solace`), as on a listing's `building`. An unknown building is HTTP 404 and is not charged. A block is HTTP 503 with `Retry-After` and is not charged.

        Everything StreetEasy publishes about one building.

        Address and area, year built, floors and unit count, description, amenities, policies
        (including pets), rental and sale availability by bedroom count, and nearby schools. An
        unknown building is a 404 and is not charged.

        Credits: 2 (an unknown building and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/streeteasy-building

        Args:
            url: A StreetEasy building link (/building/<building>), as in a listing's building.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/streeteasy/building", json=_drop_none(body))

    async def agent(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StreetEasy agent's published profile.

        `url` is an agent profile link (`/profile/<id>`) or the bare profile id. The anonymous profile has no email, phone or licence number, and this response does not add them. An unknown profile is HTTP 404 and is not charged. A block is HTTP 503 with `Retry-After` and is not charged.

        What an agent's StreetEasy profile publishes anonymously.

        Name, licence display type, brokerage, bio and verified past sales/rental counts. Email,
        phone and licence number are not on the anonymous profile page (they sit behind its
        contact form), so they are not returned. An unknown profile is a 404 and is not charged.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/streeteasy-agent

        Args:
            url: A StreetEasy agent profile link (/profile/<id>) or the bare profile id.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/streeteasy/agent", json=_drop_none(body))

    async def listing(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StreetEasy listing's full record.

        `url` is one listing link. A unit listing is `/building/<slug>/<unit>` (for example `/building/solace/ph16`). A house or townhouse is `/building/<slug>/sale/<id>` or `/building/<slug>/rental/<id>`. Pass the `url` from a search row. An unknown listing is HTTP 404 and is not charged. A block is HTTP 503 with `Retry-After` and is not charged.

        Everything StreetEasy publishes about one listing.

        Price (with net-effective rent, or taxes, common charges and the estimated monthly
        payment for a sale), the full description, rooms, amenities and features, photos, status
        and price history, days on market, the building and the listing office as published. An
        unknown listing is a 404 and is not charged.

        Credits: 2 (an unknown listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/streeteasy-listing

        Args:
            url: A StreetEasy listing link, as in a search result's url.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/streeteasy/listing", json=_drop_none(body))


class AsyncApartments:
    """Apartments.com: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: str,
        min_beds: Optional[int] = None,
        max_beds: Optional[int] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        pet_friendly: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Apartments.com US rental search.

        Search Apartments.com rental properties in a US city/state.

        Returns up to 40 properties per page with listing id, name, address, rent range,
        bedrooms, specials, amenities, phone, image, and URL. Empty pages, unmatched locations
        (404), and 503 refusals are not billed.

        Credits: 5 per page (an empty page, an unknown location and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/apartments-search

        Args:
            location: US city and state ('Austin, TX', 'austin-tx') or Apartments.com city URL.
            min_beds: Minimum bedrooms (0 for studio).
            max_beds: Maximum bedrooms.
            min_price: Minimum monthly rent in USD.
            max_price: Maximum monthly rent in USD.
            pet_friendly: Optional pet filter: 'dogs', 'cats', or 'both'.
            page: Result page (1-28). (default 1, 1..28)
        """
        body = {
            "location": location,
            "min_beds": min_beds,
            "max_beds": max_beds,
            "min_price": min_price,
            "max_price": max_price,
            "pet_friendly": pet_friendly,
            "page": page,
        }
        return await self._client.request("POST", "/v1/apartments/search", json=_drop_none(body))

    async def property(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Apartments.com property with floor plans and units.

        Full details and floor plans for one Apartments.com property by `url`.

        Includes name, description, phone, address, coordinates, rent min/max,
        rent specials flag, every floor plan/unit (`beds`, `baths`, `rent_min`,
        `rent_max`, `sqft_min`, `sqft_max`, `available_date`), and photos.
        Unknown properties return 404 and are not billed.

        Credits: 5 (an unknown property and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/apartments-property

        Args:
            url: An apartments.com property URL matching https://www.apartments.com/<slug>/<listing_id>/.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/apartments/property", json=_drop_none(body))


class AsyncDomain:
    """Domain: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def locations(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find Domain location slugs by place name.

        Domain.com.au suburbs, areas and regions for a place name, from the site's own search
        box, with the `slug` `POST /v1/domain/search` takes as `location`. A trailing state or
        postcode narrows the match (`Surry Hills NSW`); a bare postcode lists its suburbs. No
        match is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domain-locations

        Args:
            query: Suburb, area, region or postcode, e.g. `Bondi Beach`, `Surry Hills NSW`, `3000`.
            limit: Most results returned. (default 10, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/domain/locations", json=_drop_none(body))

    async def search(
        self,
        *,
        location: str,
        mode: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Domain.com.au listings.

        One page of Domain listings.

        `location` is a Domain slug or a place name (`Bondi Beach`), which is
        resolved with `POST /v1/domain/locations` first. This call can take
        several seconds. Prices stay as Domain's
        display text — ranges and slogans are never parsed into a number.

        Credits: 3 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domain-search

        Args:
            location: Domain location slug (`sydney-nsw-2000`, `eastern-suburbs-nsw`) or a place name (`Bondi
                Beach`, `Surry Hills NSW`), resolved to the first match of `POST /v1/domain/locations`.
            mode: sale or rent. (default 'sale')
            page: Result page. (default 1, 1..200)
        """
        body = {
            "location": location,
            "mode": mode,
            "page": page,
        }
        return await self._client.request("POST", "/v1/domain/search", json=_drop_none(body))


class AsyncFotocasa:
    """Fotocasa Spain: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: Optional[str] = None,
        operation: Optional[str] = None,
        property_type: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_rooms: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.FotocasaSearchResponse]":
        """Search 500,000+ Spanish homes for sale & rent on Fotocasa with agency phones, prices and sqm.

        Search Spanish real estate listings on Fotocasa by city/province, buy/rent, price, and
        rooms.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fotocasa-search

        Args:
            location: Spanish city/province (`madrid`, `barcelona`, `valencia`, `malaga`, `alicante`,
                `sevilla`, `mallorca`, `zaragoza`, `spain`) or 9-part Fotocasa `combinedLocationIds`.
                (default 'madrid')
            operation: Transaction type: `buy` or `rent`. (default 'buy')
            property_type: Property category: `home`, `commercial`, `office`, `garage`, or `land`. (default 'home')
            min_price: Optional minimum price in EUR.
            max_price: Optional maximum price in EUR.
            min_rooms: Optional minimum bedrooms.
            page: 1-based page number. (default 1, 1..100)
            limit: Properties per page (1-30). (default 30, 1..30)
        """
        body = {
            "location": location,
            "operation": operation,
            "property_type": property_type,
            "min_price": min_price,
            "max_price": max_price,
            "min_rooms": min_rooms,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/fotocasa/search", json=_drop_none(body))


class AsyncOnthemarket:
    """OnTheMarket: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        mode: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_bedrooms: Optional[int] = None,
        location: Optional[str] = None,
        place: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """OnTheMarket sale or rent listings.

        One page (up to 30) of OnTheMarket listings, for sale or to rent.

        `location` is turned into OnTheMarket's place slug (`St Albans` ->
        `st-albans`), or pass `place`. Prices are OnTheMarket's display text;
        `price` is its number when the text is one amount (with `price_period`
        for rents). An unknown place is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/onthemarket-search

        Args:
            mode: sale or rent. (default 'sale')
            min_price: Minimum price (GBP; per month for rent).
            max_price: Maximum price (GBP; per month for rent).
            min_bedrooms: Minimum bedrooms.
            location: Place name, turned into OnTheMarket's slug (St Albans -> st-albans). Ignored when place
                is supplied.
            place: OnTheMarket place slug from its URLs, e.g. st-albans.
            page: Result page. (default 1, 1..50)
        """
        body = {
            "mode": mode,
            "min_price": min_price,
            "max_price": max_price,
            "min_bedrooms": min_bedrooms,
            "location": location,
            "place": place,
            "page": page,
        }
        return await self._client.request("POST", "/v1/onthemarket/search", json=_drop_none(body))


class AsyncOtodom:
    """Otodom Poland Property: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: Optional[str] = None,
        transaction: Optional[str] = None,
        property_type: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        area_min: Optional[int] = None,
        area_max: Optional[int] = None,
    ) -> "ApiResponse[t.OtodomSearchResponse]":
        """Search Polish real estate listings for sale or rent on Otodom.pl.

        Search apartments, houses, land, and commercial properties in Poland on Otodom.pl.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/otodom-search

        Args:
            location: Polish city shortcut ('warszawa', 'krakow', 'wroclaw', 'gdansk', 'poznan', 'lodz',
                'katowice') or Otodom voivodeship/city path (e.g. 'mazowieckie/warszawa'). (default
                'warszawa')
            transaction: Listing type: 'buy' (or 'sprzedaz') or 'rent' (or 'wynajem'). (default 'buy')
            property_type: Property type: 'apartment', 'house', 'land', 'commercial', or 'room'. (default
                'apartment')
            page: Result page number (1-100). (default 1, 1..100)
            limit: Maximum listings to return per page (1-72). (default 36, 1..72)
            price_min: Optional minimum price in PLN.
            price_max: Optional maximum price in PLN.
            area_min: Optional minimum area in square meters.
            area_max: Optional maximum area in square meters.
        """
        body = {
            "location": location,
            "transaction": transaction,
            "property_type": property_type,
            "page": page,
            "limit": limit,
            "price_min": price_min,
            "price_max": price_max,
            "area_min": area_min,
            "area_max": area_max,
        }
        return await self._client.request("POST", "/v1/otodom/search", json=_drop_none(body))


class AsyncProperati:
    """Properati: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        country: Optional[Union[Literal["ar", "co", "ec", "pe"], str]] = None,
        operation: Optional[Union[Literal["venta", "alquiler", "arriendo", "sale", "rent"], str]] = None,
        location: Optional[str] = None,
        property_type: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Properati LATAM real estate listings.

        Search Properati properties for sale or rent across Argentina, Colombia, Ecuador, and
        Peru.

        Credits: 2 per page of up to 30 listings (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/properati-search

        Args:
            country: LATAM country site: ar (Argentina), co (Colombia), ec (Ecuador), or pe (Peru). (default
                'ar')
            operation: Listing transaction type (venta/sale or alquiler/arriendo/rent). (default 'venta')
            location: Optional city or region slug (e.g. 'capital-federal', 'quito', 'lima', 'antioquia-
                colombia').
            property_type: Optional property type slug (e.g. 'departamento', 'apartamento', 'casa', 'oficina').
            page: Result page (1-based, up to 30 listings per page). (default 1, 1..100)
        """
        body = {
            "country": country,
            "operation": operation,
            "location": location,
            "property_type": property_type,
            "page": page,
        }
        return await self._client.request("POST", "/v1/properati/search", json=_drop_none(body))

    async def listing(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full details for one Properati property listing.

        Fetch full property details, description, price, features, agency, and photos from a
        Properati listing URL.

        Credits: 2 (an unknown or removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/properati-listing

        Args:
            url: Full Properati listing URL (properati.com.{ar,co,ec,pe}/detalle/...).
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/properati/listing", json=_drop_none(body))


class AsyncRightmove:
    """Rightmove: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: Optional[str] = None,
        location_identifier: Optional[str] = None,
        page: Optional[int] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_bedrooms: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Rightmove sale listings.

        One page (24) of Rightmove sale listings.

        `location` resolves through Rightmove's own typeahead, or pass a
        ready `location_identifier`. Each listing carries the asking price
        with its display text, address, bedrooms, type and coordinates.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rightmove-search

        Args:
            location: Place name, resolved via Rightmove's own place search. Ignored when location_identifier
                is supplied.
            location_identifier: Rightmove TYPE^id identifier, e.g. REGION^87490.
            page: Result page. (default 1, 1..100)
            min_price: Minimum price (GBP).
            max_price: Maximum price (GBP).
            min_bedrooms: Minimum bedrooms.
        """
        body = {
            "location": location,
            "location_identifier": location_identifier,
            "page": page,
            "min_price": min_price,
            "max_price": max_price,
            "min_bedrooms": min_bedrooms,
        }
        return await self._client.request("POST", "/v1/rightmove/search", json=_drop_none(body))


class AsyncUsRealEstateAgents:
    """US Real Estate Agents: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        state: Union[Literal["NY", "CO", "CA", "CT", "TX", "DE", "PA"], str],
        name: Optional[str] = None,
        city: Optional[str] = None,
        brokerage: Optional[str] = None,
        license_number: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[t.UsRealEstateAgentsSearchResponse]":
        """Search US licensed real estate agents and brokers across NY, CO, CA, CT, TX, DE, and PA.

        Search official US state real estate licensing registries by state, name, city,
        brokerage, or license number.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-real-estate-agents-search

        Args:
            state: Two-letter US state code: NY, CO, CA, CT, TX, DE, or PA.
            name: Licensee name or last name.
            city: Business or mailing city.
            brokerage: Brokerage or company name (NY, CO, CT).
            license_number: State real estate license number.
            limit: Maximum licensees to return (1-200). (default 25, 1..200)
            offset: Pagination offset (NY, CO, CT). (default 0, 0..10000)
        """
        body = {
            "state": state,
            "name": name,
            "city": city,
            "brokerage": brokerage,
            "license_number": license_number,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request(
            "POST",
            "/v1/us_real_estate_agents/search",
            json=_drop_none(body),
        )


class AsyncZoopla:
    """Zoopla: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        mode: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_bedrooms: Optional[int] = None,
        location: Optional[str] = None,
        area: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Zoopla sale or rent listings.

        One page (25) of Zoopla listings, for sale or to rent.

        `location` resolves through Zoopla's own search box, or pass the `area`
        slug from a Zoopla URL. Each listing carries the price as a number and
        as Zoopla's text, address, bedrooms, bathrooms, type, floor area when
        known, coordinates, agent and listing date; `total_results` is the
        count for the whole search.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zoopla-search

        Args:
            mode: sale or rent. (default 'sale')
            min_price: Minimum price (GBP; per month for rent).
            max_price: Maximum price (GBP; per month for rent).
            min_bedrooms: Minimum bedrooms.
            location: Place name or postcode, resolved via Zoopla's own search box. Ignored when area is
                supplied.
            area: Zoopla area slug from its URLs, e.g. bristol or london/islington.
            page: Result page. (default 1, 1..40)
        """
        body = {
            "mode": mode,
            "min_price": min_price,
            "max_price": max_price,
            "min_bedrooms": min_bedrooms,
            "location": location,
            "area": area,
            "page": page,
        }
        return await self._client.request("POST", "/v1/zoopla/search", json=_drop_none(body))
