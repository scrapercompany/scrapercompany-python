"""Hotels, flights, rentals and travel resource classes.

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
        rate-limits this more aggressively than the calendar.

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
        compact: Optional[bool] = None,
    ) -> "ApiResponse[t.CalendarResponse]":
        """Price a forward horizon in one call.

        Forward horizon of nightly rates — the cheap bulk path.

        Credits: 8, plus 3 per night with `basis: mainstream` and 3 per `verify_sources`
        spot-check (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/calendar

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            country: Two-letter `gl` override. Normally set by `market`.
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            days: Nights to price, starting at `start`. Max 330. (default 90, 1..330)
            start: First stay date. Defaults to tomorrow.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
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
                block. The calendar gives one price per night and never says which source it came from —
                usually a mainstream OTA, but where a discounter undercuts them it reports the
                discounter. Measured on four properties: three matched the cheapest mainstream OTA to
                the cent, the fourth's figure was Super.com's at 15% under. Costs one offers lookup per
                sampled night, so it is a sample, not every date. (default 0, 0..5)
            compact: Return only essential fields per night (stay_date, rate, rate_total, rate_including_vat,
                currency, rates_include_tax) for smaller responses over MCP. Omits base/tax/fees
                breakdown, mainstream rates, and min_length_of_stay details. (default false)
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
            "compact": compact,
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
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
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

        Per-OTA breakdown for one night.

        Costs 10 credits, or 14 when `require_rooms` is set (up to three extra page fetches). A
        failed call is free. Much heavier than /v1/calendar, so use it for the dates that
        matter, not all of them.

        Each offer's `link` is the booking site's own page for that rate, when Google's listing
        carries one. `fees` is usually null: when Google shows both the before-tax and the total
        price, the whole difference is reported as `tax`. `partner_tax` and `partner_fees` are
        the booking site's own figures, on its own (room-only) basis.

        Credits: 10 (14 with require_rooms; failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/offers

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Alternative to `nights`; wins if both are given.
            nights: Ignored when `check_out` is given. (default 1, 1..30)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Null
                when omitted.
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
            rates_include_tax: Which basis the summary price uses. Defaults to the market convention.
            property_name: Improves official-site detection
            include_metasearch: Include metasearch aggregators (Trivago, Vio, Kayak, Goseek) alongside real OTAs. Off by
                default: they resell other sources, so they inflate the offer count without adding
                inventory. (default false)
            free_cancellation_only: Only offers with a stated free-cancellation deadline (default false)
            device: Render profile. Google returns a different offer list per device and desktop is the
                thinnest — iphone found 17 offers where desktop found 12 on the same property. (default
                'iphone')
            coverage: Fetch this many device profiles and merge. Each one is an extra page fetch; 2 is the
                sensible maximum. (default 1, 1..3)
            require_sources: Sources to insist on; retries a thin answer. Defaults to official + Booking + Hotels.com
                + Expedia + Agoda. Pass [] to disable.
            require_rooms: Fetch again (up to 3 extra pages) until an offer carries per-room detail. Google omits
                room detail from about half of its pages at random; `carried_room_detail` says which you
                got. A truthy value costs 14 credits instead of 10. A failed call is free either way.
                (default false)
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
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        rooms: Optional[int] = None,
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
        omits entirely. A source with `rooms: 0` means this page carried none for it, NOT that
        the OTA has no inventory.

        Google serves a room-less variant of the page about half the time (measured 2026-10-03,
        18 of 36 pages), which is why this used to come back empty so often. It now fetches
        again up to `room_attempts` times (default 3) and keeps the first page with room detail;
        `render.renders` is what that cost. A matrix still without rooms is `status:
        "no_room_detail"` and is not billed. Zero partner offers (sold out or "Contact this
        property") is `status: "no_offers"`, also unbilled — distinct from a thin room-less
        render that still listed sellers.

        Prices are per room. `rooms` is echoed on `search_parameters` and does not multiply the
        totals. `nights` is the priced stay, including when the caller sent `check_out` instead
        of `nights`.

        Each cell's `price` is the pre-tax stay. It equals `total` when Google does not split
        tax out of a tax-inclusive display. `total` is the full stay including taxes. Both are
        rounded to the cent. `search_parameters.market` is the market the caller sent, or null
        when it was omitted — the same value as `property.requested_market`. Currency still
        chooses the fetch market when `market` is omitted; that choice is not reported as a
        request.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rooms

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Alternative to `nights`; wins if both are given. The stay cannot exceed 30 nights, the
                same cap as `nights`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            rooms: Number of rooms requested. Prices in the matrix are per room
                (`search_parameters.price_scope` is `per_room`); the count is echoed and does not
                multiply the totals. (default 1, 1..10)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Null
                when omitted.
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
            sources: Defaults to ['Official site', 'Booking.com', 'Hotels.com', 'Expedia']
            room_attempts: Extra page fetches to try when a page carries no room detail. Google serves a room-less
                variant of the same page about half the time (measured 2026-10-03), so one page alone
                returns an empty matrix that often. 0 restores single-fetch behaviour. (default 3, 0..5)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "rooms": rooms,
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

        Prices reflect the point of sale the request was served from;
        `meta` and `warnings` say which market that was.

        Credits: 4 per page of results; an empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/hotels-destination-search

        Args:
            q: Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels
                in Montreal`, `Paris`, `hotels near JFK`. Google resolves it to a place; the response
                reports which in `search_information.location`.
            check_in: First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in_date`.
            check_out: Departure date, after `check_in`; at most 30 nights. Also accepted as `check_out_date`.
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
            check_in_date: First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in`.
            check_out_date: Departure date, after `check_in_date`; at most 30 nights. Also accepted as `check_out`.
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
        hl: Optional[str] = None,
        property_name: Optional[str] = None,
        sources: Optional[List[str]] = None,
        source_coverage: Optional[Union[Literal["adaptive", "full"], str]] = None,
    ) -> "ApiResponse[t.SerpPropertyResponse]":
        """google_hotels_property, drop-in.

        Drop-in shape for the standard SERP API google_hotels_property.

        Repointing an existing integration is a base-URL change. `extracted_price` is populated
        where SERP API may omit it, and prices are exact floats rather than rounded integers.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels-property

        Args:
            property_token: Google property token — The standard SERP API name for the same value `/v1/search`
                returns as `token`.
            check_in_date: First night of the stay, `YYYY-MM-DD`.
            check_out_date: Departure date. Must be after `check_in_date`.
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter country for the Google request, the standard SERP API spelling of `market`.
                (default 'us')
            hl: Language for the Google response (e.g. `en`, `fr`, `pt-BR`), the standard SERP API
                language parameter. (default 'en')
            property_name: Optional. Improves official-site detection when the hotel's own row is labelled with its
                brand name.
            sources: Optional seller allowlist. Names are canonicalized, so `Expedia.com` and `Expedia` are
                equivalent. Omit for all Google sellers.
            source_coverage: `full` starts iPhone and desktop fetches in parallel for maximum breadth. `adaptive`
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
            "hl": hl,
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
                bed. Any value 1-8 works. (default 2, 1..8)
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
        a date range for flexible-date comparison. An answer with no priced date is free.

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

    def explore(
        self,
        *,
        origin: str,
        destination_region: Optional[str] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        stops: Optional[int] = None,
        max_price: Optional[int] = None,
        max_duration: Optional[int] = None,
        sort_by: Optional[Union[Literal["price", "duration", "recommended"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Flights Explore destination discovery ('Fly Anywhere').

        Cheapest flight destinations from an origin airport or city ("Fly Anywhere").

        Returns destinations with city, destination airport, origin airport, cheapest round-trip
        dates, price, airline, stops, flight duration, coordinates, thumbnail, currency, and a
        Google Flights link. Optionally scope to a `destination_region` (e.g. `Europe`, `Asia`,
        `Italy`) or filter by `max_price`, `stops`, and `max_duration`. Empty answers are not
        billed.

        Credits: 4 (no destinations and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-explore

        Args:
            origin: Origin IATA airport code (`JFK`, `LHR`, `YUL`) or city name (`New York`, `London`).
            destination_region: Optional destination region or country to explore (e.g. `Europe`, `Asia`, `Italy`).
                Google's region page lists only its top few deals per origin (3 in every page checked),
                so a region answer is short. Omit to explore destinations worldwide.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            hl: Interface language code (e.g. `en`, `fr`, `pt-BR`). (default 'en')
            gl: Market/country code (ISO 3166-1 alpha-2, e.g. `us`). (default 'us')
            stops: Maximum number of stops: `0` (nonstop), `1`, or `2`.
            max_price: Optional maximum fare in `currency`.
            max_duration: Optional maximum outbound flight duration in minutes.
            sort_by: Sort order for returned destinations. (default 'price')
            limit: Maximum destinations to return. (default 20, 1..50)
        """
        body = {
            "origin": origin,
            "destination_region": destination_region,
            "currency": currency,
            "hl": hl,
            "gl": gl,
            "stops": stops,
            "max_price": max_price,
            "max_duration": max_duration,
            "sort_by": sort_by,
            "limit": limit,
        }
        return self._client.request(
            "POST",
            "/v1/serp/google_flights_explore",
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
        ambiguous candidates were found; `matches` remains available for manual review. A
        deployment without Booking support answers HTTP 501, like the rate endpoints. An answer
        with no candidate in `matches` is free.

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

    def hotels(
        self,
        *,
        check_in: str,
        query: Optional[str] = None,
        dest_id: Optional[int] = None,
        dest_type: Optional[Union[Literal["airport", "city", "country", "district", "hotel", "landmark", "region"], str]] = None,
        url: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        language: Optional[str] = None,
        sort: Optional[Union[Literal["bayesian_review_score", "class", "class_and_price", "class_asc", "distance_from_search", "popularity", "price", "price_from_high_to_low", "review_score_and_price", "upsort_bh"], str]] = None,
        stars: Optional[List[str]] = None,
        min_review_score: Optional[Union[Literal[6, 7, 8, 9], int]] = None,
        property_types: Optional[List[str]] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        free_cancellation: Optional[bool] = None,
        no_prepayment: Optional[bool] = None,
        meal_plan: Optional[Union[Literal["all_inclusive", "all_meals", "breakfast", "breakfast_and_dinner", "breakfast_and_lunch", "kitchen"], str]] = None,
        filters: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search a destination for properties and prices.

        The properties Booking.com lists for a place and a stay.

        Each property carries its `hotel_id`, the `pagename` and `country` that
        `POST /v1/ota/booking` and `/v1/ota/booking/rooms` price, the stay
        price (total, per night, before-discount, and taxes where Booking
        states them), review score and count, stars, property type, address,
        coordinates, distance, photo, the matched room and Booking's policy
        flags. Filters and sort orders are Booking's own. Page on with
        `pagination.next_offset`, resending the same body.

        Billed per started 25 properties returned; an empty answer is free.

        Credits: 4 per started 25 properties returned (an empty answer, a place Booking.com
        cannot find and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-hotels

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`. Taken from `url` when it has one.
            query: Destination as a guest would type it: a city, region, district, landmark or airport.
                Booking resolves free text itself; `search_information.destination` says what it chose.
                For an exact place use `dest_id`.
            dest_id: Booking's destination id from `POST /v1/ota/booking/destinations` (negative for most
                cities, e.g. Lisbon is `-2167973`).
            dest_type: The `dest_type` that came with `dest_id`.
            url: A `booking.com/searchresults.html` link. Its destination, dates, guests, filters
                (`nflt`), sort (`order`), currency and language are used unless this request sets them.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..90)
            adults: Adults across all rooms. (default 2, 1..30)
            children_ages: One age (0-17) per child. Booking prices children by age.
            rooms: Rooms requested. (default 1, 1..30)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            language: Booking's site language for names and labels (`en-us`, `en-gb`, `fr`, `de`, `es`, `it`,
                `pt-pt`, `ja`...). (default 'en-us')
            sort: Booking's own sort orders: - `popularity`: Our top picks (Booking's default) -
                `upsort_bh`: Homes and apartments first - `price`: Price, lowest first -
                `price_from_high_to_low`: Price, highest first - `review_score_and_price`: Best reviewed
                and lowest price - `class`: Stars, highest first - `class_asc`: Stars, lowest first -
                `class_and_price`: Stars and price - `distance_from_search`: Distance from the searched
                place - `bayesian_review_score`: Top reviewed (default 'popularity')
            stars: Star classes to keep: any of `1`-`5` and `unrated`.
            min_review_score: Booking's review filter: 6, 7, 8 or 9 and up. Booking also keeps properties with no
                reviews yet (`review_score` null).
            property_types: Booking's property types by name (`Hotels`, `Apartments`, `Hostels`, `Resorts`,
                `Villas`...) or numeric `ht_id`. Booking groups some types with others, so a row's own
                `property_type` can differ.
            price_min: Lowest price per night, in `currency`.
            price_max: Highest price per night, in `currency`.
            free_cancellation: Only properties with a free-cancellation rate. (default false)
            no_prepayment: Only properties that take no prepayment. (default false)
            meal_plan: Keep properties with this meal plan.
            filters: Advanced: Booking's own filter string (the `nflt` parameter of a search link, e.g.
                `hotelfacility=107;di=929`), added to the fields above.
            limit: Properties to return, in Booking's order. Billed per started 25 returned. (default 25,
                1..1000)
            offset: Properties to skip: page on with `pagination.next_offset`. Booking lists about 1,000
                properties per search at most. (default 0, 0..1000)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
        """
        body = {
            "query": query,
            "dest_id": dest_id,
            "dest_type": dest_type,
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "language": language,
            "sort": sort,
            "stars": stars,
            "min_review_score": min_review_score,
            "property_types": property_types,
            "price_min": price_min,
            "price_max": price_max,
            "free_cancellation": free_cancellation,
            "no_prepayment": no_prepayment,
            "meal_plan": meal_plan,
            "filters": filters,
            "limit": limit,
            "offset": offset,
            "country_market": country_market,
        }
        return self._client.request("POST", "/v1/ota/booking/hotels", json=_drop_none(body))

    def calendar(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        start: Optional[str] = None,
        days: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        single_room: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
        price_mode: Optional[Union[Literal["standard", "after_promotions"], str]] = None,
    ) -> "ApiResponse[t.BookingCalendarResponse]":
        """Price calendar — 61 dates per call.

        Booking.com forward horizon — 61 dates per call.

        `price` is Booking.com's displayed average nightly price for the
        requested occupancy, as Booking shows it to a visitor from
        `country_market` (default: the hotel's own country). It follows that
        market's price display. With `country_market: "FR"` (and other
        tax-inclusive European displays) it includes VAT and the local city
        tax for every adult in the party; with `country_market: "US"` city tax
        is left out, and at some properties VAT is too. Prices are rounded to
        whole currency units and carry no tax breakdown.

        By default (`price_mode: "after_promotions"`), every available night is
        re-priced from Booking's own search listing for the hotel, so `price` is
        the lowest payable price after promotions (matching the cheapest rate
        `POST /v1/ota/booking/rooms` returns for that night), with the calendar's
        pre-promotion figure in `standard_price`, the crossed-out price in
        `original_price`, and `on_promotion`, `discount_percent` and
        `deal_badges`. Some discounts show no crossed-out price; they are flagged
        by `on_promotion` with `original_price` null. Up to 62 days per call,
        12 base credits plus 1 credit per night priced from the listing.

        Pass `price_mode: "standard"` for Booking's pre-promotion calendar price
        (12 credits flat, up to 365 days). For full room-level after-promotion
        prices across up to 31 check-in dates in one call, use
        `POST /v1/ota/booking/rooms/calendar` (or `POST /v1/ota/booking/rooms`
        for a single stay).

        For 2+ adults, a night Booking recommends as two rooms is checked against the hotel's
        room grid when `single_room: true`: if a single room seats all adults, that single
        room's after-promotion price is returned (`price_source: "rooms"`); only nights with
        genuinely no single room that fits come back as `no_single_room` with
        `multi_room_price`.

        12 credits base (plus surcharges) when at least one night is priced or flagged
        `no_single_room`; free when the calendar is empty or every day is unpriced. A partial
        calendar (some priced nights) is charged for the nights priced. Sold-out rooms on `POST
        /v1/ota/booking/rooms` stay charged.

        Credits: 12, plus 1 per night priced after promotions (the default `price_mode`, up to
        62 days a call; 30 nights cost about 42). `price_mode: "standard"` is a flat 12 for up
        to 365 days. An empty calendar and failed requests are free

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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            single_room: Only price one room that seats every adult. Booking's calendar answers a party no single
                room fits that night with the cheapest set of rooms, summed (3 adults on a night with
                only Doubles: a 1-adult room plus a 2-adult room). With this on, those nights come back
                unpriced with `availability: no_single_room` and the summed figure in
                `multi_room_price`. Needs `rooms` 1 and `adults` 2 or more. Each smaller party is read
                too, so it adds 6 credits per adult below the party (3 adults: 12 + 12 = 24 credits).
                (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
            price_mode: `after_promotions` (default): each available night is re-priced from Booking's own
                search listing for the hotel, so `price` is the lowest price a guest pays that night
                after promotions (it matches the cheapest rate in `POST /v1/ota/booking/rooms`), with
                the calendar's figure in `standard_price`, Booking's crossed-out price in
                `original_price`, and `on_promotion`, `discount_percent` and `deal_badges`.
                `price_source` says where each night's price came from (`search`, `rooms` when verified
                for `single_room: true`, or `calendar` when the listing could not price it). Up to 62
                days per call; adds 1 credit per night priced from the listing. Pass `standard` for
                Booking's pre-promotion calendar price (12 credits, up to 365 days). (default
                'after_promotions')
        """
        body = {
            "pagename": pagename,
            "country": country,
            "start": start,
            "days": days,
            "currency": currency,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "single_room": single_room,
            "country_market": country_market,
            "price_mode": price_mode,
        }
        return self._client.request("POST", "/v1/ota/booking", json=_drop_none(body))

    def reviews(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        url: Optional[str] = None,
        skip: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[Union[Literal["MOST_RELEVANT", "NEWEST_FIRST", "OLDEST_FIRST", "SCORE_ASC", "SCORE_DESC"], str]] = None,
        text: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews for one property.

        Booking.com guest reviews for one property slug.

        Ratings are 0-10; each review keeps the guest, their country, the room type, the stay
        dates, and the property's reply. `text` filters by keyword server-side. That answer is
        billed like any other: only a reply with nothing in it is free.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-reviews

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`. Taken from `url` when it is given.
            country: Two-letter segment before the slug in that URL. (default 'us')
            url: A Booking.com hotel page link, instead of `pagename` and `country`.
            skip: Reviews to skip before this page. (default 0, 0..)
            limit: Reviews per page (Booking caps at 25). (default 10, 1..25)
            sort: One of Booking's own sort enums: `MOST_RELEVANT`, `NEWEST_FIRST`, `OLDEST_FIRST`,
                `SCORE_DESC` (highest scores first), `SCORE_ASC` (lowest first). (default
                'MOST_RELEVANT')
            text: Keyword filter Booking applies server-side.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "url": url,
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
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
        device: Optional[Union[Literal["desktop", "mobile"], str]] = None,
    ) -> "ApiResponse[t.BookingRoomsResponse]":
        """Room types and rate plans.

        Booking.com room types and rate plans for one stay window.

        Fills the gap left by `/v1/rooms`: Google's entity page frequently carries no room
        detail for the Booking.com row, so this goes to Booking directly.

        Prices come from the property page's room grid (`device: "desktop"`, 12 credits) or
        mobile room cards (`device: "mobile"`, 18 credits), enriched with room size and
        occupancy when Booking.com provides them.

        Each rate plan carries `tax_included` / `taxes_and_fees` from the page
        JSON (amount wins even when the excludes list is empty), `partner_offer`
        for third-party rows, `mobile_rate` when Booking.com explicitly labels a
        mobile-only discount, and a structured `discounts` breakdown. Partner
        `room_id` is set only when the row reliably ties to a parent room;
        otherwise it is null.

        Credits: 12 for `device: "desktop"` (default), 18 for `device: "mobile"` (failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-rooms

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`, e.g. `moxy-boston-downtown` from
                `booking.com/hotel/us/moxy-boston-downtown.html`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
            device: Browser profile for the Booking.com page: `desktop` (default, 12 credits) or `mobile`
                (18 credits, requests the mobile web view to surface `Mobile-only price` discounts where
                offered). (default 'desktop')
        """
        body = {
            "pagename": pagename,
            "country": country,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "country_market": country_market,
            "device": device,
        }
        return self._client.request("POST", "/v1/ota/booking/rooms", json=_drop_none(body))

    def rooms_calendar(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        start: Optional[str] = None,
        days: Optional[int] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        single_room: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.BookingRoomsCalendarResponse]":
        """Room-level after-promotion prices across a date range.

        Room types and after-promotion rate plans across up to 31 check-in dates.

        One call prices the whole range for the `country_market` you ask for. With `nights` 1 and more than
        3 dates, a quick calendar check skips the dates that are sold out, which are not billed. Each date
        returns every room type and rate plan with `price` (after promotions), `original_price`,
        `on_promotion` and `discount_percent`. `tax_included` says whether `price` includes taxes
        and fees, and `free_cancellation` and `non_refundable` give the cancellation terms. `start_date` is
        accepted as an alias of `start`.

        12 credits for the first date fetched plus 5 for each further date fetched (sold-out
        dates skipped by the check are not billed, and a sweep with nothing in it is free).

        Credits: 12 for the first fetched night plus 5 for each further night fetched (up to 31
        dates, so at most 162; 7 dates cost up to 42). Dates the sold-out check skips are not
        billed. An empty sweep and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/booking-rooms-calendar

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`, e.g. `avenir-montmartre` from
                `booking.com/hotel/fr/avenir-montmartre.html`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            start: First check-in date (defaults to today).
            days: Number of consecutive check-in dates to price (1-31). (default 7, 1..31)
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            single_room: Keep only rate plans whose room seats the full party (`fits_occupancy` true when
                occupancy is labelled). Nights where no single room seats all adults come back with
                `availability: no_single_room` and empty `rooms`. (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "start": start,
            "days": days,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "single_room": single_room,
            "country_market": country_market,
        }
        return self._client.request(
            "POST",
            "/v1/ota/booking/rooms/calendar",
            json=_drop_none(body),
        )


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

        Add `city` to disambiguate brands, then store
        `recommended_match.property_id` for
        `POST /v1/ota/expedia`. It is null when only weak or ambiguous candidates
        were found. Expedia ids match Hotels.com's for newer properties only.
        An answer with no candidate in `matches` is free.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Sent with the name to Expedia's search and used to rank same-brand
                hotels in other cities lower.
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
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
        rooms: Optional[bool] = None,
        country_market: Optional[Union[Literal["CA", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.ExpediaRatesResponse]":
        """Rooms, rate plans and headline for one stay window.

        Expedia's own rooms and rate plans.

        Each offer has the upstream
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
            children_ages: One age (0-17) per child.
            market: Expedia point-of-sale, which is how currency is selected - there is no currency field.
                `US` prices in USD on www.expedia.com, `CA` in CAD on www.expedia.ca. The display basis
                differs by market (the US room card leads with the stay total, CA with the nightly
                price), so compare within one market. (default 'US')
            rooms: Return every room type and rate plan. False returns the headline price only. Same credit
                cost. (default true)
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
            "children_ages": children_ages,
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

        Expedia guest reviews for one property.

        Ratings are 0-10 parsed from the upstream score label; the "Verified review" disclaimer
        and "Liked: …" themes ride in `labels`, exactly as Expedia publishes them. Page by
        `start_index += size`.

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

        Add `city` to disambiguate common brands, then store `recommended_match.property_id` for
        headline-price and room calls. It is null when only weak or ambiguous candidates were
        found. An answer with no candidate in `matches` is free.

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
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        country_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.HotelsPriceResponse]":
        """Headline price for one stay window.

        Hotels.com headline price for one stay window.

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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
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
            "children_ages": children_ages,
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

        Hotels.com guest reviews for one property.

        The same reviews Expedia answers, with the Hotels.com point-of-sale. Page by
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
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[t.HotelsRoomsResponse]":
        """Room types and rate plans.

        Hotels.com room types and rate plans for one stay window.

        The same answer as `/v1/ota/hotels` with the room grid included. Each
        rate plan keeps its
        `price` (the card's lead price; on the US and DE points-of-sale the stay
        total including taxes and fees) and adds the labelled `total` and
        `nightly`, a derived `taxes_and_fees`, the payment model and the
        inventory source.

        Heavier than the headline price, so use it on the dates that matter rather than sweeping
        a horizon.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-rooms

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`, or from
                `hotels.com/h38766175.Hotel-Information` (not the legacy `ho…` number).
            check_in: First night of the stay, `YYYY-MM-DD`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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

        No partner credentials are needed. Add `city` to disambiguate common brands, then store
        `recommended_match.property_id` for room and rate-plan calls. It is null when only weak
        or ambiguous candidates were found. An answer with no candidate in `matches` is free.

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
        children_ages: Optional[List[int]] = None,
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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            currency: One of 40 supported. Unlike Hotels.com these ARE comparable — Agoda converts one
                underlying rate. (default 'USD')
            tax_breakdown: Also read Agoda's "per night before taxes" view and return each offer's
                `price_before_taxes` plus the derived stay `taxes_and_fees` (with its own provenance).
                Doubles the upstream request; same credit cost. (default false)
            probe_min_stay: Agoda answers a minimum-stay restriction as "sold out" (measured: Moxy Boston 2026-10-20
                is sold out at 1-4 nights and priced at 7, the minimum Booking and Expedia state). When
                Agoda says sold out, re-ask the same check-in at 2, 3, 4, 5 and 7 nights and report
                `availability: min_stay` with `min_stay_quote` if one prices. False keeps Agoda's flag
                as is. (default true)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "tax_breakdown": tax_breakdown,
            "probe_min_stay": probe_min_stay,
            "country_market": country_market,
        }
        return self._client.request("POST", "/v1/ota/agoda", json=_drop_none(body))

    def reviews(
        self,
        *,
        property_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "rating_high", "rating_low", "helpful"], str]] = None,
        providers: Optional[List[Union[Literal["agoda", "booking"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews: Agoda's own and Booking.com-sourced.

        Agoda guest reviews for one property id, newest first by default.

        Agoda shows Booking.com's reviews next to its own; each row says which in `provider`.
        Agoda pages per provider (a page of 10 holds up to 10 of each); `providers` filters
        after the fetch. Ratings 0-10; the property's reply and its date ride on the row.
        `total` (page 1 only) is Agoda's combined count across providers.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/agoda-reviews

        Args:
            property_id: Numeric id from `POST /v1/ota/agoda/search`, or the `hotel_id` in an Agoda URL.
            page: Page, from 1. (default 1, 1..500)
            page_size: Reviews per page per provider. (default 10, 1..50)
            sort: Agoda's own sort options. (default 'recent')
            providers: Keep only these providers' reviews.
        """
        body = {
            "property_id": property_id,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "providers": providers,
        }
        return self._client.request("POST", "/v1/ota/agoda/reviews", json=_drop_none(body))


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

        `types` picks the kinds of place (hotels by
        default; any of `hotel`, `restaurant`, `attraction`) and every match
        carries its `type` and `geo_id`. Add `city` to rank same-name places
        elsewhere lower, then store `recommended_match.location_id` for
        `/v1/ota/tripadvisor/reviews` (any type) or `POST /v1/ota/tripadvisor`
        (hotels). It is null when only weak or ambiguous candidates were found.
        An answer with no candidate in `matches` is free.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-search

        Args:
            name: Place name as a visitor would search for it (`query` is accepted as an alias).
            city: Strongly recommended. Sent with the name to Tripadvisor's search and used to rank same-
                name places in other cities lower.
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
                bed. Any value 1-8 works. (default 2, 1..8)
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

        **Standard paging**: one upstream page per request. Ratings are 0-5; each review keeps the author, trip type,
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

        Returns name, type, link, street address, coordinates, review count, the **rating
        breakdown** (count per star, from Tripadvisor's own rating filter) and the rating it
        averages to (`rating_basis`), **sub-ratings** (hotels: value, rooms, location,
        cleanliness, service, sleep quality; restaurants: food, service, value, atmosphere;
        averaged over the newest 20 reviews that rated them, see `sub_ratings_basis`) and photos
        (the main photo plus recent review photos).

        Phone, website, email, hours, ranking, awards, price, cuisines, category, amenities,
        description and timezone are empty: Tripadvisor no longer serves them, and `warnings`
        says so. A place with no reviews answers 404.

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
                `hostelworld.com/pwa/hosteldetails.php/88047/...`.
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

    def reviews(
        self,
        *,
        property_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "oldest", "rating_high", "rating_low"], str]] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Hostel guest reviews with sub-ratings and property replies.

        Hostelworld guest reviews for one property id or URL, newest first by default. Ratings
        are on Hostelworld's 0-10 scale, with category sub-ratings (value, safety, location,
        staff, atmosphere, cleanliness, facilities) and the property's `management_reply` when
        present.

        Credits: 2 per page of reviews (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hostelworld-reviews

        Args:
            property_id: Numeric Hostelworld property id (e.g. `282310`) or full Hostelworld property URL (e.g.
                `https://www.hostelworld.com/hostels/p/282310/mad-monkey-nacpan-beach/`).
            page: Page, from 1. (default 1, 1..500)
            page_size: Reviews per page. (default 10, 1..50)
            sort: Hostelworld's own sort options. (default 'recent')
            language: Optional ISO language filter (e.g. `en`, `es`, `de`). Omit to return reviews in all
                languages.
        """
        body = {
            "property_id": property_id,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "language": language,
        }
        return self._client.request("POST", "/v1/ota/hostelworld/reviews", json=_drop_none(body))


class Airbnb:
    """Airbnb: https://scrapercompany.com/airbnb-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def reviews(
        self,
        *,
        listing_id: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "relevant", "rating_high", "rating_low"], str]] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Listing reviews with the host's replies.

        Airbnb listing reviews.

        Ratings 1-5; the host's reply is
        `management_reply`, dated to the month (`YYYY-MM`) because that is all
        Airbnb publishes. Page with `next_page_token` (the next `offset`).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/airbnb-reviews

        Args:
            listing_id: Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or
                `properties[].id` from `/v1/serp/airbnb`.
            offset: Rows to skip; page by `offset += limit` or use `next_page_token`. (default 0, 0..)
            limit: Reviews per page. (default 24, 1..50)
            sort: Airbnb's own review sorts. (default 'recent')
            airbnb_domain: Airbnb domain to ask. (default 'airbnb.com')
        """
        body = {
            "listing_id": listing_id,
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "airbnb_domain": airbnb_domain,
        }
        return self._client.request("POST", "/v1/ota/airbnb/reviews", json=_drop_none(body))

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
        amenities: Optional[Union[str, List[str]]] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbSearchResponse]":
        """Airbnb search, SERP-compatible.

        Search Airbnb with the standard SERP API request names and response hierarchy.

        Use `next_page_token` from the response for the next page. The same engine is also
        available at the standard SERP API GET-style `/api/v1/search?engine=airbnb`.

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
            amenities: Comma-separated or list of Airbnb amenity keys, such as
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
                the default currency. `airbnb.ca`, `airbnb.com` and `airbnb.co.uk` all work. (default
                'airbnb.com')
            months: Calendar months to return, starting at `start_month` (default 3). (default 3, 1..12)
            start_month: First month, 1-12. Defaults to the current month.
            start_year: Year of `start_month`. Defaults to the current year.
            price_nights: `none`: availability only (one upstream request). `sample`: quote `max_price_quotes`
                check-in dates spread evenly over the valid ones (default 12). `all`: quote every valid
                check-in date in order, up to `max_price_quotes` (default and maximum 92). Each quote is
                one credit. (default 'sample')
            include_listing: Add title, property type, rating, capacity and coordinates. No extra credits. (default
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
                the default currency. `airbnb.ca`, `airbnb.com` and `airbnb.co.uk` all work. (default
                'airbnb.com')
            price_nights: ScraperCompany addition. Default `none` returns exactly the standard SERP API fields at
                the base cost. `none`: availability only (one upstream request). `sample`: quote
                `max_price_quotes` check-in dates spread evenly over the valid ones (default 12). `all`:
                quote every valid check-in date in order, up to `max_price_quotes` (default and maximum
                92). Each quote is one credit. (default 'none')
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
        children_ages: Optional[List[int]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[t.VrboSearchResponse]":
        """Vacation-rental listings with stay prices.

        Search Vrbo by destination and dates.

        Returns Vrbo's recommended listings with the numeric `property_id` that
        `POST /v1/ota/vrbo` quotes, the listing id and URL, and Vrbo's own nightly
        and stay prices. Page past the first 50 with `offset` (`limit=50,
        offset=50` is page two).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-search

        Args:
            destination: Place as a guest would type it, e.g. `South Lake Tahoe, California`. Vrbo resolves it to
                a region.
            check_in: First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in_date`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins. Also accepted
                as `check_out_date`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            children_ages: One age (0-17) per child.
            limit: Maximum listings to return, in Vrbo's recommended order. (default 20, 1..50)
            offset: Listings to skip, for paging past the first 50: `limit=50, offset=50` is the second
                page. Each page is its own request. (default 0, 0..1000)
            market: Vrbo / Expedia Group vacation-rental point-of-sale: `US` (vrbo.com, USD), `AU`
                (stayz.com.au, AUD), `FR` (abritel.fr, EUR), `DE` (fewo-direkt.de, EUR), `NZ`
                (bookabach.co.nz, NZD). (default 'US')
        """
        body = {
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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
        url: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.VrboQuoteResponse]":
        """Stay quote for one vacation rental.

        A Vrbo stay quote: nightly and total price, fees and payment model.

        The total is Vrbo's own figure and `fees_included` repeats its "All fees
        included" label; Vrbo does not itemise cleaning and service fees and
        taxes there, so they are not invented here. A stay Vrbo
        will not sell as asked (minimum stay, dates taken) returns
        `available: false` with Vrbo's reason, billed like any other answer.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-quote

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            property_id: Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not
                the id in the Vrbo URL.
            listing_id: The listing id in a Vrbo / regional brand URL, e.g. `20218736ha`, `9210340`,
                `11952963a`. Resolved to `property_id` with one page load.
            url: A Vrbo, Stayz (`stayz.com.au`), Abritel (`abritel.fr`), FeWo-direkt (`fewo-direkt.de`)
                or Bookabach (`bookabach.co.nz`) listing URL. Infers `market` when not explicitly set.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            children_ages: One age (0-17) per child.
            market: Vrbo / regional point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when
                omitted. (default 'US')
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Per-date availability and stay rules for one rental.

        Vrbo's own calendar for one listing: 12 months by default (up to 24).

        Each date says whether it is `available`, whether a stay may start
        (`checkin_allowed`) or end (`checkout_allowed`) on it with Vrbo's reason
        when not (`checkin_rule`: `not_available`, `min_prior_notification`,
        `changeover_exclusion`, ...), and the minimum and maximum stay starting
        that day. An unavailable date is only that: Vrbo does not say whether a
        guest booked it or the owner blocked it.

        `include_prices=true` adds the date picker's nightly figure per date,
        labelled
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
            listing_id: The listing id in a Vrbo / regional brand URL, e.g. `20218736ha` or `9210340`. Resolved
                to `property_id` with one page load.
            url: A Vrbo, Stayz, Abritel, FeWo-direkt or Bookabach listing URL, e.g.
                `https://www.vrbo.com/20218736ha` or `https://www.stayz.com.au/holiday-rental/p9210340`.
                Its listing id and market are resolved automatically.
            start_date: First date of the calendar (default today). Not in the past.
            months: Months of dates from `start_date` (default 12, at most 24: Vrbo's calendar reaches about
                730 days ahead). More than 12 months costs more credits. (default 12, 1..24)
            include_prices: Add Vrbo's date-picker nightly price to each date. These are indicative, not quotes:
                they do not match the stay price `POST /v1/ota/vrbo` returns. Costs more credits.
                (default false)
            market: Vrbo / regional point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when
                omitted. (default 'US')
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

    def reviews(
        self,
        *,
        property_id: Optional[str] = None,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
        size: Optional[int] = None,
        start_index: Optional[int] = None,
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews with the owner's replies.

        Vrbo guest reviews. Ratings 0-10; each owner reply is dated. Page by
        `start_index += size`.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-reviews

        Args:
            property_id: Numeric id from `POST /v1/ota/vrbo/search`.
            listing_id: The listing id in a Vrbo / regional URL, e.g. `20218736ha` or `9210340`.
            url: A Vrbo, Stayz, Abritel, FeWo-direkt or Bookabach listing URL.
            size: Reviews per page. (default 10, 1..25)
            start_index: Row to start from; page by `start_index += size`. (default 0, 0..)
            market: Point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when omitted. (default
                'US')
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "url": url,
            "size": size,
            "start_index": start_index,
            "market": market,
        }
        return self._client.request("POST", "/v1/ota/vrbo/reviews", json=_drop_none(body))


class Official:
    """Official hotel sites (direct rates): https://scrapercompany.com/hotel-direct-rates-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rates(
        self,
        *,
        url: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        children: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        qualified_rates: Optional[List[Union[Literal["aaa", "senior", "government"], str]]] = None,
        promo_code: Optional[str] = None,
    ) -> "ApiResponse[t.OfficialResponse]":
        """Rates from the hotel's own booking engine.

        Rates from the hotel's own booking engine.

        The hotel website is resolved to its booking page, then the booking
        engine is detected automatically: over 50 are supported, with more added
        regularly. The caller never chooses a vendor.
        ``property_id`` is the rental or property key when ``property_ref`` ends
        in one: the part after the last slash. Other engines leave it null.
        ``property_ref`` itself is unchanged.
        Every rate carries `access_type` and the loyalty fields
        (`loyalty_program`, `points`, `cash_component`,
        `member_discount_vs_public`); the response's `loyalty` object summarises
        public vs member vs points for the property. Chain rates also carry the
        brand's own `rate_code`, a normalised `rate_category` (`bar`, `rack`,
        `advance_purchase`, `member`, `points`, `package`, `promo`,
        `qualified`, `unknown`) with its `rate_category_source`, and
        `refundable` / `meal_plan` where the brand states them; every other
        engine is labelled from its rate names.

        Credits: 4, or 19 for the few hotel sites that need more work to read;
        `x-credits-charged` shows what a call cost. Failed requests are free.

        Reference: https://scrapercompany.com/docs/reference/official

        Args:
            url: The hotel's public homepage or property page. The API finds its booking link and detects
                the booking engine automatically; a direct booking URL is also accepted.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            children: Children besides `adults`, ages in `children_ages`; 422 if the hotel cannot price
                children. (default 0, 0..6)
            children_ages: One age (0-17) per child.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            qualified_rates: Also shop these eligibility-restricted rates where the hotel's engine offers them
                (Hilton, Marriott, Radisson): `aaa`, `senior`, `government`. They come back with
                `access_type: "qualified"` and `rate_category: "qualified"`, never count as the public
                price, and add 1 credit per type the engine searched. `qualified_rates` in the response
                says which were searched.
            promo_code: Promotional or voucher code for special rates, where the hotel's booking engine takes
                one. A code in the booking link you send is used too; this field wins when both are
                given. Letters, digits, `_` and `-` only (anything else is a 422). Rates a code unlocks
                come back with `access_type: "promo"` and never replace `cheapest_rate`. Without a code
                you get public rates only.
        """
        body = {
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "children": children,
            "children_ages": children_ages,
            "currency": currency,
            "qualified_rates": qualified_rates,
            "promo_code": promo_code,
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
        children_ages: Optional[List[int]] = None,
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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            booking_pagename: Booking slug. Omit to skip Booking entirely.
            booking_country: Two-letter segment before the slug in the Booking URL. (default 'us')
            hotels_property_id: Hotels.com numeric id from `POST /v1/ota/hotels/search`. Omit to skip Hotels.com.
            hotels_market: Hotels.com point-of-sale; also picks its currency. (default 'US')
            agoda_property_id: Agoda numeric id from `POST /v1/ota/agoda/search`. Omit to skip Agoda.
            expedia_property_id: Expedia numeric id from `POST /v1/ota/expedia/search`. Omit to skip Expedia.
            expedia_market: Expedia point-of-sale; also picks its currency. (default 'US')
            agoda_probe_min_stay: Re-ask a sold-out Agoda stay at 2..7 nights to tell a minimum-stay restriction from a
                sell-out (Agoda reports both as sold out). Up to six extra Agoda calls per sold-out row,
                so off by default here; `POST /v1/ota/agoda` probes by default. (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour. In a comparison it applies to Booking and
                Agoda, and becomes `hotels_market`/`expedia_market` when those are not given and the
                source sells that point-of-sale.
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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
            callback_url: Optional public HTTPS endpoint. A signed `job.completed` event is POSTed after the batch
                finishes. Verify `x-scrapercompany-signature` with the enabled HTTPS webhook secret for
                this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`. A submission is rejected
                with 503 when callback signing is not enabled.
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


class Amadeus:
    """Amadeus compatibility: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def flight_offers(
        self,
        *,
        originLocationCode: str,
        destinationLocationCode: str,
        departureDate: str,
        returnDate: Optional[str] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        travelClass: Optional[Union[Literal["ECONOMY", "PREMIUM_ECONOMY", "BUSINESS", "FIRST"], str]] = None,
        nonStop: Optional[bool] = None,
        includedAirlineCodes: Optional[List[str]] = None,
        excludedAirlineCodes: Optional[List[str]] = None,
        maxPrice: Optional[float] = None,
        currencyCode: Optional[str] = None,
        max: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amadeus-compatible Flight Offers Search (v2/shopping/flight-offers).

        Drop-in replacement for retired Amadeus Self-Service Flight Offers Search (`GET
        /v2/shopping/flight-offers`).

        Accepts Amadeus parameter names (`originLocationCode`, `destinationLocationCode`,
        `departureDate`, `returnDate`, `adults`, `children`, `infants`, `travelClass`,
        `nonStop`, `includedAirlineCodes`, `excludedAirlineCodes`, `maxPrice`,
        `currencyCode`, `max`) and returns Amadeus-shaped `flight-offer` JSON with
        `itineraries[].segments[]`, ISO-8601 durations, string prices, and
        `dictionaries.carriers`.

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amadeus-flight-offers

        Args:
            originLocationCode: 3-letter IATA origin airport code (e.g. `JFK`).
            destinationLocationCode: 3-letter IATA destination airport code (e.g. `LAX`).
            departureDate: Outbound departure date (`YYYY-MM-DD`).
            returnDate: Optional return date (`YYYY-MM-DD`). Omit for one-way.
            adults: Number of adult passengers (1-9). (default 1, 1..9)
            children: Number of child passengers (0-9). (default 0, 0..9)
            infants: Number of infant passengers (0-9). (default 0, 0..9)
            travelClass: Cabin class. (default 'ECONOMY')
            nonStop: When true, return only nonstop flights. (default false)
            includedAirlineCodes: Optional list of 2-letter IATA airline codes to include.
            excludedAirlineCodes: Optional list of 2-letter IATA airline codes to exclude.
            maxPrice: Optional maximum total price filter.
            currencyCode: 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
            max: Maximum flight offers to return (1-250). (default 50, 1..250)
        """
        body = {
            "originLocationCode": originLocationCode,
            "destinationLocationCode": destinationLocationCode,
            "departureDate": departureDate,
            "returnDate": returnDate,
            "adults": adults,
            "children": children,
            "infants": infants,
            "travelClass": travelClass,
            "nonStop": nonStop,
            "includedAirlineCodes": includedAirlineCodes,
            "excludedAirlineCodes": excludedAirlineCodes,
            "maxPrice": maxPrice,
            "currencyCode": currencyCode,
            "max": max,
        }
        return self._client.request("POST", "/v1/amadeus/flight_offers", json=_drop_none(body))

    def cheapest_dates(
        self,
        *,
        origin: str,
        destination: str,
        departureDate: str,
        oneWay: Optional[bool] = None,
        duration: Optional[int] = None,
        dateWindowDays: Optional[int] = None,
        maxPrice: Optional[float] = None,
        currencyCode: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amadeus-compatible Flight Cheapest Date Search (v1/shopping/flight-dates).

        Drop-in replacement for retired Amadeus Self-Service Flight Cheapest Date Search (`GET
        /v1/shopping/flight-dates`).

        Scans departure dates around `departureDate` and returns Amadeus-shaped
        `flight-date` objects sorted cheapest-first.

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amadeus-cheapest-dates

        Args:
            origin: 3-letter IATA origin airport code.
            destination: 3-letter IATA destination airport code.
            departureDate: Center departure date (`YYYY-MM-DD`).
            oneWay: When true, scan one-way fares. (default false)
            duration: Sets the return date: `departureDate` plus this many days. Every scanned departure keeps
                that return date, so trip length varies; read `returnDate` (ignored when `oneWay` is
                true). (default 5)
            dateWindowDays: Number of departure days to scan around `departureDate` (3-60). (default 14, 3..60)
            maxPrice: Optional maximum price filter.
            currencyCode: 3-letter ISO currency code. (default 'USD')
        """
        body = {
            "origin": origin,
            "destination": destination,
            "departureDate": departureDate,
            "oneWay": oneWay,
            "duration": duration,
            "dateWindowDays": dateWindowDays,
            "maxPrice": maxPrice,
            "currencyCode": currencyCode,
        }
        return self._client.request("POST", "/v1/amadeus/cheapest_dates", json=_drop_none(body))

    def price_metrics(
        self,
        *,
        originIataCode: str,
        destinationIataCode: str,
        departureDate: str,
        currencyCode: Optional[str] = None,
        returnDate: Optional[str] = None,
        oneWay: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amadeus-compatible Flight Price Analysis (v1/analytics/itinerary-price-metrics).

        Drop-in replacement for retired Amadeus Self-Service Flight Price Analysis (`GET
        /v1/analytics/itinerary-price-metrics`).

        Returns MINIMUM, FIRST, MEDIUM, THIRD, and MAXIMUM price quartiles from live itineraries
        plus Google Flights price insights (`low`/`typical`/`high`).

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amadeus-price-metrics

        Args:
            originIataCode: 3-letter IATA origin airport code.
            destinationIataCode: 3-letter IATA destination airport code.
            departureDate: Departure date (`YYYY-MM-DD`).
            currencyCode: 3-letter ISO currency code. (default 'USD')
            returnDate: Return date (`YYYY-MM-DD`) to analyze round-trip prices. Needed when `oneWay` is false.
            oneWay: True for one-way prices, false for round-trip prices (send `returnDate` too). Defaults
                to one-way unless `returnDate` is given.
        """
        body = {
            "originIataCode": originIataCode,
            "destinationIataCode": destinationIataCode,
            "departureDate": departureDate,
            "currencyCode": currencyCode,
            "returnDate": returnDate,
            "oneWay": oneWay,
        }
        return self._client.request("POST", "/v1/amadeus/price_metrics", json=_drop_none(body))


class Attractions:
    """Attractions: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def calendar(
        self,
        *,
        park: Optional[str] = None,
        url: Optional[str] = None,
        start_date: Optional[str] = None,
        days: Optional[int] = None,
        include_capacity: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Ticket price and status for every visit date at a park.

        A theme park's day tickets for every visit date in a range.

        Name the park by `park` id (from GET /v1/attractions/parks) or by its website `url`.
        Each date has a `status` (`open`, `closed`, `sold_out`, or `unavailable` when the park's
        shop lists nothing for it), the headline `price` (the cheapest adult or one-price day
        ticket; free tickets never count), `availability` where the park shows it, and every
        ticket with `price`, `price_before_tax`, `tax` and `list_price` (the gate or
        undiscounted price). `summary.cheapest_dates` lists the lowest priced open dates. Prices
        are in the park's own currency.

        With `include_capacity`, each date also carries `capacity`: the park's
        daily capacity (`total`), tickets sold (`sold`), `remaining` and
        `percent_available`, each only where the park's shop states it (null
        otherwise, and the whole object null for parks that show none).

        Credits: 4 per started 31 days, plus 2 per started 31 days with include_capacity (a
        calendar with no priced date, an unknown park and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/attractions-calendar

        Args:
            park: Park id from GET /v1/attractions/parks, e.g. `dollywood` or `alton-towers`.
            url: The park's website or ticket-shop URL, instead of `park`. Parks sharing one site are
                told apart by path (`https://www.sixflags.com/knotts`).
            start_date: First visit date, `YYYY-MM-DD`; defaults to today where the park is.
            days: Visit dates to return from start_date, 1 to 92. Each started 31 days is billed
                separately. (default 31, 1..92)
            include_capacity: Also return each date's capacity numbers (daily capacity, tickets sold, remaining,
                percent available) where the park's shop states them. Only for parks whose `capacity` is
                true in GET /v1/attractions/parks (others answer 422, free). Adds 2 credits per started
                31 days. (default false)
        """
        body = {
            "park": park,
            "url": url,
            "start_date": start_date,
            "days": days,
            "include_capacity": include_capacity,
        }
        return self._client.request("POST", "/v1/attractions/calendar", json=_drop_none(body))

    def attraction_parks(self) -> "ApiResponse[Dict[str, Any]]":
        """The theme parks the calendar covers.

        Every park /v1/attractions/calendar serves: its `id` (pass it as
        `park`), name, operator, country, time zone, currency and website.
        Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/attraction-parks
        """
        return self._client.request("GET", "/v1/attractions/parks")


class Aviation:
    """Aviation: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def registration(
        self,
        *,
        n_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """FAA aircraft registration by N-number.

        Current FAA registration: owner, make/model, serial, engine, airworthiness and
        certificate dates.

        Read live. Only when the FAA registry blocks us or cannot be reached is
        the record answered from the FAA's daily releasable database, marked
        `data_source`, `data_as_of`, `partial` and `unavailable_fields`.

        Credits: 2 (a number with no current registration and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-registration

        Args:
            n_number: US registration number, e.g. N172SP (the N is optional in the source's own form but
                required here).
        """
        body = {
            "n_number": n_number,
        }
        return self._client.request("POST", "/v1/aircraft/registration", json=_drop_none(body))

    def documents(
        self,
        *,
        n_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """FAA recent aircraft document-index receipts.

        FAA document-index receipts for one N-number, last 180 days.

        Each row carries collateral, document type, party (when the public page publishes it)
        and receipt date. This is not a title opinion and not a complete chain: the FAA
        publishes only the last 180 days here.

        Credits: 2 (an empty window and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-documents

        Args:
            n_number: US registration number, e.g. N172SP (the N is optional in the source's own form but
                required here).
        """
        body = {
            "n_number": n_number,
        }
        return self._client.request("POST", "/v1/aircraft/documents", json=_drop_none(body))

    def records(
        self,
        *,
        n_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """FAA registration plus recent document-index receipts.

        Current registration and last-180-day FAA document receipts in one call. The
        registration is complete; the document window is not a full title chain.

        Credits: 4 (a number with no current registration and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-records

        Args:
            n_number: US registration number, e.g. N172SP (the N is optional in the source's own form but
                required here).
        """
        body = {
            "n_number": n_number,
        }
        return self._client.request("POST", "/v1/aircraft/records", json=_drop_none(body))

    def search(
        self,
        *,
        dataset: Optional[Union[Literal["registered", "deregistered", "reserved", "dealers", "documents", "models", "engines"], str]] = None,
        n_number: Optional[str] = None,
        serial_number: Optional[str] = None,
        mode_s_hex: Optional[str] = None,
        name: Optional[str] = None,
        manufacturer: Optional[str] = None,
        model: Optional[str] = None,
        mfr_mdl_code: Optional[str] = None,
        engine_manufacturer: Optional[str] = None,
        eng_mfr_mdl: Optional[str] = None,
        state: Optional[str] = None,
        city: Optional[str] = None,
        zip: Optional[str] = None,
        country: Optional[str] = None,
        export_country: Optional[str] = None,
        type_aircraft: Optional[Union[Literal["Glider", "Balloon", "Blimp/Dirigible", "Fixed Wing Single-Engine", "Fixed Wing Multi-Engine", "Rotorcraft", "Weight-Shift-Control", "Powered Parachute", "Gyroplane", "Hybrid Lift", "Other"], str]] = None,
        type_engine: Optional[Union[Literal["None", "Reciprocating", "Turbo-prop", "Turbo-shaft", "Turbo-jet", "Turbo-fan", "Ramjet", "2 Cycle", "4 Cycle", "Unknown", "Electric", "Rotary"], str]] = None,
        type_registrant: Optional[Union[Literal["Individual", "Partnership", "Corporation", "Co-Owned", "Government", "LLC", "Non-Citizen Corporation", "Non-Citizen Co-Owned"], str]] = None,
        status_code: Optional[str] = None,
        reservation_type: Optional[str] = None,
        certificate_number: Optional[str] = None,
        expired: Optional[bool] = None,
        collateral: Optional[str] = None,
        document_type: Optional[str] = None,
        document_id: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        seats_from: Optional[int] = None,
        seats_to: Optional[int] = None,
        engines_from: Optional[int] = None,
        engines_to: Optional[int] = None,
        horsepower_from: Optional[int] = None,
        horsepower_to: Optional[int] = None,
        thrust_from: Optional[int] = None,
        thrust_to: Optional[int] = None,
        expiration_from: Optional[str] = None,
        expiration_to: Optional[str] = None,
        certificate_issue_from: Optional[str] = None,
        certificate_issue_to: Optional[str] = None,
        cancel_from: Optional[str] = None,
        cancel_to: Optional[str] = None,
        reserved_from: Optional[str] = None,
        reserved_to: Optional[str] = None,
        received_from: Optional[str] = None,
        received_to: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search the FAA aircraft registry.

        Search every US-registered aircraft (or the deregistered, reserved, dealer,
        document-index, aircraft-model or engine-model tables) by N-number, owner name,
        manufacturer, model, state, city, ZIP, year, type, seats, horsepower, status and dates.
        Up to 100 records a page, with the total. 2 credits a page; a page with no records is
        free.

        From the FAA's daily releasable database: as fresh as the FAA's last working-day file
        (``data_as_of``). Owners the FAA withholds are blank. For one aircraft's live record use
        ``/v1/aircraft/registration``.

        Credits: 2 a page (a page with no records and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-search

        Args:
            dataset: registered (current registrations), deregistered, reserved (N-numbers), dealers,
                documents (FAA document index), models (aircraft model reference) or engines (engine
                model reference). (default 'registered')
            n_number: Tail number, e.g. N172SP (the N is optional).
            serial_number: Manufacturer serial number, exact.
            mode_s_hex: Mode S code, hex (ICAO 24-bit address).
            name: Owner, registrant, dealer or document party: names starting with this. Individuals are
                LAST FIRST.
            manufacturer: Aircraft manufacturer, starting with this.
            model: Aircraft model, starting with this.
            mfr_mdl_code: FAA aircraft model code.
            engine_manufacturer: Engine manufacturer, starting with this.
            eng_mfr_mdl: FAA engine model code (engines dataset).
            state: Two-letter state.
            city: Owner's or dealer's city, exact (e.g. AUSTIN).
            zip: Five-digit ZIP code.
            country: FAA country code, e.g. US.
            export_country: Deregistered: country exported to.
            type_aircraft: Aircraft type, as the FAA labels it.
            type_engine: Engine type, as the FAA labels it.
            type_registrant: Who the aircraft is registered to.
            status_code: FAA status code, e.g. V (valid).
            reservation_type: Reserved: FAA reservation type, e.g. AA.
            certificate_number: Dealers: certificate number.
            expired: Dealers: only expired (true) or current (false).
            collateral: Documents: collateral as the FAA writes it.
            document_type: Documents: BOS, S/A, REL, ...
            document_id: Documents: FAA document id, exact.
            year_from: Year manufactured, from.
            year_to: Year manufactured, up to.
            seats_from: Seats, from.
            seats_to: Seats, up to.
            engines_from: Number of engines, from.
            engines_to: Number of engines, up to.
            horsepower_from: Engine horsepower, from.
            horsepower_to: Engine horsepower, up to.
            thrust_from: Engine thrust in pounds, from.
            thrust_to: Engine thrust in pounds, up to.
            expiration_from: YYYY-MM-DD
            expiration_to: Registration expiration date, up to (YYYY-MM-DD).
            certificate_issue_from: Certificate issue date, from (YYYY-MM-DD).
            certificate_issue_to: Certificate issue date, up to (YYYY-MM-DD).
            cancel_from: Deregistered: cancel date, from.
            cancel_to: Deregistered: cancel date, up to (YYYY-MM-DD).
            reserved_from: Reserved: date reserved, from (YYYY-MM-DD).
            reserved_to: Reserved: date reserved, up to (YYYY-MM-DD).
            received_from: Documents: received date, from.
            received_to: Documents: received date, up to (YYYY-MM-DD).
            limit: Records per page (up to 100). (default 50, 1..100)
            page: Page number, from 1. (default 1, 1..10000)
        """
        body = {
            "dataset": dataset,
            "n_number": n_number,
            "serial_number": serial_number,
            "mode_s_hex": mode_s_hex,
            "name": name,
            "manufacturer": manufacturer,
            "model": model,
            "mfr_mdl_code": mfr_mdl_code,
            "engine_manufacturer": engine_manufacturer,
            "eng_mfr_mdl": eng_mfr_mdl,
            "state": state,
            "city": city,
            "zip": zip,
            "country": country,
            "export_country": export_country,
            "type_aircraft": type_aircraft,
            "type_engine": type_engine,
            "type_registrant": type_registrant,
            "status_code": status_code,
            "reservation_type": reservation_type,
            "certificate_number": certificate_number,
            "expired": expired,
            "collateral": collateral,
            "document_type": document_type,
            "document_id": document_id,
            "year_from": year_from,
            "year_to": year_to,
            "seats_from": seats_from,
            "seats_to": seats_to,
            "engines_from": engines_from,
            "engines_to": engines_to,
            "horsepower_from": horsepower_from,
            "horsepower_to": horsepower_to,
            "thrust_from": thrust_from,
            "thrust_to": thrust_to,
            "expiration_from": expiration_from,
            "expiration_to": expiration_to,
            "certificate_issue_from": certificate_issue_from,
            "certificate_issue_to": certificate_issue_to,
            "cancel_from": cancel_from,
            "cancel_to": cancel_to,
            "reserved_from": reserved_from,
            "reserved_to": reserved_to,
            "received_from": received_from,
            "received_to": received_to,
            "limit": limit,
            "page": page,
        }
        return self._client.request("POST", "/v1/aircraft/search", json=_drop_none(body))


class CarRental:
    """Car rental: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def discovercars_cars(
        self,
        *,
        pickup: str,
        dropoff: str,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
        location: Optional[str] = None,
        place_id: Optional[int] = None,
        driver_age: Optional[int] = None,
        residence_country: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DiscoverCars: every supplier's offer for one rental.

        Car-rental offers from every supplier DiscoverCars sells at a place.

        One pick-up place (`location` text such as `LAX`, or `place_id`) and a
        rental window. Each offer has the supplier, car, ACRISS code, class, the
        rental `total` as DiscoverCars lists it in `currency`, free cancellation,
        payment type, mileage, fuel policy, deposit and the supplier's rating;
        `cheapest_by_class` gives the lowest total per car class. Offers come
        cheapest first; `limit` caps how many are returned.

        Credits: 10 per search (no offers, an unknown place and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/discovercars-cars

        Args:
            pickup: Pick-up date and local time, `YYYY-MM-DDTHH:MM`.
            dropoff: Drop-off date and local time, `YYYY-MM-DDTHH:MM`; same place as pick-up.
            currency: Currency of every price. (default 'USD')
            limit: Offers to return, cheapest first. (default 100, 1..1000)
            location: Airport code, airport or city name, looked up with DiscoverCars' own search box. A
                numeric DiscoverCars `place_id` (e.g. `1729` or `"1729"`) is also accepted and treated
                as `place_id`. Ignored with `place_id`.
            place_id: DiscoverCars place id (LAX is 4798): `place_id` of a result from `POST
                /v1/cars/discovercars/locations`.
            driver_age: Driver's age. (default 35, 18..99)
            residence_country: Driver's country of residence (ISO code); some suppliers price by it. (default 'US')
        """
        body = {
            "pickup": pickup,
            "dropoff": dropoff,
            "currency": currency,
            "limit": limit,
            "location": location,
            "place_id": place_id,
            "driver_age": driver_age,
            "residence_country": residence_country,
        }
        return self._client.request("POST", "/v1/cars/discovercars", json=_drop_none(body))

    def sixt_cars(
        self,
        *,
        pickup: str,
        dropoff: str,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
        location: Optional[str] = None,
        branch_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Sixt: every offer at one branch for one rental.

        Car-rental offers from Sixt's own fleet at one branch.

        One branch (`location` text such as `LAX`, or `branch_id` like
        `BRANCH:40352`) and a rental window. Each offer has the car, ACRISS
        code, class, the rental `total` (gross, as sixt.com shows it) with
        `total_net` and `total_tax`, the gross price per day, seats, bags and
        mileage. A pick-up too soon or outside what the branch sells is a 422; an
        unknown branch a 404.

        Credits: 4 per search (no offers, an unknown branch and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sixt-cars

        Args:
            pickup: Pick-up date and local time, `YYYY-MM-DDTHH:MM`.
            dropoff: Drop-off date and local time, `YYYY-MM-DDTHH:MM`; same place as pick-up.
            currency: Currency of every price. (default 'USD')
            limit: Offers to return, cheapest first. (default 100, 1..1000)
            location: Airport code, city or address, looked up with Sixt's own search box. Ignored with
                branch_id.
            branch_id: Sixt branch id (`BRANCH:40352` is Los Angeles airport): `branch_id` of a result from
                `POST /v1/cars/sixt/locations`.
        """
        body = {
            "pickup": pickup,
            "dropoff": dropoff,
            "currency": currency,
            "limit": limit,
            "location": location,
            "branch_id": branch_id,
        }
        return self._client.request("POST", "/v1/cars/sixt", json=_drop_none(body))

    def discovercars_locations(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DiscoverCars: find place ids by name.

        Places DiscoverCars rents from for a text: airports, cities,
        stations and downtown offices, best match first, with the `place_id`
        `POST /v1/cars/discovercars` takes. A city also has an "all locations"
        place. No match is an empty list and is not charged.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/discovercars-locations

        Args:
            query: Airport code, airport, city, station or address, as typed into the site's own search
                box.
            limit: Most results returned. (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request(
            "POST",
            "/v1/cars/discovercars/locations",
            json=_drop_none(body),
        )

    def sixt_locations(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Sixt: find branch ids by name.

        Sixt branches for a text, best match first, with the `branch_id`
        `POST /v1/cars/sixt` takes, the branch type (airport, train_station,
        downtown), address and coordinates. A city lists all its branches
        (`total` counts them). No branch is an empty list and is not charged.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sixt-locations

        Args:
            query: Airport code, airport, city, station or address, as typed into the site's own search
                box.
            limit: Most results returned. (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/cars/sixt/locations", json=_drop_none(body))


class Cruisemapper:
    """Cruises: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def cruises(
        self,
        *,
        region: Optional[Union[str, int]] = None,
        cruise_type: Optional[Union[str, int]] = None,
        departure_port: Optional[Union[str, int]] = None,
        port_of_call: Optional[Union[str, int]] = None,
        ship: Optional[Union[str, int]] = None,
        line: Optional[Union[str, int]] = None,
        nights: Optional[Union[Literal["any", "1-2", "3-5", "6-10", "11-14", "15+"], str]] = None,
        month: Optional[str] = None,
        max_price_usd: Optional[int] = None,
        page: Optional[int] = None,
        include_itinerary: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Cruise search by region, port, ship, line, length and month.

        One page (15) of scheduled cruises, earliest departure first.

        Each cruise carries its id, departure date, ship, cruise line, nights, departure and
        arrival port, round-trip flag and lowest listed price per person in USD. Filter by
        destination region, cruise theme, departure port, port of call, ship, line, length,
        month and maximum price; ports, ships and lines can be given by name, CruiseMapper URL
        or id. With include_itinerary each cruise also gets its day-by-day ports with arrival
        and departure times and the route distance. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-cruises

        Args:
            region: Destination region, by name or id, e.g. 'Bahamas - Caribbean - Bermuda' (8), 'Alaska'
                (22), 'Mediterranean - Black Sea' (4), 'Europe Rivers' (14). A unique part of the name
                is enough ('caribbean').
            cruise_type: Cruise theme, by name or id, e.g. 'Christmas', 'New Year', 'Transatlantic', 'Panama
                Canal', 'Reposition Spring', 'Mini', 'World'.
            departure_port: Port the cruise leaves from: a port name ('Miami'), a CruiseMapper port URL or a port
                id.
            port_of_call: A port the cruise visits: name, CruiseMapper port URL or port id.
            ship: Ship name ('Wonder Of The Seas'), CruiseMapper ship URL or ship id.
            line: Cruise line name ('Royal Caribbean'), CruiseMapper cruise-line URL or line id.
            nights: Cruise length in nights. (default 'any')
            month: YYYY-MM. Lists cruises departing on or after the first day of this month (results are
                sorted by departure date, so the first pages hold this month). Default: from today.
            max_price_usd: Highest price per person in USD (up to 10000). Cruises with no listed price are still
                included, with price_usd null.
            page: Result page, 15 cruises per page. (default 1, 1..10000)
            include_itinerary: Also return each cruise's day-by-day itinerary (ports, dates, arrival and departure
                times), route distance in nautical miles and theme. (default false)
        """
        body = {
            "region": region,
            "cruise_type": cruise_type,
            "departure_port": departure_port,
            "port_of_call": port_of_call,
            "ship": ship,
            "line": line,
            "nights": nights,
            "month": month,
            "max_price_usd": max_price_usd,
            "page": page,
            "include_itinerary": include_itinerary,
        }
        return self._client.request("POST", "/v1/cruisemapper/cruises", json=_drop_none(body))

    def ship(
        self,
        *,
        ship: Union[str, int],
    ) -> "ApiResponse[Dict[str, Any]]":
        """One cruise ship: specs, live position and cruises.

        One cruise ship by name, CruiseMapper URL or id.

        Returns IMO and MMSI, cruise line, photo, specifications (year built, flag, builder,
        class, tonnage, length, beam, speed, passengers, crew, decks, cabins, sister ships,
        owner, operator), the latest reported position with speed, course and destination, the
        current itinerary and every listed cruise with date, length, departure port and lowest
        price. An unknown ship is a 404 and is not charged.

        Credits: 3 (an unknown ship and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-ship

        Args:
            ship: Ship name, CruiseMapper ship URL or ship id.
        """
        body = {
            "ship": ship,
        }
        return self._client.request("POST", "/v1/cruisemapper/ship", json=_drop_none(body))

    def positions(
        self,
        *,
        line: Optional[Union[str, int]] = None,
        min_lat: Optional[float] = None,
        max_lat: Optional[float] = None,
        min_lon: Optional[float] = None,
        max_lon: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live positions of tracked cruise ships.

        Latest reported position of every tracked cruise ship (about 1,100 world-wide),
        optionally for one cruise line and/or inside a lat/lon box.

        Each ship carries name, IMO, MMSI, flag, cruise line and operating brand, latitude and
        longitude, speed in knots, course, heading, reported destination and report time (UTC).
        Course and heading are null when the ship does not report them. An empty result is not
        charged.

        Credits: 2 per started 10 ships (a ship with no position and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-positions

        Args:
            line: Only ships of this cruise line (name or id), or of this operating brand (e.g. 'MOBY
                LINES').
            min_lat: Box south edge.
            max_lat: Box north edge.
            min_lon: Box west edge.
            max_lon: Box east edge (must be greater than min_lon).
        """
        body = {
            "line": line,
            "min_lat": min_lat,
            "max_lat": max_lat,
            "min_lon": min_lon,
            "max_lon": max_lon,
        }
        return self._client.request("POST", "/v1/cruisemapper/positions", json=_drop_none(body))

    def port(
        self,
        *,
        port: Union[str, int],
        month: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A cruise port's ship calls for one month.

        One cruise port's schedule for a month (default: this month).

        Returns the port's name, country, region and local time, and every ship call with date,
        ship, cruise line and local arrival and departure time. A time the port has not
        published is null. The months with a published schedule are listed in available_months.
        An empty month is not charged.

        Credits: 2 (an unknown port and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-port

        Args:
            port: Port name ('Miami'), CruiseMapper port URL or port id.
            month: YYYY-MM. Default: the current month.
        """
        body = {
            "port": port,
            "month": month,
        }
        return self._client.request("POST", "/v1/cruisemapper/port", json=_drop_none(body))


class Flightstats:
    """FlightStats: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def airport(
        self,
        *,
        airport: Optional[str] = None,
        board: Optional[Union[Literal["arrivals", "departures"], str]] = None,
        date: Optional[str] = None,
        hour: Optional[int] = None,
        include_codeshares: Optional[bool] = None,
        carrier: Optional[str] = None,
        limit: Optional[int] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[t.FlightStatsAirportResponse]":
        """Fetch airport arrivals or departures flight board from FlightStats.

        Fetch live and scheduled airport arrivals or departures from FlightStats by airport code
        or URL.

        Credits: 2 per airport board (empty boards, unknown airports and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/flightstats-airport

        Args:
            airport: 3- or 4-character IATA/ICAO/FS airport code (e.g. `DPS`, `JFK`, `LHR`). Optional when
                `url` is supplied.
            board: Flight board direction: `arrivals` (default) or `departures`. (default 'arrivals')
            date: Optional flight date in `YYYY-MM-DD` format (defaults to today).
            hour: Optional local hour (0-23) selecting the 6-hour FlightStats time window (e.g. `0`, `6`,
                `12`, `18`).
            include_codeshares: Include codeshare marketing flights (default `true`; set `false` for operating carriers
                only). (default true)
            carrier: Optional airline code filter (e.g. `GA`, `SQ`, `TNU`, `AA`).
            limit: Maximum number of flights to return (1-500, default 50). (default 50, 1..500)
            url: Optional direct FlightStats arrivals/departures URL (e.g.
                `https://www.flightstats.com/v2/flight-
                tracker/arrivals/DPS/?year=2027&month=1&date=15&hour=12`).
        """
        body = {
            "airport": airport,
            "board": board,
            "date": date,
            "hour": hour,
            "include_codeshares": include_codeshares,
            "carrier": carrier,
            "limit": limit,
            "url": url,
        }
        return self._client.request("POST", "/v1/flightstats/airport", json=_drop_none(body))

    def route(
        self,
        *,
        origin: Optional[str] = None,
        destination: Optional[str] = None,
        date: Optional[str] = None,
        hour: Optional[int] = None,
        include_codeshares: Optional[bool] = None,
        carrier: Optional[str] = None,
        limit: Optional[int] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[t.FlightStatsRouteResponse]":
        """Fetch flights between two airports from FlightStats.

        Fetch scheduled and live flights on an origin-to-destination route from FlightStats.

        Credits: 2 per route schedule (empty routes, unknown airports and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/flightstats-route

        Args:
            origin: Origin airport IATA/ICAO/FS code (e.g. `CGK`, `JFK`). Optional when `url` is supplied.
            destination: Destination airport IATA/ICAO/FS code (e.g. `DPS`, `LHR`). Optional when `url` is
                supplied.
            date: Optional flight date in `YYYY-MM-DD` format (defaults to today).
            hour: Optional local hour (0-23) selecting the FlightStats time window.
            include_codeshares: Include codeshare marketing flights (default `true`). (default true)
            carrier: Optional airline code filter (e.g. `GA`, `6D`, `AA`).
            limit: Maximum number of flights to return (1-500, default 50). (default 50, 1..500)
            url: Optional direct FlightStats route URL.
        """
        body = {
            "origin": origin,
            "destination": destination,
            "date": date,
            "hour": hour,
            "include_codeshares": include_codeshares,
            "carrier": carrier,
            "limit": limit,
            "url": url,
        }
        return self._client.request("POST", "/v1/flightstats/route", json=_drop_none(body))

    def flight(
        self,
        *,
        flight: Optional[str] = None,
        carrier: Optional[str] = None,
        flight_number: Optional[str] = None,
        date: Optional[str] = None,
        flight_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[t.FlightStatsFlightResponse]":
        """Fetch live flight status, gates, terminals, delays, and aircraft from FlightStats.

        Fetch live FlightStats status for an individual flight by flight code, carrier+number,
        or URL.

        Credits: 2 per flight lookup (unknown flights and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/flightstats-flight

        Args:
            flight: Combined carrier + flight number (e.g. `AA100`, `TNU5104`, `6E 4549`).
            carrier: Airline IATA/ICAO/FS code (e.g. `AA`, `TNU`, `GA`).
            flight_number: Flight number digits (e.g. `100`, `5104`).
            date: Optional flight date in `YYYY-MM-DD` format (defaults to today).
            flight_id: Optional FlightStats numeric `flightId` returned by airport or route queries.
            url: Optional direct FlightStats individual flight URL.
        """
        body = {
            "flight": flight,
            "carrier": carrier,
            "flight_number": flight_number,
            "date": date,
            "flight_id": flight_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/flightstats/flight", json=_drop_none(body))


class Flixbus:
    """FlixBus: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def cities(
        self,
        *,
        query: str,
        lang: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search FlixBus and FlixTrain cities and retrieve city UUIDs.

        Autocomplete FlixBus / FlixTrain cities with UUIDs, country codes, coordinates, and
        train station flags.

        Credits: 2 per call of up to 30 cities (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/flixbus-cities

        Args:
            query: City name to search (e.g. 'Berlin', 'Paris', 'New York').
            lang: 2-letter language code. (default 'en')
            limit: Maximum cities to return (1-30). (default 10, 1..30)
        """
        body = {
            "query": query,
            "lang": lang,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/flixbus/cities", json=_drop_none(body))

    def trips(
        self,
        *,
        from_city: str,
        to_city: str,
        departure_date: str,
        adults: Optional[int] = None,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search live FlixBus and FlixTrain departures and ticket prices.

        Search live FlixBus / FlixTrain trips between two city names or UUIDs with prices,
        durations, stations, and seats left.

        Credits: 2 per call of up to 100 trips (no trips, an unknown city and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/flixbus-trips

        Args:
            from_city: Origin city name (e.g. 'Berlin') or FlixBus city UUID.
            to_city: Destination city name (e.g. 'Munich') or FlixBus city UUID.
            departure_date: Travel date (YYYY-MM-DD).
            adults: Number of adult passengers (1-9). (default 1, 1..9)
            currency: 3-letter currency code (e.g. 'EUR', 'USD', 'GBP'). (default 'EUR')
            limit: Maximum trips to return (1-100). (default 25, 1..100)
        """
        body = {
            "from_city": from_city,
            "to_city": to_city,
            "departure_date": departure_date,
            "adults": adults,
            "currency": currency,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/flixbus/trips", json=_drop_none(body))


class Getyourguide:
    """GetYourGuide: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def activities(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
        currency: Optional[str] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """GetYourGuide tours and activities in a place, 24 a page.

        One page (up to 24) of GetYourGuide tours and activities in a place.

        Give `query` (a city, area or landmark such as "Barcelona" or "Eiffel
        Tower"; the answer's `location` says which place it matched), or a
        GetYourGuide place `location` link or id. Activities come in
        GetYourGuide's own order. Each row has the `activity_id` (feed it to
        `/v1/getyourguide/activity` or `/v1/getyourguide/reviews`), title,
        summary, link, rating and review count, the "from" price with the
        original price and discount in your `currency`, category, image,
        duration or validity, free-cancellation, skip-the-line and other flags,
        how often it was booked yesterday, and availability.

        A place with no more activities (a page past the last) is an empty page and is not
        billed; a query that matches no place is a 404 and is not billed. A refusal or a spent
        time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 per page of up to 24 activities (an empty page, an unmatched place and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/getyourguide-activities

        Args:
            query: A city, area or landmark: 'Barcelona', 'Eiffel Tower', 'Colosseum'.
            location: A GetYourGuide place link (https://www.getyourguide.com/rome-l33/) or its numeric id
                ('33').
            page: Result page, 24 activities each. (default 1, 1..50)
            currency: ISO currency for prices: USD, EUR, GBP, CAD, AUD ... (default 'USD')
            language: Language of titles and descriptions: en, de, fr, es, it ... (default 'en')
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
            "currency": currency,
            "language": language,
        }
        return self._client.request("POST", "/v1/getyourguide/activities", json=_drop_none(body))

    def activity(
        self,
        *,
        activity_id: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One GetYourGuide activity in full.

        One GetYourGuide tour or activity in full, by `activity_id` or link.

        Title, rating and review count, the "from" price in your `currency`, the activity
        provider (operator), short and full description, highlights, what is and is not
        included, duration, cancellation policy, guide languages, the key details GetYourGuide
        lists, itinerary stops, the place (breadcrumbs, country, city), audience notes (not
        suitable for, what to bring, not allowed, know before you go) and images. An unknown
        activity is a 404 and is not billed. A refusal or a spent time budget is 503 with
        `Retry-After` and is not billed.

        Credits: 10 per activity (an unknown activity and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/getyourguide-activity

        Args:
            activity_id: The activity id (activity_id from /v1/getyourguide/activities, or the number after -t in
                its link).
            url: A GetYourGuide activity link ending in -t<id>/.
            currency: ISO currency for the price. (default 'USD')
        """
        body = {
            "activity_id": activity_id,
            "url": url,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/getyourguide/activity", json=_drop_none(body))

    def reviews(
        self,
        *,
        activity_id: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """The newest reviews of a GetYourGuide activity.

        Up to 50 of an activity's newest reviews, by `activity_id` or link.

        Each review has its rating, text, title, author first name and country, language, date,
        traveler type and photo links; the answer also carries the activity's total review
        count, average rating and per-category ratings (guide, value for money, ...). Page with
        `offset`; GetYourGuide serves the latest ~350 reviews. An empty page is not billed; an
        unknown activity is a 404 and is not billed.

        Credits: 2 per page of up to 50 reviews (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/getyourguide-reviews

        Args:
            activity_id: The activity id (activity_id from /v1/getyourguide/activities, or the number after -t in
                its link).
            url: A GetYourGuide activity link ending in -t<id>/.
            currency: ISO currency for the price. (default 'USD')
            limit: Reviews to return (1-50). (default 20, 1..50)
            offset: Skip this many of the newest reviews (GetYourGuide serves the latest ~350). (default 0,
                0..300)
            language: Preferred language code. (default 'en')
        """
        body = {
            "activity_id": activity_id,
            "url": url,
            "currency": currency,
            "limit": limit,
            "offset": offset,
            "language": language,
        }
        return self._client.request("POST", "/v1/getyourguide/reviews", json=_drop_none(body))


class Ikyu:
    """Ikyu: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.IkyuResponse]":
        """Rooms and plans for one stay.

        Ikyu (一休.com): every room and plan for one stay.

            JPY only. `total_tax_included` is the stay for every guest in the one
            room, with consumption tax included and the booking's own points used at
            once, as the site shows it; `total_without_points` is the same stay
            without them and `list_total` the plan before the site's own discount.
            `price` is the nightly average. Local accommodation and bathing taxes are
            paid at the hotel and never included. A full hotel answers
            `availability: sold_out`; dates not on sale are a 422. One room per
            quote.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ikyu-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Ikyu hotel number (eight digits, `00000065`), or a hotel URL such as
                `www.ikyu.com/00000065/`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return self._client.request("POST", "/v1/ota/ikyu", json=_drop_none(body))

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find an Ikyu hotel number by name.

        Ikyu hotel numbers for a hotel name in Japanese or English, from Ikyu's own search box,
        with the `hotel_no` `POST /v1/ota/ikyu` takes. English names come back in English. No
        candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ikyu-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/ikyu/search", json=_drop_none(body))


class Jalan:
    """Jalan: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.JalanResponse]":
        """Plans and rooms for one stay.

        Jalan (じゃらんnet): every plan and room for one stay.

        JPY only. `total_tax_included` is the stay for every adult in the one room, with
        consumption tax and service charge included; `price` is its nightly average and
        `price_per_adult` the cheapest night per adult. Local accommodation and bathing taxes
        are paid at the hotel and never included. A sale keeps the struck-through total in
        `regular_total`.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jalan-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Jalan hotel number (six digits, `yad389255` or `389255`), or a hotel URL such as
                `jalan.net/yad389255/`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return self._client.request("POST", "/v1/ota/jalan", json=_drop_none(body))

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Jalan hotel number by name.

        Jalan hotel numbers for a hotel name, from Jalan's own search box, with the `hotel_no`
        `POST /v1/ota/jalan` takes. Jalan names hotels in Japanese, so an English name with no
        match is looked up on Yahoo! Travel for its Japanese name and searched again
        (`translated` says so). No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jalan-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/jalan/search", json=_drop_none(body))


class Klook:
    """Klook: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def activities(
        self,
        *,
        query: Optional[str] = None,
        city: Optional[str] = None,
        city_id: Optional[int] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Klook tours and activities by keyword or city.

        One page of Klook tours, attractions, and activities.

        Give `query` (e.g. "shibuya", "tokyo", "universal studios"), `city` (city
        name such as "Tokyo", a Klook city link, or numeric id), `city_id`, or a
        combination of `city`/`city_id` and `query`. Each activity carries its
        `activity_id`, title, description, canonical link, rating, review count,
        booking count, from-price and original price in your `currency`, tags,
        promo badges, sold-out flag, and images.

        Empty pages, unmatched cities (404), and 503 refusals are not billed.

        Credits: 2 per page (an empty page, an unmatched city and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/klook-activities

        Args:
            query: Free-text keyword such as 'shibuya', 'tokyo', or 'disneyland'.
            city: City name ('Tokyo', 'Singapore'), Klook city URL, or numeric city id.
            city_id: Numeric Klook city_id from /v1/klook/locations (e.g. 28 for Tokyo).
            page: Result page (1-50). (default 1, 1..50)
            page_size: Activities per page (1-50). (default 24, 1..50)
            currency: ISO currency for prices: USD, EUR, JPY, SGD ... (default 'USD')
        """
        body = {
            "query": query,
            "city": city,
            "city_id": city_id,
            "page": page,
            "page_size": page_size,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/klook/activities", json=_drop_none(body))

    def locations(
        self,
        *,
        query: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resolve a city or destination name to Klook city IDs.

        Resolve a city or destination name to Klook `city_id` values.

        Feed `city_id` to `POST /v1/klook/activities`. Empty matches are not billed.

        Credits: 1 (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/klook-locations

        Args:
            query: City or destination name to resolve.
        """
        body = {
            "query": query,
        }
        return self._client.request("POST", "/v1/klook/locations", json=_drop_none(body))


class Lastminute:
    """lastminute.com: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def price(
        self,
        *,
        hotel: str,
        check_in: str,
        destination: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.LastminuteResponse]":
        """Headline price for one stay.

        lastminute.com: one hotel's headline price for one stay.

        The stay for one room as lastminute.com's deal card shows it ("Total
        price for 2 nights"), in GBP, with the crossed-out price, free
        cancellation, pay later and breakfast or room only. There is no room
        list, and no tax is itemised. A hotel lastminute.com marks sold out
        answers `availability: sold_out`; dates about a year out and past dates
        are a 422; a hotel id with no page, or not listed for the stay, is a
        404.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/lastminute-price

        Args:
            hotel: lastminute.com hotel id, or its page URL (`.../one-aldwych_hid-134218`).
            check_in: First night of the stay, `YYYY-MM-DD`.
            destination: The hotel's city code (`TOR-5370` is London). Omit it and it is read from the hotel's
                page.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the one room quoted. (default 2, 1..6)
        """
        body = {
            "hotel": hotel,
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
        }
        return self._client.request("POST", "/v1/ota/lastminute", json=_drop_none(body))

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a lastminute.com hotel id by name.

        lastminute.com hotel ids for a hotel name, from the site's own search
        box: each match has the `hotel_id` and `destination` code
        `POST /v1/ota/lastminute` takes. A city name also fills `destinations`
        (London is `TOR-5370`). No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/lastminute-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/lastminute/search", json=_drop_none(body))


class Maritime:
    """Maritime: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def vessels(
        self,
        *,
        lat: float,
        lon: float,
        zoom: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live vessels near a point (MarineTraffic).

        One call returns the vessels in the single map tile that contains the point. `zoom` is
        an integer from 1 to 20 (default 12); a lower zoom covers more sea. There is no page
        token: `total` is how many vessels this tile returned. `speed_knots` is speed in knots.
        Each position is the latest one reported for that vessel in the tile. The response does
        not promise that every vessel in the area is listed, or that a position is newer than
        any particular age. `elapsed_s` is included with the position.

        A tile with no vessels is HTTP 200 and is not charged. A block, an upstream failure, or
        a tile whose rows cannot be read is HTTP 503 with `Retry-After` and is not charged.

        Live AIS vessel positions in the MarineTraffic tile holding a point.

        Each vessel carries its latest reported position, speed (knots), course, heading,
        destination, flag and dimensions. One tile answers per call; lower zooms cover more sea.
        An empty tile is not charged.

        Credits: 2 when the tile contains vessels (an empty tile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maritime-vessels

        Args:
            lat: Latitude of the point to look up. (-90..90)
            lon: Longitude of the point to look up. (-180..180)
            zoom: Map zoom (1-20). One tile at this zoom answers; lower zooms cover more sea. (default 12,
                1..20)
        """
        body = {
            "lat": lat,
            "lon": lon,
            "zoom": zoom,
        }
        return self._client.request("POST", "/v1/maritime/vessels", json=_drop_none(body))


class Opentable:
    """OpenTable: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        term: str,
        metro_id: Optional[int] = None,
        covers: Optional[int] = None,
        date_time: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """OpenTable restaurant search.

        Search OpenTable restaurants by keyword/location (up to 50 per page).

        Returns restaurant name, id, cuisine, neighborhood, price band, rating, review count,
        recent reservations, address, coordinates, phone, top review, awards, photo, and profile
        URL. Empty pages and 503 refusals are not billed.

        Credits: 5 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/opentable-search

        Args:
            term: Search term such as 'sushi new york', 'italian chicago', or a restaurant name.
            metro_id: Optional OpenTable metroId (e.g. 8 for New York City).
            covers: Party size (1-20). (default 2, 1..20)
            date_time: Optional ISO local dining time: YYYY-MM-DDTHH:MM.
            page: Result page (1-10). (default 1, 1..10)
        """
        body = {
            "term": term,
            "metro_id": metro_id,
            "covers": covers,
            "date_time": date_time,
            "page": page,
        }
        return self._client.request("POST", "/v1/opentable/search", json=_drop_none(body))

    def restaurant(
        self,
        *,
        slug: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One OpenTable restaurant profile with menus and reviews.

        Full OpenTable restaurant profile by `slug` or profile `url`.

        Includes description, cuisine, neighborhood, price band, ratings, hours, dress code,
        parking, transit, chef, payment options, full menus, diner reviews, coordinates, and
        photos. Unknown restaurants return 404 and are not billed.

        Credits: 5 (an unknown restaurant and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/opentable-restaurant

        Args:
            slug: Restaurant slug after /r/ in an OpenTable link (e.g. 'carbone-new-york').
            url: An opentable.com restaurant profile URL ending in /r/<slug>.
        """
        body = {
            "slug": slug,
            "url": url,
        }
        return self._client.request("POST", "/v1/opentable/restaurant", json=_drop_none(body))


class Rakuten:
    """Rakuten Travel: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.RakutenResponse]":
        """Room types and plans for one stay.

        Rakuten Travel (楽天トラベル): every room type and plan for one stay.

        JPY only. `price` is the room's nightly average and `total_tax_included` the whole stay
        for one room with consumption tax included; local accommodation and bathing taxes are
        paid at the hotel and never included. `member_price` is set when a plan has a member
        price. A full hotel answers `availability: sold_out`; one room per quote.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rakuten-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Rakuten Travel hotel number, or a hotel URL that carries it:
                `travel.rakuten.co.jp/HOTEL/74637/` or
                `hotel.travel.rakuten.co.jp/hotelinfo/plan/74637`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return self._client.request("POST", "/v1/ota/rakuten", json=_drop_none(body))

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Rakuten Travel hotel number by name.

        Rakuten Travel hotel numbers for a hotel name, from Rakuten's own keyword search, with
        the `hotel_no` `POST /v1/ota/rakuten` takes. Rakuten lists hotels under Japanese names
        only, so an English name with no match is looked up on Yahoo! Travel for its Japanese
        name and searched again (`translated` says so). No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rakuten-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/rakuten/search", json=_drop_none(body))


class Ryanair:
    """Ryanair: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def oneway(
        self,
        *,
        origin: str,
        departure_from: str,
        departure_to: str,
        destination: Optional[str] = None,
        currency: Optional[str] = None,
        max_price: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search lowest Ryanair one-way fares from an origin airport.

        Search Ryanair's lowest one-way flight prices across a date window.

        Credits: 2 per call of up to 100 fares (no fares and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ryanair-oneway

        Args:
            origin: 3-letter origin airport IATA code (e.g. 'STN', 'DUB', 'MAD').
            departure_from: Earliest departure date (YYYY-MM-DD).
            departure_to: Latest departure date (YYYY-MM-DD).
            destination: Optional 3-letter destination airport IATA code.
            currency: 3-letter currency code (e.g. 'EUR', 'GBP', 'USD'). (default 'EUR')
            max_price: Optional maximum fare price cap.
            limit: Maximum fares to return (1-100). (default 20, 1..100)
        """
        body = {
            "origin": origin,
            "departure_from": departure_from,
            "departure_to": departure_to,
            "destination": destination,
            "currency": currency,
            "max_price": max_price,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ryanair/oneway", json=_drop_none(body))

    def roundtrip(
        self,
        *,
        origin: str,
        departure_from: str,
        departure_to: str,
        return_from: str,
        return_to: str,
        destination: Optional[str] = None,
        currency: Optional[str] = None,
        max_price: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search lowest Ryanair round-trip fares across outbound and return windows.

        Search Ryanair's lowest round-trip flight deals with outbound and inbound leg details.

        Credits: 2 per call of up to 100 fares (no fares and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ryanair-roundtrip

        Args:
            origin: 3-letter origin airport IATA code (e.g. 'STN', 'DUB').
            departure_from: Earliest outbound date (YYYY-MM-DD).
            departure_to: Latest outbound date (YYYY-MM-DD).
            return_from: Earliest return date (YYYY-MM-DD).
            return_to: Latest return date (YYYY-MM-DD).
            destination: Optional 3-letter destination airport IATA code.
            currency: 3-letter currency code (e.g. 'EUR', 'GBP'). (default 'EUR')
            max_price: Optional maximum round-trip price cap.
            limit: Maximum fares to return (1-100). (default 20, 1..100)
        """
        body = {
            "origin": origin,
            "departure_from": departure_from,
            "departure_to": departure_to,
            "return_from": return_from,
            "return_to": return_to,
            "destination": destination,
            "currency": currency,
            "max_price": max_price,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ryanair/roundtrip", json=_drop_none(body))


class Skyscanner:
    """Skyscanner: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def prices(
        self,
        *,
        departure: str,
        arrival: str,
        departure_date: Optional[str] = None,
        return_date: Optional[str] = None,
        direct_only: Optional[bool] = None,
        market: Optional[str] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Skyscanner indicative fares for a route.

        Cheapest indicative fares by IATA code, for a month, a day or the next twelve months.

        Prices are Skyscanner's recent cheapest fares, not a live search: no airlines, times or
        segments. A month or day returns the cheapest connecting and non-stop fares it has, each
        with its date. With no date, the twelve-month table is return fares; each row's
        `trip_type` says which. A route with no fare returns an empty list and is not billed.

        Credits: 2 per route (no fares and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/skyscanner-prices

        Args:
            departure: Origin airport or city IATA code.
            arrival: Destination airport or city IATA code.
            departure_date: `YYYY-MM` or `YYYY-MM-DD`. Leave out for monthly prices.
            return_date: `YYYY-MM` or `YYYY-MM-DD`; asks for a return fare.
            direct_only: Only non-stop fares. Needs `departure_date`. (default false)
            market: Skyscanner market/region code. (default 'US')
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            locale: BCP-47 locale. (default 'en-US')
        """
        body = {
            "departure": departure,
            "arrival": arrival,
            "departure_date": departure_date,
            "return_date": return_date,
            "direct_only": direct_only,
            "market": market,
            "currency": currency,
            "locale": locale,
        }
        return self._client.request("POST", "/v1/skyscanner/prices", json=_drop_none(body))


class Tiqets:
    """Tiqets: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Tiqets tours, museum tickets, and attractions.

        Search Tiqets tours, museum tickets, and attractions by keyword/city or listing URL with
        pricing, rating, and review count.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiqets-search

        Args:
            query: City, attraction, or keyword (e.g. `paris`, `rome`, `louvre`).
            url: Optional Tiqets city/search listing URL (overrides `query`).
            currency: 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
            language: 2-letter language code (e.g. `en`, `fr`, `de`, `es`, `it`). (default 'en')
            page: Result page (1-20). (default 1, 1..20)
        """
        body = {
            "query": query,
            "url": url,
            "currency": currency,
            "language": language,
            "page": page,
        }
        return self._client.request("POST", "/v1/tiqets/search", json=_drop_none(body))

    def activity(
        self,
        *,
        url: str,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full Tiqets activity/venue details and featured reviews.

        Fetch full details, pricing, rating, images, and featured reviews for a single Tiqets
        activity or venue URL.

        Credits: 2 per activity (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiqets-activity

        Args:
            url: Full Tiqets activity or venue URL (e.g. `https://www.tiqets.com/en/disneyland-paris-
                tickets-l133192/`).
            currency: 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
        """
        body = {
            "url": url,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/tiqets/activity", json=_drop_none(body))


class Tripcom:
    """Trip.com: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rates(
        self,
        *,
        check_in: str,
        hotel_id: Optional[str] = None,
        url: Optional[str] = None,
        city_id: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Stay rate and itemized tax/fee breakdown for one Trip.com hotel.

        Live Trip.com stay rate, room summary, and itemized price breakdown (room subtotal,
        online taxes & fees, prepay total, and due-at-hotel mandatory/resort fees) for one
        hotel.

        Supply `hotel_id` (from `POST /v1/ota/tripcom/search`) or a Trip.com hotel
        `url`. Passing `city_id` avoids a separate city lookup. Unavailable dates
        return `available: false` (unbilled when no rate is returned).

        Credits: 12 (an unavailable stay and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripcom-rates

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_id: Trip.com numeric hotel id from `POST /v1/ota/tripcom/search` or a Trip.com hotel URL.
            url: A Trip.com hotel URL, e.g. `https://www.trip.com/hotels/detail/?hotelId=2138139`.
            city_id: Optional Trip.com numeric city id (from `POST /v1/ota/tripcom/search`); resolved
                automatically when omitted.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. (default 2, 1..10)
            children: Children in the room. (default 0, 0..6)
            rooms: Number of rooms. (default 1, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
        """
        body = {
            "hotel_id": hotel_id,
            "url": url,
            "city_id": city_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children": children,
            "rooms": rooms,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/ota/tripcom", json=_drop_none(body))

    def hotels(
        self,
        *,
        check_in: str,
        city: Optional[str] = None,
        city_id: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Trip.com city hotel listings with live prices and breakdowns.

        Search Trip.com hotels in a city for stay dates with live nightly and tax-inclusive
        total prices, room types, guest ratings, coordinates, and itemized price breakdowns.
        Empty answers are not billed.

        Credits: 4 (no hotels and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripcom-hotels

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            city: City name (e.g. `Chicago`, `Paris`, `Tokyo`). Resolved to Trip.com's numeric city id
                when `city_id` is omitted.
            city_id: Trip.com numeric city id (e.g. `549` for Chicago, `192` for Paris).
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. (default 2, 1..10)
            children: Children in the room. (default 0, 0..6)
            rooms: Number of rooms. (default 1, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            limit: Maximum hotels to return. (default 12, 1..50)
        """
        body = {
            "city": city,
            "city_id": city_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children": children,
            "rooms": rooms,
            "currency": currency,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/tripcom/hotels", json=_drop_none(body))

    def reviews(
        self,
        *,
        property_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "relevant", "rating_high", "rating_low"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews with the hotel's replies.

        Trip.com guest reviews, newest first by default. Ratings 0-10; rows written on Ctrip
        carry `provider: "ctrip"`. The hotel's reply and its date ride on the row. Trip.com
        folds repeat stays by the same guest, so paging covers fewer rows than `total` (a
        warning says how many).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripcom-reviews

        Args:
            property_id: Trip.com hotel id from `POST /v1/ota/tripcom/search` or the digits after `hotel-detail-`
                in a Trip.com URL.
            page: Page, from 1. (default 1, 1..500)
            page_size: Reviews per page. (default 10, 1..50)
            sort: Trip.com's own sort options. (default 'recent')
        """
        body = {
            "property_id": property_id,
            "page": page,
            "page_size": page_size,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/ota/tripcom/reviews", json=_drop_none(body))


class Trivago:
    """Trivago: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def deals(
        self,
        *,
        check_in: str,
        hotel_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        market: Optional[Union[t.Market52V2, str]] = None,
        currency: Optional[Union[t.Currency36, str]] = None,
    ) -> "ApiResponse[t.TrivagoResponse]":
        """Every partner's deal for one stay.

        Trivago metasearch: each partner's deals for one hotel and stay.

        Partners include Booking.com, Expedia, Agoda, Trip.com, Priceline and the
        hotel's own site. Each offer's `total` is the stay for every room with
        taxes and fees as the partner reported them to Trivago; `price` is the
        stay as Trivago shows it in the `market` (before taxes in the US, all-in
        in Europe). Amounts are whole units. `property` carries the cheapest
        `total`. A finished search with no deal is `availability: sold_out`;
        one still running after the wait (`complete: false`) keeps the deals
        that came.

        Name the hotel by `hotel_id`, a Trivago hotel `url`, or `name` (+
        `city`), looked up in Trivago's suggestions: `resolved` says which hotel
        was used.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trivago-deals

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_id: Trivago hotel id: the number after `100-` in a Trivago URL's `search=` (`12715` is The
                Savoy, London).
            url: A Trivago hotel page on any Trivago domain, carrying `search=100-<id>`.
            name: Hotel name, looked up in Trivago's own search suggestions; the first hotel is used and
                `resolved` lists it with the other candidates. Add `city`.
            city: With `name`: the city, sent with it.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in all rooms, spread over them (1 to 4 per room). Totals cover all. (default 2,
                1..32)
            rooms: Rooms requested. (default 1, 1..8)
            market: Trivago market (ISO country; `GB` is trivago.co.uk): language, partners and price
                display (US before taxes, Europe all-in). (default 'US')
            currency: Currency of every price; omit for the market's own.
        """
        body = {
            "hotel_id": hotel_id,
            "url": url,
            "name": name,
            "city": city,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "market": market,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/ota/trivago", json=_drop_none(body))


class Viator:
    """Viator: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def activities(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Viator tours and activities by query or destination, 24 a page.

        One page (up to 24) of Viator tours and activities.

        Give `query` (free text such as "Colosseum", "Paris food tour" or
        "Grand Canyon") or `location` (a Viator destination link such as
        ``https://www.viator.com/Paris/d479-ttd`` or destination id such as
        ``479`` or ``d479``). Each row carries `product_code` (feed it to
        `/v1/viator/activity` or `/v1/viator/reviews`), title, description, link,
        rating and review count, from-price and original/discount amount in your
        `currency`, destination, duration, free-cancellation and likely-to-sell-out
        flags, badges, languages, and image.

        An empty page is not billed; an unknown destination is a 404 and is not billed. A
        refusal or a spent time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 per page (an empty page, an unknown destination and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/viator-activities

        Args:
            query: Free-text search query: 'Colosseum', 'Paris food tour', 'Grand Canyon'.
            location: A Viator destination link (https://www.viator.com/Paris/d479-ttd) or destination id
                ('479' or 'd479').
            page: Result page, 24 activities each. (default 1, 1..50)
            currency: ISO currency for prices: USD, EUR, GBP, CAD, AUD ... (default 'USD')
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/viator/activities", json=_drop_none(body))

    def activity(
        self,
        *,
        product_code: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Viator tour or activity in full.

        One Viator tour or activity in full, by `product_code` or tour link.

        Title, Tripadvisor location id, rating and review count, from-price and sale/sell-out
        flags in your `currency`, duration, free-cancellation and private-tour flags, offered
        languages, full overview, inclusions, exclusions, additional info, cancellation policy,
        itinerary stops (with durations, admission status, and coordinates), departure and
        return locations, tour options, FAQs, breadcrumbs, AI review summary, and images. An
        unknown tour is a 404 and is not billed.

        Credits: 2 (an unknown tour and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/viator-activity

        Args:
            product_code: Viator product code (product_code from /v1/viator/activities or after - in
                /d<dest>-<code>).
            url: A Viator tour link ending in /d<dest>-<code>.
            currency: ISO currency for the price. (default 'USD')
        """
        body = {
            "product_code": product_code,
            "url": url,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/viator/activity", json=_drop_none(body))

    def reviews(
        self,
        *,
        product_code: Optional[str] = None,
        url: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Reviews and AI summary of a Viator tour.

        Up to 30 reviews and the AI review summary of a Viator tour.

        Give `product_code` or a Viator tour `url`. Each review carries its
        rating, title, text, author username, published date, travel date,
        helpful votes, party type, provider (`viator` or `tripadvisor`),
        operator response, and photos; the answer also carries the tour's
        combined `total_reviews`, `viator_review_count`, average `rating`, and
        `ai_review_summary`. An empty review list is not billed; an unknown tour
        is a 404 and is not billed.

        Credits: 2 (no reviews, an unknown tour and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/viator-reviews

        Args:
            product_code: Viator product code (e.g. 15932P15).
            url: A Viator tour link ending in /d<dest>-<code>.
            limit: Reviews to return (1-30). (default 30, 1..30)
        """
        body = {
            "product_code": product_code,
            "url": url,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/viator/reviews", json=_drop_none(body))


class YahooTravel:
    """Yahoo! Travel: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.YahooTravelResponse]":
        """Rooms and plans for one stay.

        Yahoo! Travel (Yahoo!トラベル, on the Ikyu platform): every room and plan for one stay.

            JPY only. `total_tax_included` is the stay for every guest in the one
            room, with consumption tax included and the booking's own points used at
            once, as the site shows it; `total_without_points` is the same stay
            without them and `list_total` the plan before the site's own discount.
            `price` is the nightly average. Local accommodation and bathing taxes are
            paid at the hotel and never included. A full hotel answers
            `availability: sold_out`; dates not on sale are a 422. One room per
            quote.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-travel-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Hotel number (eight digits, `00000065`), or a hotel URL such as
                `travel.yahoo.co.jp/00000065/`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return self._client.request("POST", "/v1/ota/yahoo_travel", json=_drop_none(body))

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Yahoo! Travel hotel number by name.

        Yahoo! Travel hotel numbers for a hotel name in Japanese or English, with the `hotel_no`
        `POST /v1/ota/yahoo_travel` takes. Yahoo! Travel sells some hotels Ikyu does not
        (numbers starting 009). An English search gives English names with `name_ja` beside
        them. No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-travel-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/yahoo_travel/search", json=_drop_none(body))


class Yanolja:
    """Yanolja: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        stay: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.YanoljaResponse]":
        """Rooms and rate plans for one stay.

        NOL (Yanolja): every room type and rate plan at one Korean stay.

        KRW only. `total` is the stay for one room as it goes into the cart,
        before coupons and points; `list_total` is before NOL's own discount and
        `price` the nightly average. Plans that cannot be booked (sold out, too
        many guests for the room) come back with `bookable: false`, NOL's reason
        and no price. A stay NOL marks sold out answers `availability:
        sold_out`; dates it does not sell, stays longer than the property allows
        and parties no room takes are a 422.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yanolja-rooms

        Args:
            stay: NOL stay id, or its page URL (`nol.yanolja.com/stay/domestic/3000998`).
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the one room quoted. (default 2, 1..20)
        """
        body = {
            "stay": stay,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
        }
        return self._client.request("POST", "/v1/ota/yanolja", json=_drop_none(body))

    def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a NOL (Yanolja) stay id by name.

        NOL stay ids for a property name in Korea, from NOL's own search box, with the `stay_id`
        `POST /v1/ota/yanolja` takes as `stay`. Names are Korean; an English name matches when
        NOL keeps it (often in brackets) or its romanisation is close. No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yanolja-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ota/yanolja/search", json=_drop_none(body))


class Zenhotels:
    """ZenHotels: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def rooms(
        self,
        *,
        check_in: str,
        url: Optional[str] = None,
        hotel: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[t.ZenHotelsResponse]":
        """Rooms and rates for one stay.

        ZenHotels: every room and rate at one hotel for one stay.

        Each rate's `total` is the stay for every room with the taxes the rate shows (VAT, often
        city and occupancy taxes). Taxes paid at the hotel (a resort fee, a city tax) are in
        `taxes_at_hotel`, sometimes in the hotel's own currency; `total_with_hotel_taxes` adds
        them when they are in the stay's currency, else it is null. A hotel with no room for the
        stay is `availability: sold_out`; dates ZenHotels does not sell yet (about a year out),
        past dates and stays over 30 nights are a 422.

        Name the hotel by its ZenHotels `url`, its slug (`hotel`), or `name` (+
        `city`), looked up in the site's search box: `resolved` says which hotel
        was used.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zenhotels-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            url: A ZenHotels hotel page (`.../mid7801627/<slug>/`).
            hotel: The hotel's slug, the last part of its URL.
            name: Hotel name, looked up in ZenHotels' own search box; the first hotel is used and
                `resolved` lists it with the others. Add `city`.
            city: With `name`: the city, sent with it.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in all rooms, spread over them (1 to 6 per room). Totals cover all. (default 2,
                1..36)
            rooms: Rooms requested. (default 1, 1..6)
            currency: Currency of the totals (a code ZenHotels does not sell in is a 422). (default 'USD')
        """
        body = {
            "url": url,
            "hotel": hotel,
            "name": name,
            "city": city,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
        }
        return self._client.request("POST", "/v1/ota/zenhotels", json=_drop_none(body))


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
        rate-limits this more aggressively than the calendar.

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
        compact: Optional[bool] = None,
    ) -> "ApiResponse[t.CalendarResponse]":
        """Price a forward horizon in one call.

        Forward horizon of nightly rates — the cheap bulk path.

        Credits: 8, plus 3 per night with `basis: mainstream` and 3 per `verify_sources`
        spot-check (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/calendar

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Omit
                to derive it from `currency`.
            country: Two-letter `gl` override. Normally set by `market`.
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            days: Nights to price, starting at `start`. Max 330. (default 90, 1..330)
            start: First stay date. Defaults to tomorrow.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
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
                block. The calendar gives one price per night and never says which source it came from —
                usually a mainstream OTA, but where a discounter undercuts them it reports the
                discounter. Measured on four properties: three matched the cheapest mainstream OTA to
                the cent, the fourth's figure was Super.com's at 15% under. Costs one offers lookup per
                sampled night, so it is a sample, not every date. (default 0, 0..5)
            compact: Return only essential fields per night (stay_date, rate, rate_total, rate_including_vat,
                currency, rates_include_tax) for smaller responses over MCP. Omits base/tax/fees
                breakdown, mainstream rates, and min_length_of_stay details. (default false)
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
            "compact": compact,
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
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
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

        Per-OTA breakdown for one night.

        Costs 10 credits, or 14 when `require_rooms` is set (up to three extra page fetches). A
        failed call is free. Much heavier than /v1/calendar, so use it for the dates that
        matter, not all of them.

        Each offer's `link` is the booking site's own page for that rate, when Google's listing
        carries one. `fees` is usually null: when Google shows both the before-tax and the total
        price, the whole difference is reported as `tax`. `partner_tax` and `partner_fees` are
        the booking site's own figures, on its own (room-only) basis.

        Credits: 10 (14 with require_rooms; failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/offers

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Alternative to `nights`; wins if both are given.
            nights: Ignored when `check_out` is given. (default 1, 1..30)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Null
                when omitted.
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
            rates_include_tax: Which basis the summary price uses. Defaults to the market convention.
            property_name: Improves official-site detection
            include_metasearch: Include metasearch aggregators (Trivago, Vio, Kayak, Goseek) alongside real OTAs. Off by
                default: they resell other sources, so they inflate the offer count without adding
                inventory. (default false)
            free_cancellation_only: Only offers with a stated free-cancellation deadline (default false)
            device: Render profile. Google returns a different offer list per device and desktop is the
                thinnest — iphone found 17 offers where desktop found 12 on the same property. (default
                'iphone')
            coverage: Fetch this many device profiles and merge. Each one is an extra page fetch; 2 is the
                sensible maximum. (default 1, 1..3)
            require_sources: Sources to insist on; retries a thin answer. Defaults to official + Booking + Hotels.com
                + Expedia + Agoda. Pass [] to disable.
            require_rooms: Fetch again (up to 3 extra pages) until an offer carries per-room detail. Google omits
                room detail from about half of its pages at random; `carried_room_detail` says which you
                got. A truthy value costs 14 credits instead of 10. A failed call is free either way.
                (default false)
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
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        rooms: Optional[int] = None,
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
        omits entirely. A source with `rooms: 0` means this page carried none for it, NOT that
        the OTA has no inventory.

        Google serves a room-less variant of the page about half the time (measured 2026-10-03,
        18 of 36 pages), which is why this used to come back empty so often. It now fetches
        again up to `room_attempts` times (default 3) and keeps the first page with room detail;
        `render.renders` is what that cost. A matrix still without rooms is `status:
        "no_room_detail"` and is not billed. Zero partner offers (sold out or "Contact this
        property") is `status: "no_offers"`, also unbilled — distinct from a thin room-less
        render that still listed sellers.

        Prices are per room. `rooms` is echoed on `search_parameters` and does not multiply the
        totals. `nights` is the priced stay, including when the caller sent `check_out` instead
        of `nights`.

        Each cell's `price` is the pre-tax stay. It equals `total` when Google does not split
        tax out of a tax-inclusive display. `total` is the full stay including taxes. Both are
        rounded to the cent. `search_parameters.market` is the market the caller sent, or null
        when it was omitted — the same value as `property.requested_market`. Currency still
        chooses the fetch market when `market` is omitted; that choice is not reported as a
        request.

        Credits: 5 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rooms

        Args:
            token: Google property token. Get one from `POST /v1/search` — it is the `token` on each match.
                Looks like `ChUIoben2Mv6-CYaCi9tLzA3czVwbjQQAQ`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Alternative to `nights`; wins if both are given. The stay cannot exceed 30 nights, the
                same cap as `nights`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            rooms: Number of rooms requested. Prices in the matrix are per room
                (`search_parameters.price_scope` is `per_room`); the count is echoed and does not
                multiply the totals. (default 1, 1..10)
            market: Market/country, e.g. `US`, `MX`, `AU`, `GB`. Sets `gl` and the default tax basis. Null
                when omitted.
            currency: ISO currency for the returned prices. It is part of the request, so it does not depend
                on where the request is served from.
            adults: Occupancy. Any value 1-8 works. Children are not supported by the calendar. (default 2,
                1..8)
            sources: Defaults to ['Official site', 'Booking.com', 'Hotels.com', 'Expedia']
            room_attempts: Extra page fetches to try when a page carries no room detail. Google serves a room-less
                variant of the same page about half the time (measured 2026-10-03), so one page alone
                returns an empty matrix that often. 0 restores single-fetch behaviour. (default 3, 0..5)
        """
        body = {
            "token": token,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "rooms": rooms,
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

        Prices reflect the point of sale the request was served from;
        `meta` and `warnings` say which market that was.

        Credits: 4 per page of results; an empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/hotels-destination-search

        Args:
            q: Destination query exactly as a traveller would type it into Google Hotels, e.g. `hotels
                in Montreal`, `Paris`, `hotels near JFK`. Google resolves it to a place; the response
                reports which in `search_information.location`.
            check_in: First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in_date`.
            check_out: Departure date, after `check_in`; at most 30 nights. Also accepted as `check_out_date`.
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
            check_in_date: First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in`.
            check_out_date: Departure date, after `check_in_date`; at most 30 nights. Also accepted as `check_out`.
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
        hl: Optional[str] = None,
        property_name: Optional[str] = None,
        sources: Optional[List[str]] = None,
        source_coverage: Optional[Union[Literal["adaptive", "full"], str]] = None,
    ) -> "ApiResponse[t.SerpPropertyResponse]":
        """google_hotels_property, drop-in.

        Drop-in shape for the standard SERP API google_hotels_property.

        Repointing an existing integration is a base-URL change. `extracted_price` is populated
        where SERP API may omit it, and prices are exact floats rather than rounded integers.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/serp-google-hotels-property

        Args:
            property_token: Google property token — The standard SERP API name for the same value `/v1/search`
                returns as `token`.
            check_in_date: First night of the stay, `YYYY-MM-DD`.
            check_out_date: Departure date. Must be after `check_in_date`.
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            gl: Two-letter country for the Google request, the standard SERP API spelling of `market`.
                (default 'us')
            hl: Language for the Google response (e.g. `en`, `fr`, `pt-BR`), the standard SERP API
                language parameter. (default 'en')
            property_name: Optional. Improves official-site detection when the hotel's own row is labelled with its
                brand name.
            sources: Optional seller allowlist. Names are canonicalized, so `Expedia.com` and `Expedia` are
                equivalent. Omit for all Google sellers.
            source_coverage: `full` starts iPhone and desktop fetches in parallel for maximum breadth. `adaptive`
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
            "hl": hl,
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
                bed. Any value 1-8 works. (default 2, 1..8)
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
        a date range for flexible-date comparison. An answer with no priced date is free.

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

    async def explore(
        self,
        *,
        origin: str,
        destination_region: Optional[str] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
        stops: Optional[int] = None,
        max_price: Optional[int] = None,
        max_duration: Optional[int] = None,
        sort_by: Optional[Union[Literal["price", "duration", "recommended"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Flights Explore destination discovery ('Fly Anywhere').

        Cheapest flight destinations from an origin airport or city ("Fly Anywhere").

        Returns destinations with city, destination airport, origin airport, cheapest round-trip
        dates, price, airline, stops, flight duration, coordinates, thumbnail, currency, and a
        Google Flights link. Optionally scope to a `destination_region` (e.g. `Europe`, `Asia`,
        `Italy`) or filter by `max_price`, `stops`, and `max_duration`. Empty answers are not
        billed.

        Credits: 4 (no destinations and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-flights-explore

        Args:
            origin: Origin IATA airport code (`JFK`, `LHR`, `YUL`) or city name (`New York`, `London`).
            destination_region: Optional destination region or country to explore (e.g. `Europe`, `Asia`, `Italy`).
                Google's region page lists only its top few deals per origin (3 in every page checked),
                so a region answer is short. Omit to explore destinations worldwide.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            hl: Interface language code (e.g. `en`, `fr`, `pt-BR`). (default 'en')
            gl: Market/country code (ISO 3166-1 alpha-2, e.g. `us`). (default 'us')
            stops: Maximum number of stops: `0` (nonstop), `1`, or `2`.
            max_price: Optional maximum fare in `currency`.
            max_duration: Optional maximum outbound flight duration in minutes.
            sort_by: Sort order for returned destinations. (default 'price')
            limit: Maximum destinations to return. (default 20, 1..50)
        """
        body = {
            "origin": origin,
            "destination_region": destination_region,
            "currency": currency,
            "hl": hl,
            "gl": gl,
            "stops": stops,
            "max_price": max_price,
            "max_duration": max_duration,
            "sort_by": sort_by,
            "limit": limit,
        }
        return await self._client.request(
            "POST",
            "/v1/serp/google_flights_explore",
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
        ambiguous candidates were found; `matches` remains available for manual review. A
        deployment without Booking support answers HTTP 501, like the rate endpoints. An answer
        with no candidate in `matches` is free.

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

    async def hotels(
        self,
        *,
        check_in: str,
        query: Optional[str] = None,
        dest_id: Optional[int] = None,
        dest_type: Optional[Union[Literal["airport", "city", "country", "district", "hotel", "landmark", "region"], str]] = None,
        url: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        language: Optional[str] = None,
        sort: Optional[Union[Literal["bayesian_review_score", "class", "class_and_price", "class_asc", "distance_from_search", "popularity", "price", "price_from_high_to_low", "review_score_and_price", "upsort_bh"], str]] = None,
        stars: Optional[List[str]] = None,
        min_review_score: Optional[Union[Literal[6, 7, 8, 9], int]] = None,
        property_types: Optional[List[str]] = None,
        price_min: Optional[int] = None,
        price_max: Optional[int] = None,
        free_cancellation: Optional[bool] = None,
        no_prepayment: Optional[bool] = None,
        meal_plan: Optional[Union[Literal["all_inclusive", "all_meals", "breakfast", "breakfast_and_dinner", "breakfast_and_lunch", "kitchen"], str]] = None,
        filters: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search a destination for properties and prices.

        The properties Booking.com lists for a place and a stay.

        Each property carries its `hotel_id`, the `pagename` and `country` that
        `POST /v1/ota/booking` and `/v1/ota/booking/rooms` price, the stay
        price (total, per night, before-discount, and taxes where Booking
        states them), review score and count, stars, property type, address,
        coordinates, distance, photo, the matched room and Booking's policy
        flags. Filters and sort orders are Booking's own. Page on with
        `pagination.next_offset`, resending the same body.

        Billed per started 25 properties returned; an empty answer is free.

        Credits: 4 per started 25 properties returned (an empty answer, a place Booking.com
        cannot find and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-hotels

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`. Taken from `url` when it has one.
            query: Destination as a guest would type it: a city, region, district, landmark or airport.
                Booking resolves free text itself; `search_information.destination` says what it chose.
                For an exact place use `dest_id`.
            dest_id: Booking's destination id from `POST /v1/ota/booking/destinations` (negative for most
                cities, e.g. Lisbon is `-2167973`).
            dest_type: The `dest_type` that came with `dest_id`.
            url: A `booking.com/searchresults.html` link. Its destination, dates, guests, filters
                (`nflt`), sort (`order`), currency and language are used unless this request sets them.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..90)
            adults: Adults across all rooms. (default 2, 1..30)
            children_ages: One age (0-17) per child. Booking prices children by age.
            rooms: Rooms requested. (default 1, 1..30)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            language: Booking's site language for names and labels (`en-us`, `en-gb`, `fr`, `de`, `es`, `it`,
                `pt-pt`, `ja`...). (default 'en-us')
            sort: Booking's own sort orders: - `popularity`: Our top picks (Booking's default) -
                `upsort_bh`: Homes and apartments first - `price`: Price, lowest first -
                `price_from_high_to_low`: Price, highest first - `review_score_and_price`: Best reviewed
                and lowest price - `class`: Stars, highest first - `class_asc`: Stars, lowest first -
                `class_and_price`: Stars and price - `distance_from_search`: Distance from the searched
                place - `bayesian_review_score`: Top reviewed (default 'popularity')
            stars: Star classes to keep: any of `1`-`5` and `unrated`.
            min_review_score: Booking's review filter: 6, 7, 8 or 9 and up. Booking also keeps properties with no
                reviews yet (`review_score` null).
            property_types: Booking's property types by name (`Hotels`, `Apartments`, `Hostels`, `Resorts`,
                `Villas`...) or numeric `ht_id`. Booking groups some types with others, so a row's own
                `property_type` can differ.
            price_min: Lowest price per night, in `currency`.
            price_max: Highest price per night, in `currency`.
            free_cancellation: Only properties with a free-cancellation rate. (default false)
            no_prepayment: Only properties that take no prepayment. (default false)
            meal_plan: Keep properties with this meal plan.
            filters: Advanced: Booking's own filter string (the `nflt` parameter of a search link, e.g.
                `hotelfacility=107;di=929`), added to the fields above.
            limit: Properties to return, in Booking's order. Billed per started 25 returned. (default 25,
                1..1000)
            offset: Properties to skip: page on with `pagination.next_offset`. Booking lists about 1,000
                properties per search at most. (default 0, 0..1000)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
        """
        body = {
            "query": query,
            "dest_id": dest_id,
            "dest_type": dest_type,
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "language": language,
            "sort": sort,
            "stars": stars,
            "min_review_score": min_review_score,
            "property_types": property_types,
            "price_min": price_min,
            "price_max": price_max,
            "free_cancellation": free_cancellation,
            "no_prepayment": no_prepayment,
            "meal_plan": meal_plan,
            "filters": filters,
            "limit": limit,
            "offset": offset,
            "country_market": country_market,
        }
        return await self._client.request("POST", "/v1/ota/booking/hotels", json=_drop_none(body))

    async def calendar(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        start: Optional[str] = None,
        days: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        single_room: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
        price_mode: Optional[Union[Literal["standard", "after_promotions"], str]] = None,
    ) -> "ApiResponse[t.BookingCalendarResponse]":
        """Price calendar — 61 dates per call.

        Booking.com forward horizon — 61 dates per call.

        `price` is Booking.com's displayed average nightly price for the
        requested occupancy, as Booking shows it to a visitor from
        `country_market` (default: the hotel's own country). It follows that
        market's price display. With `country_market: "FR"` (and other
        tax-inclusive European displays) it includes VAT and the local city
        tax for every adult in the party; with `country_market: "US"` city tax
        is left out, and at some properties VAT is too. Prices are rounded to
        whole currency units and carry no tax breakdown.

        By default (`price_mode: "after_promotions"`), every available night is
        re-priced from Booking's own search listing for the hotel, so `price` is
        the lowest payable price after promotions (matching the cheapest rate
        `POST /v1/ota/booking/rooms` returns for that night), with the calendar's
        pre-promotion figure in `standard_price`, the crossed-out price in
        `original_price`, and `on_promotion`, `discount_percent` and
        `deal_badges`. Some discounts show no crossed-out price; they are flagged
        by `on_promotion` with `original_price` null. Up to 62 days per call,
        12 base credits plus 1 credit per night priced from the listing.

        Pass `price_mode: "standard"` for Booking's pre-promotion calendar price
        (12 credits flat, up to 365 days). For full room-level after-promotion
        prices across up to 31 check-in dates in one call, use
        `POST /v1/ota/booking/rooms/calendar` (or `POST /v1/ota/booking/rooms`
        for a single stay).

        For 2+ adults, a night Booking recommends as two rooms is checked against the hotel's
        room grid when `single_room: true`: if a single room seats all adults, that single
        room's after-promotion price is returned (`price_source: "rooms"`); only nights with
        genuinely no single room that fits come back as `no_single_room` with
        `multi_room_price`.

        12 credits base (plus surcharges) when at least one night is priced or flagged
        `no_single_room`; free when the calendar is empty or every day is unpriced. A partial
        calendar (some priced nights) is charged for the nights priced. Sold-out rooms on `POST
        /v1/ota/booking/rooms` stay charged.

        Credits: 12, plus 1 per night priced after promotions (the default `price_mode`, up to
        62 days a call; 30 nights cost about 42). `price_mode: "standard"` is a flat 12 for up
        to 365 days. An empty calendar and failed requests are free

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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            single_room: Only price one room that seats every adult. Booking's calendar answers a party no single
                room fits that night with the cheapest set of rooms, summed (3 adults on a night with
                only Doubles: a 1-adult room plus a 2-adult room). With this on, those nights come back
                unpriced with `availability: no_single_room` and the summed figure in
                `multi_room_price`. Needs `rooms` 1 and `adults` 2 or more. Each smaller party is read
                too, so it adds 6 credits per adult below the party (3 adults: 12 + 12 = 24 credits).
                (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
            price_mode: `after_promotions` (default): each available night is re-priced from Booking's own
                search listing for the hotel, so `price` is the lowest price a guest pays that night
                after promotions (it matches the cheapest rate in `POST /v1/ota/booking/rooms`), with
                the calendar's figure in `standard_price`, Booking's crossed-out price in
                `original_price`, and `on_promotion`, `discount_percent` and `deal_badges`.
                `price_source` says where each night's price came from (`search`, `rooms` when verified
                for `single_room: true`, or `calendar` when the listing could not price it). Up to 62
                days per call; adds 1 credit per night priced from the listing. Pass `standard` for
                Booking's pre-promotion calendar price (12 credits, up to 365 days). (default
                'after_promotions')
        """
        body = {
            "pagename": pagename,
            "country": country,
            "start": start,
            "days": days,
            "currency": currency,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "single_room": single_room,
            "country_market": country_market,
            "price_mode": price_mode,
        }
        return await self._client.request("POST", "/v1/ota/booking", json=_drop_none(body))

    async def reviews(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        url: Optional[str] = None,
        skip: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[Union[Literal["MOST_RELEVANT", "NEWEST_FIRST", "OLDEST_FIRST", "SCORE_ASC", "SCORE_DESC"], str]] = None,
        text: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews for one property.

        Booking.com guest reviews for one property slug.

        Ratings are 0-10; each review keeps the guest, their country, the room type, the stay
        dates, and the property's reply. `text` filters by keyword server-side. That answer is
        billed like any other: only a reply with nothing in it is free.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-reviews

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`. Taken from `url` when it is given.
            country: Two-letter segment before the slug in that URL. (default 'us')
            url: A Booking.com hotel page link, instead of `pagename` and `country`.
            skip: Reviews to skip before this page. (default 0, 0..)
            limit: Reviews per page (Booking caps at 25). (default 10, 1..25)
            sort: One of Booking's own sort enums: `MOST_RELEVANT`, `NEWEST_FIRST`, `OLDEST_FIRST`,
                `SCORE_DESC` (highest scores first), `SCORE_ASC` (lowest first). (default
                'MOST_RELEVANT')
            text: Keyword filter Booking applies server-side.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "url": url,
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
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
        device: Optional[Union[Literal["desktop", "mobile"], str]] = None,
    ) -> "ApiResponse[t.BookingRoomsResponse]":
        """Room types and rate plans.

        Booking.com room types and rate plans for one stay window.

        Fills the gap left by `/v1/rooms`: Google's entity page frequently carries no room
        detail for the Booking.com row, so this goes to Booking directly.

        Prices come from the property page's room grid (`device: "desktop"`, 12 credits) or
        mobile room cards (`device: "mobile"`, 18 credits), enriched with room size and
        occupancy when Booking.com provides them.

        Each rate plan carries `tax_included` / `taxes_and_fees` from the page
        JSON (amount wins even when the excludes list is empty), `partner_offer`
        for third-party rows, `mobile_rate` when Booking.com explicitly labels a
        mobile-only discount, and a structured `discounts` breakdown. Partner
        `room_id` is set only when the row reliably ties to a parent room;
        otherwise it is null.

        Credits: 12 for `device: "desktop"` (default), 18 for `device: "mobile"` (failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/booking-rooms

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`, e.g. `moxy-boston-downtown` from
                `booking.com/hotel/us/moxy-boston-downtown.html`.
            check_in: First night of the stay, `YYYY-MM-DD`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
            device: Browser profile for the Booking.com page: `desktop` (default, 12 credits) or `mobile`
                (18 credits, requests the mobile web view to surface `Mobile-only price` discounts where
                offered). (default 'desktop')
        """
        body = {
            "pagename": pagename,
            "country": country,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "country_market": country_market,
            "device": device,
        }
        return await self._client.request("POST", "/v1/ota/booking/rooms", json=_drop_none(body))

    async def rooms_calendar(
        self,
        *,
        pagename: str,
        country: Optional[Union[t.Country, str]] = None,
        start: Optional[str] = None,
        days: Optional[int] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        single_room: Optional[bool] = None,
        country_market: Optional[Union[t.CountryMarket, str]] = None,
    ) -> "ApiResponse[t.BookingRoomsCalendarResponse]":
        """Room-level after-promotion prices across a date range.

        Room types and after-promotion rate plans across up to 31 check-in dates.

        One call prices the whole range for the `country_market` you ask for. With `nights` 1 and more than
        3 dates, a quick calendar check skips the dates that are sold out, which are not billed. Each date
        returns every room type and rate plan with `price` (after promotions), `original_price`,
        `on_promotion` and `discount_percent`. `tax_included` says whether `price` includes taxes
        and fees, and `free_cancellation` and `non_refundable` give the cancellation terms. `start_date` is
        accepted as an alias of `start`.

        12 credits for the first date fetched plus 5 for each further date fetched (sold-out
        dates skipped by the check are not billed, and a sweep with nothing in it is free).

        Credits: 12 for the first fetched night plus 5 for each further night fetched (up to 31
        dates, so at most 162; 7 dates cost up to 42). Dates the sold-out check skips are not
        billed. An empty sweep and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/booking-rooms-calendar

        Args:
            pagename: URL slug returned by `POST /v1/ota/booking/search`, e.g. `avenir-montmartre` from
                `booking.com/hotel/fr/avenir-montmartre.html`.
            country: Two-letter segment before the slug in that URL. (default 'us')
            start: First check-in date (defaults to today).
            days: Number of consecutive check-in dates to price (1-31). (default 7, 1..31)
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            single_room: Keep only rate plans whose room seats the full party (`fits_occupancy` true when
                occupancy is labelled). Nights where no single room seats all adults come back with
                `availability: no_single_room` and empty `rooms`. (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
        """
        body = {
            "pagename": pagename,
            "country": country,
            "start": start,
            "days": days,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "single_room": single_room,
            "country_market": country_market,
        }
        return await self._client.request(
            "POST",
            "/v1/ota/booking/rooms/calendar",
            json=_drop_none(body),
        )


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

        Add `city` to disambiguate brands, then store
        `recommended_match.property_id` for
        `POST /v1/ota/expedia`. It is null when only weak or ambiguous candidates
        were found. Expedia ids match Hotels.com's for newer properties only.
        An answer with no candidate in `matches` is free.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/expedia-search

        Args:
            name: Hotel name as a guest would search for it.
            city: Strongly recommended. Sent with the name to Expedia's search and used to rank same-brand
                hotels in other cities lower.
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
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["CA", "US"], str]] = None,
        rooms: Optional[bool] = None,
        country_market: Optional[Union[Literal["CA", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.ExpediaRatesResponse]":
        """Rooms, rate plans and headline for one stay window.

        Expedia's own rooms and rate plans.

        Each offer has the upstream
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
            children_ages: One age (0-17) per child.
            market: Expedia point-of-sale, which is how currency is selected - there is no currency field.
                `US` prices in USD on www.expedia.com, `CA` in CAD on www.expedia.ca. The display basis
                differs by market (the US room card leads with the stay total, CA with the nightly
                price), so compare within one market. (default 'US')
            rooms: Return every room type and rate plan. False returns the headline price only. Same credit
                cost. (default true)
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
            "children_ages": children_ages,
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

        Expedia guest reviews for one property.

        Ratings are 0-10 parsed from the upstream score label; the "Verified review" disclaimer
        and "Liked: …" themes ride in `labels`, exactly as Expedia publishes them. Page by
        `start_index += size`.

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

        Add `city` to disambiguate common brands, then store `recommended_match.property_id` for
        headline-price and room calls. It is null when only weak or ambiguous candidates were
        found. An answer with no candidate in `matches` is free.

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
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        country_market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.HotelsPriceResponse]":
        """Headline price for one stay window.

        Hotels.com headline price for one stay window.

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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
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
            "children_ages": children_ages,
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

        Hotels.com guest reviews for one property.

        The same reviews Expedia answers, with the Hotels.com point-of-sale. Page by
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
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["AU", "CA", "DE", "EU", "FR", "GB", "IE", "IT", "NL", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[t.HotelsRoomsResponse]":
        """Room types and rate plans.

        Hotels.com room types and rate plans for one stay window.

        The same answer as `/v1/ota/hotels` with the room grid included. Each
        rate plan keeps its
        `price` (the card's lead price; on the US and DE points-of-sale the stay
        total including taxes and fees) and adds the labelled `total` and
        `nightly`, a derived `taxes_and_fees`, the payment model and the
        inventory source.

        Heavier than the headline price, so use it on the dates that matter rather than sweeping
        a horizon.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hotels-rooms

        Args:
            property_id: Numeric id returned by `POST /v1/ota/hotels/search`, or from
                `hotels.com/h38766175.Hotel-Information` (not the legacy `ho…` number).
            check_in: First night of the stay, `YYYY-MM-DD`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            market: Point-of-sale; also selects the currency. (default 'US')
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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

        No partner credentials are needed. Add `city` to disambiguate common brands, then store
        `recommended_match.property_id` for room and rate-plan calls. It is null when only weak
        or ambiguous candidates were found. An answer with no candidate in `matches` is free.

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
        children_ages: Optional[List[int]] = None,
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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            rooms: Rooms requested. (default 1, 1..8)
            currency: One of 40 supported. Unlike Hotels.com these ARE comparable — Agoda converts one
                underlying rate. (default 'USD')
            tax_breakdown: Also read Agoda's "per night before taxes" view and return each offer's
                `price_before_taxes` plus the derived stay `taxes_and_fees` (with its own provenance).
                Doubles the upstream request; same credit cost. (default false)
            probe_min_stay: Agoda answers a minimum-stay restriction as "sold out" (measured: Moxy Boston 2026-10-20
                is sold out at 1-4 nights and priced at 7, the minimum Booking and Expedia state). When
                Agoda says sold out, re-ask the same check-in at 2, 3, 4, 5 and 7 nights and report
                `availability: min_stay` with `min_stay_quote` if one prices. False keeps Agoda's flag
                as is. (default true)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour.
        """
        body = {
            "property_id": property_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
            "rooms": rooms,
            "currency": currency,
            "tax_breakdown": tax_breakdown,
            "probe_min_stay": probe_min_stay,
            "country_market": country_market,
        }
        return await self._client.request("POST", "/v1/ota/agoda", json=_drop_none(body))

    async def reviews(
        self,
        *,
        property_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "rating_high", "rating_low", "helpful"], str]] = None,
        providers: Optional[List[Union[Literal["agoda", "booking"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews: Agoda's own and Booking.com-sourced.

        Agoda guest reviews for one property id, newest first by default.

        Agoda shows Booking.com's reviews next to its own; each row says which in `provider`.
        Agoda pages per provider (a page of 10 holds up to 10 of each); `providers` filters
        after the fetch. Ratings 0-10; the property's reply and its date ride on the row.
        `total` (page 1 only) is Agoda's combined count across providers.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/agoda-reviews

        Args:
            property_id: Numeric id from `POST /v1/ota/agoda/search`, or the `hotel_id` in an Agoda URL.
            page: Page, from 1. (default 1, 1..500)
            page_size: Reviews per page per provider. (default 10, 1..50)
            sort: Agoda's own sort options. (default 'recent')
            providers: Keep only these providers' reviews.
        """
        body = {
            "property_id": property_id,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "providers": providers,
        }
        return await self._client.request("POST", "/v1/ota/agoda/reviews", json=_drop_none(body))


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

        `types` picks the kinds of place (hotels by
        default; any of `hotel`, `restaurant`, `attraction`) and every match
        carries its `type` and `geo_id`. Add `city` to rank same-name places
        elsewhere lower, then store `recommended_match.location_id` for
        `/v1/ota/tripadvisor/reviews` (any type) or `POST /v1/ota/tripadvisor`
        (hotels). It is null when only weak or ambiguous candidates were found.
        An answer with no candidate in `matches` is free.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripadvisor-search

        Args:
            name: Place name as a visitor would search for it (`query` is accepted as an alias).
            city: Strongly recommended. Sent with the name to Tripadvisor's search and used to rank same-
                name places in other cities lower.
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
                bed. Any value 1-8 works. (default 2, 1..8)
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

        **Standard paging**: one upstream page per request. Ratings are 0-5; each review keeps the author, trip type,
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

        Returns name, type, link, street address, coordinates, review count, the **rating
        breakdown** (count per star, from Tripadvisor's own rating filter) and the rating it
        averages to (`rating_basis`), **sub-ratings** (hotels: value, rooms, location,
        cleanliness, service, sleep quality; restaurants: food, service, value, atmosphere;
        averaged over the newest 20 reviews that rated them, see `sub_ratings_basis`) and photos
        (the main photo plus recent review photos).

        Phone, website, email, hours, ranking, awards, price, cuisines, category, amenities,
        description and timezone are empty: Tripadvisor no longer serves them, and `warnings`
        says so. A place with no reviews answers 404.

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
                `hostelworld.com/pwa/hosteldetails.php/88047/...`.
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

    async def reviews(
        self,
        *,
        property_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "oldest", "rating_high", "rating_low"], str]] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Hostel guest reviews with sub-ratings and property replies.

        Hostelworld guest reviews for one property id or URL, newest first by default. Ratings
        are on Hostelworld's 0-10 scale, with category sub-ratings (value, safety, location,
        staff, atmosphere, cleanliness, facilities) and the property's `management_reply` when
        present.

        Credits: 2 per page of reviews (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hostelworld-reviews

        Args:
            property_id: Numeric Hostelworld property id (e.g. `282310`) or full Hostelworld property URL (e.g.
                `https://www.hostelworld.com/hostels/p/282310/mad-monkey-nacpan-beach/`).
            page: Page, from 1. (default 1, 1..500)
            page_size: Reviews per page. (default 10, 1..50)
            sort: Hostelworld's own sort options. (default 'recent')
            language: Optional ISO language filter (e.g. `en`, `es`, `de`). Omit to return reviews in all
                languages.
        """
        body = {
            "property_id": property_id,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "language": language,
        }
        return await self._client.request("POST", "/v1/ota/hostelworld/reviews", json=_drop_none(body))


class AsyncAirbnb:
    """Airbnb: https://scrapercompany.com/airbnb-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def reviews(
        self,
        *,
        listing_id: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "relevant", "rating_high", "rating_low"], str]] = None,
        airbnb_domain: Optional[Union[t.AirbnbDomain, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Listing reviews with the host's replies.

        Airbnb listing reviews.

        Ratings 1-5; the host's reply is
        `management_reply`, dated to the month (`YYYY-MM`) because that is all
        Airbnb publishes. Page with `next_page_token` (the next `offset`).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/airbnb-reviews

        Args:
            listing_id: Numeric Airbnb listing id: the number in `https://www.airbnb.com/rooms/<id>`, or
                `properties[].id` from `/v1/serp/airbnb`.
            offset: Rows to skip; page by `offset += limit` or use `next_page_token`. (default 0, 0..)
            limit: Reviews per page. (default 24, 1..50)
            sort: Airbnb's own review sorts. (default 'recent')
            airbnb_domain: Airbnb domain to ask. (default 'airbnb.com')
        """
        body = {
            "listing_id": listing_id,
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "airbnb_domain": airbnb_domain,
        }
        return await self._client.request("POST", "/v1/ota/airbnb/reviews", json=_drop_none(body))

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
        amenities: Optional[Union[str, List[str]]] = None,
        next_page_token: Optional[str] = None,
        zero_retention: Optional[bool] = None,
    ) -> "ApiResponse[t.AirbnbSearchResponse]":
        """Airbnb search, SERP-compatible.

        Search Airbnb with the standard SERP API request names and response hierarchy.

        Use `next_page_token` from the response for the next page. The same engine is also
        available at the standard SERP API GET-style `/api/v1/search?engine=airbnb`.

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
            amenities: Comma-separated or list of Airbnb amenity keys, such as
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
                the default currency. `airbnb.ca`, `airbnb.com` and `airbnb.co.uk` all work. (default
                'airbnb.com')
            months: Calendar months to return, starting at `start_month` (default 3). (default 3, 1..12)
            start_month: First month, 1-12. Defaults to the current month.
            start_year: Year of `start_month`. Defaults to the current year.
            price_nights: `none`: availability only (one upstream request). `sample`: quote `max_price_quotes`
                check-in dates spread evenly over the valid ones (default 12). `all`: quote every valid
                check-in date in order, up to `max_price_quotes` (default and maximum 92). Each quote is
                one credit. (default 'sample')
            include_listing: Add title, property type, rating, capacity and coordinates. No extra credits. (default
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
                the default currency. `airbnb.ca`, `airbnb.com` and `airbnb.co.uk` all work. (default
                'airbnb.com')
            price_nights: ScraperCompany addition. Default `none` returns exactly the standard SERP API fields at
                the base cost. `none`: availability only (one upstream request). `sample`: quote
                `max_price_quotes` check-in dates spread evenly over the valid ones (default 12). `all`:
                quote every valid check-in date in order, up to `max_price_quotes` (default and maximum
                92). Each quote is one credit. (default 'none')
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
        children_ages: Optional[List[int]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[t.VrboSearchResponse]":
        """Vacation-rental listings with stay prices.

        Search Vrbo by destination and dates.

        Returns Vrbo's recommended listings with the numeric `property_id` that
        `POST /v1/ota/vrbo` quotes, the listing id and URL, and Vrbo's own nightly
        and stay prices. Page past the first 50 with `offset` (`limit=50,
        offset=50` is page two).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-search

        Args:
            destination: Place as a guest would type it, e.g. `South Lake Tahoe, California`. Vrbo resolves it to
                a region.
            check_in: First night of the stay, `YYYY-MM-DD`. Also accepted as `check_in_date`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins. Also accepted
                as `check_out_date`.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            children_ages: One age (0-17) per child.
            limit: Maximum listings to return, in Vrbo's recommended order. (default 20, 1..50)
            offset: Listings to skip, for paging past the first 50: `limit=50, offset=50` is the second
                page. Each page is its own request. (default 0, 0..1000)
            market: Vrbo / Expedia Group vacation-rental point-of-sale: `US` (vrbo.com, USD), `AU`
                (stayz.com.au, AUD), `FR` (abritel.fr, EUR), `DE` (fewo-direkt.de, EUR), `NZ`
                (bookabach.co.nz, NZD). (default 'US')
        """
        body = {
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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
        url: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
        retry_min_stay: Optional[bool] = None,
    ) -> "ApiResponse[t.VrboQuoteResponse]":
        """Stay quote for one vacation rental.

        A Vrbo stay quote: nightly and total price, fees and payment model.

        The total is Vrbo's own figure and `fees_included` repeats its "All fees
        included" label; Vrbo does not itemise cleaning and service fees and
        taxes there, so they are not invented here. A stay Vrbo
        will not sell as asked (minimum stay, dates taken) returns
        `available: false` with Vrbo's reason, billed like any other answer.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-quote

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            property_id: Numeric id returned by `POST /v1/ota/vrbo/search` (`property_id` on each listing). Not
                the id in the Vrbo URL.
            listing_id: The listing id in a Vrbo / regional brand URL, e.g. `20218736ha`, `9210340`,
                `11952963a`. Resolved to `property_id` with one page load.
            url: A Vrbo, Stayz (`stayz.com.au`), Abritel (`abritel.fr`), FeWo-direkt (`fewo-direkt.de`)
                or Bookabach (`bookabach.co.nz`) listing URL. Infers `market` when not explicitly set.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..28)
            adults: Guests (adults). (default 2, 1..16)
            children_ages: One age (0-17) per child.
            market: Vrbo / regional point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when
                omitted. (default 'US')
            retry_min_stay: When the source answers `availability: min_stay`, price that minimum stay once more and
                return it as `property.min_stay_quote` (its own dates, nights and provenance). The stay
                you asked for is never replaced. One extra upstream call, only when a minimum stay
                applies. (default false)
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Per-date availability and stay rules for one rental.

        Vrbo's own calendar for one listing: 12 months by default (up to 24).

        Each date says whether it is `available`, whether a stay may start
        (`checkin_allowed`) or end (`checkout_allowed`) on it with Vrbo's reason
        when not (`checkin_rule`: `not_available`, `min_prior_notification`,
        `changeover_exclusion`, ...), and the minimum and maximum stay starting
        that day. An unavailable date is only that: Vrbo does not say whether a
        guest booked it or the owner blocked it.

        `include_prices=true` adds the date picker's nightly figure per date,
        labelled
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
            listing_id: The listing id in a Vrbo / regional brand URL, e.g. `20218736ha` or `9210340`. Resolved
                to `property_id` with one page load.
            url: A Vrbo, Stayz, Abritel, FeWo-direkt or Bookabach listing URL, e.g.
                `https://www.vrbo.com/20218736ha` or `https://www.stayz.com.au/holiday-rental/p9210340`.
                Its listing id and market are resolved automatically.
            start_date: First date of the calendar (default today). Not in the past.
            months: Months of dates from `start_date` (default 12, at most 24: Vrbo's calendar reaches about
                730 days ahead). More than 12 months costs more credits. (default 12, 1..24)
            include_prices: Add Vrbo's date-picker nightly price to each date. These are indicative, not quotes:
                they do not match the stay price `POST /v1/ota/vrbo` returns. Costs more credits.
                (default false)
            market: Vrbo / regional point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when
                omitted. (default 'US')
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

    async def reviews(
        self,
        *,
        property_id: Optional[str] = None,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
        size: Optional[int] = None,
        start_index: Optional[int] = None,
        market: Optional[Union[Literal["AU", "DE", "FR", "NZ", "US"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews with the owner's replies.

        Vrbo guest reviews. Ratings 0-10; each owner reply is dated. Page by
        `start_index += size`.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vrbo-reviews

        Args:
            property_id: Numeric id from `POST /v1/ota/vrbo/search`.
            listing_id: The listing id in a Vrbo / regional URL, e.g. `20218736ha` or `9210340`.
            url: A Vrbo, Stayz, Abritel, FeWo-direkt or Bookabach listing URL.
            size: Reviews per page. (default 10, 1..25)
            start_index: Row to start from; page by `start_index += size`. (default 0, 0..)
            market: Point-of-sale (`US`, `AU`, `FR`, `DE`, `NZ`). Inferred from `url` when omitted. (default
                'US')
        """
        body = {
            "property_id": property_id,
            "listing_id": listing_id,
            "url": url,
            "size": size,
            "start_index": start_index,
            "market": market,
        }
        return await self._client.request("POST", "/v1/ota/vrbo/reviews", json=_drop_none(body))


class AsyncOfficial:
    """Official hotel sites (direct rates): https://scrapercompany.com/hotel-direct-rates-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rates(
        self,
        *,
        url: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        children: Optional[int] = None,
        children_ages: Optional[List[int]] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        qualified_rates: Optional[List[Union[Literal["aaa", "senior", "government"], str]]] = None,
        promo_code: Optional[str] = None,
    ) -> "ApiResponse[t.OfficialResponse]":
        """Rates from the hotel's own booking engine.

        Rates from the hotel's own booking engine.

        The hotel website is resolved to its booking page, then the booking
        engine is detected automatically: over 50 are supported, with more added
        regularly. The caller never chooses a vendor.
        ``property_id`` is the rental or property key when ``property_ref`` ends
        in one: the part after the last slash. Other engines leave it null.
        ``property_ref`` itself is unchanged.
        Every rate carries `access_type` and the loyalty fields
        (`loyalty_program`, `points`, `cash_component`,
        `member_discount_vs_public`); the response's `loyalty` object summarises
        public vs member vs points for the property. Chain rates also carry the
        brand's own `rate_code`, a normalised `rate_category` (`bar`, `rack`,
        `advance_purchase`, `member`, `points`, `package`, `promo`,
        `qualified`, `unknown`) with its `rate_category_source`, and
        `refundable` / `meal_plan` where the brand states them; every other
        engine is labelled from its rate names.

        Credits: 4, or 19 for the few hotel sites that need more work to read;
        `x-credits-charged` shows what a call cost. Failed requests are free.

        Reference: https://scrapercompany.com/docs/reference/official

        Args:
            url: The hotel's public homepage or property page. The API finds its booking link and detects
                the booking engine automatically; a direct booking URL is also accepted.
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. Two is the hotel default; pass one for a hostel, which is priced per
                bed. Any value 1-8 works. (default 2, 1..8)
            rooms: Rooms requested. (default 1, 1..8)
            children: Children besides `adults`, ages in `children_ages`; 422 if the hotel cannot price
                children. (default 0, 0..6)
            children_ages: One age (0-17) per child.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            qualified_rates: Also shop these eligibility-restricted rates where the hotel's engine offers them
                (Hilton, Marriott, Radisson): `aaa`, `senior`, `government`. They come back with
                `access_type: "qualified"` and `rate_category: "qualified"`, never count as the public
                price, and add 1 credit per type the engine searched. `qualified_rates` in the response
                says which were searched.
            promo_code: Promotional or voucher code for special rates, where the hotel's booking engine takes
                one. A code in the booking link you send is used too; this field wins when both are
                given. Letters, digits, `_` and `-` only (anything else is a 422). Rates a code unlocks
                come back with `access_type: "promo"` and never replace `cheapest_rate`. Without a code
                you get public rates only.
        """
        body = {
            "url": url,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "children": children,
            "children_ages": children_ages,
            "currency": currency,
            "qualified_rates": qualified_rates,
            "promo_code": promo_code,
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
        children_ages: Optional[List[int]] = None,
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
                bed. Any value 1-8 works. (default 2, 1..8)
            children_ages: One age (0-17) per child.
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            booking_pagename: Booking slug. Omit to skip Booking entirely.
            booking_country: Two-letter segment before the slug in the Booking URL. (default 'us')
            hotels_property_id: Hotels.com numeric id from `POST /v1/ota/hotels/search`. Omit to skip Hotels.com.
            hotels_market: Hotels.com point-of-sale; also picks its currency. (default 'US')
            agoda_property_id: Agoda numeric id from `POST /v1/ota/agoda/search`. Omit to skip Agoda.
            expedia_property_id: Expedia numeric id from `POST /v1/ota/expedia/search`. Omit to skip Expedia.
            expedia_market: Expedia point-of-sale; also picks its currency. (default 'US')
            agoda_probe_min_stay: Re-ask a sold-out Agoda stay at 2..7 nights to tell a minimum-stay restriction from a
                sell-out (Agoda reports both as sold out). Up to six extra Agoda calls per sold-out row,
                so off by default here; `POST /v1/ota/agoda` probes by default. (default false)
            country_market: Visitor country (point of sale), two letters, e.g. `GB`. Booking and Agoda price by the
                visitor's country - measured 2026-10-03, Booking showed a GB visitor 321 USD where US
                and CA visitors saw 276 for the same night - so this asks for the price a visitor from
                that country sees. The answer's `point_of_sale` block echoes it, with a `warning` when
                the price could not be confirmed as seen from that country (it may then be the default
                market's). Omit for the previous behaviour. In a comparison it applies to Booking and
                Agoda, and becomes `hotels_market`/`expedia_market` when those are not given and the
                source sells that point-of-sale.
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children_ages": children_ages,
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
            callback_url: Optional public HTTPS endpoint. A signed `job.completed` event is POSTed after the batch
                finishes. Verify `x-scrapercompany-signature` with the enabled HTTPS webhook secret for
                this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`. A submission is rejected
                with 503 when callback signing is not enabled.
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


class AsyncAmadeus:
    """Amadeus compatibility: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def flight_offers(
        self,
        *,
        originLocationCode: str,
        destinationLocationCode: str,
        departureDate: str,
        returnDate: Optional[str] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        infants: Optional[int] = None,
        travelClass: Optional[Union[Literal["ECONOMY", "PREMIUM_ECONOMY", "BUSINESS", "FIRST"], str]] = None,
        nonStop: Optional[bool] = None,
        includedAirlineCodes: Optional[List[str]] = None,
        excludedAirlineCodes: Optional[List[str]] = None,
        maxPrice: Optional[float] = None,
        currencyCode: Optional[str] = None,
        max: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amadeus-compatible Flight Offers Search (v2/shopping/flight-offers).

        Drop-in replacement for retired Amadeus Self-Service Flight Offers Search (`GET
        /v2/shopping/flight-offers`).

        Accepts Amadeus parameter names (`originLocationCode`, `destinationLocationCode`,
        `departureDate`, `returnDate`, `adults`, `children`, `infants`, `travelClass`,
        `nonStop`, `includedAirlineCodes`, `excludedAirlineCodes`, `maxPrice`,
        `currencyCode`, `max`) and returns Amadeus-shaped `flight-offer` JSON with
        `itineraries[].segments[]`, ISO-8601 durations, string prices, and
        `dictionaries.carriers`.

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amadeus-flight-offers

        Args:
            originLocationCode: 3-letter IATA origin airport code (e.g. `JFK`).
            destinationLocationCode: 3-letter IATA destination airport code (e.g. `LAX`).
            departureDate: Outbound departure date (`YYYY-MM-DD`).
            returnDate: Optional return date (`YYYY-MM-DD`). Omit for one-way.
            adults: Number of adult passengers (1-9). (default 1, 1..9)
            children: Number of child passengers (0-9). (default 0, 0..9)
            infants: Number of infant passengers (0-9). (default 0, 0..9)
            travelClass: Cabin class. (default 'ECONOMY')
            nonStop: When true, return only nonstop flights. (default false)
            includedAirlineCodes: Optional list of 2-letter IATA airline codes to include.
            excludedAirlineCodes: Optional list of 2-letter IATA airline codes to exclude.
            maxPrice: Optional maximum total price filter.
            currencyCode: 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
            max: Maximum flight offers to return (1-250). (default 50, 1..250)
        """
        body = {
            "originLocationCode": originLocationCode,
            "destinationLocationCode": destinationLocationCode,
            "departureDate": departureDate,
            "returnDate": returnDate,
            "adults": adults,
            "children": children,
            "infants": infants,
            "travelClass": travelClass,
            "nonStop": nonStop,
            "includedAirlineCodes": includedAirlineCodes,
            "excludedAirlineCodes": excludedAirlineCodes,
            "maxPrice": maxPrice,
            "currencyCode": currencyCode,
            "max": max,
        }
        return await self._client.request("POST", "/v1/amadeus/flight_offers", json=_drop_none(body))

    async def cheapest_dates(
        self,
        *,
        origin: str,
        destination: str,
        departureDate: str,
        oneWay: Optional[bool] = None,
        duration: Optional[int] = None,
        dateWindowDays: Optional[int] = None,
        maxPrice: Optional[float] = None,
        currencyCode: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amadeus-compatible Flight Cheapest Date Search (v1/shopping/flight-dates).

        Drop-in replacement for retired Amadeus Self-Service Flight Cheapest Date Search (`GET
        /v1/shopping/flight-dates`).

        Scans departure dates around `departureDate` and returns Amadeus-shaped
        `flight-date` objects sorted cheapest-first.

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amadeus-cheapest-dates

        Args:
            origin: 3-letter IATA origin airport code.
            destination: 3-letter IATA destination airport code.
            departureDate: Center departure date (`YYYY-MM-DD`).
            oneWay: When true, scan one-way fares. (default false)
            duration: Sets the return date: `departureDate` plus this many days. Every scanned departure keeps
                that return date, so trip length varies; read `returnDate` (ignored when `oneWay` is
                true). (default 5)
            dateWindowDays: Number of departure days to scan around `departureDate` (3-60). (default 14, 3..60)
            maxPrice: Optional maximum price filter.
            currencyCode: 3-letter ISO currency code. (default 'USD')
        """
        body = {
            "origin": origin,
            "destination": destination,
            "departureDate": departureDate,
            "oneWay": oneWay,
            "duration": duration,
            "dateWindowDays": dateWindowDays,
            "maxPrice": maxPrice,
            "currencyCode": currencyCode,
        }
        return await self._client.request("POST", "/v1/amadeus/cheapest_dates", json=_drop_none(body))

    async def price_metrics(
        self,
        *,
        originIataCode: str,
        destinationIataCode: str,
        departureDate: str,
        currencyCode: Optional[str] = None,
        returnDate: Optional[str] = None,
        oneWay: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amadeus-compatible Flight Price Analysis (v1/analytics/itinerary-price-metrics).

        Drop-in replacement for retired Amadeus Self-Service Flight Price Analysis (`GET
        /v1/analytics/itinerary-price-metrics`).

        Returns MINIMUM, FIRST, MEDIUM, THIRD, and MAXIMUM price quartiles from live itineraries
        plus Google Flights price insights (`low`/`typical`/`high`).

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amadeus-price-metrics

        Args:
            originIataCode: 3-letter IATA origin airport code.
            destinationIataCode: 3-letter IATA destination airport code.
            departureDate: Departure date (`YYYY-MM-DD`).
            currencyCode: 3-letter ISO currency code. (default 'USD')
            returnDate: Return date (`YYYY-MM-DD`) to analyze round-trip prices. Needed when `oneWay` is false.
            oneWay: True for one-way prices, false for round-trip prices (send `returnDate` too). Defaults
                to one-way unless `returnDate` is given.
        """
        body = {
            "originIataCode": originIataCode,
            "destinationIataCode": destinationIataCode,
            "departureDate": departureDate,
            "currencyCode": currencyCode,
            "returnDate": returnDate,
            "oneWay": oneWay,
        }
        return await self._client.request("POST", "/v1/amadeus/price_metrics", json=_drop_none(body))


class AsyncAttractions:
    """Attractions: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def calendar(
        self,
        *,
        park: Optional[str] = None,
        url: Optional[str] = None,
        start_date: Optional[str] = None,
        days: Optional[int] = None,
        include_capacity: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Ticket price and status for every visit date at a park.

        A theme park's day tickets for every visit date in a range.

        Name the park by `park` id (from GET /v1/attractions/parks) or by its website `url`.
        Each date has a `status` (`open`, `closed`, `sold_out`, or `unavailable` when the park's
        shop lists nothing for it), the headline `price` (the cheapest adult or one-price day
        ticket; free tickets never count), `availability` where the park shows it, and every
        ticket with `price`, `price_before_tax`, `tax` and `list_price` (the gate or
        undiscounted price). `summary.cheapest_dates` lists the lowest priced open dates. Prices
        are in the park's own currency.

        With `include_capacity`, each date also carries `capacity`: the park's
        daily capacity (`total`), tickets sold (`sold`), `remaining` and
        `percent_available`, each only where the park's shop states it (null
        otherwise, and the whole object null for parks that show none).

        Credits: 4 per started 31 days, plus 2 per started 31 days with include_capacity (a
        calendar with no priced date, an unknown park and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/attractions-calendar

        Args:
            park: Park id from GET /v1/attractions/parks, e.g. `dollywood` or `alton-towers`.
            url: The park's website or ticket-shop URL, instead of `park`. Parks sharing one site are
                told apart by path (`https://www.sixflags.com/knotts`).
            start_date: First visit date, `YYYY-MM-DD`; defaults to today where the park is.
            days: Visit dates to return from start_date, 1 to 92. Each started 31 days is billed
                separately. (default 31, 1..92)
            include_capacity: Also return each date's capacity numbers (daily capacity, tickets sold, remaining,
                percent available) where the park's shop states them. Only for parks whose `capacity` is
                true in GET /v1/attractions/parks (others answer 422, free). Adds 2 credits per started
                31 days. (default false)
        """
        body = {
            "park": park,
            "url": url,
            "start_date": start_date,
            "days": days,
            "include_capacity": include_capacity,
        }
        return await self._client.request("POST", "/v1/attractions/calendar", json=_drop_none(body))

    async def attraction_parks(self) -> "ApiResponse[Dict[str, Any]]":
        """The theme parks the calendar covers.

        Every park /v1/attractions/calendar serves: its `id` (pass it as
        `park`), name, operator, country, time zone, currency and website.
        Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/attraction-parks
        """
        return await self._client.request("GET", "/v1/attractions/parks")


class AsyncAviation:
    """Aviation: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def registration(
        self,
        *,
        n_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """FAA aircraft registration by N-number.

        Current FAA registration: owner, make/model, serial, engine, airworthiness and
        certificate dates.

        Read live. Only when the FAA registry blocks us or cannot be reached is
        the record answered from the FAA's daily releasable database, marked
        `data_source`, `data_as_of`, `partial` and `unavailable_fields`.

        Credits: 2 (a number with no current registration and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-registration

        Args:
            n_number: US registration number, e.g. N172SP (the N is optional in the source's own form but
                required here).
        """
        body = {
            "n_number": n_number,
        }
        return await self._client.request("POST", "/v1/aircraft/registration", json=_drop_none(body))

    async def documents(
        self,
        *,
        n_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """FAA recent aircraft document-index receipts.

        FAA document-index receipts for one N-number, last 180 days.

        Each row carries collateral, document type, party (when the public page publishes it)
        and receipt date. This is not a title opinion and not a complete chain: the FAA
        publishes only the last 180 days here.

        Credits: 2 (an empty window and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-documents

        Args:
            n_number: US registration number, e.g. N172SP (the N is optional in the source's own form but
                required here).
        """
        body = {
            "n_number": n_number,
        }
        return await self._client.request("POST", "/v1/aircraft/documents", json=_drop_none(body))

    async def records(
        self,
        *,
        n_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """FAA registration plus recent document-index receipts.

        Current registration and last-180-day FAA document receipts in one call. The
        registration is complete; the document window is not a full title chain.

        Credits: 4 (a number with no current registration and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-records

        Args:
            n_number: US registration number, e.g. N172SP (the N is optional in the source's own form but
                required here).
        """
        body = {
            "n_number": n_number,
        }
        return await self._client.request("POST", "/v1/aircraft/records", json=_drop_none(body))

    async def search(
        self,
        *,
        dataset: Optional[Union[Literal["registered", "deregistered", "reserved", "dealers", "documents", "models", "engines"], str]] = None,
        n_number: Optional[str] = None,
        serial_number: Optional[str] = None,
        mode_s_hex: Optional[str] = None,
        name: Optional[str] = None,
        manufacturer: Optional[str] = None,
        model: Optional[str] = None,
        mfr_mdl_code: Optional[str] = None,
        engine_manufacturer: Optional[str] = None,
        eng_mfr_mdl: Optional[str] = None,
        state: Optional[str] = None,
        city: Optional[str] = None,
        zip: Optional[str] = None,
        country: Optional[str] = None,
        export_country: Optional[str] = None,
        type_aircraft: Optional[Union[Literal["Glider", "Balloon", "Blimp/Dirigible", "Fixed Wing Single-Engine", "Fixed Wing Multi-Engine", "Rotorcraft", "Weight-Shift-Control", "Powered Parachute", "Gyroplane", "Hybrid Lift", "Other"], str]] = None,
        type_engine: Optional[Union[Literal["None", "Reciprocating", "Turbo-prop", "Turbo-shaft", "Turbo-jet", "Turbo-fan", "Ramjet", "2 Cycle", "4 Cycle", "Unknown", "Electric", "Rotary"], str]] = None,
        type_registrant: Optional[Union[Literal["Individual", "Partnership", "Corporation", "Co-Owned", "Government", "LLC", "Non-Citizen Corporation", "Non-Citizen Co-Owned"], str]] = None,
        status_code: Optional[str] = None,
        reservation_type: Optional[str] = None,
        certificate_number: Optional[str] = None,
        expired: Optional[bool] = None,
        collateral: Optional[str] = None,
        document_type: Optional[str] = None,
        document_id: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        seats_from: Optional[int] = None,
        seats_to: Optional[int] = None,
        engines_from: Optional[int] = None,
        engines_to: Optional[int] = None,
        horsepower_from: Optional[int] = None,
        horsepower_to: Optional[int] = None,
        thrust_from: Optional[int] = None,
        thrust_to: Optional[int] = None,
        expiration_from: Optional[str] = None,
        expiration_to: Optional[str] = None,
        certificate_issue_from: Optional[str] = None,
        certificate_issue_to: Optional[str] = None,
        cancel_from: Optional[str] = None,
        cancel_to: Optional[str] = None,
        reserved_from: Optional[str] = None,
        reserved_to: Optional[str] = None,
        received_from: Optional[str] = None,
        received_to: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search the FAA aircraft registry.

        Search every US-registered aircraft (or the deregistered, reserved, dealer,
        document-index, aircraft-model or engine-model tables) by N-number, owner name,
        manufacturer, model, state, city, ZIP, year, type, seats, horsepower, status and dates.
        Up to 100 records a page, with the total. 2 credits a page; a page with no records is
        free.

        From the FAA's daily releasable database: as fresh as the FAA's last working-day file
        (``data_as_of``). Owners the FAA withholds are blank. For one aircraft's live record use
        ``/v1/aircraft/registration``.

        Credits: 2 a page (a page with no records and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/aircraft-search

        Args:
            dataset: registered (current registrations), deregistered, reserved (N-numbers), dealers,
                documents (FAA document index), models (aircraft model reference) or engines (engine
                model reference). (default 'registered')
            n_number: Tail number, e.g. N172SP (the N is optional).
            serial_number: Manufacturer serial number, exact.
            mode_s_hex: Mode S code, hex (ICAO 24-bit address).
            name: Owner, registrant, dealer or document party: names starting with this. Individuals are
                LAST FIRST.
            manufacturer: Aircraft manufacturer, starting with this.
            model: Aircraft model, starting with this.
            mfr_mdl_code: FAA aircraft model code.
            engine_manufacturer: Engine manufacturer, starting with this.
            eng_mfr_mdl: FAA engine model code (engines dataset).
            state: Two-letter state.
            city: Owner's or dealer's city, exact (e.g. AUSTIN).
            zip: Five-digit ZIP code.
            country: FAA country code, e.g. US.
            export_country: Deregistered: country exported to.
            type_aircraft: Aircraft type, as the FAA labels it.
            type_engine: Engine type, as the FAA labels it.
            type_registrant: Who the aircraft is registered to.
            status_code: FAA status code, e.g. V (valid).
            reservation_type: Reserved: FAA reservation type, e.g. AA.
            certificate_number: Dealers: certificate number.
            expired: Dealers: only expired (true) or current (false).
            collateral: Documents: collateral as the FAA writes it.
            document_type: Documents: BOS, S/A, REL, ...
            document_id: Documents: FAA document id, exact.
            year_from: Year manufactured, from.
            year_to: Year manufactured, up to.
            seats_from: Seats, from.
            seats_to: Seats, up to.
            engines_from: Number of engines, from.
            engines_to: Number of engines, up to.
            horsepower_from: Engine horsepower, from.
            horsepower_to: Engine horsepower, up to.
            thrust_from: Engine thrust in pounds, from.
            thrust_to: Engine thrust in pounds, up to.
            expiration_from: YYYY-MM-DD
            expiration_to: Registration expiration date, up to (YYYY-MM-DD).
            certificate_issue_from: Certificate issue date, from (YYYY-MM-DD).
            certificate_issue_to: Certificate issue date, up to (YYYY-MM-DD).
            cancel_from: Deregistered: cancel date, from.
            cancel_to: Deregistered: cancel date, up to (YYYY-MM-DD).
            reserved_from: Reserved: date reserved, from (YYYY-MM-DD).
            reserved_to: Reserved: date reserved, up to (YYYY-MM-DD).
            received_from: Documents: received date, from.
            received_to: Documents: received date, up to (YYYY-MM-DD).
            limit: Records per page (up to 100). (default 50, 1..100)
            page: Page number, from 1. (default 1, 1..10000)
        """
        body = {
            "dataset": dataset,
            "n_number": n_number,
            "serial_number": serial_number,
            "mode_s_hex": mode_s_hex,
            "name": name,
            "manufacturer": manufacturer,
            "model": model,
            "mfr_mdl_code": mfr_mdl_code,
            "engine_manufacturer": engine_manufacturer,
            "eng_mfr_mdl": eng_mfr_mdl,
            "state": state,
            "city": city,
            "zip": zip,
            "country": country,
            "export_country": export_country,
            "type_aircraft": type_aircraft,
            "type_engine": type_engine,
            "type_registrant": type_registrant,
            "status_code": status_code,
            "reservation_type": reservation_type,
            "certificate_number": certificate_number,
            "expired": expired,
            "collateral": collateral,
            "document_type": document_type,
            "document_id": document_id,
            "year_from": year_from,
            "year_to": year_to,
            "seats_from": seats_from,
            "seats_to": seats_to,
            "engines_from": engines_from,
            "engines_to": engines_to,
            "horsepower_from": horsepower_from,
            "horsepower_to": horsepower_to,
            "thrust_from": thrust_from,
            "thrust_to": thrust_to,
            "expiration_from": expiration_from,
            "expiration_to": expiration_to,
            "certificate_issue_from": certificate_issue_from,
            "certificate_issue_to": certificate_issue_to,
            "cancel_from": cancel_from,
            "cancel_to": cancel_to,
            "reserved_from": reserved_from,
            "reserved_to": reserved_to,
            "received_from": received_from,
            "received_to": received_to,
            "limit": limit,
            "page": page,
        }
        return await self._client.request("POST", "/v1/aircraft/search", json=_drop_none(body))


class AsyncCarRental:
    """Car rental: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def discovercars_cars(
        self,
        *,
        pickup: str,
        dropoff: str,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
        location: Optional[str] = None,
        place_id: Optional[int] = None,
        driver_age: Optional[int] = None,
        residence_country: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DiscoverCars: every supplier's offer for one rental.

        Car-rental offers from every supplier DiscoverCars sells at a place.

        One pick-up place (`location` text such as `LAX`, or `place_id`) and a
        rental window. Each offer has the supplier, car, ACRISS code, class, the
        rental `total` as DiscoverCars lists it in `currency`, free cancellation,
        payment type, mileage, fuel policy, deposit and the supplier's rating;
        `cheapest_by_class` gives the lowest total per car class. Offers come
        cheapest first; `limit` caps how many are returned.

        Credits: 10 per search (no offers, an unknown place and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/discovercars-cars

        Args:
            pickup: Pick-up date and local time, `YYYY-MM-DDTHH:MM`.
            dropoff: Drop-off date and local time, `YYYY-MM-DDTHH:MM`; same place as pick-up.
            currency: Currency of every price. (default 'USD')
            limit: Offers to return, cheapest first. (default 100, 1..1000)
            location: Airport code, airport or city name, looked up with DiscoverCars' own search box. A
                numeric DiscoverCars `place_id` (e.g. `1729` or `"1729"`) is also accepted and treated
                as `place_id`. Ignored with `place_id`.
            place_id: DiscoverCars place id (LAX is 4798): `place_id` of a result from `POST
                /v1/cars/discovercars/locations`.
            driver_age: Driver's age. (default 35, 18..99)
            residence_country: Driver's country of residence (ISO code); some suppliers price by it. (default 'US')
        """
        body = {
            "pickup": pickup,
            "dropoff": dropoff,
            "currency": currency,
            "limit": limit,
            "location": location,
            "place_id": place_id,
            "driver_age": driver_age,
            "residence_country": residence_country,
        }
        return await self._client.request("POST", "/v1/cars/discovercars", json=_drop_none(body))

    async def sixt_cars(
        self,
        *,
        pickup: str,
        dropoff: str,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
        location: Optional[str] = None,
        branch_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Sixt: every offer at one branch for one rental.

        Car-rental offers from Sixt's own fleet at one branch.

        One branch (`location` text such as `LAX`, or `branch_id` like
        `BRANCH:40352`) and a rental window. Each offer has the car, ACRISS
        code, class, the rental `total` (gross, as sixt.com shows it) with
        `total_net` and `total_tax`, the gross price per day, seats, bags and
        mileage. A pick-up too soon or outside what the branch sells is a 422; an
        unknown branch a 404.

        Credits: 4 per search (no offers, an unknown branch and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sixt-cars

        Args:
            pickup: Pick-up date and local time, `YYYY-MM-DDTHH:MM`.
            dropoff: Drop-off date and local time, `YYYY-MM-DDTHH:MM`; same place as pick-up.
            currency: Currency of every price. (default 'USD')
            limit: Offers to return, cheapest first. (default 100, 1..1000)
            location: Airport code, city or address, looked up with Sixt's own search box. Ignored with
                branch_id.
            branch_id: Sixt branch id (`BRANCH:40352` is Los Angeles airport): `branch_id` of a result from
                `POST /v1/cars/sixt/locations`.
        """
        body = {
            "pickup": pickup,
            "dropoff": dropoff,
            "currency": currency,
            "limit": limit,
            "location": location,
            "branch_id": branch_id,
        }
        return await self._client.request("POST", "/v1/cars/sixt", json=_drop_none(body))

    async def discovercars_locations(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DiscoverCars: find place ids by name.

        Places DiscoverCars rents from for a text: airports, cities,
        stations and downtown offices, best match first, with the `place_id`
        `POST /v1/cars/discovercars` takes. A city also has an "all locations"
        place. No match is an empty list and is not charged.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/discovercars-locations

        Args:
            query: Airport code, airport, city, station or address, as typed into the site's own search
                box.
            limit: Most results returned. (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request(
            "POST",
            "/v1/cars/discovercars/locations",
            json=_drop_none(body),
        )

    async def sixt_locations(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Sixt: find branch ids by name.

        Sixt branches for a text, best match first, with the `branch_id`
        `POST /v1/cars/sixt` takes, the branch type (airport, train_station,
        downtown), address and coordinates. A city lists all its branches
        (`total` counts them). No branch is an empty list and is not charged.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sixt-locations

        Args:
            query: Airport code, airport, city, station or address, as typed into the site's own search
                box.
            limit: Most results returned. (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/cars/sixt/locations", json=_drop_none(body))


class AsyncCruisemapper:
    """Cruises: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def cruises(
        self,
        *,
        region: Optional[Union[str, int]] = None,
        cruise_type: Optional[Union[str, int]] = None,
        departure_port: Optional[Union[str, int]] = None,
        port_of_call: Optional[Union[str, int]] = None,
        ship: Optional[Union[str, int]] = None,
        line: Optional[Union[str, int]] = None,
        nights: Optional[Union[Literal["any", "1-2", "3-5", "6-10", "11-14", "15+"], str]] = None,
        month: Optional[str] = None,
        max_price_usd: Optional[int] = None,
        page: Optional[int] = None,
        include_itinerary: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Cruise search by region, port, ship, line, length and month.

        One page (15) of scheduled cruises, earliest departure first.

        Each cruise carries its id, departure date, ship, cruise line, nights, departure and
        arrival port, round-trip flag and lowest listed price per person in USD. Filter by
        destination region, cruise theme, departure port, port of call, ship, line, length,
        month and maximum price; ports, ships and lines can be given by name, CruiseMapper URL
        or id. With include_itinerary each cruise also gets its day-by-day ports with arrival
        and departure times and the route distance. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-cruises

        Args:
            region: Destination region, by name or id, e.g. 'Bahamas - Caribbean - Bermuda' (8), 'Alaska'
                (22), 'Mediterranean - Black Sea' (4), 'Europe Rivers' (14). A unique part of the name
                is enough ('caribbean').
            cruise_type: Cruise theme, by name or id, e.g. 'Christmas', 'New Year', 'Transatlantic', 'Panama
                Canal', 'Reposition Spring', 'Mini', 'World'.
            departure_port: Port the cruise leaves from: a port name ('Miami'), a CruiseMapper port URL or a port
                id.
            port_of_call: A port the cruise visits: name, CruiseMapper port URL or port id.
            ship: Ship name ('Wonder Of The Seas'), CruiseMapper ship URL or ship id.
            line: Cruise line name ('Royal Caribbean'), CruiseMapper cruise-line URL or line id.
            nights: Cruise length in nights. (default 'any')
            month: YYYY-MM. Lists cruises departing on or after the first day of this month (results are
                sorted by departure date, so the first pages hold this month). Default: from today.
            max_price_usd: Highest price per person in USD (up to 10000). Cruises with no listed price are still
                included, with price_usd null.
            page: Result page, 15 cruises per page. (default 1, 1..10000)
            include_itinerary: Also return each cruise's day-by-day itinerary (ports, dates, arrival and departure
                times), route distance in nautical miles and theme. (default false)
        """
        body = {
            "region": region,
            "cruise_type": cruise_type,
            "departure_port": departure_port,
            "port_of_call": port_of_call,
            "ship": ship,
            "line": line,
            "nights": nights,
            "month": month,
            "max_price_usd": max_price_usd,
            "page": page,
            "include_itinerary": include_itinerary,
        }
        return await self._client.request("POST", "/v1/cruisemapper/cruises", json=_drop_none(body))

    async def ship(
        self,
        *,
        ship: Union[str, int],
    ) -> "ApiResponse[Dict[str, Any]]":
        """One cruise ship: specs, live position and cruises.

        One cruise ship by name, CruiseMapper URL or id.

        Returns IMO and MMSI, cruise line, photo, specifications (year built, flag, builder,
        class, tonnage, length, beam, speed, passengers, crew, decks, cabins, sister ships,
        owner, operator), the latest reported position with speed, course and destination, the
        current itinerary and every listed cruise with date, length, departure port and lowest
        price. An unknown ship is a 404 and is not charged.

        Credits: 3 (an unknown ship and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-ship

        Args:
            ship: Ship name, CruiseMapper ship URL or ship id.
        """
        body = {
            "ship": ship,
        }
        return await self._client.request("POST", "/v1/cruisemapper/ship", json=_drop_none(body))

    async def positions(
        self,
        *,
        line: Optional[Union[str, int]] = None,
        min_lat: Optional[float] = None,
        max_lat: Optional[float] = None,
        min_lon: Optional[float] = None,
        max_lon: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live positions of tracked cruise ships.

        Latest reported position of every tracked cruise ship (about 1,100 world-wide),
        optionally for one cruise line and/or inside a lat/lon box.

        Each ship carries name, IMO, MMSI, flag, cruise line and operating brand, latitude and
        longitude, speed in knots, course, heading, reported destination and report time (UTC).
        Course and heading are null when the ship does not report them. An empty result is not
        charged.

        Credits: 2 per started 10 ships (a ship with no position and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-positions

        Args:
            line: Only ships of this cruise line (name or id), or of this operating brand (e.g. 'MOBY
                LINES').
            min_lat: Box south edge.
            max_lat: Box north edge.
            min_lon: Box west edge.
            max_lon: Box east edge (must be greater than min_lon).
        """
        body = {
            "line": line,
            "min_lat": min_lat,
            "max_lat": max_lat,
            "min_lon": min_lon,
            "max_lon": max_lon,
        }
        return await self._client.request("POST", "/v1/cruisemapper/positions", json=_drop_none(body))

    async def port(
        self,
        *,
        port: Union[str, int],
        month: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A cruise port's ship calls for one month.

        One cruise port's schedule for a month (default: this month).

        Returns the port's name, country, region and local time, and every ship call with date,
        ship, cruise line and local arrival and departure time. A time the port has not
        published is null. The months with a published schedule are listed in available_months.
        An empty month is not charged.

        Credits: 2 (an unknown port and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cruisemapper-port

        Args:
            port: Port name ('Miami'), CruiseMapper port URL or port id.
            month: YYYY-MM. Default: the current month.
        """
        body = {
            "port": port,
            "month": month,
        }
        return await self._client.request("POST", "/v1/cruisemapper/port", json=_drop_none(body))


class AsyncFlightstats:
    """FlightStats: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def airport(
        self,
        *,
        airport: Optional[str] = None,
        board: Optional[Union[Literal["arrivals", "departures"], str]] = None,
        date: Optional[str] = None,
        hour: Optional[int] = None,
        include_codeshares: Optional[bool] = None,
        carrier: Optional[str] = None,
        limit: Optional[int] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[t.FlightStatsAirportResponse]":
        """Fetch airport arrivals or departures flight board from FlightStats.

        Fetch live and scheduled airport arrivals or departures from FlightStats by airport code
        or URL.

        Credits: 2 per airport board (empty boards, unknown airports and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/flightstats-airport

        Args:
            airport: 3- or 4-character IATA/ICAO/FS airport code (e.g. `DPS`, `JFK`, `LHR`). Optional when
                `url` is supplied.
            board: Flight board direction: `arrivals` (default) or `departures`. (default 'arrivals')
            date: Optional flight date in `YYYY-MM-DD` format (defaults to today).
            hour: Optional local hour (0-23) selecting the 6-hour FlightStats time window (e.g. `0`, `6`,
                `12`, `18`).
            include_codeshares: Include codeshare marketing flights (default `true`; set `false` for operating carriers
                only). (default true)
            carrier: Optional airline code filter (e.g. `GA`, `SQ`, `TNU`, `AA`).
            limit: Maximum number of flights to return (1-500, default 50). (default 50, 1..500)
            url: Optional direct FlightStats arrivals/departures URL (e.g.
                `https://www.flightstats.com/v2/flight-
                tracker/arrivals/DPS/?year=2027&month=1&date=15&hour=12`).
        """
        body = {
            "airport": airport,
            "board": board,
            "date": date,
            "hour": hour,
            "include_codeshares": include_codeshares,
            "carrier": carrier,
            "limit": limit,
            "url": url,
        }
        return await self._client.request("POST", "/v1/flightstats/airport", json=_drop_none(body))

    async def route(
        self,
        *,
        origin: Optional[str] = None,
        destination: Optional[str] = None,
        date: Optional[str] = None,
        hour: Optional[int] = None,
        include_codeshares: Optional[bool] = None,
        carrier: Optional[str] = None,
        limit: Optional[int] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[t.FlightStatsRouteResponse]":
        """Fetch flights between two airports from FlightStats.

        Fetch scheduled and live flights on an origin-to-destination route from FlightStats.

        Credits: 2 per route schedule (empty routes, unknown airports and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/flightstats-route

        Args:
            origin: Origin airport IATA/ICAO/FS code (e.g. `CGK`, `JFK`). Optional when `url` is supplied.
            destination: Destination airport IATA/ICAO/FS code (e.g. `DPS`, `LHR`). Optional when `url` is
                supplied.
            date: Optional flight date in `YYYY-MM-DD` format (defaults to today).
            hour: Optional local hour (0-23) selecting the FlightStats time window.
            include_codeshares: Include codeshare marketing flights (default `true`). (default true)
            carrier: Optional airline code filter (e.g. `GA`, `6D`, `AA`).
            limit: Maximum number of flights to return (1-500, default 50). (default 50, 1..500)
            url: Optional direct FlightStats route URL.
        """
        body = {
            "origin": origin,
            "destination": destination,
            "date": date,
            "hour": hour,
            "include_codeshares": include_codeshares,
            "carrier": carrier,
            "limit": limit,
            "url": url,
        }
        return await self._client.request("POST", "/v1/flightstats/route", json=_drop_none(body))

    async def flight(
        self,
        *,
        flight: Optional[str] = None,
        carrier: Optional[str] = None,
        flight_number: Optional[str] = None,
        date: Optional[str] = None,
        flight_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[t.FlightStatsFlightResponse]":
        """Fetch live flight status, gates, terminals, delays, and aircraft from FlightStats.

        Fetch live FlightStats status for an individual flight by flight code, carrier+number,
        or URL.

        Credits: 2 per flight lookup (unknown flights and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/flightstats-flight

        Args:
            flight: Combined carrier + flight number (e.g. `AA100`, `TNU5104`, `6E 4549`).
            carrier: Airline IATA/ICAO/FS code (e.g. `AA`, `TNU`, `GA`).
            flight_number: Flight number digits (e.g. `100`, `5104`).
            date: Optional flight date in `YYYY-MM-DD` format (defaults to today).
            flight_id: Optional FlightStats numeric `flightId` returned by airport or route queries.
            url: Optional direct FlightStats individual flight URL.
        """
        body = {
            "flight": flight,
            "carrier": carrier,
            "flight_number": flight_number,
            "date": date,
            "flight_id": flight_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/flightstats/flight", json=_drop_none(body))


class AsyncFlixbus:
    """FlixBus: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def cities(
        self,
        *,
        query: str,
        lang: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search FlixBus and FlixTrain cities and retrieve city UUIDs.

        Autocomplete FlixBus / FlixTrain cities with UUIDs, country codes, coordinates, and
        train station flags.

        Credits: 2 per call of up to 30 cities (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/flixbus-cities

        Args:
            query: City name to search (e.g. 'Berlin', 'Paris', 'New York').
            lang: 2-letter language code. (default 'en')
            limit: Maximum cities to return (1-30). (default 10, 1..30)
        """
        body = {
            "query": query,
            "lang": lang,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/flixbus/cities", json=_drop_none(body))

    async def trips(
        self,
        *,
        from_city: str,
        to_city: str,
        departure_date: str,
        adults: Optional[int] = None,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search live FlixBus and FlixTrain departures and ticket prices.

        Search live FlixBus / FlixTrain trips between two city names or UUIDs with prices,
        durations, stations, and seats left.

        Credits: 2 per call of up to 100 trips (no trips, an unknown city and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/flixbus-trips

        Args:
            from_city: Origin city name (e.g. 'Berlin') or FlixBus city UUID.
            to_city: Destination city name (e.g. 'Munich') or FlixBus city UUID.
            departure_date: Travel date (YYYY-MM-DD).
            adults: Number of adult passengers (1-9). (default 1, 1..9)
            currency: 3-letter currency code (e.g. 'EUR', 'USD', 'GBP'). (default 'EUR')
            limit: Maximum trips to return (1-100). (default 25, 1..100)
        """
        body = {
            "from_city": from_city,
            "to_city": to_city,
            "departure_date": departure_date,
            "adults": adults,
            "currency": currency,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/flixbus/trips", json=_drop_none(body))


class AsyncGetyourguide:
    """GetYourGuide: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def activities(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
        currency: Optional[str] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """GetYourGuide tours and activities in a place, 24 a page.

        One page (up to 24) of GetYourGuide tours and activities in a place.

        Give `query` (a city, area or landmark such as "Barcelona" or "Eiffel
        Tower"; the answer's `location` says which place it matched), or a
        GetYourGuide place `location` link or id. Activities come in
        GetYourGuide's own order. Each row has the `activity_id` (feed it to
        `/v1/getyourguide/activity` or `/v1/getyourguide/reviews`), title,
        summary, link, rating and review count, the "from" price with the
        original price and discount in your `currency`, category, image,
        duration or validity, free-cancellation, skip-the-line and other flags,
        how often it was booked yesterday, and availability.

        A place with no more activities (a page past the last) is an empty page and is not
        billed; a query that matches no place is a 404 and is not billed. A refusal or a spent
        time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 per page of up to 24 activities (an empty page, an unmatched place and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/getyourguide-activities

        Args:
            query: A city, area or landmark: 'Barcelona', 'Eiffel Tower', 'Colosseum'.
            location: A GetYourGuide place link (https://www.getyourguide.com/rome-l33/) or its numeric id
                ('33').
            page: Result page, 24 activities each. (default 1, 1..50)
            currency: ISO currency for prices: USD, EUR, GBP, CAD, AUD ... (default 'USD')
            language: Language of titles and descriptions: en, de, fr, es, it ... (default 'en')
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
            "currency": currency,
            "language": language,
        }
        return await self._client.request("POST", "/v1/getyourguide/activities", json=_drop_none(body))

    async def activity(
        self,
        *,
        activity_id: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One GetYourGuide activity in full.

        One GetYourGuide tour or activity in full, by `activity_id` or link.

        Title, rating and review count, the "from" price in your `currency`, the activity
        provider (operator), short and full description, highlights, what is and is not
        included, duration, cancellation policy, guide languages, the key details GetYourGuide
        lists, itinerary stops, the place (breadcrumbs, country, city), audience notes (not
        suitable for, what to bring, not allowed, know before you go) and images. An unknown
        activity is a 404 and is not billed. A refusal or a spent time budget is 503 with
        `Retry-After` and is not billed.

        Credits: 10 per activity (an unknown activity and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/getyourguide-activity

        Args:
            activity_id: The activity id (activity_id from /v1/getyourguide/activities, or the number after -t in
                its link).
            url: A GetYourGuide activity link ending in -t<id>/.
            currency: ISO currency for the price. (default 'USD')
        """
        body = {
            "activity_id": activity_id,
            "url": url,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/getyourguide/activity", json=_drop_none(body))

    async def reviews(
        self,
        *,
        activity_id: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """The newest reviews of a GetYourGuide activity.

        Up to 50 of an activity's newest reviews, by `activity_id` or link.

        Each review has its rating, text, title, author first name and country, language, date,
        traveler type and photo links; the answer also carries the activity's total review
        count, average rating and per-category ratings (guide, value for money, ...). Page with
        `offset`; GetYourGuide serves the latest ~350 reviews. An empty page is not billed; an
        unknown activity is a 404 and is not billed.

        Credits: 2 per page of up to 50 reviews (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/getyourguide-reviews

        Args:
            activity_id: The activity id (activity_id from /v1/getyourguide/activities, or the number after -t in
                its link).
            url: A GetYourGuide activity link ending in -t<id>/.
            currency: ISO currency for the price. (default 'USD')
            limit: Reviews to return (1-50). (default 20, 1..50)
            offset: Skip this many of the newest reviews (GetYourGuide serves the latest ~350). (default 0,
                0..300)
            language: Preferred language code. (default 'en')
        """
        body = {
            "activity_id": activity_id,
            "url": url,
            "currency": currency,
            "limit": limit,
            "offset": offset,
            "language": language,
        }
        return await self._client.request("POST", "/v1/getyourguide/reviews", json=_drop_none(body))


class AsyncIkyu:
    """Ikyu: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.IkyuResponse]":
        """Rooms and plans for one stay.

        Ikyu (一休.com): every room and plan for one stay.

            JPY only. `total_tax_included` is the stay for every guest in the one
            room, with consumption tax included and the booking's own points used at
            once, as the site shows it; `total_without_points` is the same stay
            without them and `list_total` the plan before the site's own discount.
            `price` is the nightly average. Local accommodation and bathing taxes are
            paid at the hotel and never included. A full hotel answers
            `availability: sold_out`; dates not on sale are a 422. One room per
            quote.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ikyu-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Ikyu hotel number (eight digits, `00000065`), or a hotel URL such as
                `www.ikyu.com/00000065/`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return await self._client.request("POST", "/v1/ota/ikyu", json=_drop_none(body))

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find an Ikyu hotel number by name.

        Ikyu hotel numbers for a hotel name in Japanese or English, from Ikyu's own search box,
        with the `hotel_no` `POST /v1/ota/ikyu` takes. English names come back in English. No
        candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ikyu-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/ikyu/search", json=_drop_none(body))


class AsyncJalan:
    """Jalan: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.JalanResponse]":
        """Plans and rooms for one stay.

        Jalan (じゃらんnet): every plan and room for one stay.

        JPY only. `total_tax_included` is the stay for every adult in the one room, with
        consumption tax and service charge included; `price` is its nightly average and
        `price_per_adult` the cheapest night per adult. Local accommodation and bathing taxes
        are paid at the hotel and never included. A sale keeps the struck-through total in
        `regular_total`.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jalan-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Jalan hotel number (six digits, `yad389255` or `389255`), or a hotel URL such as
                `jalan.net/yad389255/`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return await self._client.request("POST", "/v1/ota/jalan", json=_drop_none(body))

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Jalan hotel number by name.

        Jalan hotel numbers for a hotel name, from Jalan's own search box, with the `hotel_no`
        `POST /v1/ota/jalan` takes. Jalan names hotels in Japanese, so an English name with no
        match is looked up on Yahoo! Travel for its Japanese name and searched again
        (`translated` says so). No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jalan-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/jalan/search", json=_drop_none(body))


class AsyncKlook:
    """Klook: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def activities(
        self,
        *,
        query: Optional[str] = None,
        city: Optional[str] = None,
        city_id: Optional[int] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Klook tours and activities by keyword or city.

        One page of Klook tours, attractions, and activities.

        Give `query` (e.g. "shibuya", "tokyo", "universal studios"), `city` (city
        name such as "Tokyo", a Klook city link, or numeric id), `city_id`, or a
        combination of `city`/`city_id` and `query`. Each activity carries its
        `activity_id`, title, description, canonical link, rating, review count,
        booking count, from-price and original price in your `currency`, tags,
        promo badges, sold-out flag, and images.

        Empty pages, unmatched cities (404), and 503 refusals are not billed.

        Credits: 2 per page (an empty page, an unmatched city and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/klook-activities

        Args:
            query: Free-text keyword such as 'shibuya', 'tokyo', or 'disneyland'.
            city: City name ('Tokyo', 'Singapore'), Klook city URL, or numeric city id.
            city_id: Numeric Klook city_id from /v1/klook/locations (e.g. 28 for Tokyo).
            page: Result page (1-50). (default 1, 1..50)
            page_size: Activities per page (1-50). (default 24, 1..50)
            currency: ISO currency for prices: USD, EUR, JPY, SGD ... (default 'USD')
        """
        body = {
            "query": query,
            "city": city,
            "city_id": city_id,
            "page": page,
            "page_size": page_size,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/klook/activities", json=_drop_none(body))

    async def locations(
        self,
        *,
        query: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resolve a city or destination name to Klook city IDs.

        Resolve a city or destination name to Klook `city_id` values.

        Feed `city_id` to `POST /v1/klook/activities`. Empty matches are not billed.

        Credits: 1 (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/klook-locations

        Args:
            query: City or destination name to resolve.
        """
        body = {
            "query": query,
        }
        return await self._client.request("POST", "/v1/klook/locations", json=_drop_none(body))


class AsyncLastminute:
    """lastminute.com: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def price(
        self,
        *,
        hotel: str,
        check_in: str,
        destination: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.LastminuteResponse]":
        """Headline price for one stay.

        lastminute.com: one hotel's headline price for one stay.

        The stay for one room as lastminute.com's deal card shows it ("Total
        price for 2 nights"), in GBP, with the crossed-out price, free
        cancellation, pay later and breakfast or room only. There is no room
        list, and no tax is itemised. A hotel lastminute.com marks sold out
        answers `availability: sold_out`; dates about a year out and past dates
        are a 422; a hotel id with no page, or not listed for the stay, is a
        404.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/lastminute-price

        Args:
            hotel: lastminute.com hotel id, or its page URL (`.../one-aldwych_hid-134218`).
            check_in: First night of the stay, `YYYY-MM-DD`.
            destination: The hotel's city code (`TOR-5370` is London). Omit it and it is read from the hotel's
                page.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the one room quoted. (default 2, 1..6)
        """
        body = {
            "hotel": hotel,
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
        }
        return await self._client.request("POST", "/v1/ota/lastminute", json=_drop_none(body))

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a lastminute.com hotel id by name.

        lastminute.com hotel ids for a hotel name, from the site's own search
        box: each match has the `hotel_id` and `destination` code
        `POST /v1/ota/lastminute` takes. A city name also fills `destinations`
        (London is `TOR-5370`). No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/lastminute-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/lastminute/search", json=_drop_none(body))


class AsyncMaritime:
    """Maritime: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def vessels(
        self,
        *,
        lat: float,
        lon: float,
        zoom: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live vessels near a point (MarineTraffic).

        One call returns the vessels in the single map tile that contains the point. `zoom` is
        an integer from 1 to 20 (default 12); a lower zoom covers more sea. There is no page
        token: `total` is how many vessels this tile returned. `speed_knots` is speed in knots.
        Each position is the latest one reported for that vessel in the tile. The response does
        not promise that every vessel in the area is listed, or that a position is newer than
        any particular age. `elapsed_s` is included with the position.

        A tile with no vessels is HTTP 200 and is not charged. A block, an upstream failure, or
        a tile whose rows cannot be read is HTTP 503 with `Retry-After` and is not charged.

        Live AIS vessel positions in the MarineTraffic tile holding a point.

        Each vessel carries its latest reported position, speed (knots), course, heading,
        destination, flag and dimensions. One tile answers per call; lower zooms cover more sea.
        An empty tile is not charged.

        Credits: 2 when the tile contains vessels (an empty tile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maritime-vessels

        Args:
            lat: Latitude of the point to look up. (-90..90)
            lon: Longitude of the point to look up. (-180..180)
            zoom: Map zoom (1-20). One tile at this zoom answers; lower zooms cover more sea. (default 12,
                1..20)
        """
        body = {
            "lat": lat,
            "lon": lon,
            "zoom": zoom,
        }
        return await self._client.request("POST", "/v1/maritime/vessels", json=_drop_none(body))


class AsyncOpentable:
    """OpenTable: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        term: str,
        metro_id: Optional[int] = None,
        covers: Optional[int] = None,
        date_time: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """OpenTable restaurant search.

        Search OpenTable restaurants by keyword/location (up to 50 per page).

        Returns restaurant name, id, cuisine, neighborhood, price band, rating, review count,
        recent reservations, address, coordinates, phone, top review, awards, photo, and profile
        URL. Empty pages and 503 refusals are not billed.

        Credits: 5 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/opentable-search

        Args:
            term: Search term such as 'sushi new york', 'italian chicago', or a restaurant name.
            metro_id: Optional OpenTable metroId (e.g. 8 for New York City).
            covers: Party size (1-20). (default 2, 1..20)
            date_time: Optional ISO local dining time: YYYY-MM-DDTHH:MM.
            page: Result page (1-10). (default 1, 1..10)
        """
        body = {
            "term": term,
            "metro_id": metro_id,
            "covers": covers,
            "date_time": date_time,
            "page": page,
        }
        return await self._client.request("POST", "/v1/opentable/search", json=_drop_none(body))

    async def restaurant(
        self,
        *,
        slug: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One OpenTable restaurant profile with menus and reviews.

        Full OpenTable restaurant profile by `slug` or profile `url`.

        Includes description, cuisine, neighborhood, price band, ratings, hours, dress code,
        parking, transit, chef, payment options, full menus, diner reviews, coordinates, and
        photos. Unknown restaurants return 404 and are not billed.

        Credits: 5 (an unknown restaurant and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/opentable-restaurant

        Args:
            slug: Restaurant slug after /r/ in an OpenTable link (e.g. 'carbone-new-york').
            url: An opentable.com restaurant profile URL ending in /r/<slug>.
        """
        body = {
            "slug": slug,
            "url": url,
        }
        return await self._client.request("POST", "/v1/opentable/restaurant", json=_drop_none(body))


class AsyncRakuten:
    """Rakuten Travel: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.RakutenResponse]":
        """Room types and plans for one stay.

        Rakuten Travel (楽天トラベル): every room type and plan for one stay.

        JPY only. `price` is the room's nightly average and `total_tax_included` the whole stay
        for one room with consumption tax included; local accommodation and bathing taxes are
        paid at the hotel and never included. `member_price` is set when a plan has a member
        price. A full hotel answers `availability: sold_out`; one room per quote.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rakuten-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Rakuten Travel hotel number, or a hotel URL that carries it:
                `travel.rakuten.co.jp/HOTEL/74637/` or
                `hotel.travel.rakuten.co.jp/hotelinfo/plan/74637`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return await self._client.request("POST", "/v1/ota/rakuten", json=_drop_none(body))

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Rakuten Travel hotel number by name.

        Rakuten Travel hotel numbers for a hotel name, from Rakuten's own keyword search, with
        the `hotel_no` `POST /v1/ota/rakuten` takes. Rakuten lists hotels under Japanese names
        only, so an English name with no match is looked up on Yahoo! Travel for its Japanese
        name and searched again (`translated` says so). No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/rakuten-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/rakuten/search", json=_drop_none(body))


class AsyncRyanair:
    """Ryanair: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def oneway(
        self,
        *,
        origin: str,
        departure_from: str,
        departure_to: str,
        destination: Optional[str] = None,
        currency: Optional[str] = None,
        max_price: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search lowest Ryanair one-way fares from an origin airport.

        Search Ryanair's lowest one-way flight prices across a date window.

        Credits: 2 per call of up to 100 fares (no fares and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ryanair-oneway

        Args:
            origin: 3-letter origin airport IATA code (e.g. 'STN', 'DUB', 'MAD').
            departure_from: Earliest departure date (YYYY-MM-DD).
            departure_to: Latest departure date (YYYY-MM-DD).
            destination: Optional 3-letter destination airport IATA code.
            currency: 3-letter currency code (e.g. 'EUR', 'GBP', 'USD'). (default 'EUR')
            max_price: Optional maximum fare price cap.
            limit: Maximum fares to return (1-100). (default 20, 1..100)
        """
        body = {
            "origin": origin,
            "departure_from": departure_from,
            "departure_to": departure_to,
            "destination": destination,
            "currency": currency,
            "max_price": max_price,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ryanair/oneway", json=_drop_none(body))

    async def roundtrip(
        self,
        *,
        origin: str,
        departure_from: str,
        departure_to: str,
        return_from: str,
        return_to: str,
        destination: Optional[str] = None,
        currency: Optional[str] = None,
        max_price: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search lowest Ryanair round-trip fares across outbound and return windows.

        Search Ryanair's lowest round-trip flight deals with outbound and inbound leg details.

        Credits: 2 per call of up to 100 fares (no fares and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ryanair-roundtrip

        Args:
            origin: 3-letter origin airport IATA code (e.g. 'STN', 'DUB').
            departure_from: Earliest outbound date (YYYY-MM-DD).
            departure_to: Latest outbound date (YYYY-MM-DD).
            return_from: Earliest return date (YYYY-MM-DD).
            return_to: Latest return date (YYYY-MM-DD).
            destination: Optional 3-letter destination airport IATA code.
            currency: 3-letter currency code (e.g. 'EUR', 'GBP'). (default 'EUR')
            max_price: Optional maximum round-trip price cap.
            limit: Maximum fares to return (1-100). (default 20, 1..100)
        """
        body = {
            "origin": origin,
            "departure_from": departure_from,
            "departure_to": departure_to,
            "return_from": return_from,
            "return_to": return_to,
            "destination": destination,
            "currency": currency,
            "max_price": max_price,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ryanair/roundtrip", json=_drop_none(body))


class AsyncSkyscanner:
    """Skyscanner: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def prices(
        self,
        *,
        departure: str,
        arrival: str,
        departure_date: Optional[str] = None,
        return_date: Optional[str] = None,
        direct_only: Optional[bool] = None,
        market: Optional[str] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Skyscanner indicative fares for a route.

        Cheapest indicative fares by IATA code, for a month, a day or the next twelve months.

        Prices are Skyscanner's recent cheapest fares, not a live search: no airlines, times or
        segments. A month or day returns the cheapest connecting and non-stop fares it has, each
        with its date. With no date, the twelve-month table is return fares; each row's
        `trip_type` says which. A route with no fare returns an empty list and is not billed.

        Credits: 2 per route (no fares and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/skyscanner-prices

        Args:
            departure: Origin airport or city IATA code.
            arrival: Destination airport or city IATA code.
            departure_date: `YYYY-MM` or `YYYY-MM-DD`. Leave out for monthly prices.
            return_date: `YYYY-MM` or `YYYY-MM-DD`; asks for a return fare.
            direct_only: Only non-stop fares. Needs `departure_date`. (default false)
            market: Skyscanner market/region code. (default 'US')
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            locale: BCP-47 locale. (default 'en-US')
        """
        body = {
            "departure": departure,
            "arrival": arrival,
            "departure_date": departure_date,
            "return_date": return_date,
            "direct_only": direct_only,
            "market": market,
            "currency": currency,
            "locale": locale,
        }
        return await self._client.request("POST", "/v1/skyscanner/prices", json=_drop_none(body))


class AsyncTiqets:
    """Tiqets: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Tiqets tours, museum tickets, and attractions.

        Search Tiqets tours, museum tickets, and attractions by keyword/city or listing URL with
        pricing, rating, and review count.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiqets-search

        Args:
            query: City, attraction, or keyword (e.g. `paris`, `rome`, `louvre`).
            url: Optional Tiqets city/search listing URL (overrides `query`).
            currency: 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
            language: 2-letter language code (e.g. `en`, `fr`, `de`, `es`, `it`). (default 'en')
            page: Result page (1-20). (default 1, 1..20)
        """
        body = {
            "query": query,
            "url": url,
            "currency": currency,
            "language": language,
            "page": page,
        }
        return await self._client.request("POST", "/v1/tiqets/search", json=_drop_none(body))

    async def activity(
        self,
        *,
        url: str,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full Tiqets activity/venue details and featured reviews.

        Fetch full details, pricing, rating, images, and featured reviews for a single Tiqets
        activity or venue URL.

        Credits: 2 per activity (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiqets-activity

        Args:
            url: Full Tiqets activity or venue URL (e.g. `https://www.tiqets.com/en/disneyland-paris-
                tickets-l133192/`).
            currency: 3-letter ISO currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
        """
        body = {
            "url": url,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/tiqets/activity", json=_drop_none(body))


class AsyncTripcom:
    """Trip.com: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rates(
        self,
        *,
        check_in: str,
        hotel_id: Optional[str] = None,
        url: Optional[str] = None,
        city_id: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Stay rate and itemized tax/fee breakdown for one Trip.com hotel.

        Live Trip.com stay rate, room summary, and itemized price breakdown (room subtotal,
        online taxes & fees, prepay total, and due-at-hotel mandatory/resort fees) for one
        hotel.

        Supply `hotel_id` (from `POST /v1/ota/tripcom/search`) or a Trip.com hotel
        `url`. Passing `city_id` avoids a separate city lookup. Unavailable dates
        return `available: false` (unbilled when no rate is returned).

        Credits: 12 (an unavailable stay and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripcom-rates

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_id: Trip.com numeric hotel id from `POST /v1/ota/tripcom/search` or a Trip.com hotel URL.
            url: A Trip.com hotel URL, e.g. `https://www.trip.com/hotels/detail/?hotelId=2138139`.
            city_id: Optional Trip.com numeric city id (from `POST /v1/ota/tripcom/search`); resolved
                automatically when omitted.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. (default 2, 1..10)
            children: Children in the room. (default 0, 0..6)
            rooms: Number of rooms. (default 1, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
        """
        body = {
            "hotel_id": hotel_id,
            "url": url,
            "city_id": city_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children": children,
            "rooms": rooms,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/ota/tripcom", json=_drop_none(body))

    async def hotels(
        self,
        *,
        check_in: str,
        city: Optional[str] = None,
        city_id: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        children: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[Union[t.Currency39, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Trip.com city hotel listings with live prices and breakdowns.

        Search Trip.com hotels in a city for stay dates with live nightly and tax-inclusive
        total prices, room types, guest ratings, coordinates, and itemized price breakdowns.
        Empty answers are not billed.

        Credits: 4 (no hotels and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripcom-hotels

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            city: City name (e.g. `Chicago`, `Paris`, `Tokyo`). Resolved to Trip.com's numeric city id
                when `city_id` is omitted.
            city_id: Trip.com numeric city id (e.g. `549` for Chicago, `192` for Paris).
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the room. (default 2, 1..10)
            children: Children in the room. (default 0, 0..6)
            rooms: Number of rooms. (default 1, 1..10)
            currency: ISO 4217 code for the returned prices. Major currencies include AED, AUD, BRL, CAD, CHF,
                CNY, EUR, GBP, HKD, INR, JPY, KRW, MXN, NZD, SGD, USD; all 39 supported codes are listed
                in the enum. (default 'USD')
            limit: Maximum hotels to return. (default 12, 1..50)
        """
        body = {
            "city": city,
            "city_id": city_id,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "children": children,
            "rooms": rooms,
            "currency": currency,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/tripcom/hotels", json=_drop_none(body))

    async def reviews(
        self,
        *,
        property_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["recent", "relevant", "rating_high", "rating_low"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Guest reviews with the hotel's replies.

        Trip.com guest reviews, newest first by default. Ratings 0-10; rows written on Ctrip
        carry `provider: "ctrip"`. The hotel's reply and its date ride on the row. Trip.com
        folds repeat stays by the same guest, so paging covers fewer rows than `total` (a
        warning says how many).

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tripcom-reviews

        Args:
            property_id: Trip.com hotel id from `POST /v1/ota/tripcom/search` or the digits after `hotel-detail-`
                in a Trip.com URL.
            page: Page, from 1. (default 1, 1..500)
            page_size: Reviews per page. (default 10, 1..50)
            sort: Trip.com's own sort options. (default 'recent')
        """
        body = {
            "property_id": property_id,
            "page": page,
            "page_size": page_size,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/ota/tripcom/reviews", json=_drop_none(body))


class AsyncTrivago:
    """Trivago: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def deals(
        self,
        *,
        check_in: str,
        hotel_id: Optional[str] = None,
        url: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        market: Optional[Union[t.Market52V2, str]] = None,
        currency: Optional[Union[t.Currency36, str]] = None,
    ) -> "ApiResponse[t.TrivagoResponse]":
        """Every partner's deal for one stay.

        Trivago metasearch: each partner's deals for one hotel and stay.

        Partners include Booking.com, Expedia, Agoda, Trip.com, Priceline and the
        hotel's own site. Each offer's `total` is the stay for every room with
        taxes and fees as the partner reported them to Trivago; `price` is the
        stay as Trivago shows it in the `market` (before taxes in the US, all-in
        in Europe). Amounts are whole units. `property` carries the cheapest
        `total`. A finished search with no deal is `availability: sold_out`;
        one still running after the wait (`complete: false`) keeps the deals
        that came.

        Name the hotel by `hotel_id`, a Trivago hotel `url`, or `name` (+
        `city`), looked up in Trivago's suggestions: `resolved` says which hotel
        was used.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trivago-deals

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_id: Trivago hotel id: the number after `100-` in a Trivago URL's `search=` (`12715` is The
                Savoy, London).
            url: A Trivago hotel page on any Trivago domain, carrying `search=100-<id>`.
            name: Hotel name, looked up in Trivago's own search suggestions; the first hotel is used and
                `resolved` lists it with the other candidates. Add `city`.
            city: With `name`: the city, sent with it.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in all rooms, spread over them (1 to 4 per room). Totals cover all. (default 2,
                1..32)
            rooms: Rooms requested. (default 1, 1..8)
            market: Trivago market (ISO country; `GB` is trivago.co.uk): language, partners and price
                display (US before taxes, Europe all-in). (default 'US')
            currency: Currency of every price; omit for the market's own.
        """
        body = {
            "hotel_id": hotel_id,
            "url": url,
            "name": name,
            "city": city,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "market": market,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/ota/trivago", json=_drop_none(body))


class AsyncViator:
    """Viator: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def activities(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Viator tours and activities by query or destination, 24 a page.

        One page (up to 24) of Viator tours and activities.

        Give `query` (free text such as "Colosseum", "Paris food tour" or
        "Grand Canyon") or `location` (a Viator destination link such as
        ``https://www.viator.com/Paris/d479-ttd`` or destination id such as
        ``479`` or ``d479``). Each row carries `product_code` (feed it to
        `/v1/viator/activity` or `/v1/viator/reviews`), title, description, link,
        rating and review count, from-price and original/discount amount in your
        `currency`, destination, duration, free-cancellation and likely-to-sell-out
        flags, badges, languages, and image.

        An empty page is not billed; an unknown destination is a 404 and is not billed. A
        refusal or a spent time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 per page (an empty page, an unknown destination and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/viator-activities

        Args:
            query: Free-text search query: 'Colosseum', 'Paris food tour', 'Grand Canyon'.
            location: A Viator destination link (https://www.viator.com/Paris/d479-ttd) or destination id
                ('479' or 'd479').
            page: Result page, 24 activities each. (default 1, 1..50)
            currency: ISO currency for prices: USD, EUR, GBP, CAD, AUD ... (default 'USD')
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/viator/activities", json=_drop_none(body))

    async def activity(
        self,
        *,
        product_code: Optional[str] = None,
        url: Optional[str] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Viator tour or activity in full.

        One Viator tour or activity in full, by `product_code` or tour link.

        Title, Tripadvisor location id, rating and review count, from-price and sale/sell-out
        flags in your `currency`, duration, free-cancellation and private-tour flags, offered
        languages, full overview, inclusions, exclusions, additional info, cancellation policy,
        itinerary stops (with durations, admission status, and coordinates), departure and
        return locations, tour options, FAQs, breadcrumbs, AI review summary, and images. An
        unknown tour is a 404 and is not billed.

        Credits: 2 (an unknown tour and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/viator-activity

        Args:
            product_code: Viator product code (product_code from /v1/viator/activities or after - in
                /d<dest>-<code>).
            url: A Viator tour link ending in /d<dest>-<code>.
            currency: ISO currency for the price. (default 'USD')
        """
        body = {
            "product_code": product_code,
            "url": url,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/viator/activity", json=_drop_none(body))

    async def reviews(
        self,
        *,
        product_code: Optional[str] = None,
        url: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Reviews and AI summary of a Viator tour.

        Up to 30 reviews and the AI review summary of a Viator tour.

        Give `product_code` or a Viator tour `url`. Each review carries its
        rating, title, text, author username, published date, travel date,
        helpful votes, party type, provider (`viator` or `tripadvisor`),
        operator response, and photos; the answer also carries the tour's
        combined `total_reviews`, `viator_review_count`, average `rating`, and
        `ai_review_summary`. An empty review list is not billed; an unknown tour
        is a 404 and is not billed.

        Credits: 2 (no reviews, an unknown tour and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/viator-reviews

        Args:
            product_code: Viator product code (e.g. 15932P15).
            url: A Viator tour link ending in /d<dest>-<code>.
            limit: Reviews to return (1-30). (default 30, 1..30)
        """
        body = {
            "product_code": product_code,
            "url": url,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/viator/reviews", json=_drop_none(body))


class AsyncYahooTravel:
    """Yahoo! Travel: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        check_in: str,
        hotel_no: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.YahooTravelResponse]":
        """Rooms and plans for one stay.

        Yahoo! Travel (Yahoo!トラベル, on the Ikyu platform): every room and plan for one stay.

            JPY only. `total_tax_included` is the stay for every guest in the one
            room, with consumption tax included and the booking's own points used at
            once, as the site shows it; `total_without_points` is the same stay
            without them and `list_total` the plan before the site's own discount.
            `price` is the nightly average. Local accommodation and bathing taxes are
            paid at the hotel and never included. A full hotel answers
            `availability: sold_out`; dates not on sale are a 422. One room per
            quote.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-travel-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            hotel_no: Hotel number (eight digits, `00000065`), or a hotel URL such as
                `travel.yahoo.co.jp/00000065/`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..14)
            adults: Adults in the one room quoted. Totals are for all of them. (default 2, 1..9)
        """
        body = {
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "hotel_no": hotel_no,
        }
        return await self._client.request("POST", "/v1/ota/yahoo_travel", json=_drop_none(body))

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a Yahoo! Travel hotel number by name.

        Yahoo! Travel hotel numbers for a hotel name in Japanese or English, with the `hotel_no`
        `POST /v1/ota/yahoo_travel` takes. Yahoo! Travel sells some hotels Ikyu does not
        (numbers starting 009). An English search gives English names with `name_ja` beside
        them. No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-travel-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/yahoo_travel/search", json=_drop_none(body))


class AsyncYanolja:
    """Yanolja: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        stay: str,
        check_in: str,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
    ) -> "ApiResponse[t.YanoljaResponse]":
        """Rooms and rate plans for one stay.

        NOL (Yanolja): every room type and rate plan at one Korean stay.

        KRW only. `total` is the stay for one room as it goes into the cart,
        before coupons and points; `list_total` is before NOL's own discount and
        `price` the nightly average. Plans that cannot be booked (sold out, too
        many guests for the room) come back with `bookable: false`, NOL's reason
        and no price. A stay NOL marks sold out answers `availability:
        sold_out`; dates it does not sell, stays longer than the property allows
        and parties no room takes are a 422.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yanolja-rooms

        Args:
            stay: NOL stay id, or its page URL (`nol.yanolja.com/stay/domestic/3000998`).
            check_in: First night of the stay, `YYYY-MM-DD`.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in the one room quoted. (default 2, 1..20)
        """
        body = {
            "stay": stay,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
        }
        return await self._client.request("POST", "/v1/ota/yanolja", json=_drop_none(body))

    async def search(
        self,
        *,
        name: str,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find a NOL (Yanolja) stay id by name.

        NOL stay ids for a property name in Korea, from NOL's own search box, with the `stay_id`
        `POST /v1/ota/yanolja` takes as `stay`. Names are Korean; an English name matches when
        NOL keeps it (often in brackets) or its romanisation is close. No candidate is free.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yanolja-search

        Args:
            name: Hotel name as a guest would type it. Japanese and Korean sites list most hotels under
                their local-language name only.
            city: City or area, used to rank candidates.
            limit: Most candidates returned. (default 5, 1..10)
        """
        body = {
            "name": name,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ota/yanolja/search", json=_drop_none(body))


class AsyncZenhotels:
    """ZenHotels: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def rooms(
        self,
        *,
        check_in: str,
        url: Optional[str] = None,
        hotel: Optional[str] = None,
        name: Optional[str] = None,
        city: Optional[str] = None,
        check_out: Optional[str] = None,
        nights: Optional[int] = None,
        adults: Optional[int] = None,
        rooms: Optional[int] = None,
        currency: Optional[str] = None,
    ) -> "ApiResponse[t.ZenHotelsResponse]":
        """Rooms and rates for one stay.

        ZenHotels: every room and rate at one hotel for one stay.

        Each rate's `total` is the stay for every room with the taxes the rate shows (VAT, often
        city and occupancy taxes). Taxes paid at the hotel (a resort fee, a city tax) are in
        `taxes_at_hotel`, sometimes in the hotel's own currency; `total_with_hotel_taxes` adds
        them when they are in the stay's currency, else it is null. A hotel with no room for the
        stay is `availability: sold_out`; dates ZenHotels does not sell yet (about a year out),
        past dates and stays over 30 nights are a 422.

        Name the hotel by its ZenHotels `url`, its slug (`hotel`), or `name` (+
        `city`), looked up in the site's search box: `resolved` says which hotel
        was used.

        Credits: 12 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zenhotels-rooms

        Args:
            check_in: First night of the stay, `YYYY-MM-DD`.
            url: A ZenHotels hotel page (`.../mid7801627/<slug>/`).
            hotel: The hotel's slug, the last part of its URL.
            name: Hotel name, looked up in ZenHotels' own search box; the first hotel is used and
                `resolved` lists it with the others. Add `city`.
            city: With `name`: the city, sent with it.
            check_out: Departure date. An alternative to `nights` — if both are given, this wins.
            nights: Length of stay. Ignored when `check_out` is supplied. (default 1, 1..30)
            adults: Adults in all rooms, spread over them (1 to 6 per room). Totals cover all. (default 2,
                1..36)
            rooms: Rooms requested. (default 1, 1..6)
            currency: Currency of the totals (a code ZenHotels does not sell in is a 422). (default 'USD')
        """
        body = {
            "url": url,
            "hotel": hotel,
            "name": name,
            "city": city,
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "adults": adults,
            "rooms": rooms,
            "currency": currency,
        }
        return await self._client.request("POST", "/v1/ota/zenhotels", json=_drop_none(body))
