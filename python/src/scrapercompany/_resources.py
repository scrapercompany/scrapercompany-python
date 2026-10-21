"""Resource classes: one method per API operation.

AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand.
"""



# ruff: noqa
# fmt: off



from __future__ import annotations



from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union



from . import types as t
from ._transport import AsyncTransport, SyncTransport
from ._utils import _drop_none, _new_idempotency_key, _quote



if TYPE_CHECKING:
    from ._response import ApiResponse



class GoogleHotels:
    """Google Hotels: https://scrapercompany.com/google-hotels-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def find_property(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        market: Optional[Union[t.CountryMarket, str]] = None,
        fallback_markets: Optional[List[str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        limit: Optional[int] = None,
        verify: Optional[bool] = None,
    ) -> "ApiResponse[t.SearchResponse]":
        """Find a property token by name.

        Resolve a hotel name to candidate property tokens.

        Verification is on by default: each candidate is checked with a calendar lookup (slower,
        but no extra credits; a search costs 2 credits). That is the right default for
        onboarding: a wrong token yields rates that are entirely plausible and belong to a
        different hotel. Turn it off only when a human is going to confirm the choice anyway.

        Not a hot path — tokens are stable, so resolve once and store the result. Google
        rate-limits search more aggressively than the calendar.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/search

        Args:
            name: Property name as a guest would type it. Fuzzy — exact punctuation does not matter.
            city: Strongly recommended. Without it a common brand name matches the wrong city.
            market: ISO country/Google market to try first, e.g. `US`, `MX`, `GD`. Search accepts markets
                beyond the pricing markets listed by `GET /v1/markets` because property tokens are
                global; the response reports where it matched.
            fallback_markets: Markets tried in order only when the requested market returns zero candidates. Defaults
                to `US`, which often indexes Caribbean properties absent from their local Google market.
                Pass `[]` to disable fallback. The response always reports `attempted_markets`,
                `matched_market`, and `market_fallback_used`. (default ["US"])
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum.
            limit: Candidates to return, best match first. (default 5, 1..10)
            verify: Fetch each candidate to confirm the token resolves and read back its real name. Slower,
                far fewer wrong matches. (default true)
        """
        body = {
            "name": name,
            "city": city,
            "market": market,
            "fallback_markets": fallback_markets,
            "currency": currency,
            "limit": limit,
            "verify": verify,
        }
        return self._client.request("POST", "/v1/search", json=_drop_none(body))

    def calendar(
        self,
        *,
        token: str,
        market: Optional[Union[t.Market52, str]] = None,
        country: Optional[Union[t.Country, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        days: Optional[int] = None,
        start: Optional[str] = None,
        adults: Optional[int] = None,
        los: Optional[int] = None,
        rates_include_tax: Optional[bool] = None,
        is_hostel: Optional[bool] = None,
        probe_min_stay: Optional[bool] = None,
        basis: Optional[Union[Literal["cheapest", "mainstream"], str]] = None,
        verify_sources: Optional[int] = None,
    ) -> "ApiResponse[t.CalendarResponse]":
        """Price a forward horizon in one call.

        Forward horizon of nightly rates — the cheap bulk path.

        Credits: 8, plus 5 per night with `basis: mainstream` and 5 per `verify_sources`
        spot-check (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/calendar

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            country: Two-letter `gl` override. Normally set by `market`.
            currency: ISO currency for the returned prices.
            days: Nights to price, starting at `start`. Max 330. (default 90, 1..330)
            start: First stay date. Defaults to tomorrow.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            los: Length of stay per quote. Nightly price genuinely moves with LOS. (default 1, 1..30)
            rates_include_tax: Overrides the market default; pass the property's own setting
            is_hostel: Hostels are priced per bed rather than per room, so occupancy changes the rate
                differently. Set this and the per-person maths is applied. (default false)
            probe_min_stay: Re-ask for any night that will not price as a single night. Google returns a two-night-
                minimum night identically to a sold-out one — empty, with no reason and no min-stay
                field — so without this, weekends silently vanish. On a beach market in August that was
                every Friday and Saturday on half the comp set. Filled rows carry `min_length_of_stay`
                and a per-night rate derived from the longer stay. Costs one extra call per probe level,
                not per date. (default true)
            basis: What the nightly figure should mean. **`cheapest` (default)** is the fast calendar path:
                one small request for the whole horizon. It returns Google's lowest bookable rate,
                including aggregators. The base/fees/taxes/total split and SERP-compatible
                `rate_before_taxes_with_fees` remain populated. **`mainstream`** also returns
                `rate_mainstream_total` / `rate_mainstream_base` / `mainstream_source` /
                `aggregator_discount` — the cheapest rate on Booking, Expedia, Hotels.com, Priceline,
                Tripadvisor or Agoda, which is what a comp-set audit means by 'the OTA rate'.
                `rate_total` is left untouched, so both bases are available. This is intentionally
                expensive: it samples multi-megabyte offers pages and, when an aggregator sets the
                floor, re-prices each date. Measured on a 14-day request it took about 8s versus 0.4s
                for `cheapest`; use it selectively. `basis_applied` reports which path ran. (default
                'cheapest')
            verify_sources: Spot-check this many nights against the per-OTA offers page and return a `source_check`
                block. The Google calendar gives one price per night and never says which source it came
                from — usually a mainstream OTA, but where a discounter undercuts them it reports the
                discounter. Measured on four properties: three matched the cheapest mainstream OTA to
                the cent, the fourth's figure was Super.com's at 15% under. Costs one ~3 MB offers fetch
                per sampled night, so it is a sample, not every date. (default 0, 0..5)
        """
        body = {
            "token": token,
            "market": market,
            "country": country,
            "currency": currency,
            "days": days,
            "start": start,
            "adults": adults,
            "los": los,
            "rates_include_tax": rates_include_tax,
            "is_hostel": is_hostel,
            "probe_min_stay": probe_min_stay,
            "basis": basis,
            "verify_sources": verify_sources,
        }
        return self._client.request("POST", "/v1/calendar", json=_drop_none(body))

    def stay(
        self,
        *,
        token: str,
        check_in: str,
        check_out: str,
        market: Optional[Union[t.Market52, str]] = None,
        country: Optional[Union[t.Country, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        rates_include_tax: Optional[bool] = None,
        is_hostel: Optional[bool] = None,
    ) -> "ApiResponse[t.StayResponse]":
        """Price one explicit stay window.

        One explicit stay window. `rate` is the WHOLE-STAY figure — length of stay moves the
        nightly price, so dividing it out would misrepresent it.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stay

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Must be after `check_in`. The gap is the LOS, and the per-night price does change with
                it.
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            country: `gl` override.
            currency: ISO currency for the returned prices.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            rates_include_tax: Which basis the summary price uses. Omit to take the market convention; pass the
                property's own setting to override.
            is_hostel: Hostels are priced per bed rather than per room, so occupancy changes the rate
                differently. Set this and the per-person maths is applied. (default false)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "check_out": check_out,
            "market": market,
            "country": country,
            "currency": currency,
            "adults": adults,
            "rates_include_tax": rates_include_tax,
            "is_hostel": is_hostel,
        }
        return self._client.request("POST", "/v1/stay", json=_drop_none(body))

    def offers(
        self,
        *,
        token: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        market: Optional[Union[t.Market52, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        rates_include_tax: Optional[bool] = None,
        property_name: Optional[str] = None,
        include_metasearch: Optional[bool] = None,
        free_cancellation_only: Optional[bool] = None,
        device: Optional[Union[Literal["android", "desktop", "iphone"], str]] = None,
        coverage: Optional[int] = None,
        require_sources: Optional[List[str]] = None,
        require_rooms: Optional[bool] = None,
    ) -> "ApiResponse[t.OffersResponse]":
        """Per-OTA offers for one night.

        Per-OTA breakdown for one night. Heavier than /v1/calendar (~365 KB on the wire vs ~30
        KB), so use it for the dates that matter, not all of them.

        Credits: 10 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/offers

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Alternative to `nights`; wins if both are given.
            nights: Ignored when `check_out` is given. (default 1, 1..30)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            currency: ISO currency for the returned prices.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            rates_include_tax: Which basis the summary price uses. Defaults to the market convention.
            property_name: Improves official-site detection
            include_metasearch: Include metasearch aggregators (Trivago, Vio, Kayak, Goseek) alongside real OTAs. Off by
                default: they resell other sources, so they inflate the offer count without adding
                inventory. (default false)
            free_cancellation_only: Only offers with a stated free-cancellation deadline (default false)
            device: Render profile. Google returns a different offer list per device and desktop is the
                thinnest — iphone found 17 offers where desktop found 12 on the same property. (default
                'iphone')
            coverage: Fetch this many device profiles and merge. Costs one ~3 MB page each; 2 is the sensible
                maximum. (default 1, 1..3)
            require_sources: Sources to insist on; retries a thin render. Defaults to official + Booking + Hotels.com
                + Expedia + Agoda. Pass [] to disable.
            require_rooms: Re-render (up to 3 extra pages, ~3 MB each) until an offer carries per-room detail.
                Google omits room detail from about half of renders at random; `carried_room_detail`
                says which you got. (default false)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "market": market,
            "currency": currency,
            "adults": adults,
            "rates_include_tax": rates_include_tax,
            "property_name": property_name,
            "include_metasearch": include_metasearch,
            "free_cancellation_only": free_cancellation_only,
            "device": device,
            "coverage": coverage,
            "require_sources": require_sources,
            "require_rooms": require_rooms,
        }
        return self._client.request("POST", "/v1/offers", json=_drop_none(body))

    def rooms(
        self,
        *,
        token: str,
        check_in: str,
        nights: Optional[int] = None,
        market: Optional[Union[t.Market52, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        sources: Optional[List[str]] = None,
        room_attempts: Optional[int] = None,
    ) -> "ApiResponse[t.RoomMatrixResponse]":
        """Room types by OTA, aligned on one signature.

        Room types by OTA, aligned onto a comparable signature.

        Each OTA names the same room its own way — on one property the official site and Expedia
        shared **zero** names verbatim — so a pivot on the raw name shows every row filled by
        one source. Rows here are keyed on a normalised signature and every cell keeps the
        source's own wording.

        Room detail rides on Google's featured-offer blocks, which the thin variant of the page
        omits entirely. A source with `rooms: 0` means this render carried none for it, NOT that
        the OTA has no inventory.

        Google serves a room-less variant of the page about half the time (measured 2026-10-03,
        18 of 36 renders), which is why this used to come back empty so often. It now re-renders
        up to `room_attempts` times (default 3) and keeps the first render with room detail;
        `render.renders` is what that cost. A matrix still without rooms is `status:
        "no_room_detail"` and is not billed.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rooms

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            currency: ISO currency for the returned prices.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            sources: Defaults to ['Official site', 'Booking.com', 'Hotels.com', 'Expedia']
            room_attempts: Extra page renders to try when a render carries no room detail. Google serves a room-
                less variant of the same page about half the time (measured 2026-10-03), so one render
                alone returns an empty matrix that often. Each render is ~3 MB upstream; 0 restores
                single-render behaviour. (default 3, 0..5)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "nights": nights,
            "market": market,
            "currency": currency,
            "adults": adults,
            "sources": sources,
            "room_attempts": room_attempts,
        }
        return self._client.request("POST", "/v1/rooms", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
        check_in: str,
        check_out: str,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        sort_by: Optional[Union[Literal["highest_rating", "lowest_price", "most_reviewed", "relevance"], str]] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        free_cancellation: Optional[bool] = None,
        special_offers: Optional[bool] = None,
        eco_certified: Optional[bool] = None,
        children_ages: Optional[List[int]] = None,
        page_token: Optional[str] = None,
        min_rating: Optional[float] = None,
        hotel_class: Optional[List[int]] = None,
        amenities: Optional[List[int]] = None,
        property_types: Optional[List[int]] = None,
    ) -> "ApiResponse[t.GoogleHotelsSearchResponse]":
        """Search a destination for hotels and prices.

        One page (~20) of the properties Google Hotels lists for a destination.

        Each property carries its `property_token` (feed it to `/v1/calendar` or
        `/v1/offers`), rating, class, amenities, images, coordinates, deal signal
        and the lowest price for the stay, itemised into base, taxes, fees and
        total with provenance. Vacation rentals add their seller rows. Page on with
        `pagination.next_page_token`, resending the same body.

        One upstream call per page. Prices follow the market Google sees the request from;
        `warnings` says when that market could not be verified.

        Credits: 4 per page of results; an empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/hotels-destination-search

        Args:
            q: Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels
                in Montreal`, `Paris`, `hotels near JFK`. Google resolves it to a place; the response
                reports which in `search_information.location`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date, after `check_in`; at most 30 nights.
            adults: Adults in the room. Encoded as one guest entry each, the way Google's own control sends
                them. (default 2, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter Google country (market). Sets the market; the currency is requested
                separately. (default 'us')
            hl: Interface language. Display strings follow it; hotel amenity names are always English.
                (default 'en')
            sort_by: Result order, as Google's Sort by control. (default 'relevance')
            price_min: Minimum nightly price in `currency`.
            price_max: Maximum nightly price in `currency`.
            free_cancellation: Only properties Google lists with free cancellation. (default false)
            special_offers: Only properties with a special offer. (default false)
            eco_certified: Only eco-certified properties. (default false)
            children_ages: One age (0-17) per child. Google prices on each age; the response is rejected if Google
                priced a different party. (default [])
            page_token: Opaque cursor from `pagination.next_page_token` of the previous page. Resend the same
                query, stay, occupancy and filters with it, exactly as with SERP API.
            min_rating: Minimum guest rating: 3.5, 4.0 or 4.5.
            hotel_class: Star classes to include, 2-5. (default [])
            amenities: Amenity filter ids: 1 Free parking, 3 Parking, 4 Indoor pool, 5 Outdoor pool, 6 Pool, 7
                Fitness center, 8 Restaurant, 9 Free breakfast, 10 Spa, 11 Beach access, 12 Child-
                friendly, 15 Bar, 19 Pet-friendly, 22 Room service, 35 Free Wi-Fi, 40 Air-conditioned,
                52 All-inclusive available, 53 Wheelchair accessible, 61 EV charger. (default [])
            property_types: Property-type filter ids: 12 Beach hotels, 13 Boutique hotels, 14 Hostels, 15 Inns, 16
                Motels, 17 Resorts, 18 Spa hotels, 19 Bed and breakfasts, 20 Other, 21 Apartment hotels,
                22 Minshuku, 23 Japanese-style business hotels, 24 Ryokan. (default [])
        """
        body = {
            "q": q,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "hl": hl,
            "sort_by": sort_by,
            "price_min": price_min,
            "price_max": price_max,
            "free_cancellation": free_cancellation,
            "special_offers": special_offers,
            "eco_certified": eco_certified,
            "check_in": check_in,
            "check_out": check_out,
            "children_ages": children_ages,
            "page_token": page_token,
            "min_rating": min_rating,
            "hotel_class": hotel_class,
            "amenities": amenities,
            "property_types": property_types,
        }
        return self._client.request("POST", "/v1/hotels/search", json=_drop_none(body))

    def serp_search(
        self,
        *,
        q: str,
        check_in_date: str,
        check_out_date: str,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        sort_by: Optional[Union[Literal["highest_rating", "lowest_price", "most_reviewed", "relevance"], str]] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        free_cancellation: Optional[bool] = None,
        special_offers: Optional[bool] = None,
        eco_certified: Optional[bool] = None,
        engine: Optional[Union[Literal["google_hotels"], str]] = None,
        property_type: Optional[Union[Literal["hotel", "vacation_rental"], str]] = None,
        children_ages: Optional[Union[str, List[int]]] = None,
        rating: Optional[Union[Literal[7, 8, 9], int]] = None,
        hotel_class: Optional[Union[str, List[int]]] = None,
        amenities: Optional[Union[str, List[int]]] = None,
        property_types: Optional[Union[str, List[int]]] = None,
        brands: Optional[Union[str, List[int]]] = None,
        for_displaced_individuals: Optional[bool] = None,
        bedrooms: Optional[int] = None,
        bathrooms: Optional[int] = None,
        bounding_box: Optional[str] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.SerpGoogleHotelsResponse]":
        """google_hotels destination search, drop-in.

        Drop-in for the standard SERP API `engine=google_hotels`.

        Same request names and response hierarchy (`search_parameters`,
        `search_information`, `properties[]`, `brands[]`, `pagination`).
        Extracted prices are exact floats rather than rounded integers, and each
        property adds `prices[]` where Google attached seller rows. Filters this
        source cannot honour are refused with 422 instead of being ignored.

        Credits: 4 per page of results; an empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels

        Args:
            q: Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels
                in Montreal`, `Paris`, `hotels near JFK`. Google resolves it to a place; the response
                reports which in `search_information.location`.
            check_in_date: First night of the stay, `YYYY-MM-DD`.
            check_out_date: Departure date, after `check_in_date`; at most 30 nights.
            adults: Adults in the room. Encoded as one guest entry each, the way Google's own control sends
                them. (default 2, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter Google country (market). Sets the market; the currency is requested
                separately. (default 'us')
            hl: Interface language. Display strings follow it; hotel amenity names are always English.
                (default 'en')
            sort_by: Result order, as Google's Sort by control. (default 'relevance')
            price_min: Minimum nightly price in `currency`.
            price_max: Maximum nightly price in `currency`.
            free_cancellation: Only properties Google lists with free cancellation. (default false)
            special_offers: Only properties with a special offer. (default false)
            eco_certified: Only eco-certified properties. (default false)
            engine: Accepted for SERP API compatibility; must be `google_hotels`. (default 'google_hotels')
            property_type: `hotel` (default) is Google's own list, which Google may blend with vacation rentals;
                each result states its `type`. `vacation_rental` is refused with 422: Google does not
                honour the rentals-only category for this search, so it is refused rather than silently
                ignored. (default 'hotel')
            children_ages: Comma-separated child ages, 0-17 (SERP API: `2,5`).
            rating: SERP API rating code: 7 (3.5+), 8 (4.0+), 9 (4.5+).
            hotel_class: Comma-separated star classes, 2-5.
            amenities: Comma-separated amenity ids (same ids as SERP API/SerpApi, e.g. 6 Pool, 35 Free Wi-Fi).
            property_types: Comma-separated property-type ids, e.g. 19 Bed and breakfasts, 14 Hostels.
            brands: Not supported: Google ignores brand filters on this search, so a non-empty value is
                refused with 422.
            for_displaced_individuals: Not supported; `true` is refused with 422. (default false)
            bedrooms: Vacation-rental filter. Not supported; a value above 0 is refused with 422.
            bathrooms: Vacation-rental filter. Not supported; a value above 0 is refused with 422.
            bounding_box: Not supported; search by `q`.
            next_page_token: Opaque cursor from `pagination.next_page_token` of the previous page. Resend the same
                query, stay, occupancy and filters with it, exactly as with SERP API.
            zero_retention: Accepted for SERP API compatibility; search results are never persisted. (default false)
        """
        body = {
            "q": q,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "hl": hl,
            "sort_by": sort_by,
            "price_min": price_min,
            "price_max": price_max,
            "free_cancellation": free_cancellation,
            "special_offers": special_offers,
            "eco_certified": eco_certified,
            "engine": engine,
            "property_type": property_type,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "children_ages": children_ages,
            "rating": rating,
            "hotel_class": hotel_class,
            "amenities": amenities,
            "property_types": property_types,
            "brands": brands,
            "for_displaced_individuals": for_displaced_individuals,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "bounding_box": bounding_box,
            "next_page_token": next_page_token,
            "zero_retention": zero_retention,
        }
        return self._client.request("POST", "/v1/serp/google_hotels", json=_drop_none(body))

    def property_details(
        self,
        *,
        property_token: str,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One property's details record: name, address, phone.

        The address-bearing render for one property token.

        The search card omits the mailing address; pinning the token answers
        with the details widget, parsed like any property card: name, mailing
        address, phone, rating, review count, class, times. Use it to confirm a
        `/v1/hotels/search` result is the property you meant before targeting it
        with rate or review calls. The stay dates it prices are transport for
        this call and not its answer.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-property

        Args:
            property_token: Token returned by `POST /v1/hotels/search`.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Country for the request. (default 'us')
            hl: Language for the request. (default 'en')
        """
        body = {
            "property_token": property_token,
            "currency": currency,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/hotels/property", json=_drop_none(body))

    def resolve(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        limit: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find properties by name and place, with addresses.

        Look up a hotel by name and place, identify it by address.

        Runs the destination search for `q` (name plus city, region or country;
        `gl` biases the market), then fetches each of the top `limit`
        candidates' details record to attach the mailing address and phone. The
        answer lists the properties with their `property_token`, ready for
        `/v1/calendar`, `/v1/offers` and `/v1/hotels/reviews`, so the lookup
        happens once and the token is stored.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-resolve

        Args:
            q: Hotel name plus city, region or country.
            gl: Country market for the search. (default 'us')
            hl: Language for the search. (default 'en')
            limit: How many candidates to resolve with addresses (1-3). (default 3, 1..3)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
            "limit": limit,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/hotels/resolve", json=_drop_none(body))

    def reviews(
        self,
        *,
        property_token: str,
        pages: Optional[int] = None,
        page_token: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews, aggregated by provider.

        Google Hotels guest reviews for one property token.

        Google mixes its own reviews with Tripadvisor's, Priceline's and others'; each row names
        its `provider` and keeps that provider's rating scale (5 for Google/Tripadvisor, 10 for
        Priceline) rather than a silently renormalised one. Ten reviews per page; `pages`
        follows Google's continuation token, and `next_page_token` continues past that.

        Credits: 2 per page fetched (`pages` 1-10; failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-hotels-reviews

        Args:
            property_token: Token returned by `POST /v1/hotels/search` or `POST /v1/hotels/property`.
            pages: How many 10-review pages to follow. (default 1, 1..10)
            page_token: Continuation token from a previous answer's `next_page_token`.
            gl: Country for the request. (default 'us')
            hl: Language for the request. (default 'en')
        """
        body = {
            "property_token": property_token,
            "pages": pages,
            "page_token": page_token,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/hotels/reviews", json=_drop_none(body))

    def serp_property(
        self,
        *,
        property_token: str,
        check_in_date: str,
        check_out_date: str,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        property_name: Optional[str] = None,
        sources: Optional[List[str]] = None,
        source_coverage: Optional[Union[Literal["adaptive", "full"], str]] = None,
    ) -> "ApiResponse[t.SerpPropertyResponse]":
        """google_hotels_property, drop-in.

        Drop-in shape for the standard SERP API google_hotels_property.

        Repointing an existing integration is a base-URL change. `extracted_price` is populated
        where SERP API may omit it, and prices are exact floats rather than rounded integers.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels-property

        Args:
            property_token: Google property token — The standard SERP API name for the same value `/v1/search`
                returns as `token`.
            check_in_date: First night of the stay, `YYYY-MM-DD`.
            check_out_date: Departure date. Must be after `check_in_date`.
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter country for the Google request, the standard SERP API spelling of `market`.
                (default 'us')
            property_name: Optional. Improves official-site detection when the hotel's own row is labelled with its
                brand name.
            sources: Optional seller allowlist. Names are canonicalized, so `Expedia.com` and `Expedia` are
                equivalent. Omit for all Google sellers.
            source_coverage: `full` starts iPhone and desktop renders in parallel for maximum breadth. `adaptive`
                starts with iPhone and fetches desktop only when a requested seller is absent. (default
                'full')
        """
        body = {
            "property_token": property_token,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "property_name": property_name,
            "sources": sources,
            "source_coverage": source_coverage,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_hotels_property",
            json=_drop_none(body),
        )

    def serp_calendar(
        self,
        *,
        property_token: str,
        days: Optional[int] = None,
        start: Optional[str] = None,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        los: Optional[int] = None,
    ) -> "ApiResponse[t.SerpCalendarResponse]":
        """Horizon sweep in the standard SERP API parameter style.

        No SERP API equivalent — a whole forward horizon in one call.

        Other SERP APIs bill one request per stay date; this returns ~330 nights in a single
        ~105 KB response. `extracted_price_before_taxes` uses the standard SERP API
        base-plus-mandatory-fees basis; `extracted_price_base` and `fees` preserve the itemised
        values.

        Credits: 8 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels-calendar

        Args:
            property_token: Google property token, as returned by `/v1/search`.
            days: Nights to price in one call. Max 330. (default 90, 1..330)
            start: First stay date. Defaults to tomorrow.
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter country for the request. (default 'us')
            los: Length of stay each night is priced at. The per-night figure genuinely moves with LOS.
                (default 1, 1..30)
        """
        body = {
            "property_token": property_token,
            "days": days,
            "start": start,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "los": los,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_hotels_calendar",
            json=_drop_none(body),
        )


class GoogleFlights:
    """Google Flights: https://scrapercompany.com/google-flights-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        departure: str,
        arrival: str,
        departure_date: str,
        return_date: Optional[str] = None,
        departure_id: Optional[str] = None,
        arrival_id: Optional[str] = None,
        multi_city: Optional[List[t.FlightsLegSpec]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants_in_seat: Optional[int] = None,
        infants_on_lap: Optional[int] = None,
        cabin_class: Optional[Union[Literal["business", "economy", "first", "premium_economy"], str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        stops: Optional[int] = None,
        include_airlines: Optional[str] = None,
        exclude_airlines: Optional[str] = None,
        max_price: Optional[int] = None,
        max_duration: Optional[int] = None,
        outbound_times: Optional[str] = None,
        return_times: Optional[str] = None,
        carry_on_bags: Optional[int] = None,
        checked_bags: Optional[int] = None,
        exclude_basic_economy: Optional[bool] = None,
        less_emissions: Optional[bool] = None,
        layover_duration: Optional[str] = None,
        connecting_airports: Optional[str] = None,
        exclude_connecting_airports: Optional[str] = None,
        sort_by: Optional[Union[Literal["arrival_time", "departure_time", "duration", "emissions", "price", "top_flights"], str]] = None,
    ) -> "ApiResponse[t.FlightsSearchResponse]":
        """Google Flights search for itineraries.

        Every itinerary Google Flights offers, with per-segment detail.

        One shopping RPC (~0.3 s, ~185 KB for a typical one-way):
        Google's best and other flights, flight numbers, operating carrier,
        aircraft, legroom, amenities, layovers, emissions, bags included, price
        insights and a Google Flights link per itinerary. Round trips and
        multi-city return the first leg's options with a `departure_token` for
        `/v1/serp/google_flights_return`; complete itineraries carry a
        `booking_token` for `/v1/serp/google_flights_booking`.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights

        Args:
            departure: IATA airport code (`JFK`) or IATA city code (`NYC`, `LON`, `PAR`, `TYO`...: every
                airport of that city). For several airports or a Google city id use `departure_id`.
            arrival: IATA airport code (`JFK`) or IATA city code (`NYC`, `LON`, `PAR`, `TYO`...: every
                airport of that city). For several airports or a Google city id use `arrival_id`.
            departure_date: Outbound flight date, `YYYY-MM-DD`.
            return_date: Return flight date for round-trip. Omit for one-way.
            departure_id: SerpApi's `departure_id`: overrides `departure` with comma-separated IATA airport/city
                codes and/or Google city ids (`/m/02_286`), up to 7. `departure` is then only the label
                echoed back.
            arrival_id: SerpApi's `arrival_id`: overrides `arrival` the same way, e.g. a city id from
                `/v1/serp/google_flights_location_search`.
            multi_city: Makes the trip multi-city: the legs after the first (`departure` -> `arrival` on
                `departure_date`), 1-4 of them, in date order. The response lists options for the first
                leg; follow `departure_token` for each next leg. Not combinable with `return_date`.
            adults: Number of adult passengers (12+ years old). (default 1, 1..9)
            children: Number of children (2-11 years old). (default 0, 0..8)
            infants_in_seat: Number of infants with seat (under 2 years old). (default 0, 0..4)
            infants_on_lap: Number of lap infants (under 2 years old); at most one per adult. (default 0, 0..4)
            cabin_class: Cabin class: economy, premium_economy, business, first. (default 'economy')
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            hl: Language code for results. (default 'en')
            gl: Market/country code (two letters). (default 'us')
            stops: Maximum stops filter: 0=nonstop only, 1=max 1 stop, 2=max 2 stops. Omit for any number
                of stops.
            include_airlines: Comma-separated IATA airline codes and/or alliances (`STAR_ALLIANCE`, `SKYTEAM`,
                `ONEWORLD`) to keep, e.g. `AC,UA`. Cannot be combined with `exclude_airlines`.
            exclude_airlines: Comma-separated airline codes to drop. Google's rule: an itinerary also sold under a
                codeshare partner that is not excluded is kept.
            max_price: Only itineraries at or below this price, in `currency`.
            max_duration: Maximum door-to-door travel time per leg, minutes.
            outbound_times: Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23;
                `8,12` = leaves 08:00-12:59). SerpApi's format. First leg.
            return_times: Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23;
                `8,12` = leaves 08:00-12:59). SerpApi's format. Return leg; needs `return_date`.
            carry_on_bags: Carry-on bags per passenger to include in the price (Google adds the airline's bag
                fees). (default 0, 0..1)
            checked_bags: Checked bags per passenger to include in the price. (default 0, 0..2)
            exclude_basic_economy: Hide basic-economy fares (Google's "Economy (exclude Basic)"; offered on US routes).
                (default false)
            less_emissions: Only flights with lower-than-typical emissions. (default false)
            layover_duration: Layover length window `min,max` in minutes, e.g. `60,240`.
            connecting_airports: Only connect through these airports (comma-separated IATA codes).
            exclude_connecting_airports: Never connect through these airports.
            sort_by: Result order (SerpApi `sort_by` 1-6 in the same order): top_flights, price,
                departure_time, arrival_time, duration, emissions. With anything but top_flights Google
                returns no separate best group. (default 'top_flights')
        """
        body = {
            "departure": departure,
            "arrival": arrival,
            "departure_date": departure_date,
            "return_date": return_date,
            "departure_id": departure_id,
            "arrival_id": arrival_id,
            "multi_city": multi_city,
            "adults": adults,
            "children": children,
            "infants_in_seat": infants_in_seat,
            "infants_on_lap": infants_on_lap,
            "cabin_class": cabin_class,
            "currency": currency,
            "hl": hl,
            "gl": gl,
            "stops": stops,
            "include_airlines": include_airlines,
            "exclude_airlines": exclude_airlines,
            "max_price": max_price,
            "max_duration": max_duration,
            "outbound_times": outbound_times,
            "return_times": return_times,
            "carry_on_bags": carry_on_bags,
            "checked_bags": checked_bags,
            "exclude_basic_economy": exclude_basic_economy,
            "less_emissions": less_emissions,
            "layover_duration": layover_duration,
            "connecting_airports": connecting_airports,
            "exclude_connecting_airports": exclude_connecting_airports,
            "sort_by": sort_by,
        }
        return self._client.request("POST", "/v1/serp/google_flights", json=_drop_none(body))

    def return_flights(
        self,
        *,
        departure_token: str,
    ) -> "ApiResponse[t.FlightsReturnResponse]":
        """Google Flights return or next-leg options.

        The return flights for a chosen outbound (or the next multi-city leg).

        SerpApi's `departure_token` flow: pass the `departure_token` of an itinerary from
        `/v1/serp/google_flights`. Prices are for the whole trip, as Google shows them. Last-leg
        options carry a `booking_token`.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-return

        Args:
            departure_token: `departure_token` of an itinerary from `/v1/serp/google_flights` (or of a previous
                `/v1/serp/google_flights_return` leg of a multi-city trip). It carries the search, so
                nothing else is needed.
        """
        body = {
            "departure_token": departure_token,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_flights_return",
            json=_drop_none(body),
        )

    def booking_options(
        self,
        *,
        booking_token: str,
    ) -> "ApiResponse[t.FlightsBookingResponse]":
        """Google Flights booking options for an itinerary.

        Who sells the itinerary and for how much (SerpApi `booking_options`).

        Airline direct and OTAs, each with price, fare name and rules, bag fees, the seller's
        local-currency price and Google's click-through as both a POST form (`booking_request`)
        and a GET link (`booking_url`). Google gathers seller prices while the request is open:
        expect 3-12 s.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-booking

        Args:
            booking_token: `booking_token` of a complete itinerary: a one-way result of `/v1/serp/google_flights`,
                or a return/last-leg result of `/v1/serp/google_flights_return`.
        """
        body = {
            "booking_token": booking_token,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_flights_booking",
            json=_drop_none(body),
        )

    def locations(
        self,
        *,
        q: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[t.FlightsLocationSearchResponse]":
        """Resolve a city or airport to IATA codes.

        Google Flights' own autocomplete: airports, cities (with their airports) and regions for
        a name. A city's `id` (`/m/...`) is accepted as `departure`/`arrival` by
        `/v1/serp/google_flights`. ~0.1 s; repeated queries are served from a 6-hour cache.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-locations

        Args:
            q: City, airport or region name, or a code (`paris`, `Heathrow`, `NYC`).
            hl: Language of the returned names. (default 'en')
            gl: Market/country code (two letters). (default 'us')
        """
        body = {
            "q": q,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_flights_location_search",
            json=_drop_none(body),
        )

    def calendar(
        self,
        *,
        departure: str,
        arrival: str,
        departure_date: str,
        return_date: Optional[str] = None,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        date_window_days: Optional[int] = None,
    ) -> "ApiResponse[t.FlightsCalendarResponse]":
        """Google Flights date-grid pricing.

        Google Flights calendar/date-grid pricing.

        Similar to the standard SERP API google_flights_calendar. Returns cheapest prices across
        a date range for flexible-date comparison.

        Credits: 6 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-calendar

        Args:
            departure: IATA departure airport code.
            arrival: IATA arrival airport code.
            departure_date: Target outbound date (center of date range).
            return_date: Target return date for round-trip. Omit for one-way.
            adults: Number of passengers. (default 1, 1..9)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            hl: Language code. (default 'en')
            gl: Market/country code. (default 'us')
            date_window_days: Days before/after target date to include in grid. (default 7, 1..30)
        """
        body = {
            "departure": departure,
            "arrival": arrival,
            "departure_date": departure_date,
            "return_date": return_date,
            "adults": adults,
            "currency": currency,
            "hl": hl,
            "gl": gl,
            "date_window_days": date_window_days,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_flights_calendar",
            json=_drop_none(body),
        )


class Booking:
    """Booking.com: https://scrapercompany.com/booking-com-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.BookingSearchResponse]":
        """Find a Booking.com slug by hotel name.

        Resolve a hotel name to Booking.com's country/slug identifier.

        Add `city` whenever possible. A slug is stable, so search once during onboarding and
        store `recommended_match` for calendar and room calls. It is null when only weak or
        ambiguous candidates were found; `matches` remains available for manual review.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended for common hotel names. It is sent to Booking.com with the name so
                results come from the intended city.
            limit: Maximum candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/booking/search", json=_drop_none(body))

    def calendar(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        start: Optional[str] = None,
        days: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.BookingCalendarResponse]":
        """Price calendar — 61 dates per call.

        Booking.com forward horizon — 61 dates per call.

        `price` is the hotel's undiscounted base rate per night, before Booking
        promotions and excluding taxes and charges, not the payable rate. It
        equals the crossed-out price only on hotels running a Late Escape Deal
        (OYO Red Hill Chennai, 2026-10-17: calendar 3,323 INR = crossed-out
        3,322.57 vs 1,196 INR payable + 93.81 taxes and charges); other deals
        strike through a lower figure. For payable prices and parity use
        `POST /v1/ota/booking/rooms`; use this for availability and trend.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-calendar

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`. For `booking.com/hotel/us/moxy-
                boston-downtown.html` the slug is `moxy-boston-downtown` and `country` is `us`.
            country: The two-letter segment in the URL *before* the slug — part of the property's address on
                Booking, not your own location. (default 'us')
            start: Defaults to today.
            days: Booking truncates any single response to 61 days, so larger windows are paged
                automatically — a year is 6 calls, not 1. (default 61, 1..365)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "start": start,
            "days": days,
            "currency": currency,
            "adults": adults,
            "rooms": rooms,
            "country_market": country_market,
        }
        return self._client.request("POST", "/v1/ota/booking", json=_drop_none(body))

    def reviews(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        skip: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[Union[Literal["MOST_RELEVANT", "NEWEST_FIRST", "OLDEST_FIRST"], str]] = None,
        text: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews from the property page's own query document.

        Booking.com guest reviews for one property slug.

        The bootstrap is the same WAF-cleared page fetch the calendar uses; it yields the CSRF
        token plus the numeric ids the reviews query needs. Ratings are 0-10; each review keeps
        the guest, their country, the room type, the stay dates, and the property's reply.
        `text` filters by keyword server-side. That answer is billed like any other: only a
        reply with nothing in it is free.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-reviews

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            skip: Reviews to skip before this page. (default 0, 0..)
            limit: Reviews per page (Booking caps at 25). (default 10, 1..25)
            sort: One of Booking's own sort enums. (default 'MOST_RELEVANT')
            text: Keyword filter Booking applies server-side.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "skip": skip,
            "limit": limit,
            "sort": sort,
            "text": text,
        }
        return self._client.request("POST", "/v1/ota/booking/reviews", json=_drop_none(body))

    def rooms(
        self,
        *,
        pagename: str,
        check_in: str,
        country: Optional[Union[t.Country, str]] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.BookingRoomsResponse]":
        """Room types and rate plans.

        Booking.com room types and rate plans for one stay window.

        Fills the gap left by `/v1/rooms`: Google's entity page frequently carries no room
        detail for the Booking.com row, so this goes to Booking directly.

        Prices come from the property page's room grid, enriched with room size and occupancy
        when Booking.com provides them.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-rooms

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`, e.g. `moxy-boston-downtown` from
                `booking.com/hotel/us/moxy-boston-downtown.html`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "country_market": country_market,
        }
        return self._client.request("POST", "/v1/ota/booking/rooms", json=_drop_none(body))


class Expedia:
    """Expedia: https://scrapercompany.com/expedia-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.ExpediaSearchResponse]":
        """Find an Expedia property id by hotel name.

        Resolve a hotel name to Expedia's numeric property identifier.

        Uses Expedia's own typeahead (one small request). Add `city`
        to disambiguate brands, then store `recommended_match.property_id` for
        `POST /v1/ota/expedia`. It is null when only weak or ambiguous candidates
        were found. Expedia ids match Hotels.com's for newer properties only.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Sent with the name to Expedia's typeahead and used to rank same-
                brand hotels in other cities lower.
            market: Expedia point-of-sale, which is how currency is selected - there is no currency field.
                `US` prices in USD on www.expedia.com, `CA` in CAD on www.expedia.ca. The display basis
                differs by market (the US room card leads with the stay total, CA with the nightly
                price), so compare within one market. (default 'US')
            limit: Maximum hotel candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "market": market,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/expedia/search", json=_drop_none(body))

    def rates(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
        rooms: Optional[bool] = None,
        country_market: Optional[Union[Literal["CA", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.ExpediaRatesResponse]":
        """Rooms, rate plans and headline for one stay window.

        Expedia's own rooms and rate plans.

        One request per stay. Each offer has the upstream
        stay `total` (Expedia labels it "Total with taxes and fees"), the upstream
        `nightly` price before taxes, `taxes_and_fees` derived from the two (see
        its provenance), cancellation terms read from the policy selector, and
        the payment model. `available` is false with Expedia's own
        `unavailable_reason` when the stay cannot be booked as asked - a minimum
        stay, for instance. That answer is billed like any other: only a reply
        with nothing in it is free.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-rates

        Args:
            property_id: Numeric id returned by `POST /v1/ota/expedia/search`. For `expedia.com/Chicago-Hotels-
                Hilton-Chicago.h12570.Hotel-Information` it is `12570`. Not always the Hotels.com id:
                older properties differ between brands.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Adults in the room. (default 2, 1..8)
            market: Expedia point-of-sale, which is how currency is selected - there is no currency field.
                `US` prices in USD on www.expedia.com, `CA` in CAD on www.expedia.ca. The display basis
                differs by market (the US room card leads with the stay total, CA with the nightly
                price), so compare within one market. (default 'US')
            rooms: Return every room type and rate plan (~50-250 KB upstream). False returns the headline
                price only (~6 KB). Same credit cost. (default true)
            country_market: StayAPI-style alias for `market` (the point-of-sale). Give one or the other; both must
                agree if both are given.
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "market": market,
            "rooms": rooms,
            "country_market": country_market,
            "retry_min_stay": retry_min_stay,
        }
        return self._client.request("POST", "/v1/ota/expedia", json=_drop_none(body))

    def reviews(
        self,
        *,
        property_id: str,
        size: Optional[int] = None,
        start_index: Optional[int] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews for one property, newest first.

        Expedia guest reviews via the site's own registered reviews query.

        One request, no cookies, with the same retries as search and rates. Ratings are 0-10
        parsed from the upstream score label; the "Verified review" disclaimer and "Liked: …"
        themes ride in `labels`, exactly as Expedia publishes them. Page by `start_index +=
        size`.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-reviews

        Args:
            property_id: Numeric id returned by `POST /v1/ota/expedia/search`.
            size: Reviews per page. (default 10, 1..25)
            start_index: Row to start from; page by `start_index += size`. (default 0, 0..)
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "size": size,
            "start_index": start_index,
            "market": market,
        }
        return self._client.request("POST", "/v1/ota/expedia/reviews", json=_drop_none(body))


class HotelsCom:
    """Hotels.com: https://scrapercompany.com/hotels-com-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HotelsSearchResponse]":
        """Find a Hotels.com property id by hotel name.

        Resolve a hotel name to Hotels.com's numeric property identifier.

        This uses Hotels.com's lightweight typeahead response. Add `city` to disambiguate common
        brands, then store `recommended_match.property_id` for headline-price and room calls. It
        is null when only weak or ambiguous candidates were found.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Used both in Hotels.com's query and in local candidate ranking so
                same-brand hotels in other cities rank lower.
            market: Hotels.com point-of-sale used for search results. This also matches the market accepted
                by the rate and room endpoints. (default 'US')
            limit: Maximum hotel candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "market": market,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/hotels/search", json=_drop_none(body))

    def price(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        country_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.HotelsPriceResponse]":
        """Headline price for one stay window.

        Hotels.com headline price for one stay window.

        One small request.
        `price_per_night` is the sticky bar's lead price, as it always was; on
        the US and DE points-of-sale that is the stay total including taxes and
        fees, so `price_per_night_is` says which it is and `total`/`nightly`
        carry the labelled figures. An unbookable stay is `available: false`
        with Hotels.com's own `unavailable_reason`, billed like any other
        answer; only a reply with nothing in it is free.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-price

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`. For `hotels.com/h38766175.Hotel-
                Information` it is `38766175` — digits only, no leading `h`. The `ho…` number in a page
                URL is a legacy id the rate endpoints do not price.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            market: Point-of-sale, which is how currency is selected — there is no currency field. **Prices
                are not comparable across markets**: the display basis differs, so the same night reads
                527 USD on `US` and 585 CAD on `CA`, an implied 1.11 against a real rate near 1.37. Pick
                one market per comparison. (default 'US')
            country_market: StayAPI-style alias for `market` (the point-of-sale). Give one or the other; both must
                agree if both are given.
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "market": market,
            "country_market": country_market,
            "retry_min_stay": retry_min_stay,
        }
        return self._client.request("POST", "/v1/ota/hotels", json=_drop_none(body))

    def reviews(
        self,
        *,
        property_id: str,
        size: Optional[int] = None,
        start_index: Optional[int] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews for one property, newest first.

        Hotels.com guest reviews via the site's own registered reviews query.

        The same registered query Expedia answers, POSTed to the Hotels.com
        host with the Hotels.com point-of-sale. One POST, no browser; page by
        `start_index += size`.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-com-reviews

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`, or from
                `hotels.com/h38766175.Hotel-Information` (not the legacy `ho…` number).
            size: Reviews per page. (default 10, 1..25)
            start_index: Row to start from; page by `start_index += size`. (default 0, 0..)
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "size": size,
            "start_index": start_index,
            "market": market,
        }
        return self._client.request("POST", "/v1/ota/hotels/reviews", json=_drop_none(body))

    def rooms(
        self,
        *,
        property_id: str,
        check_in: str,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[t.HotelsRoomsResponse]":
        """Room types and rate plans.

        Hotels.com room types and rate plans for one stay window.

        One request: the same document as
        `/v1/ota/hotels` with the room grid included. Each rate plan keeps its
        `price` (the card's lead price; on the US and DE points-of-sale the stay
        total including taxes and fees) and adds the labelled `total` and
        `nightly`, a derived `taxes_and_fees`, the payment model and the
        inventory source.

        ~100-200 KB against ~6 KB for the headline price, so use it on the dates that matter
        rather than sweeping a horizon.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-rooms

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`, or from
                `hotels.com/h38766175.Hotel-Information` (not the legacy `ho…` number).
            check_in: First night of the stay, `YYYY-MM-DD`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "market": market,
        }
        return self._client.request("POST", "/v1/ota/hotels/rooms", json=_drop_none(body))


class Agoda:
    """Agoda: https://scrapercompany.com/agoda-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        origin: Optional[Union[t.CountryMarket, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.AgodaSearchResponse]":
        """Find an Agoda property id by hotel name.

        Resolve a hotel name to Agoda's numeric property identifier.

        This uses Agoda's lightweight guest-facing suggestion endpoint. Add `city` to
        disambiguate common brands, then store `recommended_match.property_id` for room and
        rate-plan calls. It is null when only weak or ambiguous candidates were found.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/agoda-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Included in Agoda's query and used to rank same-brand results in
                the intended city.
            origin: Two-letter user-country context sent to Agoda. This is not the hotel's country; `city`
                identifies the location. (default 'US')
            limit: Maximum hotel candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "origin": origin,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/agoda/search", json=_drop_none(body))

    def rooms(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency, str]] = None,
        tax_breakdown: Optional[bool] = None,
        probe_min_stay: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.AgodaRoomsResponse]":
        """Rooms and rate plans for one night.

        Agoda: every room type and rate plan for one stay window.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/agoda-rooms

        Args:
            property_id: Numeric id returned by `POST /v1/ota/agoda/search`, or from the Agoda URL — the digits
                in `agoda.com/…/hotel/…-h8795952.html`, or the `hotelId` query parameter.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: One of 23 supported. Unlike Hotels.com these ARE comparable — Agoda converts one
                underlying rate. (default 'USD')
            tax_breakdown: Also read Agoda's "per night before taxes" view and return each offer's
                `price_before_taxes` plus the derived stay `taxes_and_fees` (with its own provenance).
                Doubles the upstream request; same credit cost. (default false)
            probe_min_stay: Agoda answers a minimum-stay restriction as "sold out" (measured: Moxy Boston 2026-10-20
                is sold out at 1-4 nights and priced at 7, the minimum Booking and Expedia state). When
                Agoda says sold out, re-ask the same check-in at 2, 3, 4, 5 and 7 nights (~25 KB per
                sold-out reply) and report `availability: min_stay` with `min_stay_quote` if one prices.
                False keeps Agoda's flag as is. (default true)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour.
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "tax_breakdown": tax_breakdown,
            "probe_min_stay": probe_min_stay,
            "country_market": country_market,
        }
        return self._client.request("POST", "/v1/ota/agoda", json=_drop_none(body))


class Tripadvisor:
    """Tripadvisor: https://scrapercompany.com/tripadvisor-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
        types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Tripadvisor locationId by name.

        **Not available yet.** Tripadvisor name search is not implemented in the current release: this operation always returns `502` with `{"detail": "TripadvisorError"}` (not charged). Take the `locationId` from the hotel's Tripadvisor URL instead — the digits after `-d` in `/Hotel_Review-g{geoId}-d{locationId}-...` — and pass it to `POST /v1/ota/tripadvisor`. The 200 example below shows the planned response shape.

        Resolve a hotel, restaurant or attraction name to Tripadvisor's locationId.

        Uses Tripadvisor's own typeahead after a one-request session warmup -
        without a browser, ~1-10 KB. `types` picks the kinds of place (hotels by
        default; any of `hotel`, `restaurant`, `attraction`) and every match
        carries its `type` and `geo_id`. Add `city` to rank same-name places
        elsewhere lower, then store `recommended_match.location_id` for
        `/v1/ota/tripadvisor/reviews` (any type) or `POST /v1/ota/tripadvisor`
        (hotels). It is null when only weak or ambiguous candidates were found.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-search

        Args:
            name: Place name as a visitor would search for it (`query` is accepted as an alias).
            city: Strongly recommended. Sent with the name to Tripadvisor's typeahead and used to rank
                same-name places in other cities lower.
            limit: Maximum candidates to return, best match first. (default 5, 1..10)
            types: Kinds of place to search: any of `hotel`, `restaurant`, `attraction` (default hotels
                only).
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
            "types": types,
        }
        return self._client.request("POST", "/v1/ota/tripadvisor/search", json=_drop_none(body))

    def prices(
        self,
        *,
        check_in: str,
        location_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency30, str]] = None,
    ) -> "ApiResponse[t.TripadvisorPricesResponse]":
        """Metasearch prices for one stay window.

        Tripadvisor metasearch: aggregated offers from multiple providers.

        Returns prices from Booking, Hotels.com, Expedia, and other providers as aggregated by
        Tripadvisor, for exactly the stay asked: the reply echoes the stay it priced and a
        different one is refused (503), never returned. Each offer's lead `price` means what its
        `pricing_mode` says - nightly or whole stay, before or after taxes, which Tripadvisor
        chooses per hotel - and `total` is the all-in stay total. `property.price_per_night` is
        the cheapest offer's nightly price before taxes.

        Name the hotel by `location_id`, any Tripadvisor hotel page `url`, or
        `name` (+ `city`); `resolved` echoes the location used. A name with no
        single confident match answers 404 with `candidates`, uncharged.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-prices

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            location_id: Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A
                Tripadvisor page URL is accepted here too.
            url: Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`,
                `Restaurant_Review`, `Attraction_Review`, `ShowUserReviews` ... The `-d` number is the
                location id and the `-g` number its geo id.
            name: Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly
                wins; otherwise the call answers 404 with up to five `candidates` to pick from. Add
                `city` for best results.
            city: With `name`: the city, sent with the name and used to rank same-name places elsewhere
                lower.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: One of 30 supported currencies. (default 'USD')
        """
        body = {
            "location_id": location_id,
            "url": url,
            "name": name,
            "city": city,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/ota/tripadvisor", json=_drop_none(body))

    def reviews(
        self,
        *,
        location_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        max_reviews: Optional[int] = None,
        since_date: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "detailed"], str]] = None,
        ratings: Optional[List[int]] = None,
        traveler_types: Optional[List[Union[Literal["family", "couples", "solo", "business", "friends"], str]]] = None,
        keyword: Optional[str] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews, newest first as the site orders them.

        Tripadvisor reviews for one hotel, restaurant or attraction.

        Name it by `location_id`, any Tripadvisor page `url`, or `name` (+ `city`, narrowed by
        `types`); `resolved` echoes the location used and its `type`. A name with no single
        confident match answers 404 with `candidates`, uncharged.

        **Standard paging**: one persisted-query request through the session warmup
        pricing uses. Ratings are 0-5; each review keeps the author, trip type,
        stay or visit date, management reply and language. Page by `offset += limit`.
        Tripadvisor's backend serves 20 reviews per upstream page, and each page
        is 1 credit: up to 20 reviews cost 1, `limit=30` 2 (settled for the
        pages fetched).

        **Bulk fetch**: set `max_reviews` to fetch multiple pages in parallel
        (15 at a time by default). For a place with
        ~1700 reviews, bulk completes in ~6-7 seconds vs. 30+ seconds serial.
        1 credit per upstream page that returned reviews (20 reviews each, so
        1700 reviews = 85 credits), at most 200 pages (4,000 reviews) per request.
        A request that returns no reviews is not charged.

        **Incremental refresh**: set `since_date` (ISO date YYYY-MM-DD) to stop
        fetching once older reviews are reached. For daily refresh, usually one
        upstream page (20 reviews).

        Results are deduplicated by `review_id` and returned newest first (or Tripadvisor's
        "Detailed reviews" order with `sort=detailed`). Warnings list any failed pages in bulk
        mode.

        **Filters** (applied upstream, so `total` counts the matches and every
        mode pages through matching reviews only): `ratings`,
        `traveler_types`, `keyword`, `language`.

        Each review also carries `reviewer` (id, username, profile URL,
        contributions, helpful votes, verified, hometown), `photos`,
        `sub_ratings`, `machine_translated` with `original_language`,
        `submitted_at`, `tips`, `pinned` and `management_reply_role`.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-reviews

        Args:
            location_id: Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A
                Tripadvisor page URL is accepted here too.
            url: Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`,
                `Restaurant_Review`, `Attraction_Review`, `ShowUserReviews` ... The `-d` number is the
                location id and the `-g` number its geo id.
            name: Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly
                wins; otherwise the call answers 404 with up to five `candidates` to pick from. Add
                `city` for best results.
            city: With `name`: the city, sent with the name and used to rank same-name places elsewhere
                lower.
            types: With `name`: kinds of place to search (`hotel`, `restaurant`, `attraction`; default all
                three).
            limit: Reviews per page (standard paging only). The backend returns 20 per upstream page;
                limit=30 fetches 2 pages. (default 10, 1..30)
            offset: Starting row (standard paging). Cannot be combined with `max_reviews`. (default 0, 0..)
            max_reviews: Bulk fetch: fetch up to this many reviews in parallel. When set, `offset` must be 0 and
                `limit` is ignored. Charged per upstream page (20 reviews each).
            since_date: Incremental fetch: stop once reviews older than this ISO date (YYYY-MM-DD) are reached.
                Combines with `max_reviews` or standard paging. For daily refresh, this usually costs
                just one upstream call.
            sort: `newest` (default; the owner's pinned review sits near the top) or `detailed`.
                `since_date` needs `newest`.
            ratings: Only these ratings (1-5); `total` counts matches.
            traveler_types: Only these traveler types.
            keyword: Only reviews mentioning this text.
            language: Only reviews in this language (`en`, `fr`, `zh_TW`).
        """
        body = {
            "location_id": location_id,
            "url": url,
            "name": name,
            "city": city,
            "types": types,
            "limit": limit,
            "offset": offset,
            "max_reviews": max_reviews,
            "since_date": since_date,
            "sort": sort,
            "ratings": ratings,
            "traveler_types": traveler_types,
            "keyword": keyword,
            "language": language,
        }
        return self._client.request("POST", "/v1/ota/tripadvisor/reviews", json=_drop_none(body))

    def details(
        self,
        *,
        location_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Details of a hotel, restaurant or attraction.

        Tripadvisor details for one hotel, restaurant or attraction.

        Name it by `location_id`, any Tripadvisor page `url`, or `name` (+ `city`, narrowed by
        `types`); `resolved` echoes the location used. A name with no single confident match
        answers 404 with `candidates`, and an unknown id 404, both uncharged.

        Returns name, type, address (and its parts), coordinates, rating and review count, the
        **rating breakdown** (count per star, from Tripadvisor's own rating filter),
        **sub-ratings** (hotels: value, rooms, location, cleanliness, service, sleep quality;
        restaurants: food, service, value, atmosphere; averaged over the newest 20 reviews that
        rated them, see `sub_ratings_basis`), ranking, awards, hotel class, cuisines, category
        and subcategories, tags, amenities, price level and range, phone, website, email, hours,
        fee, neighborhoods, the geo hierarchy, the description and photos (the main photo plus
        recent review photos). Review keywords and Tripadvisor's AI review summary are not
        exposed by the requests this uses, so they are not returned.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-details

        Args:
            location_id: Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A
                Tripadvisor page URL is accepted here too.
            url: Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`,
                `Restaurant_Review`, `Attraction_Review`, `ShowUserReviews` ... The `-d` number is the
                location id and the `-g` number its geo id.
            name: Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly
                wins; otherwise the call answers 404 with up to five `candidates` to pick from. Add
                `city` for best results.
            city: With `name`: the city, sent with the name and used to rank same-name places elsewhere
                lower.
            types: With `name`: kinds of place to search (`hotel`, `restaurant`, `attraction`; default all
                three).
        """
        body = {
            "location_id": location_id,
            "url": url,
            "name": name,
            "city": city,
            "types": types,
        }
        return self._client.request("POST", "/v1/ota/tripadvisor/details", json=_drop_none(body))


class Hostelworld:
    """Hostelworld: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        guests: Optional[int] = None,
    ) -> "ApiResponse[t.HostelworldResponse]":
        """Rooms and rate plans for one stay window.

        Hostelworld: every dorm bed and private room with rate plans.

        Currency is NOT selectable — Hostelworld returns the property's native currency
        (typically GBP for UK hostels). Per-bed pricing for dorms, per-room pricing for
        privates.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hostelworld-rooms

        Args:
            property_id: Numeric property id from Hostelworld URL, e.g.
                `hostelworld.com/pwa/hosteldetails.php/88047/...`
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            guests: Number of guests. For dorms, this is the number of beds needed. For private rooms, this
                is the occupancy. (default 1, 1..8)
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "guests": guests,
        }
        return self._client.request("POST", "/v1/ota/hostelworld", json=_drop_none(body))


class Airbnb:
    """Airbnb: https://scrapercompany.com/airbnb-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: Optional[str] = None,
        bounding_box: Optional[str] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        currency: Optional[Union[t.Currency51, str]] = None,
        include_taxes: Optional[bool] = None,
        check_in_date: Optional[str] = None,
        check_out_date: Optional[str] = None,
        time_period: Optional[Union[Literal["one_month", "one_week", "weekend_trip"], str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        type_of_place: Optional[Union[Literal["any", "entire_home", "room"], str]] = None,
        property_types: Optional[str] = None,
        bedrooms: Optional[int] = None,
        beds: Optional[int] = None,
        bathrooms: Optional[int] = None,
        amenities: Optional[str] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbSearchResponse]":
        """Airbnb search, SERP-compatible.

        Search Airbnb with the standard SERP API request names and response hierarchy.

        Each call runs one live Airbnb search. Use
        `next_page_token` from the response for the next page. The same engine is
        also available at the standard SERP API GET-style `/api/v1/search?engine=airbnb`.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/airbnb-search

        Args:
            q: Destination text. Required unless `bounding_box` is supplied; ignored for map bounds
                only when the two conflict.
            bounding_box: Map bounds as `[[ne_lat,ne_lng],[sw_lat,sw_lng]]`. Takes precedence over `q`.
            airbnb_domain: Country/language Airbnb host, such as `airbnb.com`, `airbnb.ca` or `fr.airbnb.ca`.
                (default 'airbnb.com')
            currency: Airbnb-supported ISO 4217 display currency. Omit to use the selected domain's default.
            include_taxes: Expose tax-inclusive totals when Airbnb includes a tax line in the search price
                breakdown. (default false)
            check_in_date: Exact check-in date, `YYYY-MM-DD`. Cannot be mixed with `time_period`.
            check_out_date: Exact departure date. Requires `check_in_date`; defaults to the next day when omitted.
            time_period: Flexible date search: `weekend_trip`, `one_week` or `one_month`. Defaults to `one_week`
                when no exact dates are supplied.
            adults: Adults aged 13+, from 0 through 16. Defaults to one when another guest count is set.
            children: Children aged 2–12. Maximum 15.
            infants: Infants under 2. Maximum 5.
            pets: Pets. Maximum 5.
            price_min: Minimum displayed trip price.
            price_max: Maximum displayed trip price.
            type_of_place: `any`, `room`, or `entire_home`. (default 'any')
            property_types: Comma-separated `house`, `guesthouse`, `apartment` and/or `hotel`.
            bedrooms: Minimum bedrooms, 0–8.
            beds: Minimum beds, 0–8.
            bathrooms: Minimum bathrooms, 0–8.
            amenities: Comma-separated SERP API amenity names, such as
                `guest_favorite,wifi,kitchen,instant_book`.
            next_page_token: Opaque cursor returned in `pagination.next_page_token`.
            zero_retention: Accepted for SERP API request compatibility. This endpoint never stores raw HTML or
                search results, regardless of the value. (default false)
        """
        body = {
            "q": q,
            "bounding_box": bounding_box,
            "airbnb_domain": airbnb_domain,
            "currency": currency,
            "include_taxes": include_taxes,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "time_period": time_period,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "price_min": price_min,
            "price_max": price_max,
            "type_of_place": type_of_place,
            "property_types": property_types,
            "bedrooms": bedrooms,
            "beds": beds,
            "bathrooms": bathrooms,
            "amenities": amenities,
            "next_page_token": next_page_token,
            "zero_retention": zero_retention,
        }
        return self._client.request("POST", "/v1/serp/airbnb", json=_drop_none(body))

    def search_get(
        self,
        *,
        engine: Optional[Union[Literal["airbnb", "google_autocomplete", "google_images", "google_videos"], str]] = None,
        q: Optional[str] = None,
        bounding_box: Optional[str] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        currency: Optional[Union[t.Currency51, str]] = None,
        include_taxes: Optional[bool] = None,
        check_in_date: Optional[str] = None,
        check_out_date: Optional[str] = None,
        time_period: Optional[Union[Literal["one_month", "one_week", "weekend_trip"], str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        type_of_place: Optional[Union[Literal["any", "entire_home", "room"], str]] = None,
        property_types: Optional[str] = None,
        bedrooms: Optional[int] = None,
        beds: Optional[int] = None,
        bathrooms: Optional[int] = None,
        amenities: Optional[str] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbSearchResponse]":
        """SERP API GET drop-in: airbnb, google_autocomplete, google_images, google_videos.

        Drop-in GET endpoint for existing SERP API integrations.

        Keep ``engine``, every existing query parameter and either the
        ``api_key`` query credential or Bearer token; only replace the origin.
        ``engine=airbnb`` takes the parameters listed here. ``engine=
        google_autocomplete``, ``google_images`` and ``google_videos`` take
        the standard SERP API parameter names for those engines (validated by the same
        models as ``POST /v1/google/autocomplete``, ``/images``, ``/videos``)
        and answer the same body; each costs what its POST route costs.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/airbnb-search-get

        Args:
            engine: `airbnb` (the parameters below), or `google_autocomplete`, `google_images`,
                `google_videos` (the parameters of `POST /v1/google/autocomplete`, `/images`, `/videos`:
                `q`, `gl`, `hl`, `location`, `uule`, `page` and each engine's filters). (default
                'airbnb')
            q: Airbnb: destination text, required unless `bounding_box` is supplied. Google engines:
                the search query (required).
            bounding_box: Map bounds as `[[ne_lat,ne_lng],[sw_lat,sw_lng]]`; takes precedence over `q`.
            airbnb_domain: Country/language Airbnb host. (default 'airbnb.com')
            currency: Airbnb-supported ISO 4217 display currency.
            include_taxes: Include tax-inclusive totals when Airbnb exposes a tax line. (default false)
            check_in_date: Exact check-in date in `YYYY-MM-DD` form.
            check_out_date: Exact check-out date; defaults to the next day.
            time_period: Flexible dates: `weekend_trip`, `one_week`, or `one_month`; cannot be mixed with exact
                dates.
            adults: Adults aged 13+, from 0 through 16.
            children: Children aged 2–12, from 0 through 15.
            infants: Infants under 2, from 0 through 5.
            pets: Pets, from 0 through 5.
            price_min: Minimum displayed trip price.
            price_max: Maximum displayed trip price.
            type_of_place: `any`, `room`, or `entire_home`. (default 'any')
            property_types: Comma-separated `house`, `guesthouse`, `apartment`, and/or `hotel`.
            bedrooms: Minimum bedrooms, from 0 through 8.
            beds: Minimum beds, from 0 through 8.
            bathrooms: Minimum bathrooms, from 0 through 8.
            amenities: Comma-separated SERP API amenity names.
            next_page_token: Opaque cursor from `pagination.next_page_token` on the prior page.
            zero_retention: Accepted for SERP API compatibility; raw search HTML and results are never persisted.
                (default false)
        """
        query = {
            "engine": engine,
            "q": q,
            "bounding_box": bounding_box,
            "airbnb_domain": airbnb_domain,
            "currency": currency,
            "include_taxes": include_taxes,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "time_period": time_period,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "price_min": price_min,
            "price_max": price_max,
            "type_of_place": type_of_place,
            "property_types": property_types,
            "bedrooms": bedrooms,
            "beds": beds,
            "bathrooms": bathrooms,
            "amenities": amenities,
            "next_page_token": next_page_token,
            "zero_retention": zero_retention,
        }
        return self._client.request("GET", "/api/v1/search", params=_drop_none(query))

    def calendar(
        self,
        *,
        listing_id: str,
        currency: Optional[Union[t.Currency51, str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        max_price_quotes: Optional[int] = None,
        stay_nights: Optional[int] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        months: Optional[int] = None,
        start_month: Optional[int] = None,
        start_year: Optional[int] = None,
        price_nights: Optional[Union[Literal["none", "sample", "all"], str]] = None,
        include_listing: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbCalendarResponse]":
        """Priced Airbnb nightly calendar.

        Day-by-day availability for 1-12 months with Airbnb's own quoted prices.

        One upstream call returns availability, min/max nights and check-in / check-out rules.
        With `price_nights` = `sample` or `all`, each priced date is the check-in of a real
        quoted stay (`stay_nights`, default the date's minimum stay) from the query the listing
        page's booking sidebar runs: the nightly figure, taxes, discounts and total the guest
        would see.

        Credits: 12, plus 1 per night actually priced (at most 92, so at most 104 a call);
        refused, failed and unsampled nights and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/airbnb-calendar

        Args:
            listing_id: Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or
                `properties[].id` from `/v1/serp/airbnb`.
            currency: Airbnb-supported ISO 4217 currency for quoted prices. Omit for the domain's default; the
                currency Airbnb actually priced in is returned on every priced day.
            adults: Adults aged 13+; quotes are priced for this party. (default 1, 1..16)
            children: Children aged 2-12. (default 0, 0..15)
            infants: Infants under 2. (default 0, 0..5)
            pets: Pets. (default 0, 0..5)
            max_price_quotes: Upper bound on price quotes, 1-92. The request holds 8 + this many credits and is
                charged 8 + the nights actually priced.
            stay_nights: Length of the stay each priced date is quoted for. Omit to use each date's own minimum
                stay. Airbnb folds cleaning and service fees into its nightly rate, so the same night
                costs less per night on a longer stay. 1-28.
            airbnb_domain: Country/language Airbnb host. The host does not change prices; it picks the market and
                the default currency. (default 'airbnb.com')
            months: Calendar months to return, starting at `start_month` (default 3). (default 3, 1..12)
            start_month: First month, 1-12. Defaults to the current month.
            start_year: Year of `start_month`. Defaults to the current year.
            price_nights: `none`: availability only (one upstream request). `sample`: quote `max_price_quotes`
                check-in dates spread evenly over the valid ones (default 12). `all`: quote every valid
                check-in date in order, up to `max_price_quotes` (default and maximum 92). Each quote is
                one ~0.9 KB upstream request and one credit. (default 'sample')
            include_listing: Add title, property type, rating, capacity and coordinates from one extra ~10 KB
                upstream request. No extra credits. (default false)
        """
        body = {
            "currency": currency,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "max_price_quotes": max_price_quotes,
            "stay_nights": stay_nights,
            "listing_id": listing_id,
            "airbnb_domain": airbnb_domain,
            "months": months,
            "start_month": start_month,
            "start_year": start_year,
            "price_nights": price_nights,
            "include_listing": include_listing,
        }
        return self._client.request("POST", "/v1/airbnb/calendar", json=_drop_none(body))

    def availability_calendar(
        self,
        *,
        property_id: str,
        currency: Optional[Union[t.Currency51, str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        max_price_quotes: Optional[int] = None,
        stay_nights: Optional[int] = None,
        engine: Optional[str] = None,
        start_month: Optional[int] = None,
        start_year: Optional[int] = None,
        months: Optional[int] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        price_nights: Optional[Union[Literal["none", "sample", "all"], str]] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbAvailabilityCalendarResponse]":
        """Airbnb availability calendar, SERP-compatible, with prices.

        The standard SERP API `airbnb_property_availability_calendar`, field for field.

        `property_id`, `start_month`, `start_year`, `months` and `airbnb_domain`
        keep the standard SERP API names and defaults, and every day keeps `date`,
        `is_available`, `is_available_for_checkin`, `is_available_for_checkout`,
        `is_bookable`, `min_nights` and `max_nights`. The standard shape has no prices;
        set `price_nights` to add a `price` object to priced days (The standard SERP API Airbnb search price vocabulary). The default `none` costs 12 credits.

        Credits: 12 with the default `price_nights: none`; with `sample` or `all`, plus 1 per
        night actually priced (at most 92). Failed requests are free

        Reference: https://scrapercompany.com/docs/reference/serp-airbnb-calendar

        Args:
            property_id: Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or
                `properties[].id` from `/v1/serp/airbnb`.
            currency: Airbnb-supported ISO 4217 currency for quoted prices. Omit for the domain's default; the
                currency Airbnb actually priced in is returned on every priced day.
            adults: Adults aged 13+; quotes are priced for this party. (default 1, 1..16)
            children: Children aged 2-12. (default 0, 0..15)
            infants: Infants under 2. (default 0, 0..5)
            pets: Pets. (default 0, 0..5)
            max_price_quotes: Upper bound on price quotes, 1-92. The request holds 8 + this many credits and is
                charged 8 + the nights actually priced.
            stay_nights: Length of the stay each priced date is quoted for. Omit to use each date's own minimum
                stay. Airbnb folds cleaning and service fees into its nightly rate, so the same night
                costs less per night on a longer stay. 1-28.
            engine: Accepted for SERP API request compatibility; the path already selects the engine.
                (default 'airbnb_property_availability_calendar')
            start_month: SERP API `start_month`: first month, 1-12. Defaults to the current month.
            start_year: SERP API `start_year`. Defaults to the current year.
            months: SERP API `months`: 1-12, default 12. (default 12, 1..12)
            airbnb_domain: Country/language Airbnb host. The host does not change prices; it picks the market and
                the default currency. (default 'airbnb.com')
            price_nights: ScraperCompany addition. Default `none` returns exactly the standard SERP API fields at
                the base cost. `none`: availability only (one upstream request). `sample`: quote
                `max_price_quotes` check-in dates spread evenly over the valid ones (default 12). `all`:
                quote every valid check-in date in order, up to `max_price_quotes` (default and maximum
                92). Each quote is one ~0.9 KB upstream request and one credit. (default 'none')
            zero_retention: Accepted for SERP API compatibility; calendars and quotes are never persisted. (default
                false)
        """
        body = {
            "currency": currency,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "max_price_quotes": max_price_quotes,
            "stay_nights": stay_nights,
            "engine": engine,
            "property_id": property_id,
            "start_month": start_month,
            "start_year": start_year,
            "months": months,
            "airbnb_domain": airbnb_domain,
            "price_nights": price_nights,
            "zero_retention": zero_retention,
        }
        return self._client.request(
            "POST",
            "/v1/serp/airbnb_property_availability_calendar",
            json=_drop_none(body),
        )


class Vrbo:
    """Vrbo: https://scrapercompany.com/vrbo-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        destination: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        market: Optional[Union[Literal["US"], str]] = None,
    ) -> "ApiResponse[t.VrboSearchResponse]":
        """Vacation-rental listings with stay prices.

        Search Vrbo by destination and dates.

        Returns Vrbo's recommended listings with the numeric `property_id` that
        `POST /v1/ota/vrbo` quotes, the listing id and URL, and Vrbo's own nightly
        and stay prices. One request returns up to 50 listings.
        Page past the first 50 with `offset` (`limit=50, offset=50` is page two).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-search

        Args:
            destination: Place as a guest would type it, e.g. `South Lake Tahoe, California`. Vrbo resolves it to
                a region.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            limit: Maximum listings to return, in Vrbo's recommended order. (default 20, 1..50)
            offset: Listings to skip, for paging past the first 50: `limit=50, offset=50` is the second
                page. Each page is its own request. (default 0, 0..1000)
            market: Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified. (default 'US')
        """
        body = {
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "limit": limit,
            "offset": offset,
            "market": market,
        }
        return self._client.request("POST", "/v1/ota/vrbo/search", json=_drop_none(body))

    def quote(
        self,
        *,
        check_in: str,
        property_id: Optional[str] = None,
        listing_id: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.VrboQuoteResponse]":
        """Stay quote for one vacation rental.

        A Vrbo stay quote: nightly and total price, fees and payment model.

        The total is Vrbo's own figure and `fees_included` repeats its "All fees
        included" label; cleaning and service fees and taxes are not itemised by
        Vrbo for this request, so they are not invented here. A stay Vrbo
        will not sell as asked (minimum stay, dates taken) returns
        `available: false` with Vrbo's reason, billed like any other answer.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-quote

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            property_id: Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not
                the id in the Vrbo URL.
            listing_id: The listing id in a Vrbo URL, e.g. `20218736ha` for `vrbo.com/20218736ha`. Resolved to
                `property_id` with one page load.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            market: Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified. (default 'US')
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "market": market,
            "retry_min_stay": retry_min_stay,
        }
        return self._client.request("POST", "/v1/ota/vrbo", json=_drop_none(body))

    def calendar(
        self,
        *,
        property_id: Optional[str] = None,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
        start_date: Optional[str] = None,
        months: Optional[int] = None,
        include_prices: Optional[bool] = None,
        market: Optional[Union[Literal["US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Per-date availability and stay rules for one rental.

        Vrbo's own calendar for one listing: 12 months by default (up to 24).

        Each date says whether it is `available`, whether a stay may start
        (`checkin_allowed`) or end (`checkout_allowed`) on it with Vrbo's reason
        when not (`checkin_rule`: `not_available`, `min_prior_notification`,
        `changeover_exclusion`, ...), and the minimum and maximum stay starting
        that day. An unavailable date is only that: Vrbo does not say whether a
        guest booked it or the owner blocked it.

        One request. `include_prices=true` uses the date
        picker's data instead and adds its nightly figure per date, labelled
        `indicative`: those prices are not quotes and do not match
        `POST /v1/ota/vrbo` for the same stay.

        Answers are cached for 3 hours (`meta.cached`). 3 credits (5 with
        `include_prices` or more than 12 months); a `listing_id` or `url` adds 24
        the first time it is resolved. Failures are free.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-calendar

        Args:
            property_id: Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not
                the id in the Vrbo URL.
            listing_id: The listing id in a Vrbo URL, e.g. `20218736ha` for `vrbo.com/20218736ha`. Resolved to
                `property_id` with one page load.
            url: A Vrbo listing URL, e.g. `https://www.vrbo.com/20218736ha`. Its listing id is resolved
                like `listing_id`.
            start_date: First date of the calendar (default today). Not in the past.
            months: Months of dates from `start_date` (default 12, at most 24: Vrbo's calendar reaches about
                730 days ahead). More than 12 months costs more credits. (default 12, 1..24)
            include_prices: Add Vrbo's date-picker nightly price to each date. These are indicative, not quotes:
                they do not match the stay price `POST /v1/ota/vrbo` returns. Costs more credits.
                (default false)
            market: Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified. (default 'US')
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "url": url,
            "start_date": start_date,
            "months": months,
            "include_prices": include_prices,
            "market": market,
        }
        return self._client.request("POST", "/v1/ota/vrbo/calendar", json=_drop_none(body))


class Official:
    """Official hotel sites (direct rates): https://scrapercompany.com/hotel-direct-rates-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def engines(self) -> "ApiResponse[t.OfficialEnginesResponse]":
        """Supported booking engines and their cost.

        Which booking engines can be scraped, and what each costs.

        Published because the spread is large — 0.2 s and no browser for SiteMinder against ~7 s
        and a browser per query for DerbySoft — and a caller batching a sweep should be able to
        plan around it.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/official-engines
        """
        return self._client.request("GET", "/v1/official/engines")

    def rates(
        self,
        *,
        url: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        qualified_rates: Optional[List[Union[Literal["aaa", "senior", "government"], str]]] = None,
    ) -> "ApiResponse[t.OfficialResponse]":
        """Rates from the hotel's own booking engine.

        Rates from the hotel's own booking engine.

        The hotel website is resolved to its booking page, then its booking engine is
        detected automatically. The caller never chooses a vendor.
        Every rate carries `access_type` and the loyalty fields
        (`loyalty_program`, `points`, `cash_component`,
        `member_discount_vs_public`); the response's `loyalty` object summarises
        public vs member vs points for the property. Chain rates also carry the
        brand's own `rate_code`, a normalised `rate_category` (`bar`, `rack`,
        `advance_purchase`, `member`, `points`, `package`, `promo`,
        `qualified`, `unknown`) with its `rate_category_source`, and
        `refundable` / `meal_plan` where the brand states them; every other
        engine is labelled from its rate names.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/official

        Args:
            url: The hotel's public homepage or property page. The API finds its booking link and detects
                the booking engine automatically; a direct booking URL is also accepted.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            qualified_rates: Also shop these eligibility-restricted rates where the hotel's engine offers them
                (Hilton, Marriott, Radisson): `aaa`, `senior`, `government`. They come back with
                `access_type: "qualified"` and `rate_category: "qualified"`, never count as the public
                price, and add 1 credit per type the engine searched. `qualified_rates` in the response
                says which were searched.
        """
        body = {
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "qualified_rates": qualified_rates,
        }
        return self._client.request("POST", "/v1/official", json=_drop_none(body))


class Ota:
    """Cross-source comparison: https://scrapercompany.com/use-cases/rate-parity-monitoring"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def sources(self) -> "ApiResponse[t.OtaSourcesResponse]":
        """What each source supports, and what it costs.

        What each OTA can actually answer.

        Published because the three are not interchangeable — one returns a whole horizon, the
        others one date; only Agoda breaks out rooms — and a caller should pick on capability
        rather than by trial and error.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ota-sources
        """
        return self._client.request("GET", "/v1/ota/sources")

    def compare(
        self,
        *,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        booking_pagename: Optional[str] = None,
        booking_country: Optional[Union[t.Country, str]] = None,
        hotels_property_id: Optional[str] = None,
        hotels_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        agoda_property_id: Optional[str] = None,
        expedia_property_id: Optional[str] = None,
        expedia_market: Optional[Union[Literal["CA", "US"], str]] = None,
        agoda_probe_min_stay: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.CompareResponse]":
        """Rate parity across Booking, Hotels.com, Agoda and Expedia.

        Fan out across every source given an identifier.

        Fail-soft per source: this returns 200 with per-source status even when one OTA is
        blocked, because losing three good answers to one bad one is worse than a partial result
        the caller can see. `comparison.comparable` is false for a single priced source, mixed
        currencies or mixed price bases; those minima and spreads are not calculated.

        Credits: 30 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ota-compare

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            booking_pagename: Booking slug. Omit to skip Booking entirely.
            booking_country: Two-letter segment before the slug in the Booking URL. (default 'us')
            hotels_property_id: Hotels.com numeric id. Omit to skip Hotels.com.
            hotels_market: Hotels.com point-of-sale; also picks its currency. (default 'US')
            agoda_property_id: Agoda numeric id. Omit to skip Agoda.
            expedia_property_id: Expedia numeric id from `POST /v1/ota/expedia/search`. Omit to skip Expedia.
            expedia_market: Expedia point-of-sale; also picks its currency. (default 'US')
            agoda_probe_min_stay: Re-ask a sold-out Agoda stay at 2..7 nights to tell a minimum-stay restriction from a
                sell-out (Agoda reports both as sold out). Up to six extra Agoda calls per sold-out row,
                so off by default here; `POST /v1/ota/agoda` probes by default. (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour. In a
                comparison it applies to Booking and Agoda, and becomes `hotels_market`/`expedia_market`
                when those are not given and the source sells that point-of-sale.
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "currency": currency,
            "booking_pagename": booking_pagename,
            "booking_country": booking_country,
            "hotels_property_id": hotels_property_id,
            "hotels_market": hotels_market,
            "agoda_property_id": agoda_property_id,
            "expedia_property_id": expedia_property_id,
            "expedia_market": expedia_market,
            "agoda_probe_min_stay": agoda_probe_min_stay,
            "country_market": country_market,
        }
        return self._client.request("POST", "/v1/ota/compare", json=_drop_none(body))


class CalendarJobs:
    """Calendar batch jobs: https://scrapercompany.com/use-cases/competitor-rate-shopping"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def submit(
        self,
        *,
        items: List[t.CalendarJobItem],
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        idempotency_key: Optional[str] = None,
    ) -> "ApiResponse[t.CalendarJob]":
        """Submit a durable calendar batch.

        Persist before returning 202; execution can survive API restarts.

        Credits: each succeeded item is priced like POST /v1/calendar, surcharges included (8
        for a default item); failed items are free

        Reference: https://scrapercompany.com/docs/reference/jobs-create

        Args:
            items: One to 50 Google calendar requests. Each item keeps its own market, currency, horizon,
                occupancy and price basis.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. ScraperCompany POSTs a signed `job.completed` event to
                it after the batch finishes. If webhook delivery is not enabled for the service, a
                submission with `callback_url` is rejected with 503.
            idempotency_key: Unique per logical submission; generated when omitted, and reused across automatic retries.
        """
        body = {
            "items": items,
            "priority": priority,
            "callback_url": callback_url,
        }
        return self._client.request(
            "POST",
            "/v1/jobs",
            json=_drop_none(body),
            idempotency_key=idempotency_key or _new_idempotency_key(),
        )

    def get(
        self,
        job_id: str,
        *,
        include_results: Optional[bool] = None,
    ) -> "ApiResponse[t.CalendarJob]":
        """Poll a calendar batch and its per-item status.

        Poll a batched calendar job and read each item's status.

        A submitted job (`POST /v1/jobs`) returns immediately with a job id; this is how you
        learn the outcome. Each item reports its own status, so one failed property does not
        hide the ones that succeeded. Results are omitted unless `include_results` is set. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jobs-get

        Args:
            job_id: job_id
            include_results: Include each completed calendar payload. Leave false for a small status-only response.
                (default false)
        """
        query = {
            "include_results": include_results,
        }
        return self._client.request("GET", f"/v1/jobs/{_quote(job_id)}", params=_drop_none(query))


class GoogleSearch:
    """Google Search, News, Images and Videos: https://scrapercompany.com/google-search-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def news(
        self,
        *,
        q: Optional[str] = None,
        topic: Optional[Union[Literal["business", "entertainment", "health", "nation", "science", "sports", "technology", "top_stories", "world"], str]] = None,
        when: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        ceid: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google News results or section headlines.

        One page (up to 100) of Google News results.

        This is Google's own published RSS wire — the same feed reader apps
        consume — so it carries the feed's semantics: newest first, one page per
        request, a `when:` freshness operator instead of a date range, and
        `link` values that are Google's canonical redirects to the publisher.
        `q` searches; `topic` reads a section feed; with neither the edition's
        top stories answer.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/news

        Args:
            q: Search query. Omit to read `topic` (or top stories).
            topic: Section feed: one of Google's reader sections.
            when: Freshness window appended to `q` (`1h`, `1d`, `7d`, `1y`).
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
            ceid: Explicit edition override (`CA:fr`, `GB:en`); built from `gl`/`hl` when omitted.
        """
        body = {
            "q": q,
            "topic": topic,
            "when": when,
            "gl": gl,
            "hl": hl,
            "ceid": ceid,
        }
        return self._client.request("POST", "/v1/news", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        page: Optional[int] = None,
        num: Optional[int] = None,
        resolve: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google organic results with PAA and AI overview.

        One rendered page of Google web results.

        Google serves a JavaScript shell to plain HTTP, so this renders the page
        in a real browser — seconds per call, the honest cost of the flagship.
        The answer carries the organic list, the People Also Ask questions (the
        questions only: answers load on expansion and are not in the DOM), the
        AI Overview text when Google generates one, and related searches.
        `link` is Google's `/goto` redirect unless `resolve=true`, which follows
        each one (one HTTP request per result). `location` (a canonical place
        name such as `Austin,Texas,United States`) or a raw `uule` localizes the
        results to a city; set `gl` to the place's country.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-search

        Args:
            q: Search query.
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form).
                Set `gl` to the place's country. Cannot be combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page (10 results per page). (default 1, 1..10)
            num: Results per page. (default 10, 1..20)
            resolve: Follow each result's `/goto` redirect to the destination URL (one HTTP request per
                result). (default false)
        """
        body = {
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "q": q,
            "page": page,
            "num": num,
            "resolve": resolve,
        }
        return self._client.request("POST", "/v1/google/search", json=_drop_none(body))

    def autocomplete(
        self,
        *,
        q: str,
        client: Optional[Union[Literal["chrome", "firefox", "gws-wiz", "psy-ab", "safari", "toolbar", "youtube"], str]] = None,
        cp: Optional[int] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google search-box suggestions for a partial query.

        The suggestions Google's search box offers for `q`.

        One plain-HTTP call to Google's own suggest endpoint (~1 KB, typically
        under 0.3 s) — no browser. Each suggestion carries its `value`; the
        default `chrome` client adds Google's `type` (`QUERY`, `NAVIGATION`)
        and `relevance` score, and `gws-wiz` adds entity `title`, `description`
        and `thumbnail`. Same request and response names as the standard SERP API `google_autocomplete`; also served at
        `GET /api/v1/search?engine=google_autocomplete`. An empty answer is not
        charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-autocomplete

        Args:
            q: The partial query to complete.
            client: Which Google suggest client to impersonate: `chrome` (type + relevance), `firefox`,
                `safari`, `toolbar`, `psy-ab`/`gws-wiz` (entity title, description, thumbnail), or
                `youtube`. (default 'chrome')
            cp: Cursor position inside `q` (0 = start). Google completes the word at the cursor; omitted
                means the end of `q`.
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
        """
        body = {
            "q": q,
            "client": client,
            "cp": cp,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/google/autocomplete", json=_drop_none(body))

    def images(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        page: Optional[int] = None,
        safe: Optional[Union[Literal["active", "blur", "off"], str]] = None,
        size: Optional[Union[Literal["large", "medium", "icon"], str]] = None,
        color: Optional[Union[t.Color, str]] = None,
        image_type: Optional[Union[Literal["clipart", "line_drawing", "gif", "face", "photo"], str]] = None,
        time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]] = None,
        usage_rights: Optional[Union[Literal["creative_commons_licenses", "commercial_or_other_licenses"], str]] = None,
        aspect_ratio: Optional[Union[Literal["square", "tall", "wide", "panoramic"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Images results with original URLs and sizes.

        One page (up to 100) of Google Images results.

        Google serves a JavaScript shell to plain HTTP, so this renders the
        images grid in a real browser — seconds per call. Each image carries
        the page `title`, the `source` page (`name`, `link`), the `original`
        image (`link`, `width`, `height`) and Google's `thumbnail`, plus the
        refinement `suggestions` and `related_searches` Google showed.
        The standard SERP API filter names (`size`, `color`, `image_type`, `time_period`,
        `usage_rights`, `aspect_ratio`, `safe`) map to Google's own `tbs`
        codes; `location`/`uule` localize. Also served at
        `GET /api/v1/search?engine=google_images`.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-images

        Args:
            q: Image search query (operators such as `site:` work).
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form).
                Set `gl` to the place's country. Cannot be combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page, 100 images per page. Later pages scroll the same render, so each costs more
                time. (default 1, 1..5)
            safe: SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them,
                `off` shows them.
            size: Image size (Google `tbs=isz:*`).
            color: Dominant color or `black_and_white` / `transparent` (Google `tbs=ic:*`).
            image_type: Image type (Google `tbs=itp:*`).
            time_period: Only results from the last hour/day/week/month/year (Google `tbs=qdr:*`).
            usage_rights: License filter (Google `tbs=sur:cl|ol`).
            aspect_ratio: Aspect ratio (Google `tbs=iar:*`).
        """
        body = {
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "q": q,
            "page": page,
            "safe": safe,
            "size": size,
            "color": color,
            "image_type": image_type,
            "time_period": time_period,
            "usage_rights": usage_rights,
            "aspect_ratio": aspect_ratio,
        }
        return self._client.request("POST", "/v1/google/images", json=_drop_none(body))

    def videos(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        page: Optional[int] = None,
        safe: Optional[Union[Literal["active", "blur", "off"], str]] = None,
        duration: Optional[Union[Literal["short", "medium", "long"], str]] = None,
        time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]] = None,
        quality: Optional[str] = None,
        captioned: Optional[str] = None,
        link: Optional[Union[Literal["raw", "resolved"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Videos results with channel, length and date.

        One rendered page (~10) of Google Videos results.

        Google serves a JavaScript shell to plain HTTP, so this renders the
        videos tab in a real browser — seconds per call. Each video carries
        `title`, `link` (the YouTube URL directly; Google's `/goto` redirect
        for other platforms unless `link="resolved"`), `displayed_link`,
        `snippet`, `length`, `source`, `channel`, `date` (Google's text: "May
        12, 2026" or "4 days ago"), the base64 `thumbnail` and any
        `key_moments`. The standard SERP API `duration`, `time_period`, `quality`,
        `captioned` and `safe` filters apply; `location`/`uule` localize. Also
        served at `GET /api/v1/search?engine=google_videos`.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-videos

        Args:
            q: Video search query (operators such as `site:youtube.com` work).
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form).
                Set `gl` to the place's country. Cannot be combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page (10 videos per page). (default 1, 1..10)
            safe: SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them,
                `off` shows them.
            duration: `short` (<4 min), `medium` (4-20 min) or `long` (>20 min) (Google `tbs=dur:*`).
            time_period: Only results from the last hour/day/week/month/year (Google `tbs=qdr:*`).
            quality: `high` keeps high-quality videos only (Google `tbs=hq:h`).
            captioned: `closed` keeps closed-captioned videos only (Google `tbs=cc:1`).
            link: `raw` keeps Google's `/goto` redirect for non-YouTube results; `resolved` follows each
                one (one HTTP request per such result). (default 'raw')
        """
        body = {
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "q": q,
            "page": page,
            "safe": safe,
            "duration": duration,
            "time_period": time_period,
            "quality": quality,
            "captioned": captioned,
            "link": link,
        }
        return self._client.request("POST", "/v1/google/videos", json=_drop_none(body))


class Bing:
    """Bing: https://scrapercompany.com/serp-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        count: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing organic web search over plain HTTP.

        One page of Bing organic results, up to 35 per request.

        Bing answers plain HTTP with no JS and no tokens. Each result keeps the title, the
        destination URL (Bing's click tracker is decoded back to the destination; an undecodable
        tracker is returned as-is rather than dropped), the display URL and the snippet.
        `related_searches` carries Bing's own refinement suggestions when the page shows them.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-search

        Args:
            q: Search query.
            first: 1-based result to start from; 11 pages past the first ten.
            count: Results per page (Bing serves up to 35). (default 10, 1..35)
            market: Bing `mkt` (`en-US`, `fr-CA`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "count": count,
            "market": market,
        }
        return self._client.request("POST", "/v1/bing/search", json=_drop_none(body))


class GoogleMaps:
    """Google Maps: https://scrapercompany.com/google-maps-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Places matching a Maps query.

        One page of Google Maps place cards.

        `q` is whatever the Maps search box takes — a business name, a
        category in a place, a landmark. Each card carries name, address,
        coordinates, rating, phone, website, category and the `place_token`
        the detail call keys off. The review count is only on the detail
        record.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-search

        Args:
            q: Maps search query.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/maps/search", json=_drop_none(body))

    def detail(
        self,
        *,
        place_token: str,
        name: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One place's detail record.

        One place's detail card: the search fields plus the review count.

        Token and name come from the same `POST /v1/maps/search` row — the token pin answers
        only when the query names the same place.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-detail

        Args:
            place_token: Place token from `POST /v1/maps/search` (`0x…:0x…`).
            name: The place's name, from the same search row as the token.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "place_token": place_token,
            "name": name,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/maps/detail", json=_drop_none(body))


class GoogleTrends:
    """Google Trends: https://scrapercompany.com/google-trends-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def interest(
        self,
        *,
        keyword: str,
        geo: Optional[Union[t.CountryMarket, str]] = None,
        time_range: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Interest over time for a keyword.

        Google Trends interest over time, one 0-100 timeline.

        Values are relative to the keyword's own peak in the window (100 =
        busiest point) — not absolute volume, exactly as Google's charts state.
        `time_range` uses Google's own grammar.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trends-interest

        Args:
            keyword: Search term to chart.
            geo: Two-letter country. (default 'US')
            time_range: Google's window grammar: `today 1-m` (default), `now 7-d`, `today 12-m`, `all`, or
                `2026-01-01 2026-06-30`. (default 'today 1-m')
            hl: Language. (default 'en-US')
        """
        body = {
            "keyword": keyword,
            "geo": geo,
            "time_range": time_range,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/trends/interest", json=_drop_none(body))

    def related(
        self,
        *,
        keyword: str,
        geo: Optional[Union[t.CountryMarket, str]] = None,
        time_range: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Related queries: top and rising.

        Google Trends related queries, split top and rising.

        Top values are 0-100 relative to the top query; rising values are growth percentages,
        and above 5000% Google answers "Breakout", carried as `breakout: true` with a null
        value.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trends-related

        Args:
            keyword: Search term.
            geo: Two-letter country. (default 'US')
            time_range: Google's window grammar (see interest over time). (default 'today 1-m')
            hl: Language. (default 'en-US')
        """
        body = {
            "keyword": keyword,
            "geo": geo,
            "time_range": time_range,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/trends/related", json=_drop_none(body))


class GoogleShopping:
    """Google Shopping: https://scrapercompany.com/serp-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Shopping products for a query.

        One rendered page of Google Shopping cards (~10 per page).

        Google serves a JavaScript shell to plain HTTP, so this renders the shopping SERP in a
        real browser — seconds per call. Each card carries the title, price, merchant and
        condition chips ("Pre-owned"), plus Google's `data-pid`. Google renders the same product
        more than once; the answer dedupes by `data-pid`.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopping-search

        Args:
            q: Shopping query.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/shopping/search", json=_drop_none(body))


class GoogleJobs:
    """Google Jobs: https://scrapercompany.com/serp-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Jobs listings for a query.

        One rendered page of Google Jobs cards.

        Google serves a JavaScript shell to plain HTTP, so this renders the jobs panel in a real
        browser — seconds per call. Each card carries the title, company, location, the upstream
        publisher (`via`), the relative posting age (Google publishes no absolute dates here),
        the employment type, and the apply links with their sources.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jobs-search

        Args:
            q: Jobs query.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/jobs/search", json=_drop_none(body))


class Linkedin:
    """LinkedIn Jobs: https://scrapercompany.com/linkedin-jobs-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        geo_id: Optional[str] = None,
        page: Optional[int] = None,
        posted_within: Optional[Union[Literal["day", "week", "month"], str]] = None,
        easy_apply: Optional[bool] = None,
        under_10_applicants: Optional[bool] = None,
        distance_miles: Optional[Union[Literal[0, 5, 10, 25, 50, 100], int]] = None,
        company_ids: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """LinkedIn job search, one page of up to 10 cards.

        One page (up to 10) of LinkedIn job cards, without a browser.

        LinkedIn's signed-out search fragment
        (`jobs-guest/jobs/api/seeMoreJobPostings/search`) over plain HTTP — no
        browser, no login. Each card carries the job id, title, company (+ its
        LinkedIn page and logo), location, the posting date from the card's own
        `datetime` plus LinkedIn's relative age verbatim ("3 weeks ago"),
        LinkedIn's badge verbatim in `insights` ("Actively Hiring", "Be an
        early applicant"), and the canonical `/jobs/view/<id>/` link. Cards
        dedupe by `job_id`.

        Paging: `page` maps to LinkedIn's `start` offset, 10 cards per page, 100 pages at most.
        `next_page` is set when the page was full; a page past the last result is an empty list
        and is not billed. LinkedIn answers loose matches rather than nothing (a nonsense
        keyword returned unrelated postings), so an empty first page is rare.

        Salary is not on guest search cards — `POST /v1/linkedin/job` carries the poster's pay
        range when there is one.

        Credits: 2 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-jobs

        Args:
            keywords: LinkedIn's `keywords`: title, skill or company words.
            location: LinkedIn's `location`, free text (a country, state or city). Without `location` or
                `geo_id` LinkedIn answered United States results.
            geo_id: LinkedIn's numeric `geoId` (e.g. `103644278` United States, `101174742` Canada), from a
                linkedin.com/jobs search URL. Pins the place when free-text `location` is ambiguous.
            page: Result page, 10 cards each (`start` = (page-1)*10). LinkedIn refuses start >= 1000, so
                100 is the deepest. (default 1, 1..100)
            posted_within: Posting age (LinkedIn's `f_TPR`: day = r86400, week = r604800, month = r2592000).
            easy_apply: Only Easy Apply postings (LinkedIn's `f_AL`). (default false)
            under_10_applicants: Only postings with fewer than 10 applicants (LinkedIn's `f_EA`). (default false)
            distance_miles: Radius around `location`, in miles (LinkedIn's `distance`; 0 = exact location). Needs a
                `location` or `geo_id`.
            company_ids: LinkedIn numeric company ids (LinkedIn's `f_C`). A posting's `company_id` comes from
                `POST /v1/linkedin/job`.
        """
        body = {
            "keywords": keywords,
            "location": location,
            "geo_id": geo_id,
            "page": page,
            "posted_within": posted_within,
            "easy_apply": easy_apply,
            "under_10_applicants": under_10_applicants,
            "distance_miles": distance_miles,
            "company_ids": company_ids,
        }
        return self._client.request("POST", "/v1/linkedin/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        job_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One LinkedIn posting's detail by id or link.

        One LinkedIn posting, without a browser, by `job_id` or a job link.

        LinkedIn's signed-out posting page (`jobs-guest/jobs/api/jobPosting/
        <id>`) over plain HTTP. Carries the title, company (+ numeric
        `company_id`, usable in `company_ids` on `POST /v1/linkedin/jobs`),
        location, relative age and applicant count verbatim ("Over 200
        applicants"), the criteria LinkedIn prints (seniority level, employment
        type, industries — each mapped to a field and also listed verbatim in
        `criteria`), the poster's pay range with LinkedIn's label for it, and
        `easy_apply` (true = LinkedIn Easy Apply, false = apply on the
        company's site, absent when no Apply control is shown).

        `description` is plain text (line breaks kept); `description_html` is
        LinkedIn's markup reduced to p/br/strong/em/u/lists/headings with every
        attribute dropped, safe to render. `closed` is true when LinkedIn shows
        "No longer accepting applications". An unknown or deleted id is a 404
        and is not billed. LinkedIn does not show signed-out visitors the
        off-site apply URL, so none is returned.

        Credits: 2 (an unknown id and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-job

        Args:
            job_id: LinkedIn's numeric job id: `job_id` of a card from `POST /v1/linkedin/jobs`.
            url: A LinkedIn job link instead of `job_id`: `linkedin.com/jobs/view/<id>` (with or without
                the title slug) or any linkedin.com jobs page carrying `currentJobId=<id>`.
        """
        body = {
            "job_id": job_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/linkedin/job", json=_drop_none(body))


class Indeed:
    """Indeed: https://scrapercompany.com/indeed-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        q: str,
        location: Optional[str] = None,
        page: Optional[int] = None,
        radius_km: Optional[int] = None,
        fromage_days: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Indeed job search over plain HTTP.

        One page (~45) of Indeed job records.

        Indeed answers plain HTTP with its own embedded job-cards model — no browser, no tokens.
        Each record carries the jobkey, title, company, location, salary (verbatim text plus
        Indeed's extracted min/max and period), the relative posting age, the creation date from
        Indeed's epoch, the company's rating, and Indeed's own redirect link. Sponsored rows
        come labelled, not dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/indeed-jobs

        Args:
            q: Job query.
            location: Indeed's `l` parameter: a city, state or `remote`.
            page: Result page. (default 1, 1..30)
            radius_km: Indeed's `radius`, in km.
            fromage_days: Posting age limit, in days (Indeed's `fromage`).
        """
        body = {
            "q": q,
            "location": location,
            "page": page,
            "radius_km": radius_km,
            "fromage_days": fromage_days,
        }
        return self._client.request("POST", "/v1/indeed/jobs", json=_drop_none(body))


class Careers:
    """Company careers boards: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        url: str,
        q: Optional[str] = None,
        location: Optional[str] = None,
        department: Optional[str] = None,
        remote_only: Optional[bool] = None,
        include_description: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Every open job behind a company's careers page.

        A company's open jobs, normalized, from its own ATS.

        Pass the careers page or the job-board URL; the API finds the applicant-tracking system
        (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee, Personio) and
        reads that ATS's public job-board API — the same JSON its embeddable board uses, no
        browser. A board URL is parsed without fetching anything; a careers page is read (plus
        at most two linked careers pages) to find the board, and a page that names none falls
        back to the board named after the company's domain on Greenhouse or Ashby, taken only
        when that ATS says the board belongs to the same company (`meta.detected_by: domain`).

        One call is one board. Greenhouse, Lever, Ashby, Workable, Recruitee
        and Personio answer the whole board in one upstream request;
        SmartRecruiters is paged 100 at a time (at most 20 pages) and Workday
        20 at a time (at most 50 pages) until `limit` jobs match.
        `include_description` on SmartRecruiters and Workday costs one detail
        request per returned job, at most 100. `total` is the ATS's own count
        before filters; `truncated` says more jobs matched than were returned
        (or paging stopped at its bound). Each job carries `posted_at` /
        `updated_at` only from the ATS field that means that,
        `employment_type` verbatim, and `compensation` only
        when the ATS publishes a range.

        No supported board found is a 422 that lists the supported ATSs; a board the ATS says
        does not exist is a 404. An empty board is not charged.

        Credits: 2 (a board with no jobs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/careers-jobs

        Args:
            url: The company's careers page or its job-board URL. Paste `https://www.figma.com/careers/`
                or `https://boards.greenhouse.io/figma` alike: the API finds the applicant-tracking
                system (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee,
                Personio) and the board internally; there is no ATS selector.
            q: Keep jobs whose title contains this text (case-insensitive).
            location: Keep jobs with a location containing this text (case-insensitive), e.g. `London` or
                `Remote`.
            department: Keep jobs whose department or team contains this text (case-insensitive).
            remote_only: Keep only jobs the ATS itself labels remote (`workplace_type: remote`). (default false)
            include_description: Add each job's `description_text` (the posting as readable text). Off by default:
                descriptions are most of the payload. On SmartRecruiters and Workday it costs one
                upstream request per job, at most 100 per call. (default false)
            limit: Most jobs to return (1-1000). The ATS is paged internally up to a bounded number of
                requests; `truncated` says when more matched. (default 100, 1..1000)
        """
        body = {
            "url": url,
            "q": q,
            "location": location,
            "department": department,
            "remote_only": remote_only,
            "include_description": include_description,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/careers/jobs", json=_drop_none(body))

    def detect(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Which ATS and job board a careers page uses.

        The applicant-tracking system and board behind a URL, no jobs.

        A job-board URL is parsed without any request. Otherwise the careers
        page is read (direct, every redirect DNS-validated) and scanned for
        embedded or linked boards — links, iframes, the Greenhouse embed
        script, URLs inside the page's JSON state, a Recruitee custom domain's
        own subdomain — following at most two same-site careers links when
        the first page has none. The board seen most often is `company`; other
        boards the page also linked are `candidates`. A page that names no
        board (or refuses this client) falls back to the board named after the
        company's domain on Greenhouse or Ashby, taken only when that ATS says
        it belongs to the same company (`detected_by: domain`, with
        `meta.board_probes`). Nothing found is a 422 listing the supported ATSs.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/careers-detect

        Args:
            url: The company's careers page or its job-board URL. Paste `https://www.figma.com/careers/`
                or `https://boards.greenhouse.io/figma` alike: the API finds the applicant-tracking
                system (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee,
                Personio) and the board internally; there is no ATS selector.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/careers/detect", json=_drop_none(body))


class Amazon:
    """Amazon: https://scrapercompany.com/amazon-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevanceblender", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank"], str]] = None,
        min_rating: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amazon product search over plain HTTP.

        One page (~48) of Amazon search results.

        Over plain HTTP. Prices follow the local point-of-sale — a Canadian exit answers CAD —
        so `price_text` keeps the display string verbatim and `currency` carries the best-effort
        guess from its symbol. Sponsored rows come labelled in `sponsored` rather than dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..20)
            sort: Amazon's own `s=` sort value; omit for Amazon's default. - `relevanceblender`: Featured
                (Amazon's default ranking) - `price-asc-rank`: Price: low to high - `price-desc-rank`:
                Price: high to low - `review-rank`: Avg. customer review - `date-desc-rank`: Newest
                arrivals Deprecated alias: `relevanceblanks` is accepted and treated as
                `relevanceblender`.
            min_rating: Amazon's customer-rating filter (0..4.5).
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
            "min_rating": min_rating,
        }
        return self._client.request("POST", "/v1/amazon/search", json=_drop_none(body))

    def reviews(
        self,
        *,
        asin: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A product's histogram and featured reviews.

        A product's ratings histogram and featured reviews.

        The `/product-reviews` list requires sign-in (measured: redirected to sign-in over plain
        HTTP and in a fresh browser), so the answer is the product page's own reviews widget,
        rendered in a real browser: the 5→1 histogram, the global ratings count, and the
        featured reviews (title, rating, date, author, body, "Verified Purchase", helpful
        votes).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-reviews

        Args:
            asin: Product ASIN.
        """
        body = {
            "asin": asin,
        }
        return self._client.request("POST", "/v1/amazon/reviews", json=_drop_none(body))


class Walmart:
    """Walmart: https://scrapercompany.com/walmart-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["best_match", "price_low", "price_high", "rating", "best_seller", "new"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Walmart product search over plain HTTP.

        One page (~40) of Walmart search results.

        Walmart's own `__NEXT_DATA__` store over plain HTTP — no browser. Each item carries
        name, brand, price with currency, rating, review count, and the item id the reviews call
        keys off. Sponsored items come labelled in `sponsored` rather than dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..50)
            sort: Walmart's own `sort=` value; omit for Walmart's default. - `best_match`: Best match
                (Walmart's default) - `price_low`: Price: low to high - `price_high`: Price: high to low
                - `rating`: Highest customer rating - `best_seller`: Best sellers - `new`: Newest
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/walmart/search", json=_drop_none(body))

    def reviews(
        self,
        *,
        item_id: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevancy", "most-helpful", "most-recent", "highest-rating", "lowest-rating"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of Walmart reviews with the summary.

        One page (10) of Walmart reviews for an item.

        Plain HTTP — no browser, no tokens. The answer carries the review list (rating, title,
        text, date normalized from Walmart's M/D/YYYY, the "Verified Purchase" badge) plus the
        summary: average, total, per-star counts and percentages, recommended percentage, and
        Walmart's own `next_page` url.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-reviews

        Args:
            item_id: Numeric item id returned by `POST /v1/walmart/search`.
            page: Review page. (default 1, 1..100)
            sort: Walmart's own review sort. - `relevancy`: Most relevant (Walmart's default) - `most-
                helpful`: Most helpful - `most-recent`: Newest first - `highest-rating`: Highest rating
                first - `lowest-rating`: Lowest rating first (default 'relevancy')
        """
        body = {
            "item_id": item_id,
            "page": page,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/walmart/reviews", json=_drop_none(body))


class GooglePlay:
    """Google Play: https://scrapercompany.com/google-play-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def app(
        self,
        *,
        app_id: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's Google Play listing, without a browser.

        One app's Play Store listing from the details page's own data blocks.

        Plain HTTP (~1.2 MB page, no browser, no login). The answer carries title, developer
        (name, Play's developer id, email, website), rating with ratings and review counts and
        the 1-5 star histogram, installs (Play's text, the minimum and Play's unrounded count),
        price, ads and in-app purchases, content rating, genre, release and update dates (Play's
        text verbatim plus ISO UTC from its epoch), version and minimum Android when the listing
        states them, description, what's new, icon, header, screenshots, video and the
        data-safety highlights. `gl` sets the storefront (currency, country histogram), `hl` the
        language. An unknown package is a 404 and is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-app

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/google_play/app", json=_drop_none(body))

    def reviews(
        self,
        *,
        app_id: str,
        sort: Optional[Union[Literal["most_relevant", "newest", "rating"], str]] = None,
        rating: Optional[int] = None,
        count: Optional[int] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's Google Play reviews.

        One page of reviews from Play's own reviews RPC (`UsvDTd`).

        Plain HTTP, no browser. `sort` is Play's order (`most_relevant`,
        `newest`, `rating`), `rating` keeps one star level, `count` sets the
        page size (up to 200). Each review: id, author name and avatar, stars,
        text, date (ISO UTC from Play's epoch), thumbs-up count, the app
        version it was written against, and the developer's reply with its
        date. Pass `next_page_token` back as `page_token` (same app_id, sort
        and rating) for the next page; it is absent on the last page. One page
        is one charge; an empty page is free; an unknown package is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-reviews

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            sort: Play's own review order. - `most_relevant`: Most relevant (Play's default order) -
                `newest`: Newest first - `rating`: Play's rating order (measured: 5-star reviews first)
                (default 'most_relevant')
            rating: Only reviews with this many stars (Play's own star filter). Omit for all.
            count: Reviews per page, 1..200. One page is one billed call whatever its size. (default 40,
                1..200)
            page_token: `next_page_token` from the previous page of the same app_id, sort and rating. Omit for
                the first page.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "sort": sort,
            "rating": rating,
            "count": count,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/google_play/reviews", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Play app search, without a browser.

        One Play Store search page: up to ~30 apps in Play's order.

        Plain HTTP, no browser. Each app: `app_id` (the package for
        `/v1/google_play/app` and `/reviews`), title, developer, rating,
        price, genre, installs text, description, icon and link. A
        navigational query ("spotify") puts Play's featured card first,
        flagged `featured`. Play serves no second page (its own next-page
        token is empty). An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-search

        Args:
            q: Search query, as typed in the Play Store.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "q": q,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/google_play/search", json=_drop_none(body))


class AppStore:
    """Apple App Store: https://scrapercompany.com/app-store-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def app(
        self,
        *,
        app_id: Optional[str] = None,
        bundle_id: Optional[str] = None,
        country: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's App Store record with rating histogram.

        One app's record from Apple's public iTunes lookup API.

        By numeric `app_id` or by `bundle_id`, in one storefront (`country`). The answer carries
        name, developer and seller, price with currency, the all-time and current-version rating
        and counts, version, release notes, release and update dates (Apple's ISO), size in
        bytes, minimum iOS, genres, content rating and advisories, description, icon,
        screenshots and languages. The 1-5 star `histogram` comes from one extra ~0.5 KB call to
        the App Store web client's catalog; if that call fails the record still answers and
        `meta.histogram_error` says why. An app missing from the storefront is a 404 and is not
        charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-app

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            bundle_id: Bundle id instead of `app_id`, e.g. `com.spotify.client` (the iTunes lookup's
                `bundleId`).
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
        """
        body = {
            "app_id": app_id,
            "bundle_id": bundle_id,
            "country": country,
        }
        return self._client.request("POST", "/v1/app_store/app", json=_drop_none(body))

    def reviews(
        self,
        *,
        app_id: str,
        country: Optional[Union[t.Country, str]] = None,
        sort: Optional[Union[Literal["most_helpful", "most_recent", "most_favorable", "most_critical"], str]] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's App Store reviews.

        One page (up to 20, Apple's cap) of written App Store reviews.

        From the App Store web client's own catalog reviews endpoint — no
        browser, no token. `sort`: `most_helpful` (the App Store page's order),
        `most_recent`, `most_favorable`, `most_critical`. Each review: id,
        title, text, stars, author, date (Apple's ISO), whether it was edited,
        and the developer's response with its date. Page with `offset` =
        the previous answer's `next_offset` (absent on the last page). Ratings
        without text are not reviews and never appear here. An empty page is
        free; an unknown app is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-reviews

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            sort: Apple's own review order. - `most_helpful`: Most helpful (the App Store page's own
                order) - `most_recent`: Newest first - `most_favorable`: Most favorable first -
                `most_critical`: Most critical first (default 'most_helpful')
            offset: Reviews to skip: 0 for the first page, then the previous answer's `next_offset` (steps
                of 20). (default 0, 0..50000)
        """
        body = {
            "app_id": app_id,
            "country": country,
            "sort": sort,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/app_store/reviews", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
        country: Optional[Union[t.Country, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """App Store app search via the iTunes Search API.

        Apps matching `q` in one storefront, from Apple's iTunes Search API.

        One call, up to `limit` apps (Apple caps it at 200 and may answer a
        few fewer). Each app: `app_id` (for `/v1/app_store/app` and
        `/reviews`), bundle id, title, developer, rating and count, price,
        primary genre, version, last update, icon and App Store URL. No
        paging: the API has no offset. An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-search

        Args:
            q: Search term.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            limit: Apps to return, 1..200 (Apple's own cap; it may answer a few fewer). One page, no
                offset. (default 50, 1..200)
        """
        body = {
            "q": q,
            "country": country,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/app_store/search", json=_drop_none(body))


class Youtube:
    """YouTube: https://scrapercompany.com/youtube-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        type: Optional[Union[Literal["channel", "movie", "playlist", "shorts", "video"], str]] = None,
        upload_date: Optional[Union[Literal["hour", "month", "today", "week", "year"], str]] = None,
        duration: Optional[Union[Literal["long", "medium", "short"], str]] = None,
        features: Optional[List[Union[Literal["hd", "subtitles", "creative_commons", "3d", "live", "purchased", "4k", "360", "location", "hdr", "vr180"], str]]] = None,
        sort: Optional[Union[Literal["popularity", "relevance"], str]] = None,
        sp: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube search: videos, Shorts, channels, playlists.

        One page (~20 rows) of YouTube search results, split by kind.

        YouTube's own InnerTube `search` call, without a browser (~0.5-1.2 MB, ~0.6 s).
        `videos` carry the id, title, channel (id, handle, verified badge),
        exact `views` when YouTube prints them exactly (`views_text` always,
        verbatim), the relative `published_time` verbatim, `length` and
        `length_seconds`, the description snippet and YouTube's badges ("4K",
        "CC", "LIVE", "New") verbatim; live rows carry `watching`. `shorts`,
        `channels` and `playlists` (incl. courses) come in their own arrays.
        Anything else on the page — ads, shelves, promos — is counted in
        `skipped_items` by renderer name, never mixed in. Filters are encoded
        as YouTube's own `sp`; `next_page_token` pages on (send it with `q`
        only). An empty page is not charged.

        Credits: 2 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-search

        Args:
            q: Search query, as typed in YouTube's box.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            type: Result type filter (YouTube's Type menu). Omit for the mixed page.
            upload_date: Upload date filter. `today`/`week`/`month`/`year` are YouTube's menu values; `hour` is
                no longer in the menu but was verified to filter.
            duration: Length filter, YouTube's buckets: `short` under 3 minutes, `medium` 3-20 minutes, `long`
                over 20 minutes.
            features: Feature filters (YouTube's Features menu), combined with AND. `subtitles` keeps videos
                with creator captions.
            sort: YouTube's Prioritize menu: `relevance` (the default) or `popularity` (most viewed
                first). Upload-date and rating sorts are no longer honoured by YouTube and are refused.
            sp: Raw `sp=` value copied from a YouTube search URL, instead of
                `type`/`upload_date`/`duration`/`features`/`sort`.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "type": type,
            "upload_date": upload_date,
            "duration": duration,
            "features": features,
            "sort": sort,
            "sp": sp,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/search", json=_drop_none(body))

    def video(
        self,
        *,
        video_id: str,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One YouTube video's metadata, counts and chapters.

        One video's metadata from two InnerTube calls (`player`, ~12 KB, then
        `next`, ~450 KB).

        Exact `views` and `length_seconds` come from the player's
        `videoDetails`; `likes` (exact) from its microformat, falling back to
        the like button's accessibility text; `published_date`/`upload_date`
        are YouTube's ISO timestamps; `date_text` and `relative_date_text` the
        watch page's own wording. The full description, keywords, category,
        hashtags, live flags (`is_live`, `live_broadcast`), `is_family_safe`,
        thumbnails and chapters (`source` says whether the creator or YouTube
        made them) complete it. Accepts an id or any video URL. A removed,
        private or never-existing video is a 404; an age-gated video answers
        its metadata with `age_restricted: true`.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-video

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/video", json=_drop_none(body))

    def transcript(
        self,
        *,
        video_id: str,
        lang: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube video's transcript as timed segments.

        One caption track as `segments` (`start_s`, `duration_s`, `text`)
        plus the joined `text`, and `available_languages` (code, name, `kind`
        `manual` or `asr` for auto-generated, `translatable`).

        The track list comes from InnerTube `player` with YouTube's iOS client
        (ANDROID as fallback) — the web client's tracks are token-gated — and
        the track itself from YouTube's `timedtext` JSON. `lang` picks the
        track (creator captions over auto-generated; omit for English, else
        YouTube's default). Entities are decoded, line breaks become spaces,
        empty cues are dropped. A video without captions, or without a track in
        `lang`, is a 404 (not charged); an age-gated video is a 404 that says
        so. Machine translation (`tlang`) is not offered: YouTube answered it
        with HTTP 429 on every measured attempt.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-transcript

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            lang: Caption language code (`en`, `pt-BR`). Creator captions win over auto-generated ones;
                `en` also matches `en-GB`. Omit for English when the video has it, else YouTube's
                default track. A language the video has no track in is a 404 that lists the ones it has.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "lang": lang,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/transcript", json=_drop_none(body))

    def comments(
        self,
        *,
        video_id: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "top"], str]] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a YouTube video's comments or replies.

        One page (~20 threads) of comments from InnerTube `next`
        continuations: the watch page (for the comments token), then the
        comments page — a third call for `sort=newest`; one call with a
        `page_token`.

        Each comment carries its id, text, the relative `published_time`
        verbatim (with "(edited)"), the author (name, channel id, handle,
        avatar, verified), `likes` and `reply_count` as exact integers when
        YouTube prints them exactly ("14K" stays in `likes_text` only),
        `is_pinned` with YouTube's `pinned_text`, `is_hearted` (creator heart)
        and `author_is_creator`. `replies_page_token` reads a thread's replies
        through this same route. `total_comments_text` is the header's count.
        Comments turned off answer `comments_disabled: true` with YouTube's
        message and no comments (not charged).

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-comments

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`). Required unless `page_token` is given.
            sort: YouTube's Sort-by menu: `top` (YouTube's featured order) or `newest` (one extra upstream
                call on the first page). A `page_token` keeps the sort it was issued with. (default
                'top')
            page_token: `next_page_token` from a previous answer, or a comment's `replies_page_token` to read
                its replies. It carries the video and the sort.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "sort": sort,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/comments", json=_drop_none(body))

    def channel(
        self,
        *,
        channel: Optional[str] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube channel's metadata and latest videos.

        A channel's header and metadata plus its Videos tab, newest first, one ~30-video page
        per call.

        `@handle` and channel URLs resolve through InnerTube
        `navigation/resolve_url` (~1 KB); a `UC…` id goes straight to `browse`
        (~440 KB). `channel` carries the title, handle, `subscribers_text` and
        `video_count_text` verbatim ("27.9M subscribers", "5.8K videos"), the
        full description, keywords, RSS URL, avatar, banner and the header's
        first link (`more_links_text` says how many more YouTube folds away).
        `videos` rows carry views and the relative age verbatim as YouTube
        prints them on the grid ("47K views", "16 hours ago"); a channel with
        no Videos tab answers its metadata with no videos. With `page_token`
        the answer is the next page of `videos` only (an empty page is not
        charged). An unknown handle or id is a 404.

        Credits: 2 (an empty answer, an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-channel

        Args:
            channel: `@handle`, a `UC…` channel id (`channels[].channel_id` or `video.channel.id` from the
                other YouTube routes) or a channel URL (`/@name`, `/channel/UC…`, `/c/…`, `/user/…`).
                Required unless `page_token` is given.
            page_token: `next_page_token` from a previous answer: the next page of videos only (`channel` is
                then null).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "channel": channel,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/channel", json=_drop_none(body))


class Trustpilot:
    """Trustpilot: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def reviews(
        self,
        *,
        domain: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Trustpilot reviews for a company domain.

        One page (20) of Trustpilot reviews, browser-rendered.

        The review page is behind an AWS WAF interstitial to plain HTTP, so
        this renders it in a real browser and reads the page's own
        `__NEXT_DATA__`: business name, TrustScore, total reviews, and each
        review's rating (1-5), title, body, author and date.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trustpilot-reviews

        Args:
            domain: Company domain as Trustpilot names it.
            page: Review page. (default 1, 1..500)
        """
        body = {
            "domain": domain,
            "page": page,
        }
        return self._client.request("POST", "/v1/trustpilot/reviews", json=_drop_none(body))


class G2:
    """G2: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def reviews(
        self,
        *,
        product: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """G2 reviews for a product.

        One page of G2 reviews, browser-rendered.

        G2 serves DataDome to some networks; a blocked page is a 502 naming the block, never an
        empty result. A served page is parsed from its Product JSON-LD and embedded reviews.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/g2-reviews

        Args:
            product: G2 product slug from its URL.
            page: Review page. (default 1, 1..500)
        """
        body = {
            "product": product,
            "page": page,
        }
        return self._client.request("POST", "/v1/g2/reviews", json=_drop_none(body))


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
        """Rightmove sale listings, without a browser.

        One page (24) of Rightmove sale listings, without a browser.

        `location` resolves through Rightmove's own typeahead, or pass a
        ready `location_identifier`. Each listing carries the asking price
        with its display text, address, bedrooms, type and coordinates.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rightmove-search

        Args:
            location: Place name, resolved via Rightmove's typeahead. Ignored when location_identifier is
                supplied.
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


class DomainAu:
    """Domain.com.au: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        location: str,
        mode: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Domain.com.au listings (browser-rendered).

        One page of Domain listings, browser-rendered.

        Akamai refuses plain HTTP, so the search page is rendered in a real browser and read
        from its `__NEXT_DATA__`. Prices stay as Domain's display text — ranges and slogans are
        never parsed into a number.

        Credits: 3 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domain-search

        Args:
            location: Domain suburb slug, e.g. sydney-nsw-2000.
            mode: sale or rent. (default 'sale')
            page: Result page. (default 1, 1..200)
        """
        body = {
            "location": location,
            "mode": mode,
            "page": page,
        }
        return self._client.request("POST", "/v1/domain/search", json=_drop_none(body))


class Markets:
    """Markets: https://scrapercompany.com/docs/reference/markets"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def list(self) -> "ApiResponse[t.MarketsResponse]":
        """List configured markets.

        The markets this deployment is configured for.

        Each entry carries the currency its rates are quoted in and whether that market's
        published rates include tax, so a caller can pick a market without hard-coding either
        fact. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/markets
        """
        return self._client.request("GET", "/v1/markets")


class Account:
    """Usage, request history and billing: https://scrapercompany.com/docs/reference/usage"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def usage(
        self,
        *,
        period: Optional[str] = None,
    ) -> "ApiResponse[t.UsageResponse]":
        """Read this API key's usage.

        Request counts, errors, bytes, and latency for the calling key only.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/usage

        Args:
            period: Aggregation window: 24 hours, 7, 30, or 90 days. (default '30d')
        """
        query = {
            "period": period,
        }
        return self._client.request("GET", "/v1/usage", params=_drop_none(query))

    def list_requests(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        status: Optional[int] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
    ) -> "ApiResponse[t.RequestHistoryResponse]":
        """List this API key's request history.

        Newest-first metadata with keyset pagination and optional filters.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/requests

        Args:
            limit:  (default 50, 1..200)
            cursor: Opaque `next_cursor` from the previous page.
            status: status
            method: method
            path: Exact normalized route path, such as `/v1/calendar`.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
            "status": status,
            "method": method,
            "path": path,
        }
        return self._client.request("GET", "/v1/requests", params=_drop_none(query))

    def get_request(self, request_id: str) -> "ApiResponse[t.RequestRecord]":
        """Read one request-history record.

        Return 404 for missing records and records owned by another key.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/request-detail

        Args:
            request_id: request_id
        """
        return self._client.request("GET", f"/v1/requests/{_quote(request_id)}")

    def billing(self) -> "ApiResponse[t.BillingSummary]":
        """Plan, credit balance and period.

        Plan, credit balance and when the current period ends.

        The first call a new integration should make: it reports whether the key is metered at
        all, what it has left and what renews when. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing
        """
        return self._client.request("GET", "/v1/billing")

    def billing_ledger(
        self,
        *,
        limit: Optional[int] = None,
        before: Optional[int] = None,
    ) -> "ApiResponse[t.BillingLedger]":
        """Credit movements, newest first.

        Credit movements newest first, one page at a time.

        Each row names the route and the amount, so a bill can be reconciled
        against the calls that caused it. Paginate with `before` using the
        `next_before` value from the previous page. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-ledger

        Args:
            limit:  (default 50, 1..200)
            before: Return entries with an id below this.
        """
        query = {
            "limit": limit,
            "before": before,
        }
        return self._client.request("GET", "/v1/billing/ledger", params=_drop_none(query))

    def billing_plans(self) -> "ApiResponse[t.BillingPlans]":
        """Plans and per-endpoint credit costs.

        Every plan, plus the credit cost of every endpoint.

        This is the authoritative price list — the same table that meters requests — so a caller
        can cost a workload before spending anything on it. `GET /v1` carries the same
        per-endpoint costs. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-plans
        """
        return self._client.request("GET", "/v1/billing/plans")


class StoredRates:
    """Stored rates: https://scrapercompany.com/docs/reference/stored-rates"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def list(
        self,
        *,
        token: str,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.StoredRatesResponse]":
        """Read current stored rates without scraping.

        Stored-rate lookup with explicit freshness metadata.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stored-rates

        Args:
            token: Google property token whose rates have already been collected into stored rates (for
                example by a `POST /v1/jobs` batch).
            start: Inclusive first stay date.
            end: Inclusive last stay date.
            limit:  (default 500, 1..2000)
        """
        query = {
            "token": token,
            "start": start,
            "end": end,
            "limit": limit,
        }
        return self._client.request("GET", "/v1/rates/stored", params=_drop_none(query))

    def status(self) -> "ApiResponse[Dict[str, Any]]":
        """Inspect stored-rates service status.

        Operational status and record counts for the stored-rates service.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/storage-status
        """
        return self._client.request("GET", "/v1/storage/status")


class AsyncGoogleHotels:
    """Google Hotels: https://scrapercompany.com/google-hotels-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def find_property(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        market: Optional[Union[t.CountryMarket, str]] = None,
        fallback_markets: Optional[List[str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        limit: Optional[int] = None,
        verify: Optional[bool] = None,
    ) -> "ApiResponse[t.SearchResponse]":
        """Find a property token by name.

        Resolve a hotel name to candidate property tokens.

        Verification is on by default: each candidate is checked with a calendar lookup (slower,
        but no extra credits; a search costs 2 credits). That is the right default for
        onboarding: a wrong token yields rates that are entirely plausible and belong to a
        different hotel. Turn it off only when a human is going to confirm the choice anyway.

        Not a hot path — tokens are stable, so resolve once and store the result. Google
        rate-limits search more aggressively than the calendar.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/search

        Args:
            name: Property name as a guest would type it. Fuzzy — exact punctuation does not matter.
            city: Strongly recommended. Without it a common brand name matches the wrong city.
            market: ISO country/Google market to try first, e.g. `US`, `MX`, `GD`. Search accepts markets
                beyond the pricing markets listed by `GET /v1/markets` because property tokens are
                global; the response reports where it matched.
            fallback_markets: Markets tried in order only when the requested market returns zero candidates. Defaults
                to `US`, which often indexes Caribbean properties absent from their local Google market.
                Pass `[]` to disable fallback. The response always reports `attempted_markets`,
                `matched_market`, and `market_fallback_used`. (default ["US"])
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum.
            limit: Candidates to return, best match first. (default 5, 1..10)
            verify: Fetch each candidate to confirm the token resolves and read back its real name. Slower,
                far fewer wrong matches. (default true)
        """
        body = {
            "name": name,
            "city": city,
            "market": market,
            "fallback_markets": fallback_markets,
            "currency": currency,
            "limit": limit,
            "verify": verify,
        }
        return await self._client.request("POST", "/v1/search", json=_drop_none(body))

    async def calendar(
        self,
        *,
        token: str,
        market: Optional[Union[t.Market52, str]] = None,
        country: Optional[Union[t.Country, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        days: Optional[int] = None,
        start: Optional[str] = None,
        adults: Optional[int] = None,
        los: Optional[int] = None,
        rates_include_tax: Optional[bool] = None,
        is_hostel: Optional[bool] = None,
        probe_min_stay: Optional[bool] = None,
        basis: Optional[Union[Literal["cheapest", "mainstream"], str]] = None,
        verify_sources: Optional[int] = None,
    ) -> "ApiResponse[t.CalendarResponse]":
        """Price a forward horizon in one call.

        Forward horizon of nightly rates — the cheap bulk path.

        Credits: 8, plus 5 per night with `basis: mainstream` and 5 per `verify_sources`
        spot-check (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/calendar

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            country: Two-letter `gl` override. Normally set by `market`.
            currency: ISO currency for the returned prices.
            days: Nights to price, starting at `start`. Max 330. (default 90, 1..330)
            start: First stay date. Defaults to tomorrow.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            los: Length of stay per quote. Nightly price genuinely moves with LOS. (default 1, 1..30)
            rates_include_tax: Overrides the market default; pass the property's own setting
            is_hostel: Hostels are priced per bed rather than per room, so occupancy changes the rate
                differently. Set this and the per-person maths is applied. (default false)
            probe_min_stay: Re-ask for any night that will not price as a single night. Google returns a two-night-
                minimum night identically to a sold-out one — empty, with no reason and no min-stay
                field — so without this, weekends silently vanish. On a beach market in August that was
                every Friday and Saturday on half the comp set. Filled rows carry `min_length_of_stay`
                and a per-night rate derived from the longer stay. Costs one extra call per probe level,
                not per date. (default true)
            basis: What the nightly figure should mean. **`cheapest` (default)** is the fast calendar path:
                one small request for the whole horizon. It returns Google's lowest bookable rate,
                including aggregators. The base/fees/taxes/total split and SERP-compatible
                `rate_before_taxes_with_fees` remain populated. **`mainstream`** also returns
                `rate_mainstream_total` / `rate_mainstream_base` / `mainstream_source` /
                `aggregator_discount` — the cheapest rate on Booking, Expedia, Hotels.com, Priceline,
                Tripadvisor or Agoda, which is what a comp-set audit means by 'the OTA rate'.
                `rate_total` is left untouched, so both bases are available. This is intentionally
                expensive: it samples multi-megabyte offers pages and, when an aggregator sets the
                floor, re-prices each date. Measured on a 14-day request it took about 8s versus 0.4s
                for `cheapest`; use it selectively. `basis_applied` reports which path ran. (default
                'cheapest')
            verify_sources: Spot-check this many nights against the per-OTA offers page and return a `source_check`
                block. The Google calendar gives one price per night and never says which source it came
                from — usually a mainstream OTA, but where a discounter undercuts them it reports the
                discounter. Measured on four properties: three matched the cheapest mainstream OTA to
                the cent, the fourth's figure was Super.com's at 15% under. Costs one ~3 MB offers fetch
                per sampled night, so it is a sample, not every date. (default 0, 0..5)
        """
        body = {
            "token": token,
            "market": market,
            "country": country,
            "currency": currency,
            "days": days,
            "start": start,
            "adults": adults,
            "los": los,
            "rates_include_tax": rates_include_tax,
            "is_hostel": is_hostel,
            "probe_min_stay": probe_min_stay,
            "basis": basis,
            "verify_sources": verify_sources,
        }
        return await self._client.request("POST", "/v1/calendar", json=_drop_none(body))

    async def stay(
        self,
        *,
        token: str,
        check_in: str,
        check_out: str,
        market: Optional[Union[t.Market52, str]] = None,
        country: Optional[Union[t.Country, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        rates_include_tax: Optional[bool] = None,
        is_hostel: Optional[bool] = None,
    ) -> "ApiResponse[t.StayResponse]":
        """Price one explicit stay window.

        One explicit stay window. `rate` is the WHOLE-STAY figure — length of stay moves the
        nightly price, so dividing it out would misrepresent it.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stay

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Must be after `check_in`. The gap is the LOS, and the per-night price does change with
                it.
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            country: `gl` override.
            currency: ISO currency for the returned prices.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            rates_include_tax: Which basis the summary price uses. Omit to take the market convention; pass the
                property's own setting to override.
            is_hostel: Hostels are priced per bed rather than per room, so occupancy changes the rate
                differently. Set this and the per-person maths is applied. (default false)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "check_out": check_out,
            "market": market,
            "country": country,
            "currency": currency,
            "adults": adults,
            "rates_include_tax": rates_include_tax,
            "is_hostel": is_hostel,
        }
        return await self._client.request("POST", "/v1/stay", json=_drop_none(body))

    async def offers(
        self,
        *,
        token: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        market: Optional[Union[t.Market52, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        rates_include_tax: Optional[bool] = None,
        property_name: Optional[str] = None,
        include_metasearch: Optional[bool] = None,
        free_cancellation_only: Optional[bool] = None,
        device: Optional[Union[Literal["android", "desktop", "iphone"], str]] = None,
        coverage: Optional[int] = None,
        require_sources: Optional[List[str]] = None,
        require_rooms: Optional[bool] = None,
    ) -> "ApiResponse[t.OffersResponse]":
        """Per-OTA offers for one night.

        Per-OTA breakdown for one night. Heavier than /v1/calendar (~365 KB on the wire vs ~30
        KB), so use it for the dates that matter, not all of them.

        Credits: 10 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/offers

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Alternative to `nights`; wins if both are given.
            nights: Ignored when `check_out` is given. (default 1, 1..30)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            currency: ISO currency for the returned prices.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            rates_include_tax: Which basis the summary price uses. Defaults to the market convention.
            property_name: Improves official-site detection
            include_metasearch: Include metasearch aggregators (Trivago, Vio, Kayak, Goseek) alongside real OTAs. Off by
                default: they resell other sources, so they inflate the offer count without adding
                inventory. (default false)
            free_cancellation_only: Only offers with a stated free-cancellation deadline (default false)
            device: Render profile. Google returns a different offer list per device and desktop is the
                thinnest — iphone found 17 offers where desktop found 12 on the same property. (default
                'iphone')
            coverage: Fetch this many device profiles and merge. Costs one ~3 MB page each; 2 is the sensible
                maximum. (default 1, 1..3)
            require_sources: Sources to insist on; retries a thin render. Defaults to official + Booking + Hotels.com
                + Expedia + Agoda. Pass [] to disable.
            require_rooms: Re-render (up to 3 extra pages, ~3 MB each) until an offer carries per-room detail.
                Google omits room detail from about half of renders at random; `carried_room_detail`
                says which you got. (default false)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "market": market,
            "currency": currency,
            "adults": adults,
            "rates_include_tax": rates_include_tax,
            "property_name": property_name,
            "include_metasearch": include_metasearch,
            "free_cancellation_only": free_cancellation_only,
            "device": device,
            "coverage": coverage,
            "require_sources": require_sources,
            "require_rooms": require_rooms,
        }
        return await self._client.request("POST", "/v1/offers", json=_drop_none(body))

    async def rooms(
        self,
        *,
        token: str,
        check_in: str,
        nights: Optional[int] = None,
        market: Optional[Union[t.Market52, str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        sources: Optional[List[str]] = None,
        room_attempts: Optional[int] = None,
    ) -> "ApiResponse[t.RoomMatrixResponse]":
        """Room types by OTA, aligned on one signature.

        Room types by OTA, aligned onto a comparable signature.

        Each OTA names the same room its own way — on one property the official site and Expedia
        shared **zero** names verbatim — so a pivot on the raw name shows every row filled by
        one source. Rows here are keyed on a normalised signature and every cell keeps the
        source's own wording.

        Room detail rides on Google's featured-offer blocks, which the thin variant of the page
        omits entirely. A source with `rooms: 0` means this render carried none for it, NOT that
        the OTA has no inventory.

        Google serves a room-less variant of the page about half the time (measured 2026-10-03,
        18 of 36 renders), which is why this used to come back empty so often. It now re-renders
        up to `room_attempts` times (default 3) and keeps the first render with room detail;
        `render.renders` is what that cost. A matrix still without rooms is `status:
        "no_room_detail"` and is not billed.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rooms

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            currency: ISO currency for the returned prices.
            adults: Occupancy: number of adults, 1-8. Children are not supported by the Google calendar.
                (default 2, 1..8)
            sources: Defaults to ['Official site', 'Booking.com', 'Hotels.com', 'Expedia']
            room_attempts: Extra page renders to try when a render carries no room detail. Google serves a room-
                less variant of the same page about half the time (measured 2026-10-03), so one render
                alone returns an empty matrix that often. Each render is ~3 MB upstream; 0 restores
                single-render behaviour. (default 3, 0..5)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "nights": nights,
            "market": market,
            "currency": currency,
            "adults": adults,
            "sources": sources,
            "room_attempts": room_attempts,
        }
        return await self._client.request("POST", "/v1/rooms", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
        check_in: str,
        check_out: str,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        sort_by: Optional[Union[Literal["highest_rating", "lowest_price", "most_reviewed", "relevance"], str]] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        free_cancellation: Optional[bool] = None,
        special_offers: Optional[bool] = None,
        eco_certified: Optional[bool] = None,
        children_ages: Optional[List[int]] = None,
        page_token: Optional[str] = None,
        min_rating: Optional[float] = None,
        hotel_class: Optional[List[int]] = None,
        amenities: Optional[List[int]] = None,
        property_types: Optional[List[int]] = None,
    ) -> "ApiResponse[t.GoogleHotelsSearchResponse]":
        """Search a destination for hotels and prices.

        One page (~20) of the properties Google Hotels lists for a destination.

        Each property carries its `property_token` (feed it to `/v1/calendar` or
        `/v1/offers`), rating, class, amenities, images, coordinates, deal signal
        and the lowest price for the stay, itemised into base, taxes, fees and
        total with provenance. Vacation rentals add their seller rows. Page on with
        `pagination.next_page_token`, resending the same body.

        One upstream call per page. Prices follow the market Google sees the request from;
        `warnings` says when that market could not be verified.

        Credits: 4 per page of results; an empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/hotels-destination-search

        Args:
            q: Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels
                in Montreal`, `Paris`, `hotels near JFK`. Google resolves it to a place; the response
                reports which in `search_information.location`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date, after `check_in`; at most 30 nights.
            adults: Adults in the room. Encoded as one guest entry each, the way Google's own control sends
                them. (default 2, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter Google country (market). Sets the market; the currency is requested
                separately. (default 'us')
            hl: Interface language. Display strings follow it; hotel amenity names are always English.
                (default 'en')
            sort_by: Result order, as Google's Sort by control. (default 'relevance')
            price_min: Minimum nightly price in `currency`.
            price_max: Maximum nightly price in `currency`.
            free_cancellation: Only properties Google lists with free cancellation. (default false)
            special_offers: Only properties with a special offer. (default false)
            eco_certified: Only eco-certified properties. (default false)
            children_ages: One age (0-17) per child. Google prices on each age; the response is rejected if Google
                priced a different party. (default [])
            page_token: Opaque cursor from `pagination.next_page_token` of the previous page. Resend the same
                query, stay, occupancy and filters with it, exactly as with SERP API.
            min_rating: Minimum guest rating: 3.5, 4.0 or 4.5.
            hotel_class: Star classes to include, 2-5. (default [])
            amenities: Amenity filter ids: 1 Free parking, 3 Parking, 4 Indoor pool, 5 Outdoor pool, 6 Pool, 7
                Fitness center, 8 Restaurant, 9 Free breakfast, 10 Spa, 11 Beach access, 12 Child-
                friendly, 15 Bar, 19 Pet-friendly, 22 Room service, 35 Free Wi-Fi, 40 Air-conditioned,
                52 All-inclusive available, 53 Wheelchair accessible, 61 EV charger. (default [])
            property_types: Property-type filter ids: 12 Beach hotels, 13 Boutique hotels, 14 Hostels, 15 Inns, 16
                Motels, 17 Resorts, 18 Spa hotels, 19 Bed and breakfasts, 20 Other, 21 Apartment hotels,
                22 Minshuku, 23 Japanese-style business hotels, 24 Ryokan. (default [])
        """
        body = {
            "q": q,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "hl": hl,
            "sort_by": sort_by,
            "price_min": price_min,
            "price_max": price_max,
            "free_cancellation": free_cancellation,
            "special_offers": special_offers,
            "eco_certified": eco_certified,
            "check_in": check_in,
            "check_out": check_out,
            "children_ages": children_ages,
            "page_token": page_token,
            "min_rating": min_rating,
            "hotel_class": hotel_class,
            "amenities": amenities,
            "property_types": property_types,
        }
        return await self._client.request("POST", "/v1/hotels/search", json=_drop_none(body))

    async def serp_search(
        self,
        *,
        q: str,
        check_in_date: str,
        check_out_date: str,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        sort_by: Optional[Union[Literal["highest_rating", "lowest_price", "most_reviewed", "relevance"], str]] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        free_cancellation: Optional[bool] = None,
        special_offers: Optional[bool] = None,
        eco_certified: Optional[bool] = None,
        engine: Optional[Union[Literal["google_hotels"], str]] = None,
        property_type: Optional[Union[Literal["hotel", "vacation_rental"], str]] = None,
        children_ages: Optional[Union[str, List[int]]] = None,
        rating: Optional[Union[Literal[7, 8, 9], int]] = None,
        hotel_class: Optional[Union[str, List[int]]] = None,
        amenities: Optional[Union[str, List[int]]] = None,
        property_types: Optional[Union[str, List[int]]] = None,
        brands: Optional[Union[str, List[int]]] = None,
        for_displaced_individuals: Optional[bool] = None,
        bedrooms: Optional[int] = None,
        bathrooms: Optional[int] = None,
        bounding_box: Optional[str] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.SerpGoogleHotelsResponse]":
        """google_hotels destination search, drop-in.

        Drop-in for the standard SERP API `engine=google_hotels`.

        Same request names and response hierarchy (`search_parameters`,
        `search_information`, `properties[]`, `brands[]`, `pagination`).
        Extracted prices are exact floats rather than rounded integers, and each
        property adds `prices[]` where Google attached seller rows. Filters this
        source cannot honour are refused with 422 instead of being ignored.

        Credits: 4 per page of results; an empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels

        Args:
            q: Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels
                in Montreal`, `Paris`, `hotels near JFK`. Google resolves it to a place; the response
                reports which in `search_information.location`.
            check_in_date: First night of the stay, `YYYY-MM-DD`.
            check_out_date: Departure date, after `check_in_date`; at most 30 nights.
            adults: Adults in the room. Encoded as one guest entry each, the way Google's own control sends
                them. (default 2, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter Google country (market). Sets the market; the currency is requested
                separately. (default 'us')
            hl: Interface language. Display strings follow it; hotel amenity names are always English.
                (default 'en')
            sort_by: Result order, as Google's Sort by control. (default 'relevance')
            price_min: Minimum nightly price in `currency`.
            price_max: Maximum nightly price in `currency`.
            free_cancellation: Only properties Google lists with free cancellation. (default false)
            special_offers: Only properties with a special offer. (default false)
            eco_certified: Only eco-certified properties. (default false)
            engine: Accepted for SERP API compatibility; must be `google_hotels`. (default 'google_hotels')
            property_type: `hotel` (default) is Google's own list, which Google may blend with vacation rentals;
                each result states its `type`. `vacation_rental` is refused with 422: Google does not
                honour the rentals-only category for this search, so it is refused rather than silently
                ignored. (default 'hotel')
            children_ages: Comma-separated child ages, 0-17 (SERP API: `2,5`).
            rating: SERP API rating code: 7 (3.5+), 8 (4.0+), 9 (4.5+).
            hotel_class: Comma-separated star classes, 2-5.
            amenities: Comma-separated amenity ids (same ids as SERP API/SerpApi, e.g. 6 Pool, 35 Free Wi-Fi).
            property_types: Comma-separated property-type ids, e.g. 19 Bed and breakfasts, 14 Hostels.
            brands: Not supported: Google ignores brand filters on this search, so a non-empty value is
                refused with 422.
            for_displaced_individuals: Not supported; `true` is refused with 422. (default false)
            bedrooms: Vacation-rental filter. Not supported; a value above 0 is refused with 422.
            bathrooms: Vacation-rental filter. Not supported; a value above 0 is refused with 422.
            bounding_box: Not supported; search by `q`.
            next_page_token: Opaque cursor from `pagination.next_page_token` of the previous page. Resend the same
                query, stay, occupancy and filters with it, exactly as with SERP API.
            zero_retention: Accepted for SERP API compatibility; search results are never persisted. (default false)
        """
        body = {
            "q": q,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "hl": hl,
            "sort_by": sort_by,
            "price_min": price_min,
            "price_max": price_max,
            "free_cancellation": free_cancellation,
            "special_offers": special_offers,
            "eco_certified": eco_certified,
            "engine": engine,
            "property_type": property_type,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "children_ages": children_ages,
            "rating": rating,
            "hotel_class": hotel_class,
            "amenities": amenities,
            "property_types": property_types,
            "brands": brands,
            "for_displaced_individuals": for_displaced_individuals,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "bounding_box": bounding_box,
            "next_page_token": next_page_token,
            "zero_retention": zero_retention,
        }
        return await self._client.request("POST", "/v1/serp/google_hotels", json=_drop_none(body))

    async def property_details(
        self,
        *,
        property_token: str,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One property's details record: name, address, phone.

        The address-bearing render for one property token.

        The search card omits the mailing address; pinning the token answers
        with the details widget, parsed like any property card: name, mailing
        address, phone, rating, review count, class, times. Use it to confirm a
        `/v1/hotels/search` result is the property you meant before targeting it
        with rate or review calls. The stay dates it prices are transport for
        this call and not its answer.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-property

        Args:
            property_token: Token returned by `POST /v1/hotels/search`.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Country for the request. (default 'us')
            hl: Language for the request. (default 'en')
        """
        body = {
            "property_token": property_token,
            "currency": currency,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/hotels/property", json=_drop_none(body))

    async def resolve(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        limit: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find properties by name and place, with addresses.

        Look up a hotel by name and place, identify it by address.

        Runs the destination search for `q` (name plus city, region or country;
        `gl` biases the market), then fetches each of the top `limit`
        candidates' details record to attach the mailing address and phone. The
        answer lists the properties with their `property_token`, ready for
        `/v1/calendar`, `/v1/offers` and `/v1/hotels/reviews`, so the lookup
        happens once and the token is stored.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-resolve

        Args:
            q: Hotel name plus city, region or country.
            gl: Country market for the search. (default 'us')
            hl: Language for the search. (default 'en')
            limit: How many candidates to resolve with addresses (1-3). (default 3, 1..3)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
            "limit": limit,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/hotels/resolve", json=_drop_none(body))

    async def reviews(
        self,
        *,
        property_token: str,
        pages: Optional[int] = None,
        page_token: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews, aggregated by provider.

        Google Hotels guest reviews for one property token.

        Google mixes its own reviews with Tripadvisor's, Priceline's and others'; each row names
        its `provider` and keeps that provider's rating scale (5 for Google/Tripadvisor, 10 for
        Priceline) rather than a silently renormalised one. Ten reviews per page; `pages`
        follows Google's continuation token, and `next_page_token` continues past that.

        Credits: 2 per page fetched (`pages` 1-10; failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-hotels-reviews

        Args:
            property_token: Token returned by `POST /v1/hotels/search` or `POST /v1/hotels/property`.
            pages: How many 10-review pages to follow. (default 1, 1..10)
            page_token: Continuation token from a previous answer's `next_page_token`.
            gl: Country for the request. (default 'us')
            hl: Language for the request. (default 'en')
        """
        body = {
            "property_token": property_token,
            "pages": pages,
            "page_token": page_token,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/hotels/reviews", json=_drop_none(body))

    async def serp_property(
        self,
        *,
        property_token: str,
        check_in_date: str,
        check_out_date: str,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        property_name: Optional[str] = None,
        sources: Optional[List[str]] = None,
        source_coverage: Optional[Union[Literal["adaptive", "full"], str]] = None,
    ) -> "ApiResponse[t.SerpPropertyResponse]":
        """google_hotels_property, drop-in.

        Drop-in shape for the standard SERP API google_hotels_property.

        Repointing an existing integration is a base-URL change. `extracted_price` is populated
        where SERP API may omit it, and prices are exact floats rather than rounded integers.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels-property

        Args:
            property_token: Google property token — The standard SERP API name for the same value `/v1/search`
                returns as `token`.
            check_in_date: First night of the stay, `YYYY-MM-DD`.
            check_out_date: Departure date. Must be after `check_in_date`.
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter country for the Google request, the standard SERP API spelling of `market`.
                (default 'us')
            property_name: Optional. Improves official-site detection when the hotel's own row is labelled with its
                brand name.
            sources: Optional seller allowlist. Names are canonicalized, so `Expedia.com` and `Expedia` are
                equivalent. Omit for all Google sellers.
            source_coverage: `full` starts iPhone and desktop renders in parallel for maximum breadth. `adaptive`
                starts with iPhone and fetches desktop only when a requested seller is absent. (default
                'full')
        """
        body = {
            "property_token": property_token,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "property_name": property_name,
            "sources": sources,
            "source_coverage": source_coverage,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_hotels_property",
            json=_drop_none(body),
        )

    async def serp_calendar(
        self,
        *,
        property_token: str,
        days: Optional[int] = None,
        start: Optional[str] = None,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        gl: Optional[Union[t.Country, str]] = None,
        los: Optional[int] = None,
    ) -> "ApiResponse[t.SerpCalendarResponse]":
        """Horizon sweep in the standard SERP API parameter style.

        No SERP API equivalent — a whole forward horizon in one call.

        Other SERP APIs bill one request per stay date; this returns ~330 nights in a single
        ~105 KB response. `extracted_price_before_taxes` uses the standard SERP API
        base-plus-mandatory-fees basis; `extracted_price_base` and `fees` preserve the itemised
        values.

        Credits: 8 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels-calendar

        Args:
            property_token: Google property token, as returned by `/v1/search`.
            days: Nights to price in one call. Max 330. (default 90, 1..330)
            start: First stay date. Defaults to tomorrow.
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter country for the request. (default 'us')
            los: Length of stay each night is priced at. The per-night figure genuinely moves with LOS.
                (default 1, 1..30)
        """
        body = {
            "property_token": property_token,
            "days": days,
            "start": start,
            "adults": adults,
            "currency": currency,
            "gl": gl,
            "los": los,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_hotels_calendar",
            json=_drop_none(body),
        )


class AsyncGoogleFlights:
    """Google Flights: https://scrapercompany.com/google-flights-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        departure: str,
        arrival: str,
        departure_date: str,
        return_date: Optional[str] = None,
        departure_id: Optional[str] = None,
        arrival_id: Optional[str] = None,
        multi_city: Optional[List[t.FlightsLegSpec]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants_in_seat: Optional[int] = None,
        infants_on_lap: Optional[int] = None,
        cabin_class: Optional[Union[Literal["business", "economy", "first", "premium_economy"], str]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        stops: Optional[int] = None,
        include_airlines: Optional[str] = None,
        exclude_airlines: Optional[str] = None,
        max_price: Optional[int] = None,
        max_duration: Optional[int] = None,
        outbound_times: Optional[str] = None,
        return_times: Optional[str] = None,
        carry_on_bags: Optional[int] = None,
        checked_bags: Optional[int] = None,
        exclude_basic_economy: Optional[bool] = None,
        less_emissions: Optional[bool] = None,
        layover_duration: Optional[str] = None,
        connecting_airports: Optional[str] = None,
        exclude_connecting_airports: Optional[str] = None,
        sort_by: Optional[Union[Literal["arrival_time", "departure_time", "duration", "emissions", "price", "top_flights"], str]] = None,
    ) -> "ApiResponse[t.FlightsSearchResponse]":
        """Google Flights search for itineraries.

        Every itinerary Google Flights offers, with per-segment detail.

        One shopping RPC (~0.3 s, ~185 KB for a typical one-way):
        Google's best and other flights, flight numbers, operating carrier,
        aircraft, legroom, amenities, layovers, emissions, bags included, price
        insights and a Google Flights link per itinerary. Round trips and
        multi-city return the first leg's options with a `departure_token` for
        `/v1/serp/google_flights_return`; complete itineraries carry a
        `booking_token` for `/v1/serp/google_flights_booking`.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights

        Args:
            departure: IATA airport code (`JFK`) or IATA city code (`NYC`, `LON`, `PAR`, `TYO`...: every
                airport of that city). For several airports or a Google city id use `departure_id`.
            arrival: IATA airport code (`JFK`) or IATA city code (`NYC`, `LON`, `PAR`, `TYO`...: every
                airport of that city). For several airports or a Google city id use `arrival_id`.
            departure_date: Outbound flight date, `YYYY-MM-DD`.
            return_date: Return flight date for round-trip. Omit for one-way.
            departure_id: SerpApi's `departure_id`: overrides `departure` with comma-separated IATA airport/city
                codes and/or Google city ids (`/m/02_286`), up to 7. `departure` is then only the label
                echoed back.
            arrival_id: SerpApi's `arrival_id`: overrides `arrival` the same way, e.g. a city id from
                `/v1/serp/google_flights_location_search`.
            multi_city: Makes the trip multi-city: the legs after the first (`departure` -> `arrival` on
                `departure_date`), 1-4 of them, in date order. The response lists options for the first
                leg; follow `departure_token` for each next leg. Not combinable with `return_date`.
            adults: Number of adult passengers (12+ years old). (default 1, 1..9)
            children: Number of children (2-11 years old). (default 0, 0..8)
            infants_in_seat: Number of infants with seat (under 2 years old). (default 0, 0..4)
            infants_on_lap: Number of lap infants (under 2 years old); at most one per adult. (default 0, 0..4)
            cabin_class: Cabin class: economy, premium_economy, business, first. (default 'economy')
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            hl: Language code for results. (default 'en')
            gl: Market/country code (two letters). (default 'us')
            stops: Maximum stops filter: 0=nonstop only, 1=max 1 stop, 2=max 2 stops. Omit for any number
                of stops.
            include_airlines: Comma-separated IATA airline codes and/or alliances (`STAR_ALLIANCE`, `SKYTEAM`,
                `ONEWORLD`) to keep, e.g. `AC,UA`. Cannot be combined with `exclude_airlines`.
            exclude_airlines: Comma-separated airline codes to drop. Google's rule: an itinerary also sold under a
                codeshare partner that is not excluded is kept.
            max_price: Only itineraries at or below this price, in `currency`.
            max_duration: Maximum door-to-door travel time per leg, minutes.
            outbound_times: Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23;
                `8,12` = leaves 08:00-12:59). SerpApi's format. First leg.
            return_times: Hour window `from,to` for departure, optionally followed by `from,to` for arrival (0-23;
                `8,12` = leaves 08:00-12:59). SerpApi's format. Return leg; needs `return_date`.
            carry_on_bags: Carry-on bags per passenger to include in the price (Google adds the airline's bag
                fees). (default 0, 0..1)
            checked_bags: Checked bags per passenger to include in the price. (default 0, 0..2)
            exclude_basic_economy: Hide basic-economy fares (Google's "Economy (exclude Basic)"; offered on US routes).
                (default false)
            less_emissions: Only flights with lower-than-typical emissions. (default false)
            layover_duration: Layover length window `min,max` in minutes, e.g. `60,240`.
            connecting_airports: Only connect through these airports (comma-separated IATA codes).
            exclude_connecting_airports: Never connect through these airports.
            sort_by: Result order (SerpApi `sort_by` 1-6 in the same order): top_flights, price,
                departure_time, arrival_time, duration, emissions. With anything but top_flights Google
                returns no separate best group. (default 'top_flights')
        """
        body = {
            "departure": departure,
            "arrival": arrival,
            "departure_date": departure_date,
            "return_date": return_date,
            "departure_id": departure_id,
            "arrival_id": arrival_id,
            "multi_city": multi_city,
            "adults": adults,
            "children": children,
            "infants_in_seat": infants_in_seat,
            "infants_on_lap": infants_on_lap,
            "cabin_class": cabin_class,
            "currency": currency,
            "hl": hl,
            "gl": gl,
            "stops": stops,
            "include_airlines": include_airlines,
            "exclude_airlines": exclude_airlines,
            "max_price": max_price,
            "max_duration": max_duration,
            "outbound_times": outbound_times,
            "return_times": return_times,
            "carry_on_bags": carry_on_bags,
            "checked_bags": checked_bags,
            "exclude_basic_economy": exclude_basic_economy,
            "less_emissions": less_emissions,
            "layover_duration": layover_duration,
            "connecting_airports": connecting_airports,
            "exclude_connecting_airports": exclude_connecting_airports,
            "sort_by": sort_by,
        }
        return await self._client.request("POST", "/v1/serp/google_flights", json=_drop_none(body))

    async def return_flights(
        self,
        *,
        departure_token: str,
    ) -> "ApiResponse[t.FlightsReturnResponse]":
        """Google Flights return or next-leg options.

        The return flights for a chosen outbound (or the next multi-city leg).

        SerpApi's `departure_token` flow: pass the `departure_token` of an itinerary from
        `/v1/serp/google_flights`. Prices are for the whole trip, as Google shows them. Last-leg
        options carry a `booking_token`.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-return

        Args:
            departure_token: `departure_token` of an itinerary from `/v1/serp/google_flights` (or of a previous
                `/v1/serp/google_flights_return` leg of a multi-city trip). It carries the search, so
                nothing else is needed.
        """
        body = {
            "departure_token": departure_token,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_flights_return",
            json=_drop_none(body),
        )

    async def booking_options(
        self,
        *,
        booking_token: str,
    ) -> "ApiResponse[t.FlightsBookingResponse]":
        """Google Flights booking options for an itinerary.

        Who sells the itinerary and for how much (SerpApi `booking_options`).

        Airline direct and OTAs, each with price, fare name and rules, bag fees, the seller's
        local-currency price and Google's click-through as both a POST form (`booking_request`)
        and a GET link (`booking_url`). Google gathers seller prices while the request is open:
        expect 3-12 s.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-booking

        Args:
            booking_token: `booking_token` of a complete itinerary: a one-way result of `/v1/serp/google_flights`,
                or a return/last-leg result of `/v1/serp/google_flights_return`.
        """
        body = {
            "booking_token": booking_token,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_flights_booking",
            json=_drop_none(body),
        )

    async def locations(
        self,
        *,
        q: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[t.FlightsLocationSearchResponse]":
        """Resolve a city or airport to IATA codes.

        Google Flights' own autocomplete: airports, cities (with their airports) and regions for
        a name. A city's `id` (`/m/...`) is accepted as `departure`/`arrival` by
        `/v1/serp/google_flights`. ~0.1 s; repeated queries are served from a 6-hour cache.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-locations

        Args:
            q: City, airport or region name, or a code (`paris`, `Heathrow`, `NYC`).
            hl: Language of the returned names. (default 'en')
            gl: Market/country code (two letters). (default 'us')
        """
        body = {
            "q": q,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_flights_location_search",
            json=_drop_none(body),
        )

    async def calendar(
        self,
        *,
        departure: str,
        arrival: str,
        departure_date: str,
        return_date: Optional[str] = None,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        date_window_days: Optional[int] = None,
    ) -> "ApiResponse[t.FlightsCalendarResponse]":
        """Google Flights date-grid pricing.

        Google Flights calendar/date-grid pricing.

        Similar to the standard SERP API google_flights_calendar. Returns cheapest prices across
        a date range for flexible-date comparison.

        Credits: 6 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-calendar

        Args:
            departure: IATA departure airport code.
            arrival: IATA arrival airport code.
            departure_date: Target outbound date (center of date range).
            return_date: Target return date for round-trip. Omit for one-way.
            adults: Number of passengers. (default 1, 1..9)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            hl: Language code. (default 'en')
            gl: Market/country code. (default 'us')
            date_window_days: Days before/after target date to include in grid. (default 7, 1..30)
        """
        body = {
            "departure": departure,
            "arrival": arrival,
            "departure_date": departure_date,
            "return_date": return_date,
            "adults": adults,
            "currency": currency,
            "hl": hl,
            "gl": gl,
            "date_window_days": date_window_days,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_flights_calendar",
            json=_drop_none(body),
        )


class AsyncBooking:
    """Booking.com: https://scrapercompany.com/booking-com-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.BookingSearchResponse]":
        """Find a Booking.com slug by hotel name.

        Resolve a hotel name to Booking.com's country/slug identifier.

        Add `city` whenever possible. A slug is stable, so search once during onboarding and
        store `recommended_match` for calendar and room calls. It is null when only weak or
        ambiguous candidates were found; `matches` remains available for manual review.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended for common hotel names. It is sent to Booking.com with the name so
                results come from the intended city.
            limit: Maximum candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/booking/search", json=_drop_none(body))

    async def calendar(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        start: Optional[str] = None,
        days: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.BookingCalendarResponse]":
        """Price calendar — 61 dates per call.

        Booking.com forward horizon — 61 dates per call.

        `price` is the hotel's undiscounted base rate per night, before Booking
        promotions and excluding taxes and charges, not the payable rate. It
        equals the crossed-out price only on hotels running a Late Escape Deal
        (OYO Red Hill Chennai, 2026-10-17: calendar 3,323 INR = crossed-out
        3,322.57 vs 1,196 INR payable + 93.81 taxes and charges); other deals
        strike through a lower figure. For payable prices and parity use
        `POST /v1/ota/booking/rooms`; use this for availability and trend.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-calendar

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`. For `booking.com/hotel/us/moxy-
                boston-downtown.html` the slug is `moxy-boston-downtown` and `country` is `us`.
            country: The two-letter segment in the URL *before* the slug — part of the property's address on
                Booking, not your own location. (default 'us')
            start: Defaults to today.
            days: Booking truncates any single response to 61 days, so larger windows are paged
                automatically — a year is 6 calls, not 1. (default 61, 1..365)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "start": start,
            "days": days,
            "currency": currency,
            "adults": adults,
            "rooms": rooms,
            "country_market": country_market,
        }
        return await self._client.request("POST", "/v1/ota/booking", json=_drop_none(body))

    async def reviews(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        skip: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[Union[Literal["MOST_RELEVANT", "NEWEST_FIRST", "OLDEST_FIRST"], str]] = None,
        text: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews from the property page's own query document.

        Booking.com guest reviews for one property slug.

        The bootstrap is the same WAF-cleared page fetch the calendar uses; it yields the CSRF
        token plus the numeric ids the reviews query needs. Ratings are 0-10; each review keeps
        the guest, their country, the room type, the stay dates, and the property's reply.
        `text` filters by keyword server-side. That answer is billed like any other: only a
        reply with nothing in it is free.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-reviews

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            skip: Reviews to skip before this page. (default 0, 0..)
            limit: Reviews per page (Booking caps at 25). (default 10, 1..25)
            sort: One of Booking's own sort enums. (default 'MOST_RELEVANT')
            text: Keyword filter Booking applies server-side.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "skip": skip,
            "limit": limit,
            "sort": sort,
            "text": text,
        }
        return await self._client.request("POST", "/v1/ota/booking/reviews", json=_drop_none(body))

    async def rooms(
        self,
        *,
        pagename: str,
        check_in: str,
        country: Optional[Union[t.Country, str]] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.BookingRoomsResponse]":
        """Room types and rate plans.

        Booking.com room types and rate plans for one stay window.

        Fills the gap left by `/v1/rooms`: Google's entity page frequently carries no room
        detail for the Booking.com row, so this goes to Booking directly.

        Prices come from the property page's room grid, enriched with room size and occupancy
        when Booking.com provides them.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-rooms

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`, e.g. `moxy-boston-downtown` from
                `booking.com/hotel/us/moxy-boston-downtown.html`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "country_market": country_market,
        }
        return await self._client.request("POST", "/v1/ota/booking/rooms", json=_drop_none(body))


class AsyncExpedia:
    """Expedia: https://scrapercompany.com/expedia-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.ExpediaSearchResponse]":
        """Find an Expedia property id by hotel name.

        Resolve a hotel name to Expedia's numeric property identifier.

        Uses Expedia's own typeahead (one small request). Add `city`
        to disambiguate brands, then store `recommended_match.property_id` for
        `POST /v1/ota/expedia`. It is null when only weak or ambiguous candidates
        were found. Expedia ids match Hotels.com's for newer properties only.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Sent with the name to Expedia's typeahead and used to rank same-
                brand hotels in other cities lower.
            market: Expedia point-of-sale, which is how currency is selected - there is no currency field.
                `US` prices in USD on www.expedia.com, `CA` in CAD on www.expedia.ca. The display basis
                differs by market (the US room card leads with the stay total, CA with the nightly
                price), so compare within one market. (default 'US')
            limit: Maximum hotel candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "market": market,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/expedia/search", json=_drop_none(body))

    async def rates(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
        rooms: Optional[bool] = None,
        country_market: Optional[Union[Literal["CA", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.ExpediaRatesResponse]":
        """Rooms, rate plans and headline for one stay window.

        Expedia's own rooms and rate plans.

        One request per stay. Each offer has the upstream
        stay `total` (Expedia labels it "Total with taxes and fees"), the upstream
        `nightly` price before taxes, `taxes_and_fees` derived from the two (see
        its provenance), cancellation terms read from the policy selector, and
        the payment model. `available` is false with Expedia's own
        `unavailable_reason` when the stay cannot be booked as asked - a minimum
        stay, for instance. That answer is billed like any other: only a reply
        with nothing in it is free.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-rates

        Args:
            property_id: Numeric id returned by `POST /v1/ota/expedia/search`. For `expedia.com/Chicago-Hotels-
                Hilton-Chicago.h12570.Hotel-Information` it is `12570`. Not always the Hotels.com id:
                older properties differ between brands.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Adults in the room. (default 2, 1..8)
            market: Expedia point-of-sale, which is how currency is selected - there is no currency field.
                `US` prices in USD on www.expedia.com, `CA` in CAD on www.expedia.ca. The display basis
                differs by market (the US room card leads with the stay total, CA with the nightly
                price), so compare within one market. (default 'US')
            rooms: Return every room type and rate plan (~50-250 KB upstream). False returns the headline
                price only (~6 KB). Same credit cost. (default true)
            country_market: StayAPI-style alias for `market` (the point-of-sale). Give one or the other; both must
                agree if both are given.
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "market": market,
            "rooms": rooms,
            "country_market": country_market,
            "retry_min_stay": retry_min_stay,
        }
        return await self._client.request("POST", "/v1/ota/expedia", json=_drop_none(body))

    async def reviews(
        self,
        *,
        property_id: str,
        size: Optional[int] = None,
        start_index: Optional[int] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews for one property, newest first.

        Expedia guest reviews via the site's own registered reviews query.

        One request, no cookies, with the same retries as search and rates. Ratings are 0-10
        parsed from the upstream score label; the "Verified review" disclaimer and "Liked: …"
        themes ride in `labels`, exactly as Expedia publishes them. Page by `start_index +=
        size`.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-reviews

        Args:
            property_id: Numeric id returned by `POST /v1/ota/expedia/search`.
            size: Reviews per page. (default 10, 1..25)
            start_index: Row to start from; page by `start_index += size`. (default 0, 0..)
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "size": size,
            "start_index": start_index,
            "market": market,
        }
        return await self._client.request("POST", "/v1/ota/expedia/reviews", json=_drop_none(body))


class AsyncHotelsCom:
    """Hotels.com: https://scrapercompany.com/hotels-com-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HotelsSearchResponse]":
        """Find a Hotels.com property id by hotel name.

        Resolve a hotel name to Hotels.com's numeric property identifier.

        This uses Hotels.com's lightweight typeahead response. Add `city` to disambiguate common
        brands, then store `recommended_match.property_id` for headline-price and room calls. It
        is null when only weak or ambiguous candidates were found.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Used both in Hotels.com's query and in local candidate ranking so
                same-brand hotels in other cities rank lower.
            market: Hotels.com point-of-sale used for search results. This also matches the market accepted
                by the rate and room endpoints. (default 'US')
            limit: Maximum hotel candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "market": market,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/hotels/search", json=_drop_none(body))

    async def price(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        country_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.HotelsPriceResponse]":
        """Headline price for one stay window.

        Hotels.com headline price for one stay window.

        One small request.
        `price_per_night` is the sticky bar's lead price, as it always was; on
        the US and DE points-of-sale that is the stay total including taxes and
        fees, so `price_per_night_is` says which it is and `total`/`nightly`
        carry the labelled figures. An unbookable stay is `available: false`
        with Hotels.com's own `unavailable_reason`, billed like any other
        answer; only a reply with nothing in it is free.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-price

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`. For `hotels.com/h38766175.Hotel-
                Information` it is `38766175` — digits only, no leading `h`. The `ho…` number in a page
                URL is a legacy id the rate endpoints do not price.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            market: Point-of-sale, which is how currency is selected — there is no currency field. **Prices
                are not comparable across markets**: the display basis differs, so the same night reads
                527 USD on `US` and 585 CAD on `CA`, an implied 1.11 against a real rate near 1.37. Pick
                one market per comparison. (default 'US')
            country_market: StayAPI-style alias for `market` (the point-of-sale). Give one or the other; both must
                agree if both are given.
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "market": market,
            "country_market": country_market,
            "retry_min_stay": retry_min_stay,
        }
        return await self._client.request("POST", "/v1/ota/hotels", json=_drop_none(body))

    async def reviews(
        self,
        *,
        property_id: str,
        size: Optional[int] = None,
        start_index: Optional[int] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews for one property, newest first.

        Hotels.com guest reviews via the site's own registered reviews query.

        The same registered query Expedia answers, POSTed to the Hotels.com
        host with the Hotels.com point-of-sale. One POST, no browser; page by
        `start_index += size`.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-com-reviews

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`, or from
                `hotels.com/h38766175.Hotel-Information` (not the legacy `ho…` number).
            size: Reviews per page. (default 10, 1..25)
            start_index: Row to start from; page by `start_index += size`. (default 0, 0..)
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "size": size,
            "start_index": start_index,
            "market": market,
        }
        return await self._client.request("POST", "/v1/ota/hotels/reviews", json=_drop_none(body))

    async def rooms(
        self,
        *,
        property_id: str,
        check_in: str,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[t.HotelsRoomsResponse]":
        """Room types and rate plans.

        Hotels.com room types and rate plans for one stay window.

        One request: the same document as
        `/v1/ota/hotels` with the room grid included. Each rate plan keeps its
        `price` (the card's lead price; on the US and DE points-of-sale the stay
        total including taxes and fees) and adds the labelled `total` and
        `nightly`, a derived `taxes_and_fees`, the payment model and the
        inventory source.

        ~100-200 KB against ~6 KB for the headline price, so use it on the dates that matter
        rather than sweeping a horizon.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-rooms

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`, or from
                `hotels.com/h38766175.Hotel-Information` (not the legacy `ho…` number).
            check_in: First night of the stay, `YYYY-MM-DD`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "market": market,
        }
        return await self._client.request("POST", "/v1/ota/hotels/rooms", json=_drop_none(body))


class AsyncAgoda:
    """Agoda: https://scrapercompany.com/agoda-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        origin: Optional[Union[t.CountryMarket, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.AgodaSearchResponse]":
        """Find an Agoda property id by hotel name.

        Resolve a hotel name to Agoda's numeric property identifier.

        This uses Agoda's lightweight guest-facing suggestion endpoint. Add `city` to
        disambiguate common brands, then store `recommended_match.property_id` for room and
        rate-plan calls. It is null when only weak or ambiguous candidates were found.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/agoda-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Included in Agoda's query and used to rank same-brand results in
                the intended city.
            origin: Two-letter user-country context sent to Agoda. This is not the hotel's country; `city`
                identifies the location. (default 'US')
            limit: Maximum hotel candidates to return, best match first. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "origin": origin,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/agoda/search", json=_drop_none(body))

    async def rooms(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency, str]] = None,
        tax_breakdown: Optional[bool] = None,
        probe_min_stay: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.AgodaRoomsResponse]":
        """Rooms and rate plans for one night.

        Agoda: every room type and rate plan for one stay window.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/agoda-rooms

        Args:
            property_id: Numeric id returned by `POST /v1/ota/agoda/search`, or from the Agoda URL — the digits
                in `agoda.com/…/hotel/…-h8795952.html`, or the `hotelId` query parameter.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: One of 23 supported. Unlike Hotels.com these ARE comparable — Agoda converts one
                underlying rate. (default 'USD')
            tax_breakdown: Also read Agoda's "per night before taxes" view and return each offer's
                `price_before_taxes` plus the derived stay `taxes_and_fees` (with its own provenance).
                Doubles the upstream request; same credit cost. (default false)
            probe_min_stay: Agoda answers a minimum-stay restriction as "sold out" (measured: Moxy Boston 2026-10-20
                is sold out at 1-4 nights and priced at 7, the minimum Booking and Expedia state). When
                Agoda says sold out, re-ask the same check-in at 2, 3, 4, 5 and 7 nights (~25 KB per
                sold-out reply) and report `availability: min_stay` with `min_stay_quote` if one prices.
                False keeps Agoda's flag as is. (default true)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour.
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "tax_breakdown": tax_breakdown,
            "probe_min_stay": probe_min_stay,
            "country_market": country_market,
        }
        return await self._client.request("POST", "/v1/ota/agoda", json=_drop_none(body))


class AsyncTripadvisor:
    """Tripadvisor: https://scrapercompany.com/tripadvisor-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
        types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Tripadvisor locationId by name.

        **Not available yet.** Tripadvisor name search is not implemented in the current release: this operation always returns `502` with `{"detail": "TripadvisorError"}` (not charged). Take the `locationId` from the hotel's Tripadvisor URL instead — the digits after `-d` in `/Hotel_Review-g{geoId}-d{locationId}-...` — and pass it to `POST /v1/ota/tripadvisor`. The 200 example below shows the planned response shape.

        Resolve a hotel, restaurant or attraction name to Tripadvisor's locationId.

        Uses Tripadvisor's own typeahead after a one-request session warmup -
        without a browser, ~1-10 KB. `types` picks the kinds of place (hotels by
        default; any of `hotel`, `restaurant`, `attraction`) and every match
        carries its `type` and `geo_id`. Add `city` to rank same-name places
        elsewhere lower, then store `recommended_match.location_id` for
        `/v1/ota/tripadvisor/reviews` (any type) or `POST /v1/ota/tripadvisor`
        (hotels). It is null when only weak or ambiguous candidates were found.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-search

        Args:
            name: Place name as a visitor would search for it (`query` is accepted as an alias).
            city: Strongly recommended. Sent with the name to Tripadvisor's typeahead and used to rank
                same-name places in other cities lower.
            limit: Maximum candidates to return, best match first. (default 5, 1..10)
            types: Kinds of place to search: any of `hotel`, `restaurant`, `attraction` (default hotels
                only).
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
            "types": types,
        }
        return await self._client.request("POST", "/v1/ota/tripadvisor/search", json=_drop_none(body))

    async def prices(
        self,
        *,
        check_in: str,
        location_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency30, str]] = None,
    ) -> "ApiResponse[t.TripadvisorPricesResponse]":
        """Metasearch prices for one stay window.

        Tripadvisor metasearch: aggregated offers from multiple providers.

        Returns prices from Booking, Hotels.com, Expedia, and other providers as aggregated by
        Tripadvisor, for exactly the stay asked: the reply echoes the stay it priced and a
        different one is refused (503), never returned. Each offer's lead `price` means what its
        `pricing_mode` says - nightly or whole stay, before or after taxes, which Tripadvisor
        chooses per hotel - and `total` is the all-in stay total. `property.price_per_night` is
        the cheapest offer's nightly price before taxes.

        Name the hotel by `location_id`, any Tripadvisor hotel page `url`, or
        `name` (+ `city`); `resolved` echoes the location used. A name with no
        single confident match answers 404 with `candidates`, uncharged.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-prices

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            location_id: Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A
                Tripadvisor page URL is accepted here too.
            url: Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`,
                `Restaurant_Review`, `Attraction_Review`, `ShowUserReviews` ... The `-d` number is the
                location id and the `-g` number its geo id.
            name: Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly
                wins; otherwise the call answers 404 with up to five `candidates` to pick from. Add
                `city` for best results.
            city: With `name`: the city, sent with the name and used to rank same-name places elsewhere
                lower.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: One of 30 supported currencies. (default 'USD')
        """
        body = {
            "location_id": location_id,
            "url": url,
            "name": name,
            "city": city,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/ota/tripadvisor", json=_drop_none(body))

    async def reviews(
        self,
        *,
        location_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        max_reviews: Optional[int] = None,
        since_date: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "detailed"], str]] = None,
        ratings: Optional[List[int]] = None,
        traveler_types: Optional[List[Union[Literal["family", "couples", "solo", "business", "friends"], str]]] = None,
        keyword: Optional[str] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews, newest first as the site orders them.

        Tripadvisor reviews for one hotel, restaurant or attraction.

        Name it by `location_id`, any Tripadvisor page `url`, or `name` (+ `city`, narrowed by
        `types`); `resolved` echoes the location used and its `type`. A name with no single
        confident match answers 404 with `candidates`, uncharged.

        **Standard paging**: one persisted-query request through the session warmup
        pricing uses. Ratings are 0-5; each review keeps the author, trip type,
        stay or visit date, management reply and language. Page by `offset += limit`.
        Tripadvisor's backend serves 20 reviews per upstream page, and each page
        is 1 credit: up to 20 reviews cost 1, `limit=30` 2 (settled for the
        pages fetched).

        **Bulk fetch**: set `max_reviews` to fetch multiple pages in parallel
        (15 at a time by default). For a place with
        ~1700 reviews, bulk completes in ~6-7 seconds vs. 30+ seconds serial.
        1 credit per upstream page that returned reviews (20 reviews each, so
        1700 reviews = 85 credits), at most 200 pages (4,000 reviews) per request.
        A request that returns no reviews is not charged.

        **Incremental refresh**: set `since_date` (ISO date YYYY-MM-DD) to stop
        fetching once older reviews are reached. For daily refresh, usually one
        upstream page (20 reviews).

        Results are deduplicated by `review_id` and returned newest first (or Tripadvisor's
        "Detailed reviews" order with `sort=detailed`). Warnings list any failed pages in bulk
        mode.

        **Filters** (applied upstream, so `total` counts the matches and every
        mode pages through matching reviews only): `ratings`,
        `traveler_types`, `keyword`, `language`.

        Each review also carries `reviewer` (id, username, profile URL,
        contributions, helpful votes, verified, hometown), `photos`,
        `sub_ratings`, `machine_translated` with `original_language`,
        `submitted_at`, `tips`, `pinned` and `management_reply_role`.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-reviews

        Args:
            location_id: Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A
                Tripadvisor page URL is accepted here too.
            url: Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`,
                `Restaurant_Review`, `Attraction_Review`, `ShowUserReviews` ... The `-d` number is the
                location id and the `-g` number its geo id.
            name: Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly
                wins; otherwise the call answers 404 with up to five `candidates` to pick from. Add
                `city` for best results.
            city: With `name`: the city, sent with the name and used to rank same-name places elsewhere
                lower.
            types: With `name`: kinds of place to search (`hotel`, `restaurant`, `attraction`; default all
                three).
            limit: Reviews per page (standard paging only). The backend returns 20 per upstream page;
                limit=30 fetches 2 pages. (default 10, 1..30)
            offset: Starting row (standard paging). Cannot be combined with `max_reviews`. (default 0, 0..)
            max_reviews: Bulk fetch: fetch up to this many reviews in parallel. When set, `offset` must be 0 and
                `limit` is ignored. Charged per upstream page (20 reviews each).
            since_date: Incremental fetch: stop once reviews older than this ISO date (YYYY-MM-DD) are reached.
                Combines with `max_reviews` or standard paging. For daily refresh, this usually costs
                just one upstream call.
            sort: `newest` (default; the owner's pinned review sits near the top) or `detailed`.
                `since_date` needs `newest`.
            ratings: Only these ratings (1-5); `total` counts matches.
            traveler_types: Only these traveler types.
            keyword: Only reviews mentioning this text.
            language: Only reviews in this language (`en`, `fr`, `zh_TW`).
        """
        body = {
            "location_id": location_id,
            "url": url,
            "name": name,
            "city": city,
            "types": types,
            "limit": limit,
            "offset": offset,
            "max_reviews": max_reviews,
            "since_date": since_date,
            "sort": sort,
            "ratings": ratings,
            "traveler_types": traveler_types,
            "keyword": keyword,
            "language": language,
        }
        return await self._client.request("POST", "/v1/ota/tripadvisor/reviews", json=_drop_none(body))

    async def details(
        self,
        *,
        location_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        types: Optional[List[Union[Literal["hotel", "restaurant", "attraction"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Details of a hotel, restaurant or attraction.

        Tripadvisor details for one hotel, restaurant or attraction.

        Name it by `location_id`, any Tripadvisor page `url`, or `name` (+ `city`, narrowed by
        `types`); `resolved` echoes the location used. A name with no single confident match
        answers 404 with `candidates`, and an unknown id 404, both uncharged.

        Returns name, type, address (and its parts), coordinates, rating and review count, the
        **rating breakdown** (count per star, from Tripadvisor's own rating filter),
        **sub-ratings** (hotels: value, rooms, location, cleanliness, service, sleep quality;
        restaurants: food, service, value, atmosphere; averaged over the newest 20 reviews that
        rated them, see `sub_ratings_basis`), ranking, awards, hotel class, cuisines, category
        and subcategories, tags, amenities, price level and range, phone, website, email, hours,
        fee, neighborhoods, the geo hierarchy, the description and photos (the main photo plus
        recent review photos). Review keywords and Tripadvisor's AI review summary are not
        exposed by the requests this uses, so they are not returned.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-details

        Args:
            location_id: Numeric Tripadvisor id (the digits after `-d` in a page URL), e.g. `17768161`. A
                Tripadvisor page URL is accepted here too.
            url: Any Tripadvisor page for the location, on any Tripadvisor domain: `Hotel_Review`,
                `Restaurant_Review`, `Attraction_Review`, `ShowUserReviews` ... The `-d` number is the
                location id and the `-g` number its geo id.
            name: Place name, resolved with Tripadvisor's own search. Used only when one candidate clearly
                wins; otherwise the call answers 404 with up to five `candidates` to pick from. Add
                `city` for best results.
            city: With `name`: the city, sent with the name and used to rank same-name places elsewhere
                lower.
            types: With `name`: kinds of place to search (`hotel`, `restaurant`, `attraction`; default all
                three).
        """
        body = {
            "location_id": location_id,
            "url": url,
            "name": name,
            "city": city,
            "types": types,
        }
        return await self._client.request("POST", "/v1/ota/tripadvisor/details", json=_drop_none(body))


class AsyncHostelworld:
    """Hostelworld: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        property_id: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        guests: Optional[int] = None,
    ) -> "ApiResponse[t.HostelworldResponse]":
        """Rooms and rate plans for one stay window.

        Hostelworld: every dorm bed and private room with rate plans.

        Currency is NOT selectable — Hostelworld returns the property's native currency
        (typically GBP for UK hostels). Per-bed pricing for dorms, per-room pricing for
        privates.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hostelworld-rooms

        Args:
            property_id: Numeric property id from Hostelworld URL, e.g.
                `hostelworld.com/pwa/hosteldetails.php/88047/...`
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            guests: Number of guests. For dorms, this is the number of beds needed. For private rooms, this
                is the occupancy. (default 1, 1..8)
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "guests": guests,
        }
        return await self._client.request("POST", "/v1/ota/hostelworld", json=_drop_none(body))


class AsyncAirbnb:
    """Airbnb: https://scrapercompany.com/airbnb-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: Optional[str] = None,
        bounding_box: Optional[str] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        currency: Optional[Union[t.Currency51, str]] = None,
        include_taxes: Optional[bool] = None,
        check_in_date: Optional[str] = None,
        check_out_date: Optional[str] = None,
        time_period: Optional[Union[Literal["one_month", "one_week", "weekend_trip"], str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        type_of_place: Optional[Union[Literal["any", "entire_home", "room"], str]] = None,
        property_types: Optional[str] = None,
        bedrooms: Optional[int] = None,
        beds: Optional[int] = None,
        bathrooms: Optional[int] = None,
        amenities: Optional[str] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbSearchResponse]":
        """Airbnb search, SERP-compatible.

        Search Airbnb with the standard SERP API request names and response hierarchy.

        Each call runs one live Airbnb search. Use
        `next_page_token` from the response for the next page. The same engine is
        also available at the standard SERP API GET-style `/api/v1/search?engine=airbnb`.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/airbnb-search

        Args:
            q: Destination text. Required unless `bounding_box` is supplied; ignored for map bounds
                only when the two conflict.
            bounding_box: Map bounds as `[[ne_lat,ne_lng],[sw_lat,sw_lng]]`. Takes precedence over `q`.
            airbnb_domain: Country/language Airbnb host, such as `airbnb.com`, `airbnb.ca` or `fr.airbnb.ca`.
                (default 'airbnb.com')
            currency: Airbnb-supported ISO 4217 display currency. Omit to use the selected domain's default.
            include_taxes: Expose tax-inclusive totals when Airbnb includes a tax line in the search price
                breakdown. (default false)
            check_in_date: Exact check-in date, `YYYY-MM-DD`. Cannot be mixed with `time_period`.
            check_out_date: Exact departure date. Requires `check_in_date`; defaults to the next day when omitted.
            time_period: Flexible date search: `weekend_trip`, `one_week` or `one_month`. Defaults to `one_week`
                when no exact dates are supplied.
            adults: Adults aged 13+, from 0 through 16. Defaults to one when another guest count is set.
            children: Children aged 2–12. Maximum 15.
            infants: Infants under 2. Maximum 5.
            pets: Pets. Maximum 5.
            price_min: Minimum displayed trip price.
            price_max: Maximum displayed trip price.
            type_of_place: `any`, `room`, or `entire_home`. (default 'any')
            property_types: Comma-separated `house`, `guesthouse`, `apartment` and/or `hotel`.
            bedrooms: Minimum bedrooms, 0–8.
            beds: Minimum beds, 0–8.
            bathrooms: Minimum bathrooms, 0–8.
            amenities: Comma-separated SERP API amenity names, such as
                `guest_favorite,wifi,kitchen,instant_book`.
            next_page_token: Opaque cursor returned in `pagination.next_page_token`.
            zero_retention: Accepted for SERP API request compatibility. This endpoint never stores raw HTML or
                search results, regardless of the value. (default false)
        """
        body = {
            "q": q,
            "bounding_box": bounding_box,
            "airbnb_domain": airbnb_domain,
            "currency": currency,
            "include_taxes": include_taxes,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "time_period": time_period,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "price_min": price_min,
            "price_max": price_max,
            "type_of_place": type_of_place,
            "property_types": property_types,
            "bedrooms": bedrooms,
            "beds": beds,
            "bathrooms": bathrooms,
            "amenities": amenities,
            "next_page_token": next_page_token,
            "zero_retention": zero_retention,
        }
        return await self._client.request("POST", "/v1/serp/airbnb", json=_drop_none(body))

    async def search_get(
        self,
        *,
        engine: Optional[Union[Literal["airbnb", "google_autocomplete", "google_images", "google_videos"], str]] = None,
        q: Optional[str] = None,
        bounding_box: Optional[str] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        currency: Optional[Union[t.Currency51, str]] = None,
        include_taxes: Optional[bool] = None,
        check_in_date: Optional[str] = None,
        check_out_date: Optional[str] = None,
        time_period: Optional[Union[Literal["one_month", "one_week", "weekend_trip"], str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        type_of_place: Optional[Union[Literal["any", "entire_home", "room"], str]] = None,
        property_types: Optional[str] = None,
        bedrooms: Optional[int] = None,
        beds: Optional[int] = None,
        bathrooms: Optional[int] = None,
        amenities: Optional[str] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbSearchResponse]":
        """SERP API GET drop-in: airbnb, google_autocomplete, google_images, google_videos.

        Drop-in GET endpoint for existing SERP API integrations.

        Keep ``engine``, every existing query parameter and either the
        ``api_key`` query credential or Bearer token; only replace the origin.
        ``engine=airbnb`` takes the parameters listed here. ``engine=
        google_autocomplete``, ``google_images`` and ``google_videos`` take
        the standard SERP API parameter names for those engines (validated by the same
        models as ``POST /v1/google/autocomplete``, ``/images``, ``/videos``)
        and answer the same body; each costs what its POST route costs.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/airbnb-search-get

        Args:
            engine: `airbnb` (the parameters below), or `google_autocomplete`, `google_images`,
                `google_videos` (the parameters of `POST /v1/google/autocomplete`, `/images`, `/videos`:
                `q`, `gl`, `hl`, `location`, `uule`, `page` and each engine's filters). (default
                'airbnb')
            q: Airbnb: destination text, required unless `bounding_box` is supplied. Google engines:
                the search query (required).
            bounding_box: Map bounds as `[[ne_lat,ne_lng],[sw_lat,sw_lng]]`; takes precedence over `q`.
            airbnb_domain: Country/language Airbnb host. (default 'airbnb.com')
            currency: Airbnb-supported ISO 4217 display currency.
            include_taxes: Include tax-inclusive totals when Airbnb exposes a tax line. (default false)
            check_in_date: Exact check-in date in `YYYY-MM-DD` form.
            check_out_date: Exact check-out date; defaults to the next day.
            time_period: Flexible dates: `weekend_trip`, `one_week`, or `one_month`; cannot be mixed with exact
                dates.
            adults: Adults aged 13+, from 0 through 16.
            children: Children aged 2–12, from 0 through 15.
            infants: Infants under 2, from 0 through 5.
            pets: Pets, from 0 through 5.
            price_min: Minimum displayed trip price.
            price_max: Maximum displayed trip price.
            type_of_place: `any`, `room`, or `entire_home`. (default 'any')
            property_types: Comma-separated `house`, `guesthouse`, `apartment`, and/or `hotel`.
            bedrooms: Minimum bedrooms, from 0 through 8.
            beds: Minimum beds, from 0 through 8.
            bathrooms: Minimum bathrooms, from 0 through 8.
            amenities: Comma-separated SERP API amenity names.
            next_page_token: Opaque cursor from `pagination.next_page_token` on the prior page.
            zero_retention: Accepted for SERP API compatibility; raw search HTML and results are never persisted.
                (default false)
        """
        query = {
            "engine": engine,
            "q": q,
            "bounding_box": bounding_box,
            "airbnb_domain": airbnb_domain,
            "currency": currency,
            "include_taxes": include_taxes,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "time_period": time_period,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "price_min": price_min,
            "price_max": price_max,
            "type_of_place": type_of_place,
            "property_types": property_types,
            "bedrooms": bedrooms,
            "beds": beds,
            "bathrooms": bathrooms,
            "amenities": amenities,
            "next_page_token": next_page_token,
            "zero_retention": zero_retention,
        }
        return await self._client.request("GET", "/api/v1/search", params=_drop_none(query))

    async def calendar(
        self,
        *,
        listing_id: str,
        currency: Optional[Union[t.Currency51, str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        max_price_quotes: Optional[int] = None,
        stay_nights: Optional[int] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        months: Optional[int] = None,
        start_month: Optional[int] = None,
        start_year: Optional[int] = None,
        price_nights: Optional[Union[Literal["none", "sample", "all"], str]] = None,
        include_listing: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbCalendarResponse]":
        """Priced Airbnb nightly calendar.

        Day-by-day availability for 1-12 months with Airbnb's own quoted prices.

        One upstream call returns availability, min/max nights and check-in / check-out rules.
        With `price_nights` = `sample` or `all`, each priced date is the check-in of a real
        quoted stay (`stay_nights`, default the date's minimum stay) from the query the listing
        page's booking sidebar runs: the nightly figure, taxes, discounts and total the guest
        would see.

        Credits: 12, plus 1 per night actually priced (at most 92, so at most 104 a call);
        refused, failed and unsampled nights and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/airbnb-calendar

        Args:
            listing_id: Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or
                `properties[].id` from `/v1/serp/airbnb`.
            currency: Airbnb-supported ISO 4217 currency for quoted prices. Omit for the domain's default; the
                currency Airbnb actually priced in is returned on every priced day.
            adults: Adults aged 13+; quotes are priced for this party. (default 1, 1..16)
            children: Children aged 2-12. (default 0, 0..15)
            infants: Infants under 2. (default 0, 0..5)
            pets: Pets. (default 0, 0..5)
            max_price_quotes: Upper bound on price quotes, 1-92. The request holds 8 + this many credits and is
                charged 8 + the nights actually priced.
            stay_nights: Length of the stay each priced date is quoted for. Omit to use each date's own minimum
                stay. Airbnb folds cleaning and service fees into its nightly rate, so the same night
                costs less per night on a longer stay. 1-28.
            airbnb_domain: Country/language Airbnb host. The host does not change prices; it picks the market and
                the default currency. (default 'airbnb.com')
            months: Calendar months to return, starting at `start_month` (default 3). (default 3, 1..12)
            start_month: First month, 1-12. Defaults to the current month.
            start_year: Year of `start_month`. Defaults to the current year.
            price_nights: `none`: availability only (one upstream request). `sample`: quote `max_price_quotes`
                check-in dates spread evenly over the valid ones (default 12). `all`: quote every valid
                check-in date in order, up to `max_price_quotes` (default and maximum 92). Each quote is
                one ~0.9 KB upstream request and one credit. (default 'sample')
            include_listing: Add title, property type, rating, capacity and coordinates from one extra ~10 KB
                upstream request. No extra credits. (default false)
        """
        body = {
            "currency": currency,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "max_price_quotes": max_price_quotes,
            "stay_nights": stay_nights,
            "listing_id": listing_id,
            "airbnb_domain": airbnb_domain,
            "months": months,
            "start_month": start_month,
            "start_year": start_year,
            "price_nights": price_nights,
            "include_listing": include_listing,
        }
        return await self._client.request("POST", "/v1/airbnb/calendar", json=_drop_none(body))

    async def availability_calendar(
        self,
        *,
        property_id: str,
        currency: Optional[Union[t.Currency51, str]] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        pets: Optional[int] = None,
        max_price_quotes: Optional[int] = None,
        stay_nights: Optional[int] = None,
        engine: Optional[str] = None,
        start_month: Optional[int] = None,
        start_year: Optional[int] = None,
        months: Optional[int] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
        price_nights: Optional[Union[Literal["none", "sample", "all"], str]] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbAvailabilityCalendarResponse]":
        """Airbnb availability calendar, SERP-compatible, with prices.

        The standard SERP API `airbnb_property_availability_calendar`, field for field.

        `property_id`, `start_month`, `start_year`, `months` and `airbnb_domain`
        keep the standard SERP API names and defaults, and every day keeps `date`,
        `is_available`, `is_available_for_checkin`, `is_available_for_checkout`,
        `is_bookable`, `min_nights` and `max_nights`. The standard shape has no prices;
        set `price_nights` to add a `price` object to priced days (The standard SERP API Airbnb search price vocabulary). The default `none` costs 12 credits.

        Credits: 12 with the default `price_nights: none`; with `sample` or `all`, plus 1 per
        night actually priced (at most 92). Failed requests are free

        Reference: https://scrapercompany.com/docs/reference/serp-airbnb-calendar

        Args:
            property_id: Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or
                `properties[].id` from `/v1/serp/airbnb`.
            currency: Airbnb-supported ISO 4217 currency for quoted prices. Omit for the domain's default; the
                currency Airbnb actually priced in is returned on every priced day.
            adults: Adults aged 13+; quotes are priced for this party. (default 1, 1..16)
            children: Children aged 2-12. (default 0, 0..15)
            infants: Infants under 2. (default 0, 0..5)
            pets: Pets. (default 0, 0..5)
            max_price_quotes: Upper bound on price quotes, 1-92. The request holds 8 + this many credits and is
                charged 8 + the nights actually priced.
            stay_nights: Length of the stay each priced date is quoted for. Omit to use each date's own minimum
                stay. Airbnb folds cleaning and service fees into its nightly rate, so the same night
                costs less per night on a longer stay. 1-28.
            engine: Accepted for SERP API request compatibility; the path already selects the engine.
                (default 'airbnb_property_availability_calendar')
            start_month: SERP API `start_month`: first month, 1-12. Defaults to the current month.
            start_year: SERP API `start_year`. Defaults to the current year.
            months: SERP API `months`: 1-12, default 12. (default 12, 1..12)
            airbnb_domain: Country/language Airbnb host. The host does not change prices; it picks the market and
                the default currency. (default 'airbnb.com')
            price_nights: ScraperCompany addition. Default `none` returns exactly the standard SERP API fields at
                the base cost. `none`: availability only (one upstream request). `sample`: quote
                `max_price_quotes` check-in dates spread evenly over the valid ones (default 12). `all`:
                quote every valid check-in date in order, up to `max_price_quotes` (default and maximum
                92). Each quote is one ~0.9 KB upstream request and one credit. (default 'none')
            zero_retention: Accepted for SERP API compatibility; calendars and quotes are never persisted. (default
                false)
        """
        body = {
            "currency": currency,
            "adults": adults,
            "children": children,
            "infants": infants,
            "pets": pets,
            "max_price_quotes": max_price_quotes,
            "stay_nights": stay_nights,
            "engine": engine,
            "property_id": property_id,
            "start_month": start_month,
            "start_year": start_year,
            "months": months,
            "airbnb_domain": airbnb_domain,
            "price_nights": price_nights,
            "zero_retention": zero_retention,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/airbnb_property_availability_calendar",
            json=_drop_none(body),
        )


class AsyncVrbo:
    """Vrbo: https://scrapercompany.com/vrbo-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        destination: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        market: Optional[Union[Literal["US"], str]] = None,
    ) -> "ApiResponse[t.VrboSearchResponse]":
        """Vacation-rental listings with stay prices.

        Search Vrbo by destination and dates.

        Returns Vrbo's recommended listings with the numeric `property_id` that
        `POST /v1/ota/vrbo` quotes, the listing id and URL, and Vrbo's own nightly
        and stay prices. One request returns up to 50 listings.
        Page past the first 50 with `offset` (`limit=50, offset=50` is page two).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-search

        Args:
            destination: Place as a guest would type it, e.g. `South Lake Tahoe, California`. Vrbo resolves it to
                a region.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            limit: Maximum listings to return, in Vrbo's recommended order. (default 20, 1..50)
            offset: Listings to skip, for paging past the first 50: `limit=50, offset=50` is the second
                page. Each page is its own request. (default 0, 0..1000)
            market: Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified. (default 'US')
        """
        body = {
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "limit": limit,
            "offset": offset,
            "market": market,
        }
        return await self._client.request("POST", "/v1/ota/vrbo/search", json=_drop_none(body))

    async def quote(
        self,
        *,
        check_in: str,
        property_id: Optional[str] = None,
        listing_id: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        market: Optional[Union[Literal["US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.VrboQuoteResponse]":
        """Stay quote for one vacation rental.

        A Vrbo stay quote: nightly and total price, fees and payment model.

        The total is Vrbo's own figure and `fees_included` repeats its "All fees
        included" label; cleaning and service fees and taxes are not itemised by
        Vrbo for this request, so they are not invented here. A stay Vrbo
        will not sell as asked (minimum stay, dates taken) returns
        `available: false` with Vrbo's reason, billed like any other answer.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-quote

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            property_id: Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not
                the id in the Vrbo URL.
            listing_id: The listing id in a Vrbo URL, e.g. `20218736ha` for `vrbo.com/20218736ha`. Resolved to
                `property_id` with one page load.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            market: Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified. (default 'US')
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "market": market,
            "retry_min_stay": retry_min_stay,
        }
        return await self._client.request("POST", "/v1/ota/vrbo", json=_drop_none(body))

    async def calendar(
        self,
        *,
        property_id: Optional[str] = None,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
        start_date: Optional[str] = None,
        months: Optional[int] = None,
        include_prices: Optional[bool] = None,
        market: Optional[Union[Literal["US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Per-date availability and stay rules for one rental.

        Vrbo's own calendar for one listing: 12 months by default (up to 24).

        Each date says whether it is `available`, whether a stay may start
        (`checkin_allowed`) or end (`checkout_allowed`) on it with Vrbo's reason
        when not (`checkin_rule`: `not_available`, `min_prior_notification`,
        `changeover_exclusion`, ...), and the minimum and maximum stay starting
        that day. An unavailable date is only that: Vrbo does not say whether a
        guest booked it or the owner blocked it.

        One request. `include_prices=true` uses the date
        picker's data instead and adds its nightly figure per date, labelled
        `indicative`: those prices are not quotes and do not match
        `POST /v1/ota/vrbo` for the same stay.

        Answers are cached for 3 hours (`meta.cached`). 3 credits (5 with
        `include_prices` or more than 12 months); a `listing_id` or `url` adds 24
        the first time it is resolved. Failures are free.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-calendar

        Args:
            property_id: Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not
                the id in the Vrbo URL.
            listing_id: The listing id in a Vrbo URL, e.g. `20218736ha` for `vrbo.com/20218736ha`. Resolved to
                `property_id` with one page load.
            url: A Vrbo listing URL, e.g. `https://www.vrbo.com/20218736ha`. Its listing id is resolved
                like `listing_id`.
            start_date: First date of the calendar (default today). Not in the past.
            months: Months of dates from `start_date` (default 12, at most 24: Vrbo's calendar reaches about
                730 days ahead). More than 12 months costs more credits. (default 12, 1..24)
            include_prices: Add Vrbo's date-picker nightly price to each date. These are indicative, not quotes:
                they do not match the stay price `POST /v1/ota/vrbo` returns. Costs more credits.
                (default false)
            market: Vrbo point-of-sale. Only `US` (www.vrbo.com, USD) is verified. (default 'US')
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "url": url,
            "start_date": start_date,
            "months": months,
            "include_prices": include_prices,
            "market": market,
        }
        return await self._client.request("POST", "/v1/ota/vrbo/calendar", json=_drop_none(body))


class AsyncOfficial:
    """Official hotel sites (direct rates): https://scrapercompany.com/hotel-direct-rates-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def engines(self) -> "ApiResponse[t.OfficialEnginesResponse]":
        """Supported booking engines and their cost.

        Which booking engines can be scraped, and what each costs.

        Published because the spread is large — 0.2 s and no browser for SiteMinder against ~7 s
        and a browser per query for DerbySoft — and a caller batching a sweep should be able to
        plan around it.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/official-engines
        """
        return await self._client.request("GET", "/v1/official/engines")

    async def rates(
        self,
        *,
        url: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        qualified_rates: Optional[List[Union[Literal["aaa", "senior", "government"], str]]] = None,
    ) -> "ApiResponse[t.OfficialResponse]":
        """Rates from the hotel's own booking engine.

        Rates from the hotel's own booking engine.

        The hotel website is resolved to its booking page, then its booking engine is
        detected automatically. The caller never chooses a vendor.
        Every rate carries `access_type` and the loyalty fields
        (`loyalty_program`, `points`, `cash_component`,
        `member_discount_vs_public`); the response's `loyalty` object summarises
        public vs member vs points for the property. Chain rates also carry the
        brand's own `rate_code`, a normalised `rate_category` (`bar`, `rack`,
        `advance_purchase`, `member`, `points`, `package`, `promo`,
        `qualified`, `unknown`) with its `rate_category_source`, and
        `refundable` / `meal_plan` where the brand states them; every other
        engine is labelled from its rate names.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/official

        Args:
            url: The hotel's public homepage or property page. The API finds its booking link and detects
                the booking engine automatically; a direct booking URL is also accepted.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            qualified_rates: Also shop these eligibility-restricted rates where the hotel's engine offers them
                (Hilton, Marriott, Radisson): `aaa`, `senior`, `government`. They come back with
                `access_type: "qualified"` and `rate_category: "qualified"`, never count as the public
                price, and add 1 credit per type the engine searched. `qualified_rates` in the response
                says which were searched.
        """
        body = {
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
            "qualified_rates": qualified_rates,
        }
        return await self._client.request("POST", "/v1/official", json=_drop_none(body))


class AsyncOta:
    """Cross-source comparison: https://scrapercompany.com/use-cases/rate-parity-monitoring"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def sources(self) -> "ApiResponse[t.OtaSourcesResponse]":
        """What each source supports, and what it costs.

        What each OTA can actually answer.

        Published because the three are not interchangeable — one returns a whole horizon, the
        others one date; only Agoda breaks out rooms — and a caller should pick on capability
        rather than by trial and error.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ota-sources
        """
        return await self._client.request("GET", "/v1/ota/sources")

    async def compare(
        self,
        *,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        booking_pagename: Optional[str] = None,
        booking_country: Optional[Union[t.Country, str]] = None,
        hotels_property_id: Optional[str] = None,
        hotels_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        agoda_property_id: Optional[str] = None,
        expedia_property_id: Optional[str] = None,
        expedia_market: Optional[Union[Literal["CA", "US"], str]] = None,
        agoda_probe_min_stay: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.CompareResponse]":
        """Rate parity across Booking, Hotels.com, Agoda and Expedia.

        Fan out across every source given an identifier.

        Fail-soft per source: this returns 200 with per-source status even when one OTA is
        blocked, because losing three good answers to one bad one is worse than a partial result
        the caller can see. `comparison.comparable` is false for a single priced source, mixed
        currencies or mixed price bases; those minima and spreads are not calculated.

        Credits: 30 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ota-compare

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value from 1 to 8 is accepted. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            booking_pagename: Booking slug. Omit to skip Booking entirely.
            booking_country: Two-letter segment before the slug in the Booking URL. (default 'us')
            hotels_property_id: Hotels.com numeric id. Omit to skip Hotels.com.
            hotels_market: Hotels.com point-of-sale; also picks its currency. (default 'US')
            agoda_property_id: Agoda numeric id. Omit to skip Agoda.
            expedia_property_id: Expedia numeric id from `POST /v1/ota/expedia/search`. Omit to skip Expedia.
            expedia_market: Expedia point-of-sale; also picks its currency. (default 'US')
            agoda_probe_min_stay: Re-ask a sold-out Agoda stay at 2..7 nights to tell a minimum-stay restriction from a
                sell-out (Agoda reports both as sold out). Up to six extra Agoda calls per sold-out row,
                so off by default here; `POST /v1/ota/agoda` probes by default. (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's IP country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this selects an exit in that country.
                The answer's `point_of_sale` says whether one actually answered; without a configured
                exit there the price is the server's own market. Omit for the previous behaviour. In a
                comparison it applies to Booking and Agoda, and becomes `hotels_market`/`expedia_market`
                when those are not given and the source sells that point-of-sale.
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "currency": currency,
            "booking_pagename": booking_pagename,
            "booking_country": booking_country,
            "hotels_property_id": hotels_property_id,
            "hotels_market": hotels_market,
            "agoda_property_id": agoda_property_id,
            "expedia_property_id": expedia_property_id,
            "expedia_market": expedia_market,
            "agoda_probe_min_stay": agoda_probe_min_stay,
            "country_market": country_market,
        }
        return await self._client.request("POST", "/v1/ota/compare", json=_drop_none(body))


class AsyncCalendarJobs:
    """Calendar batch jobs: https://scrapercompany.com/use-cases/competitor-rate-shopping"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def submit(
        self,
        *,
        items: List[t.CalendarJobItem],
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        idempotency_key: Optional[str] = None,
    ) -> "ApiResponse[t.CalendarJob]":
        """Submit a durable calendar batch.

        Persist before returning 202; execution can survive API restarts.

        Credits: each succeeded item is priced like POST /v1/calendar, surcharges included (8
        for a default item); failed items are free

        Reference: https://scrapercompany.com/docs/reference/jobs-create

        Args:
            items: One to 50 Google calendar requests. Each item keeps its own market, currency, horizon,
                occupancy and price basis.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. ScraperCompany POSTs a signed `job.completed` event to
                it after the batch finishes. If webhook delivery is not enabled for the service, a
                submission with `callback_url` is rejected with 503.
            idempotency_key: Unique per logical submission; generated when omitted, and reused across automatic retries.
        """
        body = {
            "items": items,
            "priority": priority,
            "callback_url": callback_url,
        }
        return await self._client.request(
            "POST",
            "/v1/jobs",
            json=_drop_none(body),
            idempotency_key=idempotency_key or _new_idempotency_key(),
        )

    async def get(
        self,
        job_id: str,
        *,
        include_results: Optional[bool] = None,
    ) -> "ApiResponse[t.CalendarJob]":
        """Poll a calendar batch and its per-item status.

        Poll a batched calendar job and read each item's status.

        A submitted job (`POST /v1/jobs`) returns immediately with a job id; this is how you
        learn the outcome. Each item reports its own status, so one failed property does not
        hide the ones that succeeded. Results are omitted unless `include_results` is set. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jobs-get

        Args:
            job_id: job_id
            include_results: Include each completed calendar payload. Leave false for a small status-only response.
                (default false)
        """
        query = {
            "include_results": include_results,
        }
        return await self._client.request("GET", f"/v1/jobs/{_quote(job_id)}", params=_drop_none(query))


class AsyncGoogleSearch:
    """Google Search, News, Images and Videos: https://scrapercompany.com/google-search-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def news(
        self,
        *,
        q: Optional[str] = None,
        topic: Optional[Union[Literal["business", "entertainment", "health", "nation", "science", "sports", "technology", "top_stories", "world"], str]] = None,
        when: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        ceid: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google News results or section headlines.

        One page (up to 100) of Google News results.

        This is Google's own published RSS wire — the same feed reader apps
        consume — so it carries the feed's semantics: newest first, one page per
        request, a `when:` freshness operator instead of a date range, and
        `link` values that are Google's canonical redirects to the publisher.
        `q` searches; `topic` reads a section feed; with neither the edition's
        top stories answer.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/news

        Args:
            q: Search query. Omit to read `topic` (or top stories).
            topic: Section feed: one of Google's reader sections.
            when: Freshness window appended to `q` (`1h`, `1d`, `7d`, `1y`).
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
            ceid: Explicit edition override (`CA:fr`, `GB:en`); built from `gl`/`hl` when omitted.
        """
        body = {
            "q": q,
            "topic": topic,
            "when": when,
            "gl": gl,
            "hl": hl,
            "ceid": ceid,
        }
        return await self._client.request("POST", "/v1/news", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        page: Optional[int] = None,
        num: Optional[int] = None,
        resolve: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google organic results with PAA and AI overview.

        One rendered page of Google web results.

        Google serves a JavaScript shell to plain HTTP, so this renders the page
        in a real browser — seconds per call, the honest cost of the flagship.
        The answer carries the organic list, the People Also Ask questions (the
        questions only: answers load on expansion and are not in the DOM), the
        AI Overview text when Google generates one, and related searches.
        `link` is Google's `/goto` redirect unless `resolve=true`, which follows
        each one (one HTTP request per result). `location` (a canonical place
        name such as `Austin,Texas,United States`) or a raw `uule` localizes the
        results to a city; set `gl` to the place's country.

        Credits: 4 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-search

        Args:
            q: Search query.
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form).
                Set `gl` to the place's country. Cannot be combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page (10 results per page). (default 1, 1..10)
            num: Results per page. (default 10, 1..20)
            resolve: Follow each result's `/goto` redirect to the destination URL (one HTTP request per
                result). (default false)
        """
        body = {
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "q": q,
            "page": page,
            "num": num,
            "resolve": resolve,
        }
        return await self._client.request("POST", "/v1/google/search", json=_drop_none(body))

    async def autocomplete(
        self,
        *,
        q: str,
        client: Optional[Union[Literal["chrome", "firefox", "gws-wiz", "psy-ab", "safari", "toolbar", "youtube"], str]] = None,
        cp: Optional[int] = None,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google search-box suggestions for a partial query.

        The suggestions Google's search box offers for `q`.

        One plain-HTTP call to Google's own suggest endpoint (~1 KB, typically
        under 0.3 s) — no browser. Each suggestion carries its `value`; the
        default `chrome` client adds Google's `type` (`QUERY`, `NAVIGATION`)
        and `relevance` score, and `gws-wiz` adds entity `title`, `description`
        and `thumbnail`. Same request and response names as the standard SERP API `google_autocomplete`; also served at
        `GET /api/v1/search?engine=google_autocomplete`. An empty answer is not
        charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-autocomplete

        Args:
            q: The partial query to complete.
            client: Which Google suggest client to impersonate: `chrome` (type + relevance), `firefox`,
                `safari`, `toolbar`, `psy-ab`/`gws-wiz` (entity title, description, thumbnail), or
                `youtube`. (default 'chrome')
            cp: Cursor position inside `q` (0 = start). Google completes the word at the cursor; omitted
                means the end of `q`.
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
        """
        body = {
            "q": q,
            "client": client,
            "cp": cp,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/google/autocomplete", json=_drop_none(body))

    async def images(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        page: Optional[int] = None,
        safe: Optional[Union[Literal["active", "blur", "off"], str]] = None,
        size: Optional[Union[Literal["large", "medium", "icon"], str]] = None,
        color: Optional[Union[t.Color, str]] = None,
        image_type: Optional[Union[Literal["clipart", "line_drawing", "gif", "face", "photo"], str]] = None,
        time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]] = None,
        usage_rights: Optional[Union[Literal["creative_commons_licenses", "commercial_or_other_licenses"], str]] = None,
        aspect_ratio: Optional[Union[Literal["square", "tall", "wide", "panoramic"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Images results with original URLs and sizes.

        One page (up to 100) of Google Images results.

        Google serves a JavaScript shell to plain HTTP, so this renders the
        images grid in a real browser — seconds per call. Each image carries
        the page `title`, the `source` page (`name`, `link`), the `original`
        image (`link`, `width`, `height`) and Google's `thumbnail`, plus the
        refinement `suggestions` and `related_searches` Google showed.
        The standard SERP API filter names (`size`, `color`, `image_type`, `time_period`,
        `usage_rights`, `aspect_ratio`, `safe`) map to Google's own `tbs`
        codes; `location`/`uule` localize. Also served at
        `GET /api/v1/search?engine=google_images`.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-images

        Args:
            q: Image search query (operators such as `site:` work).
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form).
                Set `gl` to the place's country. Cannot be combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page, 100 images per page. Later pages scroll the same render, so each costs more
                time. (default 1, 1..5)
            safe: SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them,
                `off` shows them.
            size: Image size (Google `tbs=isz:*`).
            color: Dominant color or `black_and_white` / `transparent` (Google `tbs=ic:*`).
            image_type: Image type (Google `tbs=itp:*`).
            time_period: Only results from the last hour/day/week/month/year (Google `tbs=qdr:*`).
            usage_rights: License filter (Google `tbs=sur:cl|ol`).
            aspect_ratio: Aspect ratio (Google `tbs=iar:*`).
        """
        body = {
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "q": q,
            "page": page,
            "safe": safe,
            "size": size,
            "color": color,
            "image_type": image_type,
            "time_period": time_period,
            "usage_rights": usage_rights,
            "aspect_ratio": aspect_ratio,
        }
        return await self._client.request("POST", "/v1/google/images", json=_drop_none(body))

    async def videos(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        page: Optional[int] = None,
        safe: Optional[Union[Literal["active", "blur", "off"], str]] = None,
        duration: Optional[Union[Literal["short", "medium", "long"], str]] = None,
        time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]] = None,
        quality: Optional[str] = None,
        captioned: Optional[str] = None,
        link: Optional[Union[Literal["raw", "resolved"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Videos results with channel, length and date.

        One rendered page (~10) of Google Videos results.

        Google serves a JavaScript shell to plain HTTP, so this renders the
        videos tab in a real browser — seconds per call. Each video carries
        `title`, `link` (the YouTube URL directly; Google's `/goto` redirect
        for other platforms unless `link="resolved"`), `displayed_link`,
        `snippet`, `length`, `source`, `channel`, `date` (Google's text: "May
        12, 2026" or "4 days ago"), the base64 `thumbnail` and any
        `key_moments`. The standard SERP API `duration`, `time_period`, `quality`,
        `captioned` and `safe` filters apply; `location`/`uule` localize. Also
        served at `GET /api/v1/search?engine=google_videos`.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-videos

        Args:
            q: Video search query (operators such as `site:youtube.com` work).
            gl: Country market (Google `gl`): results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form).
                Set `gl` to the place's country. Cannot be combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page (10 videos per page). (default 1, 1..10)
            safe: SafeSearch: `active` filters explicit results, `blur` (Google's default) blurs them,
                `off` shows them.
            duration: `short` (<4 min), `medium` (4-20 min) or `long` (>20 min) (Google `tbs=dur:*`).
            time_period: Only results from the last hour/day/week/month/year (Google `tbs=qdr:*`).
            quality: `high` keeps high-quality videos only (Google `tbs=hq:h`).
            captioned: `closed` keeps closed-captioned videos only (Google `tbs=cc:1`).
            link: `raw` keeps Google's `/goto` redirect for non-YouTube results; `resolved` follows each
                one (one HTTP request per such result). (default 'raw')
        """
        body = {
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "q": q,
            "page": page,
            "safe": safe,
            "duration": duration,
            "time_period": time_period,
            "quality": quality,
            "captioned": captioned,
            "link": link,
        }
        return await self._client.request("POST", "/v1/google/videos", json=_drop_none(body))


class AsyncBing:
    """Bing: https://scrapercompany.com/serp-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        count: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing organic web search over plain HTTP.

        One page of Bing organic results, up to 35 per request.

        Bing answers plain HTTP with no JS and no tokens. Each result keeps the title, the
        destination URL (Bing's click tracker is decoded back to the destination; an undecodable
        tracker is returned as-is rather than dropped), the display URL and the snippet.
        `related_searches` carries Bing's own refinement suggestions when the page shows them.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-search

        Args:
            q: Search query.
            first: 1-based result to start from; 11 pages past the first ten.
            count: Results per page (Bing serves up to 35). (default 10, 1..35)
            market: Bing `mkt` (`en-US`, `fr-CA`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "count": count,
            "market": market,
        }
        return await self._client.request("POST", "/v1/bing/search", json=_drop_none(body))


class AsyncGoogleMaps:
    """Google Maps: https://scrapercompany.com/google-maps-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Places matching a Maps query.

        One page of Google Maps place cards.

        `q` is whatever the Maps search box takes — a business name, a
        category in a place, a landmark. Each card carries name, address,
        coordinates, rating, phone, website, category and the `place_token`
        the detail call keys off. The review count is only on the detail
        record.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-search

        Args:
            q: Maps search query.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/maps/search", json=_drop_none(body))

    async def detail(
        self,
        *,
        place_token: str,
        name: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One place's detail record.

        One place's detail card: the search fields plus the review count.

        Token and name come from the same `POST /v1/maps/search` row — the token pin answers
        only when the query names the same place.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-detail

        Args:
            place_token: Place token from `POST /v1/maps/search` (`0x…:0x…`).
            name: The place's name, from the same search row as the token.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "place_token": place_token,
            "name": name,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/maps/detail", json=_drop_none(body))


class AsyncGoogleTrends:
    """Google Trends: https://scrapercompany.com/google-trends-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def interest(
        self,
        *,
        keyword: str,
        geo: Optional[Union[t.CountryMarket, str]] = None,
        time_range: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Interest over time for a keyword.

        Google Trends interest over time, one 0-100 timeline.

        Values are relative to the keyword's own peak in the window (100 =
        busiest point) — not absolute volume, exactly as Google's charts state.
        `time_range` uses Google's own grammar.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trends-interest

        Args:
            keyword: Search term to chart.
            geo: Two-letter country. (default 'US')
            time_range: Google's window grammar: `today 1-m` (default), `now 7-d`, `today 12-m`, `all`, or
                `2026-01-01 2026-06-30`. (default 'today 1-m')
            hl: Language. (default 'en-US')
        """
        body = {
            "keyword": keyword,
            "geo": geo,
            "time_range": time_range,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/trends/interest", json=_drop_none(body))

    async def related(
        self,
        *,
        keyword: str,
        geo: Optional[Union[t.CountryMarket, str]] = None,
        time_range: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Related queries: top and rising.

        Google Trends related queries, split top and rising.

        Top values are 0-100 relative to the top query; rising values are growth percentages,
        and above 5000% Google answers "Breakout", carried as `breakout: true` with a null
        value.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trends-related

        Args:
            keyword: Search term.
            geo: Two-letter country. (default 'US')
            time_range: Google's window grammar (see interest over time). (default 'today 1-m')
            hl: Language. (default 'en-US')
        """
        body = {
            "keyword": keyword,
            "geo": geo,
            "time_range": time_range,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/trends/related", json=_drop_none(body))


class AsyncGoogleShopping:
    """Google Shopping: https://scrapercompany.com/serp-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Shopping products for a query.

        One rendered page of Google Shopping cards (~10 per page).

        Google serves a JavaScript shell to plain HTTP, so this renders the shopping SERP in a
        real browser — seconds per call. Each card carries the title, price, merchant and
        condition chips ("Pre-owned"), plus Google's `data-pid`. Google renders the same product
        more than once; the answer dedupes by `data-pid`.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopping-search

        Args:
            q: Shopping query.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/shopping/search", json=_drop_none(body))


class AsyncGoogleJobs:
    """Google Jobs: https://scrapercompany.com/serp-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        gl: Optional[Union[t.Country, str]] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Jobs listings for a query.

        One rendered page of Google Jobs cards.

        Google serves a JavaScript shell to plain HTTP, so this renders the jobs panel in a real
        browser — seconds per call. Each card carries the title, company, location, the upstream
        publisher (`via`), the relative posting age (Google publishes no absolute dates here),
        the employment type, and the apply links with their sources.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jobs-search

        Args:
            q: Jobs query.
            gl: Country market. (default 'us')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/jobs/search", json=_drop_none(body))


class AsyncLinkedin:
    """LinkedIn Jobs: https://scrapercompany.com/linkedin-jobs-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        geo_id: Optional[str] = None,
        page: Optional[int] = None,
        posted_within: Optional[Union[Literal["day", "week", "month"], str]] = None,
        easy_apply: Optional[bool] = None,
        under_10_applicants: Optional[bool] = None,
        distance_miles: Optional[Union[Literal[0, 5, 10, 25, 50, 100], int]] = None,
        company_ids: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """LinkedIn job search, one page of up to 10 cards.

        One page (up to 10) of LinkedIn job cards, without a browser.

        LinkedIn's signed-out search fragment
        (`jobs-guest/jobs/api/seeMoreJobPostings/search`) over plain HTTP — no
        browser, no login. Each card carries the job id, title, company (+ its
        LinkedIn page and logo), location, the posting date from the card's own
        `datetime` plus LinkedIn's relative age verbatim ("3 weeks ago"),
        LinkedIn's badge verbatim in `insights` ("Actively Hiring", "Be an
        early applicant"), and the canonical `/jobs/view/<id>/` link. Cards
        dedupe by `job_id`.

        Paging: `page` maps to LinkedIn's `start` offset, 10 cards per page, 100 pages at most.
        `next_page` is set when the page was full; a page past the last result is an empty list
        and is not billed. LinkedIn answers loose matches rather than nothing (a nonsense
        keyword returned unrelated postings), so an empty first page is rare.

        Salary is not on guest search cards — `POST /v1/linkedin/job` carries the poster's pay
        range when there is one.

        Credits: 2 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-jobs

        Args:
            keywords: LinkedIn's `keywords`: title, skill or company words.
            location: LinkedIn's `location`, free text (a country, state or city). Without `location` or
                `geo_id` LinkedIn answered United States results.
            geo_id: LinkedIn's numeric `geoId` (e.g. `103644278` United States, `101174742` Canada), from a
                linkedin.com/jobs search URL. Pins the place when free-text `location` is ambiguous.
            page: Result page, 10 cards each (`start` = (page-1)*10). LinkedIn refuses start >= 1000, so
                100 is the deepest. (default 1, 1..100)
            posted_within: Posting age (LinkedIn's `f_TPR`: day = r86400, week = r604800, month = r2592000).
            easy_apply: Only Easy Apply postings (LinkedIn's `f_AL`). (default false)
            under_10_applicants: Only postings with fewer than 10 applicants (LinkedIn's `f_EA`). (default false)
            distance_miles: Radius around `location`, in miles (LinkedIn's `distance`; 0 = exact location). Needs a
                `location` or `geo_id`.
            company_ids: LinkedIn numeric company ids (LinkedIn's `f_C`). A posting's `company_id` comes from
                `POST /v1/linkedin/job`.
        """
        body = {
            "keywords": keywords,
            "location": location,
            "geo_id": geo_id,
            "page": page,
            "posted_within": posted_within,
            "easy_apply": easy_apply,
            "under_10_applicants": under_10_applicants,
            "distance_miles": distance_miles,
            "company_ids": company_ids,
        }
        return await self._client.request("POST", "/v1/linkedin/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        job_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One LinkedIn posting's detail by id or link.

        One LinkedIn posting, without a browser, by `job_id` or a job link.

        LinkedIn's signed-out posting page (`jobs-guest/jobs/api/jobPosting/
        <id>`) over plain HTTP. Carries the title, company (+ numeric
        `company_id`, usable in `company_ids` on `POST /v1/linkedin/jobs`),
        location, relative age and applicant count verbatim ("Over 200
        applicants"), the criteria LinkedIn prints (seniority level, employment
        type, industries — each mapped to a field and also listed verbatim in
        `criteria`), the poster's pay range with LinkedIn's label for it, and
        `easy_apply` (true = LinkedIn Easy Apply, false = apply on the
        company's site, absent when no Apply control is shown).

        `description` is plain text (line breaks kept); `description_html` is
        LinkedIn's markup reduced to p/br/strong/em/u/lists/headings with every
        attribute dropped, safe to render. `closed` is true when LinkedIn shows
        "No longer accepting applications". An unknown or deleted id is a 404
        and is not billed. LinkedIn does not show signed-out visitors the
        off-site apply URL, so none is returned.

        Credits: 2 (an unknown id and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-job

        Args:
            job_id: LinkedIn's numeric job id: `job_id` of a card from `POST /v1/linkedin/jobs`.
            url: A LinkedIn job link instead of `job_id`: `linkedin.com/jobs/view/<id>` (with or without
                the title slug) or any linkedin.com jobs page carrying `currentJobId=<id>`.
        """
        body = {
            "job_id": job_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/linkedin/job", json=_drop_none(body))


class AsyncIndeed:
    """Indeed: https://scrapercompany.com/indeed-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        q: str,
        location: Optional[str] = None,
        page: Optional[int] = None,
        radius_km: Optional[int] = None,
        fromage_days: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Indeed job search over plain HTTP.

        One page (~45) of Indeed job records.

        Indeed answers plain HTTP with its own embedded job-cards model — no browser, no tokens.
        Each record carries the jobkey, title, company, location, salary (verbatim text plus
        Indeed's extracted min/max and period), the relative posting age, the creation date from
        Indeed's epoch, the company's rating, and Indeed's own redirect link. Sponsored rows
        come labelled, not dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/indeed-jobs

        Args:
            q: Job query.
            location: Indeed's `l` parameter: a city, state or `remote`.
            page: Result page. (default 1, 1..30)
            radius_km: Indeed's `radius`, in km.
            fromage_days: Posting age limit, in days (Indeed's `fromage`).
        """
        body = {
            "q": q,
            "location": location,
            "page": page,
            "radius_km": radius_km,
            "fromage_days": fromage_days,
        }
        return await self._client.request("POST", "/v1/indeed/jobs", json=_drop_none(body))


class AsyncCareers:
    """Company careers boards: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        url: str,
        q: Optional[str] = None,
        location: Optional[str] = None,
        department: Optional[str] = None,
        remote_only: Optional[bool] = None,
        include_description: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Every open job behind a company's careers page.

        A company's open jobs, normalized, from its own ATS.

        Pass the careers page or the job-board URL; the API finds the applicant-tracking system
        (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee, Personio) and
        reads that ATS's public job-board API — the same JSON its embeddable board uses, no
        browser. A board URL is parsed without fetching anything; a careers page is read (plus
        at most two linked careers pages) to find the board, and a page that names none falls
        back to the board named after the company's domain on Greenhouse or Ashby, taken only
        when that ATS says the board belongs to the same company (`meta.detected_by: domain`).

        One call is one board. Greenhouse, Lever, Ashby, Workable, Recruitee
        and Personio answer the whole board in one upstream request;
        SmartRecruiters is paged 100 at a time (at most 20 pages) and Workday
        20 at a time (at most 50 pages) until `limit` jobs match.
        `include_description` on SmartRecruiters and Workday costs one detail
        request per returned job, at most 100. `total` is the ATS's own count
        before filters; `truncated` says more jobs matched than were returned
        (or paging stopped at its bound). Each job carries `posted_at` /
        `updated_at` only from the ATS field that means that,
        `employment_type` verbatim, and `compensation` only
        when the ATS publishes a range.

        No supported board found is a 422 that lists the supported ATSs; a board the ATS says
        does not exist is a 404. An empty board is not charged.

        Credits: 2 (a board with no jobs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/careers-jobs

        Args:
            url: The company's careers page or its job-board URL. Paste `https://www.figma.com/careers/`
                or `https://boards.greenhouse.io/figma` alike: the API finds the applicant-tracking
                system (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee,
                Personio) and the board internally; there is no ATS selector.
            q: Keep jobs whose title contains this text (case-insensitive).
            location: Keep jobs with a location containing this text (case-insensitive), e.g. `London` or
                `Remote`.
            department: Keep jobs whose department or team contains this text (case-insensitive).
            remote_only: Keep only jobs the ATS itself labels remote (`workplace_type: remote`). (default false)
            include_description: Add each job's `description_text` (the posting as readable text). Off by default:
                descriptions are most of the payload. On SmartRecruiters and Workday it costs one
                upstream request per job, at most 100 per call. (default false)
            limit: Most jobs to return (1-1000). The ATS is paged internally up to a bounded number of
                requests; `truncated` says when more matched. (default 100, 1..1000)
        """
        body = {
            "url": url,
            "q": q,
            "location": location,
            "department": department,
            "remote_only": remote_only,
            "include_description": include_description,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/careers/jobs", json=_drop_none(body))

    async def detect(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Which ATS and job board a careers page uses.

        The applicant-tracking system and board behind a URL, no jobs.

        A job-board URL is parsed without any request. Otherwise the careers
        page is read (direct, every redirect DNS-validated) and scanned for
        embedded or linked boards — links, iframes, the Greenhouse embed
        script, URLs inside the page's JSON state, a Recruitee custom domain's
        own subdomain — following at most two same-site careers links when
        the first page has none. The board seen most often is `company`; other
        boards the page also linked are `candidates`. A page that names no
        board (or refuses this client) falls back to the board named after the
        company's domain on Greenhouse or Ashby, taken only when that ATS says
        it belongs to the same company (`detected_by: domain`, with
        `meta.board_probes`). Nothing found is a 422 listing the supported ATSs.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/careers-detect

        Args:
            url: The company's careers page or its job-board URL. Paste `https://www.figma.com/careers/`
                or `https://boards.greenhouse.io/figma` alike: the API finds the applicant-tracking
                system (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee,
                Personio) and the board internally; there is no ATS selector.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/careers/detect", json=_drop_none(body))


class AsyncAmazon:
    """Amazon: https://scrapercompany.com/amazon-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevanceblender", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank"], str]] = None,
        min_rating: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amazon product search over plain HTTP.

        One page (~48) of Amazon search results.

        Over plain HTTP. Prices follow the local point-of-sale — a Canadian exit answers CAD —
        so `price_text` keeps the display string verbatim and `currency` carries the best-effort
        guess from its symbol. Sponsored rows come labelled in `sponsored` rather than dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..20)
            sort: Amazon's own `s=` sort value; omit for Amazon's default. - `relevanceblender`: Featured
                (Amazon's default ranking) - `price-asc-rank`: Price: low to high - `price-desc-rank`:
                Price: high to low - `review-rank`: Avg. customer review - `date-desc-rank`: Newest
                arrivals Deprecated alias: `relevanceblanks` is accepted and treated as
                `relevanceblender`.
            min_rating: Amazon's customer-rating filter (0..4.5).
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
            "min_rating": min_rating,
        }
        return await self._client.request("POST", "/v1/amazon/search", json=_drop_none(body))

    async def reviews(
        self,
        *,
        asin: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A product's histogram and featured reviews.

        A product's ratings histogram and featured reviews.

        The `/product-reviews` list requires sign-in (measured: redirected to sign-in over plain
        HTTP and in a fresh browser), so the answer is the product page's own reviews widget,
        rendered in a real browser: the 5→1 histogram, the global ratings count, and the
        featured reviews (title, rating, date, author, body, "Verified Purchase", helpful
        votes).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-reviews

        Args:
            asin: Product ASIN.
        """
        body = {
            "asin": asin,
        }
        return await self._client.request("POST", "/v1/amazon/reviews", json=_drop_none(body))


class AsyncWalmart:
    """Walmart: https://scrapercompany.com/walmart-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["best_match", "price_low", "price_high", "rating", "best_seller", "new"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Walmart product search over plain HTTP.

        One page (~40) of Walmart search results.

        Walmart's own `__NEXT_DATA__` store over plain HTTP — no browser. Each item carries
        name, brand, price with currency, rating, review count, and the item id the reviews call
        keys off. Sponsored items come labelled in `sponsored` rather than dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..50)
            sort: Walmart's own `sort=` value; omit for Walmart's default. - `best_match`: Best match
                (Walmart's default) - `price_low`: Price: low to high - `price_high`: Price: high to low
                - `rating`: Highest customer rating - `best_seller`: Best sellers - `new`: Newest
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/walmart/search", json=_drop_none(body))

    async def reviews(
        self,
        *,
        item_id: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevancy", "most-helpful", "most-recent", "highest-rating", "lowest-rating"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of Walmart reviews with the summary.

        One page (10) of Walmart reviews for an item.

        Plain HTTP — no browser, no tokens. The answer carries the review list (rating, title,
        text, date normalized from Walmart's M/D/YYYY, the "Verified Purchase" badge) plus the
        summary: average, total, per-star counts and percentages, recommended percentage, and
        Walmart's own `next_page` url.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-reviews

        Args:
            item_id: Numeric item id returned by `POST /v1/walmart/search`.
            page: Review page. (default 1, 1..100)
            sort: Walmart's own review sort. - `relevancy`: Most relevant (Walmart's default) - `most-
                helpful`: Most helpful - `most-recent`: Newest first - `highest-rating`: Highest rating
                first - `lowest-rating`: Lowest rating first (default 'relevancy')
        """
        body = {
            "item_id": item_id,
            "page": page,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/walmart/reviews", json=_drop_none(body))


class AsyncGooglePlay:
    """Google Play: https://scrapercompany.com/google-play-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def app(
        self,
        *,
        app_id: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's Google Play listing, without a browser.

        One app's Play Store listing from the details page's own data blocks.

        Plain HTTP (~1.2 MB page, no browser, no login). The answer carries title, developer
        (name, Play's developer id, email, website), rating with ratings and review counts and
        the 1-5 star histogram, installs (Play's text, the minimum and Play's unrounded count),
        price, ads and in-app purchases, content rating, genre, release and update dates (Play's
        text verbatim plus ISO UTC from its epoch), version and minimum Android when the listing
        states them, description, what's new, icon, header, screenshots, video and the
        data-safety highlights. `gl` sets the storefront (currency, country histogram), `hl` the
        language. An unknown package is a 404 and is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-app

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/google_play/app", json=_drop_none(body))

    async def reviews(
        self,
        *,
        app_id: str,
        sort: Optional[Union[Literal["most_relevant", "newest", "rating"], str]] = None,
        rating: Optional[int] = None,
        count: Optional[int] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's Google Play reviews.

        One page of reviews from Play's own reviews RPC (`UsvDTd`).

        Plain HTTP, no browser. `sort` is Play's order (`most_relevant`,
        `newest`, `rating`), `rating` keeps one star level, `count` sets the
        page size (up to 200). Each review: id, author name and avatar, stars,
        text, date (ISO UTC from Play's epoch), thumbs-up count, the app
        version it was written against, and the developer's reply with its
        date. Pass `next_page_token` back as `page_token` (same app_id, sort
        and rating) for the next page; it is absent on the last page. One page
        is one charge; an empty page is free; an unknown package is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-reviews

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            sort: Play's own review order. - `most_relevant`: Most relevant (Play's default order) -
                `newest`: Newest first - `rating`: Play's rating order (measured: 5-star reviews first)
                (default 'most_relevant')
            rating: Only reviews with this many stars (Play's own star filter). Omit for all.
            count: Reviews per page, 1..200. One page is one billed call whatever its size. (default 40,
                1..200)
            page_token: `next_page_token` from the previous page of the same app_id, sort and rating. Omit for
                the first page.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "sort": sort,
            "rating": rating,
            "count": count,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/google_play/reviews", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Play app search, without a browser.

        One Play Store search page: up to ~30 apps in Play's order.

        Plain HTTP, no browser. Each app: `app_id` (the package for
        `/v1/google_play/app` and `/reviews`), title, developer, rating,
        price, genre, installs text, description, icon and link. A
        navigational query ("spotify") puts Play's featured card first,
        flagged `featured`. Play serves no second page (its own next-page
        token is empty). An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-search

        Args:
            q: Search query, as typed in the Play Store.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "q": q,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/google_play/search", json=_drop_none(body))


class AsyncAppStore:
    """Apple App Store: https://scrapercompany.com/app-store-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def app(
        self,
        *,
        app_id: Optional[str] = None,
        bundle_id: Optional[str] = None,
        country: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's App Store record with rating histogram.

        One app's record from Apple's public iTunes lookup API.

        By numeric `app_id` or by `bundle_id`, in one storefront (`country`). The answer carries
        name, developer and seller, price with currency, the all-time and current-version rating
        and counts, version, release notes, release and update dates (Apple's ISO), size in
        bytes, minimum iOS, genres, content rating and advisories, description, icon,
        screenshots and languages. The 1-5 star `histogram` comes from one extra ~0.5 KB call to
        the App Store web client's catalog; if that call fails the record still answers and
        `meta.histogram_error` says why. An app missing from the storefront is a 404 and is not
        charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-app

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            bundle_id: Bundle id instead of `app_id`, e.g. `com.spotify.client` (the iTunes lookup's
                `bundleId`).
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
        """
        body = {
            "app_id": app_id,
            "bundle_id": bundle_id,
            "country": country,
        }
        return await self._client.request("POST", "/v1/app_store/app", json=_drop_none(body))

    async def reviews(
        self,
        *,
        app_id: str,
        country: Optional[Union[t.Country, str]] = None,
        sort: Optional[Union[Literal["most_helpful", "most_recent", "most_favorable", "most_critical"], str]] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's App Store reviews.

        One page (up to 20, Apple's cap) of written App Store reviews.

        From the App Store web client's own catalog reviews endpoint — no
        browser, no token. `sort`: `most_helpful` (the App Store page's order),
        `most_recent`, `most_favorable`, `most_critical`. Each review: id,
        title, text, stars, author, date (Apple's ISO), whether it was edited,
        and the developer's response with its date. Page with `offset` =
        the previous answer's `next_offset` (absent on the last page). Ratings
        without text are not reviews and never appear here. An empty page is
        free; an unknown app is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-reviews

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            sort: Apple's own review order. - `most_helpful`: Most helpful (the App Store page's own
                order) - `most_recent`: Newest first - `most_favorable`: Most favorable first -
                `most_critical`: Most critical first (default 'most_helpful')
            offset: Reviews to skip: 0 for the first page, then the previous answer's `next_offset` (steps
                of 20). (default 0, 0..50000)
        """
        body = {
            "app_id": app_id,
            "country": country,
            "sort": sort,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/app_store/reviews", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
        country: Optional[Union[t.Country, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """App Store app search via the iTunes Search API.

        Apps matching `q` in one storefront, from Apple's iTunes Search API.

        One call, up to `limit` apps (Apple caps it at 200 and may answer a
        few fewer). Each app: `app_id` (for `/v1/app_store/app` and
        `/reviews`), bundle id, title, developer, rating and count, price,
        primary genre, version, last update, icon and App Store URL. No
        paging: the API has no offset. An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-search

        Args:
            q: Search term.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            limit: Apps to return, 1..200 (Apple's own cap; it may answer a few fewer). One page, no
                offset. (default 50, 1..200)
        """
        body = {
            "q": q,
            "country": country,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/app_store/search", json=_drop_none(body))


class AsyncYoutube:
    """YouTube: https://scrapercompany.com/youtube-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        type: Optional[Union[Literal["channel", "movie", "playlist", "shorts", "video"], str]] = None,
        upload_date: Optional[Union[Literal["hour", "month", "today", "week", "year"], str]] = None,
        duration: Optional[Union[Literal["long", "medium", "short"], str]] = None,
        features: Optional[List[Union[Literal["hd", "subtitles", "creative_commons", "3d", "live", "purchased", "4k", "360", "location", "hdr", "vr180"], str]]] = None,
        sort: Optional[Union[Literal["popularity", "relevance"], str]] = None,
        sp: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube search: videos, Shorts, channels, playlists.

        One page (~20 rows) of YouTube search results, split by kind.

        YouTube's own InnerTube `search` call, without a browser (~0.5-1.2 MB, ~0.6 s).
        `videos` carry the id, title, channel (id, handle, verified badge),
        exact `views` when YouTube prints them exactly (`views_text` always,
        verbatim), the relative `published_time` verbatim, `length` and
        `length_seconds`, the description snippet and YouTube's badges ("4K",
        "CC", "LIVE", "New") verbatim; live rows carry `watching`. `shorts`,
        `channels` and `playlists` (incl. courses) come in their own arrays.
        Anything else on the page — ads, shelves, promos — is counted in
        `skipped_items` by renderer name, never mixed in. Filters are encoded
        as YouTube's own `sp`; `next_page_token` pages on (send it with `q`
        only). An empty page is not charged.

        Credits: 2 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-search

        Args:
            q: Search query, as typed in YouTube's box.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            type: Result type filter (YouTube's Type menu). Omit for the mixed page.
            upload_date: Upload date filter. `today`/`week`/`month`/`year` are YouTube's menu values; `hour` is
                no longer in the menu but was verified to filter.
            duration: Length filter, YouTube's buckets: `short` under 3 minutes, `medium` 3-20 minutes, `long`
                over 20 minutes.
            features: Feature filters (YouTube's Features menu), combined with AND. `subtitles` keeps videos
                with creator captions.
            sort: YouTube's Prioritize menu: `relevance` (the default) or `popularity` (most viewed
                first). Upload-date and rating sorts are no longer honoured by YouTube and are refused.
            sp: Raw `sp=` value copied from a YouTube search URL, instead of
                `type`/`upload_date`/`duration`/`features`/`sort`.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "type": type,
            "upload_date": upload_date,
            "duration": duration,
            "features": features,
            "sort": sort,
            "sp": sp,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/search", json=_drop_none(body))

    async def video(
        self,
        *,
        video_id: str,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One YouTube video's metadata, counts and chapters.

        One video's metadata from two InnerTube calls (`player`, ~12 KB, then
        `next`, ~450 KB).

        Exact `views` and `length_seconds` come from the player's
        `videoDetails`; `likes` (exact) from its microformat, falling back to
        the like button's accessibility text; `published_date`/`upload_date`
        are YouTube's ISO timestamps; `date_text` and `relative_date_text` the
        watch page's own wording. The full description, keywords, category,
        hashtags, live flags (`is_live`, `live_broadcast`), `is_family_safe`,
        thumbnails and chapters (`source` says whether the creator or YouTube
        made them) complete it. Accepts an id or any video URL. A removed,
        private or never-existing video is a 404; an age-gated video answers
        its metadata with `age_restricted: true`.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-video

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/video", json=_drop_none(body))

    async def transcript(
        self,
        *,
        video_id: str,
        lang: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube video's transcript as timed segments.

        One caption track as `segments` (`start_s`, `duration_s`, `text`)
        plus the joined `text`, and `available_languages` (code, name, `kind`
        `manual` or `asr` for auto-generated, `translatable`).

        The track list comes from InnerTube `player` with YouTube's iOS client
        (ANDROID as fallback) — the web client's tracks are token-gated — and
        the track itself from YouTube's `timedtext` JSON. `lang` picks the
        track (creator captions over auto-generated; omit for English, else
        YouTube's default). Entities are decoded, line breaks become spaces,
        empty cues are dropped. A video without captions, or without a track in
        `lang`, is a 404 (not charged); an age-gated video is a 404 that says
        so. Machine translation (`tlang`) is not offered: YouTube answered it
        with HTTP 429 on every measured attempt.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-transcript

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            lang: Caption language code (`en`, `pt-BR`). Creator captions win over auto-generated ones;
                `en` also matches `en-GB`. Omit for English when the video has it, else YouTube's
                default track. A language the video has no track in is a 404 that lists the ones it has.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "lang": lang,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/transcript", json=_drop_none(body))

    async def comments(
        self,
        *,
        video_id: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "top"], str]] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a YouTube video's comments or replies.

        One page (~20 threads) of comments from InnerTube `next`
        continuations: the watch page (for the comments token), then the
        comments page — a third call for `sort=newest`; one call with a
        `page_token`.

        Each comment carries its id, text, the relative `published_time`
        verbatim (with "(edited)"), the author (name, channel id, handle,
        avatar, verified), `likes` and `reply_count` as exact integers when
        YouTube prints them exactly ("14K" stays in `likes_text` only),
        `is_pinned` with YouTube's `pinned_text`, `is_hearted` (creator heart)
        and `author_is_creator`. `replies_page_token` reads a thread's replies
        through this same route. `total_comments_text` is the header's count.
        Comments turned off answer `comments_disabled: true` with YouTube's
        message and no comments (not charged).

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-comments

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`). Required unless `page_token` is given.
            sort: YouTube's Sort-by menu: `top` (YouTube's featured order) or `newest` (one extra upstream
                call on the first page). A `page_token` keeps the sort it was issued with. (default
                'top')
            page_token: `next_page_token` from a previous answer, or a comment's `replies_page_token` to read
                its replies. It carries the video and the sort.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "sort": sort,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/comments", json=_drop_none(body))

    async def channel(
        self,
        *,
        channel: Optional[str] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube channel's metadata and latest videos.

        A channel's header and metadata plus its Videos tab, newest first, one ~30-video page
        per call.

        `@handle` and channel URLs resolve through InnerTube
        `navigation/resolve_url` (~1 KB); a `UC…` id goes straight to `browse`
        (~440 KB). `channel` carries the title, handle, `subscribers_text` and
        `video_count_text` verbatim ("27.9M subscribers", "5.8K videos"), the
        full description, keywords, RSS URL, avatar, banner and the header's
        first link (`more_links_text` says how many more YouTube folds away).
        `videos` rows carry views and the relative age verbatim as YouTube
        prints them on the grid ("47K views", "16 hours ago"); a channel with
        no Videos tab answers its metadata with no videos. With `page_token`
        the answer is the next page of `videos` only (an empty page is not
        charged). An unknown handle or id is a 404.

        Credits: 2 (an empty answer, an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-channel

        Args:
            channel: `@handle`, a `UC…` channel id (`channels[].channel_id` or `video.channel.id` from the
                other YouTube routes) or a channel URL (`/@name`, `/channel/UC…`, `/c/…`, `/user/…`).
                Required unless `page_token` is given.
            page_token: `next_page_token` from a previous answer: the next page of videos only (`channel` is
                then null).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "channel": channel,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/channel", json=_drop_none(body))


class AsyncTrustpilot:
    """Trustpilot: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def reviews(
        self,
        *,
        domain: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Trustpilot reviews for a company domain.

        One page (20) of Trustpilot reviews, browser-rendered.

        The review page is behind an AWS WAF interstitial to plain HTTP, so
        this renders it in a real browser and reads the page's own
        `__NEXT_DATA__`: business name, TrustScore, total reviews, and each
        review's rating (1-5), title, body, author and date.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trustpilot-reviews

        Args:
            domain: Company domain as Trustpilot names it.
            page: Review page. (default 1, 1..500)
        """
        body = {
            "domain": domain,
            "page": page,
        }
        return await self._client.request("POST", "/v1/trustpilot/reviews", json=_drop_none(body))


class AsyncG2:
    """G2: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def reviews(
        self,
        *,
        product: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """G2 reviews for a product.

        One page of G2 reviews, browser-rendered.

        G2 serves DataDome to some networks; a blocked page is a 502 naming the block, never an
        empty result. A served page is parsed from its Product JSON-LD and embedded reviews.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/g2-reviews

        Args:
            product: G2 product slug from its URL.
            page: Review page. (default 1, 1..500)
        """
        body = {
            "product": product,
            "page": page,
        }
        return await self._client.request("POST", "/v1/g2/reviews", json=_drop_none(body))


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
        """Rightmove sale listings, without a browser.

        One page (24) of Rightmove sale listings, without a browser.

        `location` resolves through Rightmove's own typeahead, or pass a
        ready `location_identifier`. Each listing carries the asking price
        with its display text, address, bedrooms, type and coordinates.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rightmove-search

        Args:
            location: Place name, resolved via Rightmove's typeahead. Ignored when location_identifier is
                supplied.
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


class AsyncDomainAu:
    """Domain.com.au: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        location: str,
        mode: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Domain.com.au listings (browser-rendered).

        One page of Domain listings, browser-rendered.

        Akamai refuses plain HTTP, so the search page is rendered in a real browser and read
        from its `__NEXT_DATA__`. Prices stay as Domain's display text — ranges and slogans are
        never parsed into a number.

        Credits: 3 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domain-search

        Args:
            location: Domain suburb slug, e.g. sydney-nsw-2000.
            mode: sale or rent. (default 'sale')
            page: Result page. (default 1, 1..200)
        """
        body = {
            "location": location,
            "mode": mode,
            "page": page,
        }
        return await self._client.request("POST", "/v1/domain/search", json=_drop_none(body))


class AsyncMarkets:
    """Markets: https://scrapercompany.com/docs/reference/markets"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def list(self) -> "ApiResponse[t.MarketsResponse]":
        """List configured markets.

        The markets this deployment is configured for.

        Each entry carries the currency its rates are quoted in and whether that market's
        published rates include tax, so a caller can pick a market without hard-coding either
        fact. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/markets
        """
        return await self._client.request("GET", "/v1/markets")


class AsyncAccount:
    """Usage, request history and billing: https://scrapercompany.com/docs/reference/usage"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def usage(
        self,
        *,
        period: Optional[str] = None,
    ) -> "ApiResponse[t.UsageResponse]":
        """Read this API key's usage.

        Request counts, errors, bytes, and latency for the calling key only.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/usage

        Args:
            period: Aggregation window: 24 hours, 7, 30, or 90 days. (default '30d')
        """
        query = {
            "period": period,
        }
        return await self._client.request("GET", "/v1/usage", params=_drop_none(query))

    async def list_requests(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        status: Optional[int] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
    ) -> "ApiResponse[t.RequestHistoryResponse]":
        """List this API key's request history.

        Newest-first metadata with keyset pagination and optional filters.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/requests

        Args:
            limit:  (default 50, 1..200)
            cursor: Opaque `next_cursor` from the previous page.
            status: status
            method: method
            path: Exact normalized route path, such as `/v1/calendar`.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
            "status": status,
            "method": method,
            "path": path,
        }
        return await self._client.request("GET", "/v1/requests", params=_drop_none(query))

    async def get_request(self, request_id: str) -> "ApiResponse[t.RequestRecord]":
        """Read one request-history record.

        Return 404 for missing records and records owned by another key.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/request-detail

        Args:
            request_id: request_id
        """
        return await self._client.request("GET", f"/v1/requests/{_quote(request_id)}")

    async def billing(self) -> "ApiResponse[t.BillingSummary]":
        """Plan, credit balance and period.

        Plan, credit balance and when the current period ends.

        The first call a new integration should make: it reports whether the key is metered at
        all, what it has left and what renews when. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing
        """
        return await self._client.request("GET", "/v1/billing")

    async def billing_ledger(
        self,
        *,
        limit: Optional[int] = None,
        before: Optional[int] = None,
    ) -> "ApiResponse[t.BillingLedger]":
        """Credit movements, newest first.

        Credit movements newest first, one page at a time.

        Each row names the route and the amount, so a bill can be reconciled
        against the calls that caused it. Paginate with `before` using the
        `next_before` value from the previous page. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-ledger

        Args:
            limit:  (default 50, 1..200)
            before: Return entries with an id below this.
        """
        query = {
            "limit": limit,
            "before": before,
        }
        return await self._client.request("GET", "/v1/billing/ledger", params=_drop_none(query))

    async def billing_plans(self) -> "ApiResponse[t.BillingPlans]":
        """Plans and per-endpoint credit costs.

        Every plan, plus the credit cost of every endpoint.

        This is the authoritative price list — the same table that meters requests — so a caller
        can cost a workload before spending anything on it. `GET /v1` carries the same
        per-endpoint costs. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-plans
        """
        return await self._client.request("GET", "/v1/billing/plans")


class AsyncStoredRates:
    """Stored rates: https://scrapercompany.com/docs/reference/stored-rates"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def list(
        self,
        *,
        token: str,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.StoredRatesResponse]":
        """Read current stored rates without scraping.

        Stored-rate lookup with explicit freshness metadata.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stored-rates

        Args:
            token: Google property token whose rates have already been collected into stored rates (for
                example by a `POST /v1/jobs` batch).
            start: Inclusive first stay date.
            end: Inclusive last stay date.
            limit:  (default 500, 1..2000)
        """
        query = {
            "token": token,
            "start": start,
            "end": end,
            "limit": limit,
        }
        return await self._client.request("GET", "/v1/rates/stored", params=_drop_none(query))

    async def status(self) -> "ApiResponse[Dict[str, Any]]":
        """Inspect stored-rates service status.

        Operational status and record counts for the stored-rates service.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/storage-status
        """
        return await self._client.request("GET", "/v1/storage/status")


class SyncResources:
    """Namespaced resources, attached to the client."""

    google_hotels: GoogleHotels
    google_flights: GoogleFlights
    booking: Booking
    expedia: Expedia
    hotels_com: HotelsCom
    agoda: Agoda
    tripadvisor: Tripadvisor
    hostelworld: Hostelworld
    airbnb: Airbnb
    vrbo: Vrbo
    official: Official
    ota: Ota
    calendar_jobs: CalendarJobs
    google_search: GoogleSearch
    bing: Bing
    google_maps: GoogleMaps
    google_trends: GoogleTrends
    google_shopping: GoogleShopping
    google_jobs: GoogleJobs
    linkedin: Linkedin
    indeed: Indeed
    careers: Careers
    amazon: Amazon
    walmart: Walmart
    google_play: GooglePlay
    app_store: AppStore
    youtube: Youtube
    trustpilot: Trustpilot
    g2: G2
    rightmove: Rightmove
    domain_au: DomainAu
    markets: Markets
    account: Account
    stored_rates: StoredRates

    def _init_resources(self, client: SyncTransport) -> None:
        self.google_hotels = GoogleHotels(client)
        self.google_flights = GoogleFlights(client)
        self.booking = Booking(client)
        self.expedia = Expedia(client)
        self.hotels_com = HotelsCom(client)
        self.agoda = Agoda(client)
        self.tripadvisor = Tripadvisor(client)
        self.hostelworld = Hostelworld(client)
        self.airbnb = Airbnb(client)
        self.vrbo = Vrbo(client)
        self.official = Official(client)
        self.ota = Ota(client)
        self.calendar_jobs = CalendarJobs(client)
        self.google_search = GoogleSearch(client)
        self.bing = Bing(client)
        self.google_maps = GoogleMaps(client)
        self.google_trends = GoogleTrends(client)
        self.google_shopping = GoogleShopping(client)
        self.google_jobs = GoogleJobs(client)
        self.linkedin = Linkedin(client)
        self.indeed = Indeed(client)
        self.careers = Careers(client)
        self.amazon = Amazon(client)
        self.walmart = Walmart(client)
        self.google_play = GooglePlay(client)
        self.app_store = AppStore(client)
        self.youtube = Youtube(client)
        self.trustpilot = Trustpilot(client)
        self.g2 = G2(client)
        self.rightmove = Rightmove(client)
        self.domain_au = DomainAu(client)
        self.markets = Markets(client)
        self.account = Account(client)
        self.stored_rates = StoredRates(client)


class AsyncResources:
    """Namespaced resources, attached to the client."""

    google_hotels: AsyncGoogleHotels
    google_flights: AsyncGoogleFlights
    booking: AsyncBooking
    expedia: AsyncExpedia
    hotels_com: AsyncHotelsCom
    agoda: AsyncAgoda
    tripadvisor: AsyncTripadvisor
    hostelworld: AsyncHostelworld
    airbnb: AsyncAirbnb
    vrbo: AsyncVrbo
    official: AsyncOfficial
    ota: AsyncOta
    calendar_jobs: AsyncCalendarJobs
    google_search: AsyncGoogleSearch
    bing: AsyncBing
    google_maps: AsyncGoogleMaps
    google_trends: AsyncGoogleTrends
    google_shopping: AsyncGoogleShopping
    google_jobs: AsyncGoogleJobs
    linkedin: AsyncLinkedin
    indeed: AsyncIndeed
    careers: AsyncCareers
    amazon: AsyncAmazon
    walmart: AsyncWalmart
    google_play: AsyncGooglePlay
    app_store: AsyncAppStore
    youtube: AsyncYoutube
    trustpilot: AsyncTrustpilot
    g2: AsyncG2
    rightmove: AsyncRightmove
    domain_au: AsyncDomainAu
    markets: AsyncMarkets
    account: AsyncAccount
    stored_rates: AsyncStoredRates

    def _init_resources(self, client: AsyncTransport) -> None:
        self.google_hotels = AsyncGoogleHotels(client)
        self.google_flights = AsyncGoogleFlights(client)
        self.booking = AsyncBooking(client)
        self.expedia = AsyncExpedia(client)
        self.hotels_com = AsyncHotelsCom(client)
        self.agoda = AsyncAgoda(client)
        self.tripadvisor = AsyncTripadvisor(client)
        self.hostelworld = AsyncHostelworld(client)
        self.airbnb = AsyncAirbnb(client)
        self.vrbo = AsyncVrbo(client)
        self.official = AsyncOfficial(client)
        self.ota = AsyncOta(client)
        self.calendar_jobs = AsyncCalendarJobs(client)
        self.google_search = AsyncGoogleSearch(client)
        self.bing = AsyncBing(client)
        self.google_maps = AsyncGoogleMaps(client)
        self.google_trends = AsyncGoogleTrends(client)
        self.google_shopping = AsyncGoogleShopping(client)
        self.google_jobs = AsyncGoogleJobs(client)
        self.linkedin = AsyncLinkedin(client)
        self.indeed = AsyncIndeed(client)
        self.careers = AsyncCareers(client)
        self.amazon = AsyncAmazon(client)
        self.walmart = AsyncWalmart(client)
        self.google_play = AsyncGooglePlay(client)
        self.app_store = AsyncAppStore(client)
        self.youtube = AsyncYoutube(client)
        self.trustpilot = AsyncTrustpilot(client)
        self.g2 = AsyncG2(client)
        self.rightmove = AsyncRightmove(client)
        self.domain_au = AsyncDomainAu(client)
        self.markets = AsyncMarkets(client)
        self.account = AsyncAccount(client)
        self.stored_rates = AsyncStoredRates(client)
