"""Events and ticketing resource classes.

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


class Draftkings:
    """DraftKings: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def slates(
        self,
        *,
        sport: Optional[Union[t.Sport, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List active DraftKings DFS slates (draft groups) by sport.

        List live DraftKings DFS slates with draft group IDs, game counts, start times and
        contest counts.

        Credits: 2 per call of up to 100 slates (no slates and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/draftkings-slates

        Args:
            sport: DraftKings sport code (e.g. 'NBA', 'NFL', 'MLB', 'NHL', 'PGA', 'SOC'). (default 'NBA')
            limit: Maximum slates to return (1-100). (default 30, 1..100)
        """
        body = {
            "sport": sport,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/draftkings/slates", json=_drop_none(body))

    def contests(
        self,
        *,
        sport: Optional[Union[t.Sport, str]] = None,
        draft_group_id: Optional[int] = None,
        guaranteed_only: Optional[bool] = None,
        min_prize_pool: Optional[float] = None,
        max_entry_fee: Optional[float] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List live DraftKings DFS contests ranked by prize pool.

        List DraftKings DFS contests with prize pool, entry fee, fill percentage and guaranteed
        status.

        Credits: 2 per call of up to 200 contests (no contests and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/draftkings-contests

        Args:
            sport: DraftKings sport code. (default 'NBA')
            draft_group_id: Optional DraftKings draft group (slate) ID to filter contests.
            guaranteed_only: Return only guaranteed prize pool (GPP) contests. (default false)
            min_prize_pool: Optional minimum prize pool in USD.
            max_entry_fee: Optional maximum entry fee in USD.
            limit: Maximum contests to return (1-200). (default 50, 1..200)
        """
        body = {
            "sport": sport,
            "draft_group_id": draft_group_id,
            "guaranteed_only": guaranteed_only,
            "min_prize_pool": min_prize_pool,
            "max_entry_fee": max_entry_fee,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/draftkings/contests", json=_drop_none(body))

    def salaries(
        self,
        *,
        draft_group_id: int,
        position: Optional[str] = None,
        team: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch player salary pool for a DraftKings DFS slate.

        Fetch deduplicated DraftKings DFS player salaries, positions, teams, injury status, FPPG
        and matchups.

        Credits: 2 per call of up to 500 players (an unknown slate and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/draftkings-salaries

        Args:
            draft_group_id: DraftKings draft group (slate) ID from /v1/draftkings/slates. (1..)
            position: Optional position filter (e.g. 'PG', 'QB', 'C', 'WR').
            team: Optional team abbreviation filter (e.g. 'MIL', 'LAL', 'KC').
            limit: Maximum players to return (1-500). (default 200, 1..500)
        """
        body = {
            "draft_group_id": draft_group_id,
            "position": position,
            "team": team,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/draftkings/salaries", json=_drop_none(body))


class Espn:
    """ESPN Sports: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def scoreboard(
        self,
        *,
        league: str,
        sport: Optional[str] = None,
        dates: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.EspnScoreboardResponse]":
        """Fetch live or scheduled scores and match results from ESPN (ATP/WTA Tennis, NBA, NFL, EPL, UCL & more).

        Fetch ESPN scoreboard events, competitors, scores, linescores, and betting odds for any
        supported league.

        Credits: 2 per scoreboard request (empty scoreboards and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/espn-scoreboard

        Args:
            league: League alias ('atp', 'wta', 'nba', 'nfl', 'mlb', 'nhl', 'epl', 'ucl', 'laliga',
                'bundesliga', 'mls', 'ufc', 'f1') or ESPN league slug ('eng.1', 'uefa.champions').
            sport: Optional ESPN sport slug ('tennis', 'basketball', 'football', 'baseball', 'hockey',
                'soccer', 'mma'). Inferred automatically for built-in league aliases.
            dates: Optional date filter in YYYYMMDD or YYYY-MM-DD format (e.g. '20261224').
            limit: Maximum events/matches to return (1-200). (default 50, 1..200)
        """
        body = {
            "league": league,
            "sport": sport,
            "dates": dates,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/espn/scoreboard", json=_drop_none(body))

    def standings(
        self,
        *,
        league: str,
        sport: Optional[str] = None,
        season: Optional[int] = None,
    ) -> "ApiResponse[t.EspnStandingsResponse]":
        """Fetch league standings tables from ESPN (NBA, NFL, MLB, NHL, EPL, La Liga, MLS & more).

        Fetch conference/division standings, records, points, and differentials from ESPN.

        Credits: 2 per standings request (empty standings and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/espn-standings

        Args:
            league: League alias ('epl', 'nba', 'nfl', 'mlb', 'nhl', 'laliga', 'bundesliga', 'seriea',
                'mls') or ESPN league slug.
            sport: Optional ESPN sport slug; inferred automatically for built-in aliases.
            season: Optional season year (e.g. 2026).
        """
        body = {
            "league": league,
            "sport": sport,
            "season": season,
        }
        return self._client.request("POST", "/v1/espn/standings", json=_drop_none(body))

    def news(
        self,
        *,
        league: str,
        sport: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.EspnNewsResponse]":
        """Fetch latest sports news headlines and articles from ESPN for any league.

        Fetch latest ESPN news headlines, summaries, publish timestamps, and URLs for a league.

        Credits: 2 per news page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/espn-news

        Args:
            league: League alias ('atp', 'wta', 'nba', 'nfl', 'epl', 'ucl', 'ufc', 'f1') or ESPN league
                slug.
            sport: Optional ESPN sport slug; inferred automatically for built-in aliases.
            limit: Maximum news articles to return (1-50). (default 25, 1..50)
        """
        body = {
            "league": league,
            "sport": sport,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/espn/news", json=_drop_none(body))


class Events:
    """Events: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        source: Union[t.Source, str],
        city: Optional[str] = None,
        country: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        category: Optional[str] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        source_params: Optional[Dict[str, Any]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Events from one provider, with a plain city.

        One page of events from a single provider, in a shared schema.

        Pass `source` (eventbrite, luma, residentadvisor, tradeshows, songkick, runsignup,
        sports, eventim, bandsintown, livenation, dice, allevents, university or 10times) plus a
        plain `city` where the source is city-based. Common dates, category, limit and page are
        translated into that provider's native input; `source_params` carries fields the source
        requires (league, area_id, metro_area, institution_id, site, state, industry,
        event_type, month). The per-provider routes stay available unchanged. There is no
        multi-source fan-out.

        Credits: 2, or 1 for sports and Live Nation (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/events-search

        Args:
            source: Event provider to query
            city: Plain city name (e.g. Toronto, or 'Paris, France' / 'Seattle, WA' to disambiguate).
                Translated per source; a native slug is also accepted. Songkick looks up any city by
                name
            country: Country name or code when the source needs one (tradeshows, Eventim, 10times)
            start_date: Events on or after this date, YYYY-MM-DD
            end_date: Events on or before this date, YYYY-MM-DD
            category: Category, genre or query text
            query: Optional free-text query
            limit: Maximum events to return
            page: Page number where the source paginates (default 1, 1..)
            source_params: Provider-specific fields (area_id, metro_area, league, institution_id, site, state,
                zipcode, ...)
        """
        body = {
            "source": source,
            "city": city,
            "country": country,
            "start_date": start_date,
            "end_date": end_date,
            "category": category,
            "query": query,
            "limit": limit,
            "page": page,
            "source_params": source_params,
        }
        return self._client.request("POST", "/v1/events/search", json=_drop_none(body))

    def eventbrite_search(
        self,
        *,
        city: str,
        page: Optional[int] = None,
        category: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Eventbrite events by city.

        One page (~20) of Eventbrite events from a city landing page.

        Each event carries name, dates, venue location with geo coordinates,
        the browse category it was listed under (`category`, e.g.
        `food-and-drink`), whether it is in person or online
        (`attendance_mode`), and the organizer. `price` is null here: the
        city pages carry no ticket prices. /v1/events/eventbrite/event
        returns them.

        Note: Results are relevance-ordered samples from the city, not a complete chronological
        listing.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eventbrite-search

        Args:
            city: Place slug, e.g. canada--toronto
            page: Page number (default 1, 1..)
            category: Browse slug, e.g. science-and-tech
        """
        body = {
            "city": city,
            "page": page,
            "category": category,
        }
        return self._client.request("POST", "/v1/events/eventbrite/search", json=_drop_none(body))

    def eventbrite_event(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Eventbrite event detail.

        Eventbrite event detail page with full description and pricing.

        Returns complete event data including description, organizer info, structured pricing,
        and venue details.

        Credits: 2 (a missing event and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eventbrite-event

        Args:
            url: Full Eventbrite event URL
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/events/eventbrite/event", json=_drop_none(body))

    def luma_search(
        self,
        *,
        city: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        category: Optional[str] = None,
        after: Optional[str] = None,
        pagination_cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Luma events by location.

        Luma events by city or coordinates.

        Returns tech meetups and community events with dates, location, hosts, and
        guest/interested counts. Luma events are primarily tech-focused.

        Provide either city or both latitude/longitude.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/luma-search

        Args:
            city: City name or place
            latitude: Latitude for location search
            longitude: Longitude for location search
            category: Event category filter
            after: ISO date for events after this date
            pagination_cursor: Cursor for pagination
            limit: Results per page (default 20, 1..100)
        """
        body = {
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "category": category,
            "after": after,
            "pagination_cursor": pagination_cursor,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/events/luma/search", json=_drop_none(body))

    def residentadvisor_search(
        self,
        *,
        area_id: int,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resident Advisor club nights and festivals.

        Resident Advisor events: club nights, festivals, and electronic music.

        Returns events with lineups, interested counts, venue info, and genres. The interested
        count serves as an attendance/popularity signal.

        area_id is RA's internal area code. Common area IDs: 8=New York, 13=London, 23=Los
        Angeles, 34=Berlin. Events from date_from (default today) onwards.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/residentadvisor-search

        Args:
            area_id: RA area ID (e.g., 8 New York, 13 London, 23 Los Angeles, 34 Berlin) (1..)
            date_from: Start date (YYYY-MM-DD); defaults to today
            date_to: End date (YYYY-MM-DD)
            page: Page number (default 1, 1..)
            page_size: Results per page (default 20, 1..100)
        """
        body = {
            "area_id": area_id,
            "date_from": date_from,
            "date_to": date_to,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request(
            "POST",
            "/v1/events/residentadvisor/search",
            json=_drop_none(body),
        )

    def tradeshows_search(
        self,
        *,
        country: str,
        city: Optional[str] = None,
        year: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Upcoming trade fairs by country (EventsEye).

        Upcoming trade fairs, expos and conferences in one country.

        From EventsEye's country listings: name, description, start/end date, city, venue and
        EventsEye URL. Fairs that already ended are skipped. An unknown country is a free 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tradeshows-search

        Args:
            country: Country as EventsEye spells it, e.g. germany, canada, united-kingdom
            city: Only fairs in this city (as listed, e.g. Munich)
            year: Only fairs starting in this year
        """
        body = {
            "country": country,
            "city": city,
            "year": year,
        }
        return self._client.request("POST", "/v1/events/tradeshows/search", json=_drop_none(body))

    def songkick_search(
        self,
        *,
        metro_area: Optional[str] = None,
        venue_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Songkick concerts and festivals.

        Upcoming Songkick concerts and festivals for one metro area or venue.

        metro_area is Songkick's id-slug from the metro URL, e.g. 27396-canada-toronto
        (songkick.com/metro-areas/27396-canada-toronto). An unknown id is a free 404. To search
        by plain city name use /v1/events/search with source songkick.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/songkick-search

        Args:
            metro_area: Songkick metro id-slug, e.g. 27396-canada-toronto or 11104-us-nashville
            venue_id: Songkick venue id-slug from songkick.com/venues/<id-slug>
        """
        body = {
            "metro_area": metro_area,
            "venue_id": venue_id,
        }
        return self._client.request("POST", "/v1/events/songkick/search", json=_drop_none(body))

    def races_search(
        self,
        *,
        state: Optional[str] = None,
        city: Optional[str] = None,
        zipcode: Optional[str] = None,
        radius: Optional[int] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        event_type: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """RunSignup race calendar.

        Upcoming runs, marathons and triathlons from RunSignup.

        By US state (optionally city) or ZIP code and radius; races from start_date (default
        today). Each race has name, next date, city, state, event types and RunSignup URL.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/races-search

        Args:
            state: US state code (e.g., 'NY', 'CA')
            city: City name (with state)
            zipcode: US ZIP code for a radius search
            radius: Miles around zipcode
            start_date: Races on or after (YYYY-MM-DD); default today
            end_date: Races on or before (YYYY-MM-DD)
            event_type: RunSignup event type, e.g. running_race, triathlon
            page: Page number (default 1, 1..)
            per_page: Results per page (default 20, 1..100)
        """
        body = {
            "state": state,
            "city": city,
            "zipcode": zipcode,
            "radius": radius,
            "start_date": start_date,
            "end_date": end_date,
            "event_type": event_type,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/events/races/search", json=_drop_none(body))

    def sports_schedule(
        self,
        *,
        league: str,
        team: Optional[str] = None,
        venue: Optional[str] = None,
        date_start: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Sports schedule for one league-day.

        One league-day of games from ESPN's public scoreboard (facts only).

        Teams, start time (UTC), venue name/city/country, indoor flag, status and attendance on
        completed games. MLB adds stadium capacity and coordinates from MLB statsapi. 1 credit;
        a day with no games is free.

        Credits: 1 per league-day (an empty schedule and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sports-schedule

        Args:
            league: League code: nfl, nba, mlb, nhl, epl, mls, laliga, bundesliga, seriea, ligue1
            team: Optional team name filter (substring, e.g. 'Lions')
            venue: Optional venue name filter (substring)
            date_start: The day, YYYY-MM-DD (default: today)
        """
        body = {
            "league": league,
            "team": team,
            "venue": venue,
            "date_start": date_start,
        }
        return self._client.request("POST", "/v1/events/sports/schedule", json=_drop_none(body))

    def eventim_search(
        self,
        *,
        country: str,
        city: str,
        category: Optional[str] = None,
        date: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Eventim events in one city (DE/AT/CH/NL).

        Up to 50 Eventim product groups (tours, series, events) in one city.

        Name, link, first/last date, categories, venue name/city/postcode, status
        (Available/SoldOut) and rating count. 2 credits; no results is free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eventim-search

        Args:
            country: Storefront: de (eventim.de), at (oeticket.com), ch (ticketcorner.ch), nl (eventim.nl)
            city: Storefront city id, e.g. '1' for Berlin on eventim.de
            category: Event category (optional)
            date: Events on or after this date, YYYY-MM-DD (optional)
            date_to: Events on or before this date, YYYY-MM-DD (optional)
        """
        body = {
            "country": country,
            "city": city,
            "category": category,
            "date": date,
            "date_to": date_to,
        }
        return self._client.request("POST", "/v1/events/eventim/search", json=_drop_none(body))

    def bandsintown_search(
        self,
        *,
        city: str,
        date: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bandsintown concerts by city.

        Upcoming concerts on a Bandsintown city page with public RSVP totals.

        Only the aggregate RSVP count per concert; never who RSVP'd. 2 credits; no results is
        free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bandsintown-search

        Args:
            city: City slug as in the site's URL (e.g. 'nashville-tn', 'new-york-ny')
            date: Optional date YYYY-MM-DD
        """
        body = {
            "city": city,
            "date": date,
        }
        return self._client.request("POST", "/v1/events/bandsintown/search", json=_drop_none(body))

    def livenation_search(
        self,
        *,
        site: str,
        city: Optional[str] = None,
        date: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live Nation events (AU/NZ/UK).

        One page (20) of Live Nation AU/NZ/UK concerts and festivals.

        Venue, IANA timezone, genres, lineup and ticket status. US Live Nation events are
        Ticketmaster inventory. 1 credit; no results is free.

        Credits: 1 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/livenation-search

        Args:
            site: Site code: au, nz, uk
            city: City name (optional), e.g. 'Sydney'
            date: Events on or after this date, YYYY-MM-DD (optional)
            page: Page number (20 events per page) (default 1, 1..100)
        """
        body = {
            "site": site,
            "city": city,
            "date": date,
            "page": page,
        }
        return self._client.request("POST", "/v1/events/livenation/search", json=_drop_none(body))

    def dice_search(
        self,
        *,
        city: str,
        date: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Dice events by city.

        The first page (up to 30) of Dice club nights, gigs and festivals.

        Start/end time, venue, lowest price and on-sale / sold-out status. 2 credits; an empty
        page is free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dice-search

        Args:
            city: Dice city slug: london, new-york, berlin, paris, ...
            date: Optional date YYYY-MM-DD
        """
        body = {
            "city": city,
            "date": date,
        }
        return self._client.request("POST", "/v1/events/dice/search", json=_drop_none(body))

    def allevents_search(
        self,
        *,
        city: str,
        category: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """AllEvents events by city.

        Community events, festivals and fairs on an AllEvents.in city page.

        Venue, address and coordinates per event. 2 credits; an empty page is free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/allevents-search

        Args:
            city: City slug as in the site's URL, e.g. 'nashville', 'toronto'
            category: Category slug (e.g. 'music', 'festivals'); default all
        """
        body = {
            "city": city,
            "category": category,
        }
        return self._client.request("POST", "/v1/events/allevents/search", json=_drop_none(body))

    def university_calendar(
        self,
        *,
        institution_id: str,
        academic_year: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """University academic calendar key dates.

        Move-in, classes, breaks, finals and commencement for one school-year.

        Registry: UT Austin and Ohio State. 2 credits per school-year.

        Credits: 2 per school-year (an empty calendar and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/university-calendar

        Args:
            institution_id: Institution id: ut-austin, ohio-state
            academic_year: Academic year start (2026 = 2026-27) (2020..2030)
        """
        body = {
            "institution_id": institution_id,
            "academic_year": academic_year,
        }
        return self._client.request(
            "POST",
            "/v1/events/university/calendar",
            json=_drop_none(body),
        )

    def tentimes_search(
        self,
        *,
        city: Optional[str] = None,
        country: Optional[str] = None,
        industry: Optional[str] = None,
        event_type: Optional[str] = None,
        month: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """10times trade shows and conferences by city or country.

        One 10times listing page of trade shows, conferences and expos.

        Pass a city slug (nashville-us) or a country slug (usa). Optional industry, event_type
        (tradeshows or conferences) and month filters. The public list may be capped (the page
        can say "Sign in to view more"); this route never signs in. 15 credits; an empty public
        list is free. A refusal or a changed page is 503; unknown slugs are 422.

        Credits: 15 per listing page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tentimes-search

        Args:
            city: Native slug (nashville-us, lasvegas-us) or a plain city name when it is unambiguous
            country: Native slug (usa, unitedkingdom, germany) or a country name
            industry: Industry slug, e.g. technology or medical-pharma
            event_type: tradeshows or conferences
            month: 10times month token: today, tomorrow, weekend, this week, next week, next months, or a
                month name
            start_date: Filter returned rows on or after this date, YYYY-MM-DD
            end_date: Filter returned rows on or before this date, YYYY-MM-DD
            page: Page number (reserved; the public list is one page) (default 1, 1..)
        """
        body = {
            "city": city,
            "country": country,
            "industry": industry,
            "event_type": event_type,
            "month": month,
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
        }
        return self._client.request("POST", "/v1/events/10times/search", json=_drop_none(body))

    def tentimes_event(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """10times event detail.

        One 10times event page: name, dates, venue, organizer and counts.

        Accepts a full https://10times.com/{slug} URL or a slug such as spiel. Roster suffixes
        are stripped. A page that does not finish loading in time is 503. 15 credits; failures
        are free.

        Credits: 15 per event (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tentimes-event

        Args:
            url: Full https://10times.com/{slug} URL or a slug such as spiel
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/events/10times/event", json=_drop_none(body))

    def seatgeek_search(
        self,
        *,
        q: str,
        city: Optional[str] = None,
        state: Optional[str] = None,
        country: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
        sort: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SeatGeek events with live price stats.

        One page of SeatGeek events.

        Each event carries local/UTC dates, venue and performers, plus the live secondary-market
        price stats: lowest, median, average, highest, listing and ticket counts.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seatgeek-search

        Args:
            q: Artist, team, event or venue keyword.
            city: Venue city filter.
            state: Venue state filter.
            country: Venue country code, e.g. US.
            page: One-based result page. (default 1, 1..100)
            per_page: Maximum events to return. (default 20, 1..100)
            sort: relevance, date_asc or date_desc. (default 'relevance')
        """
        body = {
            "q": q,
            "city": city,
            "state": state,
            "country": country,
            "page": page,
            "per_page": per_page,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/seatgeek/search", json=_drop_none(body))

    def ticketmaster_search(
        self,
        *,
        q: Optional[str] = None,
        url: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Ticketmaster events by keyword.

        One Ticketmaster search page (20 events).

        Each event carries local and UTC dates, venue, artists, category, its status flags and
        canonical URL. Ticket prices are not in the search payload.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ticketmaster-search

        Args:
            q: Artist, team, event or venue keyword. Needed unless url is given.
            url: A ticketmaster.com search URL; overrides q.
            page: Zero-based result page. (default 0, 0..100)
            limit: Maximum events to return (one page). (default 20, 1..20)
        """
        body = {
            "q": q,
            "url": url,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ticketmaster/search", json=_drop_none(body))

    def stubhub_search(
        self,
        *,
        q: Optional[str] = None,
        url: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """StubHub events by keyword.

        One page (20) of StubHub events.

        Each event carries local date/time, venue, URL and whether it has active listings. The
        search payload does not carry prices; see the event page. Can take several seconds.

        Credits: 5 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stubhub-search

        Args:
            q: Artist, team, event or venue keyword. Needed unless url is given.
            url: A stubhub.com search URL; overrides q.
            limit: Maximum events to return (one page). (default 20, 1..20)
        """
        body = {
            "q": q,
            "url": url,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/stubhub/search", json=_drop_none(body))


class FacebookEvents:
    """Facebook Events: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def list(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Public events from one Facebook events listing page.

        One page of public events from a Facebook events listing URL.

        An explore (city/place) page such as
        `facebook.com/events/explore/wichita-kansas/105674782800210/`, or a
        Page's public events page: the cards on that page.
        An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-events-list

        Args:
            url: A public facebook.com events listing page (an explore page or a Page's events page).
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/facebook/events", json=_drop_none(body))

    def event(
        self,
        *,
        event_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public Facebook event's detail by id or link.

        One public event in full, by `event_id` or its Facebook link.

        The listing row plus the about payload: end time and the event timezone abbreviation as
        Facebook prints it, the full description, the canceled flag, the ticket URL when the
        organizer gave one, and the hosts ("Event by …": name, id, profile link). The event's
        own exact going/interested counts are not in the signed-out payload, so the counts here
        are parsed from Facebook's own rounded sentence (carried verbatim in `social_context`).
        A deleted or private event is a 404 and is not billed.

        Credits: 2 (a missing event and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-event

        Args:
            event_id: Facebook's numeric event id: `event_id` of a row from `POST /v1/facebook/events`.
            url: A Facebook event link instead of `event_id`: `facebook.com/events/<id>` (with or without
                a venue/title slug before the id).
        """
        body = {
            "event_id": event_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/facebook/event", json=_drop_none(body))


class Meetup:
    """Meetup: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        location: Optional[str] = None,
        event_type: Optional[Union[Literal["online", "inPerson"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public Meetup events by keyword, location, and format.

        Search public Meetup community events with dates, RSVP counts, fees, host groups, and
        venues.

        Credits: 2 per call of up to 50 events (no events and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/meetup-search

        Args:
            query: Event topic or keyword (e.g. 'python', 'startup', 'hiking').
            location: Optional city or location string (e.g. 'us--ny--New York', 'London, GB').
            event_type: Optional format filter: 'online' or 'inPerson'.
            limit: Maximum events to return (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "location": location,
            "event_type": event_type,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/meetup/search", json=_drop_none(body))


class Odds:
    """Odds Comparison: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def compare(
        self,
        *,
        query: Optional[str] = None,
        sport: Optional[Union[Literal["nba", "nfl", "nhl", "mlb", "ncaab", "ncaaf"], str]] = None,
        teams: Optional[List[str]] = None,
        date: Optional[str] = None,
        sites: Optional[List[Union[Literal["polymarket", "kalshi", "pinnacle", "fanduel", "predictit", "smarkets"], str]]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Compare odds for a game or a question across sites.

        Game mode (``sport`` + ``teams``): the moneyline on Polymarket, Kalshi, Pinnacle and
        FanDuel side by side, with the best price and the no-vig consensus for each team.
        Question mode (``query``): the matching markets on Polymarket, Kalshi, PredictIt and
        Smarkets, and each outcome's price on every site that lists the same question.

        Credits: 5 per call, one game or one question across up to four sites (nothing matched
        and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/odds-compare

        Args:
            query: Question mode: words of a prediction-market question, for example 'Fed decision
                December' or '2028 Republican nominee'. Compares Polymarket, Kalshi, PredictIt and
                Smarkets. Leave out sport and teams.
            sport: Game mode: the league. Compares the game's moneyline on Polymarket, Kalshi, Pinnacle and
                FanDuel. Needs teams.
            teams: Game mode: one or two teams, as a nickname ('Lakers'), a full name ('Los Angeles
                Lakers') or, for college, the school ('Duke').
            date: Game mode: the game's US date (YYYY-MM-DD). Without it, the next game between the teams.
            sites: Optional subset of sites. Game mode takes polymarket, kalshi, pinnacle and fanduel;
                question mode takes polymarket, kalshi, predictit and smarkets. Default: all four of the
                mode.
            limit: Question mode: markets per site (1-10). (default 3, 1..10)
        """
        body = {
            "query": query,
            "sport": sport,
            "teams": teams,
            "date": date,
            "sites": sites,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/odds/compare", json=_drop_none(body))


class Transfermarkt:
    """Transfermarkt: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.TransfermarktSearchResponse]":
        """Search football players and market valuations on Transfermarkt.

        Search football players on Transfermarkt by name, returning clubs, ages, positions, and
        market values.

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/transfermarkt-search

        Args:
            query: Player name to search on Transfermarkt (e.g. 'Haaland', 'Messi', 'Mbappe').
            limit: Maximum player matches to return (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/transfermarkt/search", json=_drop_none(body))

    def player(
        self,
        *,
        player_id_or_url: str,
    ) -> "ApiResponse[t.TransfermarktPlayerResponse]":
        """Fetch a football player's full profile and market value on Transfermarkt.

        Fetch player bio, club, contract expiry, agent, nationality, and market valuation from
        Transfermarkt.

        Credits: 2 per player profile (unknown players and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/transfermarkt-player

        Args:
            player_id_or_url: Numeric Transfermarkt player ID (e.g. '418560') or full transfermarkt.com player profile
                URL.
        """
        body = {
            "player_id_or_url": player_id_or_url,
        }
        return self._client.request("POST", "/v1/transfermarkt/player", json=_drop_none(body))


class AsyncDraftkings:
    """DraftKings: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def slates(
        self,
        *,
        sport: Optional[Union[t.Sport, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List active DraftKings DFS slates (draft groups) by sport.

        List live DraftKings DFS slates with draft group IDs, game counts, start times and
        contest counts.

        Credits: 2 per call of up to 100 slates (no slates and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/draftkings-slates

        Args:
            sport: DraftKings sport code (e.g. 'NBA', 'NFL', 'MLB', 'NHL', 'PGA', 'SOC'). (default 'NBA')
            limit: Maximum slates to return (1-100). (default 30, 1..100)
        """
        body = {
            "sport": sport,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/draftkings/slates", json=_drop_none(body))

    async def contests(
        self,
        *,
        sport: Optional[Union[t.Sport, str]] = None,
        draft_group_id: Optional[int] = None,
        guaranteed_only: Optional[bool] = None,
        min_prize_pool: Optional[float] = None,
        max_entry_fee: Optional[float] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List live DraftKings DFS contests ranked by prize pool.

        List DraftKings DFS contests with prize pool, entry fee, fill percentage and guaranteed
        status.

        Credits: 2 per call of up to 200 contests (no contests and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/draftkings-contests

        Args:
            sport: DraftKings sport code. (default 'NBA')
            draft_group_id: Optional DraftKings draft group (slate) ID to filter contests.
            guaranteed_only: Return only guaranteed prize pool (GPP) contests. (default false)
            min_prize_pool: Optional minimum prize pool in USD.
            max_entry_fee: Optional maximum entry fee in USD.
            limit: Maximum contests to return (1-200). (default 50, 1..200)
        """
        body = {
            "sport": sport,
            "draft_group_id": draft_group_id,
            "guaranteed_only": guaranteed_only,
            "min_prize_pool": min_prize_pool,
            "max_entry_fee": max_entry_fee,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/draftkings/contests", json=_drop_none(body))

    async def salaries(
        self,
        *,
        draft_group_id: int,
        position: Optional[str] = None,
        team: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch player salary pool for a DraftKings DFS slate.

        Fetch deduplicated DraftKings DFS player salaries, positions, teams, injury status, FPPG
        and matchups.

        Credits: 2 per call of up to 500 players (an unknown slate and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/draftkings-salaries

        Args:
            draft_group_id: DraftKings draft group (slate) ID from /v1/draftkings/slates. (1..)
            position: Optional position filter (e.g. 'PG', 'QB', 'C', 'WR').
            team: Optional team abbreviation filter (e.g. 'MIL', 'LAL', 'KC').
            limit: Maximum players to return (1-500). (default 200, 1..500)
        """
        body = {
            "draft_group_id": draft_group_id,
            "position": position,
            "team": team,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/draftkings/salaries", json=_drop_none(body))


class AsyncEspn:
    """ESPN Sports: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def scoreboard(
        self,
        *,
        league: str,
        sport: Optional[str] = None,
        dates: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.EspnScoreboardResponse]":
        """Fetch live or scheduled scores and match results from ESPN (ATP/WTA Tennis, NBA, NFL, EPL, UCL & more).

        Fetch ESPN scoreboard events, competitors, scores, linescores, and betting odds for any
        supported league.

        Credits: 2 per scoreboard request (empty scoreboards and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/espn-scoreboard

        Args:
            league: League alias ('atp', 'wta', 'nba', 'nfl', 'mlb', 'nhl', 'epl', 'ucl', 'laliga',
                'bundesliga', 'mls', 'ufc', 'f1') or ESPN league slug ('eng.1', 'uefa.champions').
            sport: Optional ESPN sport slug ('tennis', 'basketball', 'football', 'baseball', 'hockey',
                'soccer', 'mma'). Inferred automatically for built-in league aliases.
            dates: Optional date filter in YYYYMMDD or YYYY-MM-DD format (e.g. '20261224').
            limit: Maximum events/matches to return (1-200). (default 50, 1..200)
        """
        body = {
            "league": league,
            "sport": sport,
            "dates": dates,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/espn/scoreboard", json=_drop_none(body))

    async def standings(
        self,
        *,
        league: str,
        sport: Optional[str] = None,
        season: Optional[int] = None,
    ) -> "ApiResponse[t.EspnStandingsResponse]":
        """Fetch league standings tables from ESPN (NBA, NFL, MLB, NHL, EPL, La Liga, MLS & more).

        Fetch conference/division standings, records, points, and differentials from ESPN.

        Credits: 2 per standings request (empty standings and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/espn-standings

        Args:
            league: League alias ('epl', 'nba', 'nfl', 'mlb', 'nhl', 'laliga', 'bundesliga', 'seriea',
                'mls') or ESPN league slug.
            sport: Optional ESPN sport slug; inferred automatically for built-in aliases.
            season: Optional season year (e.g. 2026).
        """
        body = {
            "league": league,
            "sport": sport,
            "season": season,
        }
        return await self._client.request("POST", "/v1/espn/standings", json=_drop_none(body))

    async def news(
        self,
        *,
        league: str,
        sport: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.EspnNewsResponse]":
        """Fetch latest sports news headlines and articles from ESPN for any league.

        Fetch latest ESPN news headlines, summaries, publish timestamps, and URLs for a league.

        Credits: 2 per news page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/espn-news

        Args:
            league: League alias ('atp', 'wta', 'nba', 'nfl', 'epl', 'ucl', 'ufc', 'f1') or ESPN league
                slug.
            sport: Optional ESPN sport slug; inferred automatically for built-in aliases.
            limit: Maximum news articles to return (1-50). (default 25, 1..50)
        """
        body = {
            "league": league,
            "sport": sport,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/espn/news", json=_drop_none(body))


class AsyncEvents:
    """Events: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        source: Union[t.Source, str],
        city: Optional[str] = None,
        country: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        category: Optional[str] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        source_params: Optional[Dict[str, Any]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Events from one provider, with a plain city.

        One page of events from a single provider, in a shared schema.

        Pass `source` (eventbrite, luma, residentadvisor, tradeshows, songkick, runsignup,
        sports, eventim, bandsintown, livenation, dice, allevents, university or 10times) plus a
        plain `city` where the source is city-based. Common dates, category, limit and page are
        translated into that provider's native input; `source_params` carries fields the source
        requires (league, area_id, metro_area, institution_id, site, state, industry,
        event_type, month). The per-provider routes stay available unchanged. There is no
        multi-source fan-out.

        Credits: 2, or 1 for sports and Live Nation (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/events-search

        Args:
            source: Event provider to query
            city: Plain city name (e.g. Toronto, or 'Paris, France' / 'Seattle, WA' to disambiguate).
                Translated per source; a native slug is also accepted. Songkick looks up any city by
                name
            country: Country name or code when the source needs one (tradeshows, Eventim, 10times)
            start_date: Events on or after this date, YYYY-MM-DD
            end_date: Events on or before this date, YYYY-MM-DD
            category: Category, genre or query text
            query: Optional free-text query
            limit: Maximum events to return
            page: Page number where the source paginates (default 1, 1..)
            source_params: Provider-specific fields (area_id, metro_area, league, institution_id, site, state,
                zipcode, ...)
        """
        body = {
            "source": source,
            "city": city,
            "country": country,
            "start_date": start_date,
            "end_date": end_date,
            "category": category,
            "query": query,
            "limit": limit,
            "page": page,
            "source_params": source_params,
        }
        return await self._client.request("POST", "/v1/events/search", json=_drop_none(body))

    async def eventbrite_search(
        self,
        *,
        city: str,
        page: Optional[int] = None,
        category: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Eventbrite events by city.

        One page (~20) of Eventbrite events from a city landing page.

        Each event carries name, dates, venue location with geo coordinates,
        the browse category it was listed under (`category`, e.g.
        `food-and-drink`), whether it is in person or online
        (`attendance_mode`), and the organizer. `price` is null here: the
        city pages carry no ticket prices. /v1/events/eventbrite/event
        returns them.

        Note: Results are relevance-ordered samples from the city, not a complete chronological
        listing.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eventbrite-search

        Args:
            city: Place slug, e.g. canada--toronto
            page: Page number (default 1, 1..)
            category: Browse slug, e.g. science-and-tech
        """
        body = {
            "city": city,
            "page": page,
            "category": category,
        }
        return await self._client.request("POST", "/v1/events/eventbrite/search", json=_drop_none(body))

    async def eventbrite_event(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Eventbrite event detail.

        Eventbrite event detail page with full description and pricing.

        Returns complete event data including description, organizer info, structured pricing,
        and venue details.

        Credits: 2 (a missing event and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eventbrite-event

        Args:
            url: Full Eventbrite event URL
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/events/eventbrite/event", json=_drop_none(body))

    async def luma_search(
        self,
        *,
        city: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        category: Optional[str] = None,
        after: Optional[str] = None,
        pagination_cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Luma events by location.

        Luma events by city or coordinates.

        Returns tech meetups and community events with dates, location, hosts, and
        guest/interested counts. Luma events are primarily tech-focused.

        Provide either city or both latitude/longitude.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/luma-search

        Args:
            city: City name or place
            latitude: Latitude for location search
            longitude: Longitude for location search
            category: Event category filter
            after: ISO date for events after this date
            pagination_cursor: Cursor for pagination
            limit: Results per page (default 20, 1..100)
        """
        body = {
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "category": category,
            "after": after,
            "pagination_cursor": pagination_cursor,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/events/luma/search", json=_drop_none(body))

    async def residentadvisor_search(
        self,
        *,
        area_id: int,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resident Advisor club nights and festivals.

        Resident Advisor events: club nights, festivals, and electronic music.

        Returns events with lineups, interested counts, venue info, and genres. The interested
        count serves as an attendance/popularity signal.

        area_id is RA's internal area code. Common area IDs: 8=New York, 13=London, 23=Los
        Angeles, 34=Berlin. Events from date_from (default today) onwards.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/residentadvisor-search

        Args:
            area_id: RA area ID (e.g., 8 New York, 13 London, 23 Los Angeles, 34 Berlin) (1..)
            date_from: Start date (YYYY-MM-DD); defaults to today
            date_to: End date (YYYY-MM-DD)
            page: Page number (default 1, 1..)
            page_size: Results per page (default 20, 1..100)
        """
        body = {
            "area_id": area_id,
            "date_from": date_from,
            "date_to": date_to,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request(
            "POST",
            "/v1/events/residentadvisor/search",
            json=_drop_none(body),
        )

    async def tradeshows_search(
        self,
        *,
        country: str,
        city: Optional[str] = None,
        year: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Upcoming trade fairs by country (EventsEye).

        Upcoming trade fairs, expos and conferences in one country.

        From EventsEye's country listings: name, description, start/end date, city, venue and
        EventsEye URL. Fairs that already ended are skipped. An unknown country is a free 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tradeshows-search

        Args:
            country: Country as EventsEye spells it, e.g. germany, canada, united-kingdom
            city: Only fairs in this city (as listed, e.g. Munich)
            year: Only fairs starting in this year
        """
        body = {
            "country": country,
            "city": city,
            "year": year,
        }
        return await self._client.request("POST", "/v1/events/tradeshows/search", json=_drop_none(body))

    async def songkick_search(
        self,
        *,
        metro_area: Optional[str] = None,
        venue_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Songkick concerts and festivals.

        Upcoming Songkick concerts and festivals for one metro area or venue.

        metro_area is Songkick's id-slug from the metro URL, e.g. 27396-canada-toronto
        (songkick.com/metro-areas/27396-canada-toronto). An unknown id is a free 404. To search
        by plain city name use /v1/events/search with source songkick.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/songkick-search

        Args:
            metro_area: Songkick metro id-slug, e.g. 27396-canada-toronto or 11104-us-nashville
            venue_id: Songkick venue id-slug from songkick.com/venues/<id-slug>
        """
        body = {
            "metro_area": metro_area,
            "venue_id": venue_id,
        }
        return await self._client.request("POST", "/v1/events/songkick/search", json=_drop_none(body))

    async def races_search(
        self,
        *,
        state: Optional[str] = None,
        city: Optional[str] = None,
        zipcode: Optional[str] = None,
        radius: Optional[int] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        event_type: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """RunSignup race calendar.

        Upcoming runs, marathons and triathlons from RunSignup.

        By US state (optionally city) or ZIP code and radius; races from start_date (default
        today). Each race has name, next date, city, state, event types and RunSignup URL.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/races-search

        Args:
            state: US state code (e.g., 'NY', 'CA')
            city: City name (with state)
            zipcode: US ZIP code for a radius search
            radius: Miles around zipcode
            start_date: Races on or after (YYYY-MM-DD); default today
            end_date: Races on or before (YYYY-MM-DD)
            event_type: RunSignup event type, e.g. running_race, triathlon
            page: Page number (default 1, 1..)
            per_page: Results per page (default 20, 1..100)
        """
        body = {
            "state": state,
            "city": city,
            "zipcode": zipcode,
            "radius": radius,
            "start_date": start_date,
            "end_date": end_date,
            "event_type": event_type,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/events/races/search", json=_drop_none(body))

    async def sports_schedule(
        self,
        *,
        league: str,
        team: Optional[str] = None,
        venue: Optional[str] = None,
        date_start: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Sports schedule for one league-day.

        One league-day of games from ESPN's public scoreboard (facts only).

        Teams, start time (UTC), venue name/city/country, indoor flag, status and attendance on
        completed games. MLB adds stadium capacity and coordinates from MLB statsapi. 1 credit;
        a day with no games is free.

        Credits: 1 per league-day (an empty schedule and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sports-schedule

        Args:
            league: League code: nfl, nba, mlb, nhl, epl, mls, laliga, bundesliga, seriea, ligue1
            team: Optional team name filter (substring, e.g. 'Lions')
            venue: Optional venue name filter (substring)
            date_start: The day, YYYY-MM-DD (default: today)
        """
        body = {
            "league": league,
            "team": team,
            "venue": venue,
            "date_start": date_start,
        }
        return await self._client.request("POST", "/v1/events/sports/schedule", json=_drop_none(body))

    async def eventim_search(
        self,
        *,
        country: str,
        city: str,
        category: Optional[str] = None,
        date: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Eventim events in one city (DE/AT/CH/NL).

        Up to 50 Eventim product groups (tours, series, events) in one city.

        Name, link, first/last date, categories, venue name/city/postcode, status
        (Available/SoldOut) and rating count. 2 credits; no results is free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eventim-search

        Args:
            country: Storefront: de (eventim.de), at (oeticket.com), ch (ticketcorner.ch), nl (eventim.nl)
            city: Storefront city id, e.g. '1' for Berlin on eventim.de
            category: Event category (optional)
            date: Events on or after this date, YYYY-MM-DD (optional)
            date_to: Events on or before this date, YYYY-MM-DD (optional)
        """
        body = {
            "country": country,
            "city": city,
            "category": category,
            "date": date,
            "date_to": date_to,
        }
        return await self._client.request("POST", "/v1/events/eventim/search", json=_drop_none(body))

    async def bandsintown_search(
        self,
        *,
        city: str,
        date: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bandsintown concerts by city.

        Upcoming concerts on a Bandsintown city page with public RSVP totals.

        Only the aggregate RSVP count per concert; never who RSVP'd. 2 credits; no results is
        free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bandsintown-search

        Args:
            city: City slug as in the site's URL (e.g. 'nashville-tn', 'new-york-ny')
            date: Optional date YYYY-MM-DD
        """
        body = {
            "city": city,
            "date": date,
        }
        return await self._client.request("POST", "/v1/events/bandsintown/search", json=_drop_none(body))

    async def livenation_search(
        self,
        *,
        site: str,
        city: Optional[str] = None,
        date: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live Nation events (AU/NZ/UK).

        One page (20) of Live Nation AU/NZ/UK concerts and festivals.

        Venue, IANA timezone, genres, lineup and ticket status. US Live Nation events are
        Ticketmaster inventory. 1 credit; no results is free.

        Credits: 1 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/livenation-search

        Args:
            site: Site code: au, nz, uk
            city: City name (optional), e.g. 'Sydney'
            date: Events on or after this date, YYYY-MM-DD (optional)
            page: Page number (20 events per page) (default 1, 1..100)
        """
        body = {
            "site": site,
            "city": city,
            "date": date,
            "page": page,
        }
        return await self._client.request("POST", "/v1/events/livenation/search", json=_drop_none(body))

    async def dice_search(
        self,
        *,
        city: str,
        date: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Dice events by city.

        The first page (up to 30) of Dice club nights, gigs and festivals.

        Start/end time, venue, lowest price and on-sale / sold-out status. 2 credits; an empty
        page is free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dice-search

        Args:
            city: Dice city slug: london, new-york, berlin, paris, ...
            date: Optional date YYYY-MM-DD
        """
        body = {
            "city": city,
            "date": date,
        }
        return await self._client.request("POST", "/v1/events/dice/search", json=_drop_none(body))

    async def allevents_search(
        self,
        *,
        city: str,
        category: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """AllEvents events by city.

        Community events, festivals and fairs on an AllEvents.in city page.

        Venue, address and coordinates per event. 2 credits; an empty page is free.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/allevents-search

        Args:
            city: City slug as in the site's URL, e.g. 'nashville', 'toronto'
            category: Category slug (e.g. 'music', 'festivals'); default all
        """
        body = {
            "city": city,
            "category": category,
        }
        return await self._client.request("POST", "/v1/events/allevents/search", json=_drop_none(body))

    async def university_calendar(
        self,
        *,
        institution_id: str,
        academic_year: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """University academic calendar key dates.

        Move-in, classes, breaks, finals and commencement for one school-year.

        Registry: UT Austin and Ohio State. 2 credits per school-year.

        Credits: 2 per school-year (an empty calendar and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/university-calendar

        Args:
            institution_id: Institution id: ut-austin, ohio-state
            academic_year: Academic year start (2026 = 2026-27) (2020..2030)
        """
        body = {
            "institution_id": institution_id,
            "academic_year": academic_year,
        }
        return await self._client.request(
            "POST",
            "/v1/events/university/calendar",
            json=_drop_none(body),
        )

    async def tentimes_search(
        self,
        *,
        city: Optional[str] = None,
        country: Optional[str] = None,
        industry: Optional[str] = None,
        event_type: Optional[str] = None,
        month: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """10times trade shows and conferences by city or country.

        One 10times listing page of trade shows, conferences and expos.

        Pass a city slug (nashville-us) or a country slug (usa). Optional industry, event_type
        (tradeshows or conferences) and month filters. The public list may be capped (the page
        can say "Sign in to view more"); this route never signs in. 15 credits; an empty public
        list is free. A refusal or a changed page is 503; unknown slugs are 422.

        Credits: 15 per listing page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tentimes-search

        Args:
            city: Native slug (nashville-us, lasvegas-us) or a plain city name when it is unambiguous
            country: Native slug (usa, unitedkingdom, germany) or a country name
            industry: Industry slug, e.g. technology or medical-pharma
            event_type: tradeshows or conferences
            month: 10times month token: today, tomorrow, weekend, this week, next week, next months, or a
                month name
            start_date: Filter returned rows on or after this date, YYYY-MM-DD
            end_date: Filter returned rows on or before this date, YYYY-MM-DD
            page: Page number (reserved; the public list is one page) (default 1, 1..)
        """
        body = {
            "city": city,
            "country": country,
            "industry": industry,
            "event_type": event_type,
            "month": month,
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
        }
        return await self._client.request("POST", "/v1/events/10times/search", json=_drop_none(body))

    async def tentimes_event(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """10times event detail.

        One 10times event page: name, dates, venue, organizer and counts.

        Accepts a full https://10times.com/{slug} URL or a slug such as spiel. Roster suffixes
        are stripped. A page that does not finish loading in time is 503. 15 credits; failures
        are free.

        Credits: 15 per event (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tentimes-event

        Args:
            url: Full https://10times.com/{slug} URL or a slug such as spiel
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/events/10times/event", json=_drop_none(body))

    async def seatgeek_search(
        self,
        *,
        q: str,
        city: Optional[str] = None,
        state: Optional[str] = None,
        country: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
        sort: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SeatGeek events with live price stats.

        One page of SeatGeek events.

        Each event carries local/UTC dates, venue and performers, plus the live secondary-market
        price stats: lowest, median, average, highest, listing and ticket counts.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seatgeek-search

        Args:
            q: Artist, team, event or venue keyword.
            city: Venue city filter.
            state: Venue state filter.
            country: Venue country code, e.g. US.
            page: One-based result page. (default 1, 1..100)
            per_page: Maximum events to return. (default 20, 1..100)
            sort: relevance, date_asc or date_desc. (default 'relevance')
        """
        body = {
            "q": q,
            "city": city,
            "state": state,
            "country": country,
            "page": page,
            "per_page": per_page,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/seatgeek/search", json=_drop_none(body))

    async def ticketmaster_search(
        self,
        *,
        q: Optional[str] = None,
        url: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Ticketmaster events by keyword.

        One Ticketmaster search page (20 events).

        Each event carries local and UTC dates, venue, artists, category, its status flags and
        canonical URL. Ticket prices are not in the search payload.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ticketmaster-search

        Args:
            q: Artist, team, event or venue keyword. Needed unless url is given.
            url: A ticketmaster.com search URL; overrides q.
            page: Zero-based result page. (default 0, 0..100)
            limit: Maximum events to return (one page). (default 20, 1..20)
        """
        body = {
            "q": q,
            "url": url,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ticketmaster/search", json=_drop_none(body))

    async def stubhub_search(
        self,
        *,
        q: Optional[str] = None,
        url: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """StubHub events by keyword.

        One page (20) of StubHub events.

        Each event carries local date/time, venue, URL and whether it has active listings. The
        search payload does not carry prices; see the event page. Can take several seconds.

        Credits: 5 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stubhub-search

        Args:
            q: Artist, team, event or venue keyword. Needed unless url is given.
            url: A stubhub.com search URL; overrides q.
            limit: Maximum events to return (one page). (default 20, 1..20)
        """
        body = {
            "q": q,
            "url": url,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/stubhub/search", json=_drop_none(body))


class AsyncFacebookEvents:
    """Facebook Events: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def list(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Public events from one Facebook events listing page.

        One page of public events from a Facebook events listing URL.

        An explore (city/place) page such as
        `facebook.com/events/explore/wichita-kansas/105674782800210/`, or a
        Page's public events page: the cards on that page.
        An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-events-list

        Args:
            url: A public facebook.com events listing page (an explore page or a Page's events page).
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/facebook/events", json=_drop_none(body))

    async def event(
        self,
        *,
        event_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public Facebook event's detail by id or link.

        One public event in full, by `event_id` or its Facebook link.

        The listing row plus the about payload: end time and the event timezone abbreviation as
        Facebook prints it, the full description, the canceled flag, the ticket URL when the
        organizer gave one, and the hosts ("Event by …": name, id, profile link). The event's
        own exact going/interested counts are not in the signed-out payload, so the counts here
        are parsed from Facebook's own rounded sentence (carried verbatim in `social_context`).
        A deleted or private event is a 404 and is not billed.

        Credits: 2 (a missing event and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-event

        Args:
            event_id: Facebook's numeric event id: `event_id` of a row from `POST /v1/facebook/events`.
            url: A Facebook event link instead of `event_id`: `facebook.com/events/<id>` (with or without
                a venue/title slug before the id).
        """
        body = {
            "event_id": event_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/facebook/event", json=_drop_none(body))


class AsyncMeetup:
    """Meetup: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        location: Optional[str] = None,
        event_type: Optional[Union[Literal["online", "inPerson"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public Meetup events by keyword, location, and format.

        Search public Meetup community events with dates, RSVP counts, fees, host groups, and
        venues.

        Credits: 2 per call of up to 50 events (no events and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/meetup-search

        Args:
            query: Event topic or keyword (e.g. 'python', 'startup', 'hiking').
            location: Optional city or location string (e.g. 'us--ny--New York', 'London, GB').
            event_type: Optional format filter: 'online' or 'inPerson'.
            limit: Maximum events to return (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "location": location,
            "event_type": event_type,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/meetup/search", json=_drop_none(body))


class AsyncOdds:
    """Odds Comparison: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def compare(
        self,
        *,
        query: Optional[str] = None,
        sport: Optional[Union[Literal["nba", "nfl", "nhl", "mlb", "ncaab", "ncaaf"], str]] = None,
        teams: Optional[List[str]] = None,
        date: Optional[str] = None,
        sites: Optional[List[Union[Literal["polymarket", "kalshi", "pinnacle", "fanduel", "predictit", "smarkets"], str]]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Compare odds for a game or a question across sites.

        Game mode (``sport`` + ``teams``): the moneyline on Polymarket, Kalshi, Pinnacle and
        FanDuel side by side, with the best price and the no-vig consensus for each team.
        Question mode (``query``): the matching markets on Polymarket, Kalshi, PredictIt and
        Smarkets, and each outcome's price on every site that lists the same question.

        Credits: 5 per call, one game or one question across up to four sites (nothing matched
        and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/odds-compare

        Args:
            query: Question mode: words of a prediction-market question, for example 'Fed decision
                December' or '2028 Republican nominee'. Compares Polymarket, Kalshi, PredictIt and
                Smarkets. Leave out sport and teams.
            sport: Game mode: the league. Compares the game's moneyline on Polymarket, Kalshi, Pinnacle and
                FanDuel. Needs teams.
            teams: Game mode: one or two teams, as a nickname ('Lakers'), a full name ('Los Angeles
                Lakers') or, for college, the school ('Duke').
            date: Game mode: the game's US date (YYYY-MM-DD). Without it, the next game between the teams.
            sites: Optional subset of sites. Game mode takes polymarket, kalshi, pinnacle and fanduel;
                question mode takes polymarket, kalshi, predictit and smarkets. Default: all four of the
                mode.
            limit: Question mode: markets per site (1-10). (default 3, 1..10)
        """
        body = {
            "query": query,
            "sport": sport,
            "teams": teams,
            "date": date,
            "sites": sites,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/odds/compare", json=_drop_none(body))


class AsyncTransfermarkt:
    """Transfermarkt: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.TransfermarktSearchResponse]":
        """Search football players and market valuations on Transfermarkt.

        Search football players on Transfermarkt by name, returning clubs, ages, positions, and
        market values.

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/transfermarkt-search

        Args:
            query: Player name to search on Transfermarkt (e.g. 'Haaland', 'Messi', 'Mbappe').
            limit: Maximum player matches to return (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/transfermarkt/search", json=_drop_none(body))

    async def player(
        self,
        *,
        player_id_or_url: str,
    ) -> "ApiResponse[t.TransfermarktPlayerResponse]":
        """Fetch a football player's full profile and market value on Transfermarkt.

        Fetch player bio, club, contract expiry, agent, nationality, and market valuation from
        Transfermarkt.

        Credits: 2 per player profile (unknown players and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/transfermarkt-player

        Args:
            player_id_or_url: Numeric Transfermarkt player ID (e.g. '418560') or full transfermarkt.com player profile
                URL.
        """
        body = {
            "player_id_or_url": player_id_or_url,
        }
        return await self._client.request("POST", "/v1/transfermarkt/player", json=_drop_none(body))
