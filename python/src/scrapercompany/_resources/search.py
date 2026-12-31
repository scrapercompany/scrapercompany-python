"""Search, maps, trends, ads and SEO resource classes.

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

        One page of Google web results.

        This call can take several seconds. The answer carries the organic
        list, the People Also Ask questions (the
        questions only: answers load on expansion and are not in the DOM), the
        AI Overview text when Google generates one, and related searches.
        `link` is Google's `/goto` redirect unless `resolve=true`, which follows
        each one (one HTTP request per result). `location` (a canonical place
        name such as `Austin,Texas,United States`) or a raw `uule` localizes the
        results to a city; `gl` sets the country the results are for.

        Credits: 7 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-search

        Args:
            q: Search query.
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form),
                which localizes results to that city. Set `gl` to the place's country. Cannot be
                combined with `uule`.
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

        Each suggestion carries its `value`; the
        default `chrome` client adds Google's `type` (`QUERY`, `NAVIGATION`)
        and `relevance` score, and `gws-wiz` adds entity `title`, `description`
        and `thumbnail`. Same request and response names as the standard SERP API `google_autocomplete`; also served at
        `GET /api/v1/search?engine=google_autocomplete`. An empty answer is not
        charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-autocomplete

        Args:
            q: The partial query to complete.
            client: Which Google suggest client's format to return: `chrome` (type + relevance), `firefox`,
                `safari`, `toolbar`, `psy-ab`/`gws-wiz` (entity title, description, thumbnail), or
                `youtube`. (default 'chrome')
            cp: Cursor position inside `q` (0 = start). Google completes the word at the cursor; omitted
                means the end of `q`.
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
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
        color: Optional[Union[t.Color14, str]] = None,
        image_type: Optional[Union[Literal["clipart", "line_drawing", "gif", "face", "photo"], str]] = None,
        time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]] = None,
        usage_rights: Optional[Union[Literal["creative_commons_licenses", "commercial_or_other_licenses"], str]] = None,
        aspect_ratio: Optional[Union[Literal["square", "tall", "wide", "panoramic"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Images results with original URLs and sizes.

        One page (up to 100) of Google Images results.

        This call can take several seconds. Each image carries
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
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form),
                which localizes results to that city. Set `gl` to the place's country. Cannot be
                combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page, 100 images per page. Later pages take longer. (default 1, 1..5)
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

        One page (~10) of Google Videos results.

        This call can take several seconds. Each video carries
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
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form),
                which localizes results to that city. Set `gl` to the place's country. Cannot be
                combined with `uule`.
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

    def patents(
        self,
        *,
        q: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Patents search results.

        One page of Google Patents records with facet counts.

        Title, snippet, priority/filing/grant/publication dates, inventor, assignee and
        publication number per record, plus assignee/inventor/CPC facet counts. `page` is
        0-based. Usually answers in a second or two.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-patents

        Args:
            q: Patent search query.
            page: Result page (0-based). (default 0, 0..99)
        """
        body = {
            "q": q,
            "page": page,
        }
        return self._client.request("POST", "/v1/google/patents", json=_drop_none(body))

    def finance(
        self,
        *,
        q: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Finance quote for a ticker.

        Current price and key stats for one security or pair.

        `q` is `TICKER:EXCHANGE` (`TSLA:NASDAQ`, `RY:TSE`, `.INX:INDEXSP`) or
        a crypto/currency pair (`BTC-USD`, `EUR-USD`). The price comes with
        its ISO currency code, the price as printed, and for listed securities
        the day's change and previous close; key stats (open/high/low, market
        cap, P/E, 52-week range, EPS, beta) as Google Finance prints them.
        An unknown symbol is a 404 and is not billed. This call can take
        several seconds.

        Credits: 3 per quote (an unknown symbol and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-finance

        Args:
            q: TICKER:EXCHANGE (TSLA:NASDAQ) or a crypto/currency pair (BTC-USD).
        """
        body = {
            "q": q,
        }
        return self._client.request("POST", "/v1/google/finance", json=_drop_none(body))

    def shorts(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Shorts results for a query.

        One page of short-form videos for a query.

        Title, YouTube Shorts link, video id, thumbnail and view count as printed. Pass
        `next_page_token` back as `page_token` for the next page; a later page can repeat a few
        Shorts from an earlier one.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-shorts

        Args:
            q: Shorts search query.
            page_token: Opaque cursor from `next_page_token`.
            gl: Country market. (default 'US')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/google/shorts", json=_drop_none(body))

    def rank(
        self,
        *,
        q: str,
        domain: str,
        page: Optional[int] = None,
        num: Optional[int] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        include_subdomains: Optional[bool] = None,
    ) -> "ApiResponse[t.GoogleRankResponse]":
        """Check a target domain's organic ranking position on Google.

        Check where a target domain ranks organically in Google search results for a query.

        Credits: 7 per rank-check page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-rank

        Args:
            q: Google search query to check rankings for.
            domain: Target domain or URL to locate in organic results (e.g. `stripe.com`,
                `https://docs.stripe.com`).
            page: 1-based Google results page to inspect (1-3, default 1). (default 1, 1..3)
            num: Organic results per page (1-20, default 10). (default 10, 1..20)
            gl: 2-letter country code (default `us`). (default 'us')
            hl: Language code (default `en`). (default 'en')
            location: Optional canonical location name (e.g. `Austin,Texas,United States`) to localize SERP
                rankings.
            uule: Optional raw Google UULE location parameter.
            include_subdomains: Match subdomains of `domain` such as `docs.stripe.com` (default `true`). (default true)
        """
        body = {
            "q": q,
            "domain": domain,
            "page": page,
            "num": num,
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "include_subdomains": include_subdomains,
        }
        return self._client.request("POST", "/v1/google/rank", json=_drop_none(body))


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
        """Bing organic web search.

        One page of Bing organic results, up to 35 per request.

        Each result keeps the title, the destination URL (Bing's click tracker is decoded back
        to the destination; an undecodable tracker is returned as-is rather than dropped), the
        display URL and the snippet. `related_searches` carries Bing's own refinement
        suggestions when the page shows them.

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

    def news(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        count: Optional[int] = None,
        freshness: Optional[Union[Literal["hour", "day", "week", "month"], str]] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing News stories for a query.

        One page of Bing News stories, up to 50 per request.

        Each story has the title, the publisher's link, the source, Bing's date
        text ("3 hours ago", or a date for older stories), the snippet and a
        thumbnail. `freshness` keeps the past hour, day, week or month;
        `sort=date` puts the newest first; `first` pages on. An empty page is
        not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-news

        Args:
            q: Search query.
            first: 1-based card to start from; 11 skips the first ten. (default 1, 1..1000)
            count: Cards to ask for (Bing often answers a few fewer). (default 10, 1..50)
            freshness: Only stories from the past hour, day, week or month.
            sort: `date` puts the newest stories first. (default 'relevance')
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "count": count,
            "freshness": freshness,
            "sort": sort,
            "market": market,
        }
        return self._client.request("POST", "/v1/bing/news", json=_drop_none(body))

    def images(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        count: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing Images results with original URLs and sizes.

        One page of Bing Images results, up to 35 per request.

        Each image has the title, the `original` image URL with its width and
        height, Bing's thumbnail, and the page it was found on (`source_url`,
        `source` domain). `first` pages on (36 is the second page of 35);
        consecutive pages can share a few images. An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-images

        Args:
            q: Search query.
            first: 1-based image to start from; 36 is the second page of 35. (default 1, 1..1000)
            count: Images per page (Bing serves up to 35). (default 35, 1..35)
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "count": count,
            "market": market,
        }
        return self._client.request("POST", "/v1/bing/images", json=_drop_none(body))

    def videos(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing Videos results with length, views and channel.

        One page of Bing Videos results.

        Each video has the title, the link on its platform, the duration, the view count and
        upload date as Bing shows them, the platform (YouTube, Vimeo, ...), the channel and a
        thumbnail. A video Bing lists twice on the page is returned once. The first page holds
        about 30 videos and later pages about 24; `first` pages on. An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-videos

        Args:
            q: Search query.
            first: 1-based video to start from; the first page holds about 30, later pages about 24.
                (default 1, 1..1000)
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "market": market,
        }
        return self._client.request("POST", "/v1/bing/videos", json=_drop_none(body))

    def shopping(
        self,
        *,
        q: str,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing Shopping offers with price and seller.

        Bing Shopping offers for a product search (one page, about 36).

        Each offer has Bing's offer id, the title, the price as shown and as a number, the
        was-price when the offer is discounted, the seller, the rating and review count when
        Bing shows them, an image and the Bing product page. Shopping answers in fewer markets
        than web search; a market or query with no offers is an empty answer and is not billed.

        Credits: 2 (no offers and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-shopping

        Args:
            q: Product search.
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country. Shopping answers in fewer markets than web search.
        """
        body = {
            "q": q,
            "market": market,
        }
        return self._client.request("POST", "/v1/bing/shopping", json=_drop_none(body))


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

    def leads(
        self,
        *,
        search_terms: List[str],
        location: str,
        max_results: Optional[int] = None,
        verify_emails: Optional[bool] = None,
        only_with_email: Optional[bool] = None,
        max_emails_per_site: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Business leads with MX-checked emails.

        Google Maps businesses with harvested, MX-checked emails.

        One Maps search per search term in `location`; each business's
        own website (home plus contact/about pages) is harvested for emails and social profile links. Each
        lead carries the Maps row (name, category, phone, website,
        rating, address, coordinates, place id) plus `email`, its
        `email_source` page, `all_emails` with per-address status, and
        the social links found on the site.

        `email_status` is an MX check only: `valid` = the domain has MX
        records and the address is not a generic role inbox;
        `risky-role` = MX records but a role inbox (`info@`, `contact@`,
        …); `invalid` = the domain answered and has no MX records. A
        lookup that failed or timed out is `unverified`, the same as
        `verify_emails` off. It never claims the mailbox itself exists.
        `only_with_email` (default) returns only businesses with an
        email; the counts (`searched`, `with_website`, `with_email`)
        always describe the whole search. A business whose site fails
        or publishes no email is data, not an error; an empty lead list
        is not billed.
        The whole call stops at its time budget; a harvest cut short is
        `meta.partial` and is not billed. A Maps block or a spent budget
        with nothing to return is 503 with `Retry-After`.

        Credits: 6 (a partial or empty result and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-leads

        Args:
            search_terms: Business types to search (one Maps search each).
            location: City or area to search in.
            max_results: Places enriched per search term. (default 10, 1..20)
            verify_emails: MX-check every harvested email domain (tags each address valid / risky-role / invalid).
                Off, or a DNS lookup that failed: `unverified`. (default true)
            only_with_email: Return only businesses with at least one harvested email. (default true)
            max_emails_per_site: Cap on addresses harvested per business site. (default 5, 1..20)
        """
        body = {
            "search_terms": search_terms,
            "location": location,
            "max_results": max_results,
            "verify_emails": verify_emails,
            "only_with_email": only_with_email,
            "max_emails_per_site": max_emails_per_site,
        }
        return self._client.request("POST", "/v1/maps/leads", json=_drop_none(body))

    def reviews(
        self,
        *,
        query: Optional[str] = None,
        place_token: Optional[str] = None,
        name: Optional[str] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.MapsReviewsResponse]":
        """Fetch Google Maps place reviews and 1-5 star rating histogram.

        Fetch Google Maps place reviews, 1-5 star distribution, reviewer badges, owner replies,
        and photos.

        Credits: 3 per place (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-reviews

        Args:
            query: Place search query (e.g. `Joe's Pizza Greenwich Village New York`). Optional when
                `place_token` and `name` are supplied.
            place_token: Optional Google Maps `0x...:0x...` place token from `/v1/maps/search`.
            name: Place name paired with `place_token` from `/v1/maps/search`.
            gl: 2-letter country code (default `us`). (default 'us')
            hl: Language code (default `en`). (default 'en')
            limit: Maximum reviews to return (1-50, default 20). (default 20, 1..50)
        """
        body = {
            "query": query,
            "place_token": place_token,
            "name": name,
            "gl": gl,
            "hl": hl,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/maps/reviews", json=_drop_none(body))

    def photos(
        self,
        *,
        query: Optional[str] = None,
        place_token: Optional[str] = None,
        name: Optional[str] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.MapsPhotosResponse]":
        """Fetch high-resolution Google Maps place and review photos.

        Fetch high-resolution place, Street View, and user-contributed photos for a Google Maps
        place.

        Credits: 3 per place (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-photos

        Args:
            query: Place search query (e.g. `Joe's Pizza Greenwich Village New York`). Optional when
                `place_token` and `name` are supplied.
            place_token: Optional Google Maps `0x...:0x...` place token from `/v1/maps/search`.
            name: Place name paired with `place_token` from `/v1/maps/search`.
            gl: 2-letter country code (default `us`). (default 'us')
            hl: Language code (default `en`). (default 'en')
            limit: Maximum photos to return (1-100, default 30). (default 30, 1..100)
        """
        body = {
            "query": query,
            "place_token": place_token,
            "name": name,
            "gl": gl,
            "hl": hl,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/maps/photos", json=_drop_none(body))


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

    def trending(
        self,
        *,
        geo: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Searches trending now in a country or region.

        The searches trending now on Google, newest first (about 10).

        Each trend has the search, Google's approximate search volume as shown ("1000+") and as
        a number, when it started, a picture with its source, and the news stories Google links
        to it. `geo` is a country (`US`) or a subdivision (`US-CA`); an unknown one is a 422. An
        empty answer is not billed.

        Credits: 2 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trends-trending

        Args:
            geo: A two-letter country (`US`) or a subdivision (`US-CA`). (default 'US')
            hl: Language for the linked news (`en`, `fr`).
        """
        body = {
            "geo": geo,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/trends/trending", json=_drop_none(body))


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

        One page of Google Shopping cards (~10 per page).

        This call can take several seconds. Each card carries the title, price, merchant and
        condition chips ("Pre-owned"), plus Google's `data-pid`. Google lists the same product
        more than once; the answer dedupes by `data-pid`.

        Credits: 5 (failed requests are free)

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


class Duckduckgo:
    """DuckDuckGo: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        region: Optional[str] = None,
        safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]] = None,
        time: Optional[Union[Literal["d", "w", "m", "y"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DuckDuckGo web results for a query.

        One page of DuckDuckGo web results: 10 on page 1, about 15 on later pages.

        Each result has its position, title, destination `link`, the address
        DuckDuckGo displays and the snippet. Ads are left out. `region` is
        DuckDuckGo's region code (`us-en`, `de-de`, `wt-wt` for none), with
        `safe_search` and a `time` filter (past day, week, month or year).
        `search_information.has_more` says whether another page follows. An empty
        page is not billed; a failed call is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/duckduckgo-search

        Args:
            q: Search query.
            region: DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for
                no region).
            safe_search: Safe search: 'strict', 'moderate' (DuckDuckGo's default) or 'off'.
            time: Only pages from the past day (d), week (w), month (m) or year (y).
            page: Result page. (default 1, 1..20)
        """
        body = {
            "q": q,
            "region": region,
            "safe_search": safe_search,
            "time": time,
            "page": page,
        }
        return self._client.request("POST", "/v1/duckduckgo/search", json=_drop_none(body))

    def news(
        self,
        *,
        q: str,
        region: Optional[str] = None,
        safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]] = None,
        time: Optional[Union[Literal["d", "w", "m"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DuckDuckGo news stories for a query.

        One page (about 30) of DuckDuckGo news stories.

        Each story has its title, `link`, publisher (`source`), snippet, publication `date`
        (UTC) and DuckDuckGo's relative date, and an image when there is one. Filter by
        `region`, `safe_search` and `time` (past day, week or month). An empty page is not
        billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/duckduckgo-news

        Args:
            q: Search query.
            region: DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for
                no region).
            safe_search: Safe search: 'strict', 'moderate' (DuckDuckGo's default) or 'off'.
            time: Only stories from the past day (d), week (w) or month (m).
            page: Result page. (default 1, 1..20)
        """
        body = {
            "q": q,
            "region": region,
            "safe_search": safe_search,
            "time": time,
            "page": page,
        }
        return self._client.request("POST", "/v1/duckduckgo/news", json=_drop_none(body))

    def images(
        self,
        *,
        q: str,
        region: Optional[str] = None,
        safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]] = None,
        size: Optional[Union[Literal["Small", "Medium", "Large", "Wallpaper"], str]] = None,
        color: Optional[Union[t.Color, str]] = None,
        type: Optional[Union[Literal["photo", "clipart", "gif", "transparent", "line"], str]] = None,
        layout: Optional[Union[Literal["Square", "Tall", "Wide"], str]] = None,
        license: Optional[Union[Literal["any", "Public", "Share", "ShareCommercially", "Modify", "ModifyCommercially"], str]] = None,
        time: Optional[Union[Literal["d", "w", "m", "y"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DuckDuckGo image results for a query.

        One page (about 100) of DuckDuckGo image results.

        Each image has its title, full-size `image` URL with width and height, a
        thumbnail, and the page it appears on (`link`). DuckDuckGo's own filters
        apply: `size`, `color`, `type`, `layout`, `license` and `time`, with
        `region` and `safe_search`. An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/duckduckgo-images

        Args:
            q: Search query.
            region: DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for
                no region).
            safe_search: Safe search: 'strict' or 'off' ('moderate' is strict for images).
            size: Image size.
            color: 'color' (any colour), 'Monochrome' or a colour.
            type: Image type: photo, clip art, animated GIF, transparent background or line drawing.
            layout: Image shape.
            license: Usage rights the image is published under.
            time: Only images from the past day, week, month or year.
            page: Result page. (default 1, 1..20)
        """
        body = {
            "q": q,
            "region": region,
            "safe_search": safe_search,
            "size": size,
            "color": color,
            "type": type,
            "layout": layout,
            "license": license,
            "time": time,
            "page": page,
        }
        return self._client.request("POST", "/v1/duckduckgo/images", json=_drop_none(body))


class GoogleAds:
    """Google Ads Transparency: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def advertisers(
        self,
        *,
        query: str,
        region: Optional[str] = None,
        advertiser_country: Optional[str] = None,
        limit: Optional[int] = None,
        domain_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Ads Transparency: look up advertisers and domains.

        Look up advertisers and website domains in Google Ads Transparency Center.

        Returns matching advertisers (`advertiser_id` `AR...`, name, country, approximate
        creative count range, verification flag and Transparency Center link) and matching
        website domains. Feed an `advertiser_id` or domain into `/v1/google/ads/search` to list
        their creatives. Empty matches are not billed.

        Credits: 1 (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-ads-advertisers

        Args:
            query: Advertiser name or website domain to look up.
            region: Filter matches to ads shown in this country: `ALL` (default) or a two-letter ISO code
                such as `US`, `GB`, `DE`.
            advertiser_country: Filter advertisers by their registered billing country (two-letter ISO code such as
                `US`).
            limit: Maximum advertiser suggestions to return (1-50). (default 10, 1..50)
            domain_limit: Maximum website domain suggestions to return (0-50). (default 10, 0..50)
        """
        body = {
            "query": query,
            "region": region,
            "advertiser_country": advertiser_country,
            "limit": limit,
            "domain_limit": domain_limit,
        }
        return self._client.request("POST", "/v1/google/ads/advertisers", json=_drop_none(body))

    def search(
        self,
        *,
        advertiser_id: Optional[str] = None,
        domain: Optional[str] = None,
        url: Optional[str] = None,
        region: Optional[str] = None,
        platform: Optional[Union[Literal["play", "maps", "search", "shopping", "youtube"], str]] = None,
        format: Optional[Union[Literal["text", "image", "video"], str]] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Ads Transparency: list creatives by advertiser, domain or URL.

        Up to 200 ad creatives from Google Ads Transparency Center in one call.

        Target an advertiser by `advertiser_id` (`AR...`), a website `domain`,
        or a pasted `adstransparency.google.com` link. Filter by `region` (ISO
        country code), `platform` (`play`, `maps`, `search`, `shopping`,
        `youtube`), `format` (`text`, `image`, `video`) and `start_date` /
        `end_date`. Each creative carries its `creative_id` (`CR...`),
        advertiser, format, preview image or render script URL, first/last
        shown dates and Transparency Center link. Continue paging with
        `next_cursor`.

        Billed by pages read (2 credits for the first 40 creatives, 1 per further page of 40);
        an empty answer is free.

        Credits: 2 for the first 40 ads, 1 more per further 40 (no ads and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/google-ads-search

        Args:
            advertiser_id: Google Ads Transparency advertiser id (`AR...`), from `/v1/google/ads/advertisers` or an
                advertiser page URL.
            domain: Website domain shown in the ads (e.g. `nike.com`).
            url: A pasted `adstransparency.google.com` advertiser or domain URL; any filters in the link
                are honoured unless overridden below.
            region: Where the ads were shown: `ALL` (default) or a two-letter ISO country code such as `US`,
                `GB`, `DE`.
            platform: Google surface where the ads ran: `play`, `maps`, `search`, `shopping` or `youtube`.
            format: Creative format: `text`, `image` or `video`.
            start_date: Only creatives shown on or after this date (YYYY-MM-DD).
            end_date: Only creatives shown on or before this date (YYYY-MM-DD).
            limit: Maximum creatives to return (1-200). Google returns 40 per page; billed as 2 credits for
                the first page plus 1 per further page. (default 40, 1..200)
            cursor: `next_cursor` from a previous `/v1/google/ads/search` response to continue paging.
        """
        body = {
            "advertiser_id": advertiser_id,
            "domain": domain,
            "url": url,
            "region": region,
            "platform": platform,
            "format": format,
            "start_date": start_date,
            "end_date": end_date,
            "limit": limit,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/google/ads/search", json=_drop_none(body))

    def creative(
        self,
        *,
        advertiser_id: Optional[str] = None,
        creative_id: Optional[str] = None,
        url: Optional[str] = None,
        region: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Ads Transparency: one creative's full details and EU stats.

        Full transparency record for one Google ad creative.

        Pass `advertiser_id` + `creative_id` (from `/v1/google/ads/search`) or a Transparency
        Center creative `url`. Returns all rendering variations, format, payer/advertiser name,
        category, targeting criteria (demographics, geography, contextual, topic of interest,
        advertiser list), synthetic-media flag, per-region impressions and shown dates, and
        EU/EEA per-platform impression breakdowns where published. An unknown creative id
        returns 404 and is not billed.

        Credits: 2 (an unknown ad and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-ads-creative

        Args:
            advertiser_id: Advertiser id (`AR...`) owning the creative, from `/v1/google/ads/search` or
                `/v1/google/ads/advertisers`.
            creative_id: Creative id (`CR...`) from `/v1/google/ads/search`.
            url: A Transparency Center creative link
                (`adstransparency.google.com/advertiser/AR.../creative/CR...`). Exclusive with
                `advertiser_id` + `creative_id`.
            region: Optional two-letter ISO country code for regional context (e.g. `DE`, `US`).
        """
        body = {
            "advertiser_id": advertiser_id,
            "creative_id": creative_id,
            "url": url,
            "region": region,
        }
        return self._client.request("POST", "/v1/google/ads/creative", json=_drop_none(body))


class Keywords:
    """Keyword Research: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def suggest(
        self,
        *,
        query: str,
        source: Optional[Union[Literal["google", "youtube", "amazon", "bing", "duckduckgo", "all"], str]] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        expand: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Multi-engine keyword autocomplete suggestions (Google, YouTube, Amazon, Bing, DDG).

        Fetch keyword autocomplete suggestions across Google, YouTube, Amazon, Bing, and
        DuckDuckGo with optional A-Z expansion.

        Credits: 2 per call of up to 300 keywords, with or without `expand` (an empty answer and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/keywords-suggest

        Args:
            query: Seed keyword or phrase.
            source: Autocomplete engine (`google`, `youtube`, `amazon`, `bing`, `duckduckgo`, or `all`).
                (default 'google')
            gl: 2-letter country code. (default 'us')
            hl: Language code. (default 'en')
            expand: Expand with A-Z suffixes for 80-150+ long-tail keyword ideas. (default false)
            limit: Maximum unique keywords to return (1-300). (default 100, 1..300)
        """
        body = {
            "query": query,
            "source": source,
            "gl": gl,
            "hl": hl,
            "expand": expand,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/keywords/suggest", json=_drop_none(body))

    def questions(
        self,
        *,
        query: str,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Question, comparison, and commercial-intent keyword ideas.

        Generate informational, commercial, comparison, and transactional keyword ideas from
        Google Autocomplete modifiers.

        Credits: 2 per seed keyword (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/keywords-questions

        Args:
            query: Seed topic or product.
            gl: 2-letter country code. (default 'us')
            hl: Language code. (default 'en')
        """
        body = {
            "query": query,
            "gl": gl,
            "hl": hl,
        }
        return self._client.request("POST", "/v1/keywords/questions", json=_drop_none(body))

    def seo_domain_rank(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Global Tranco Top-1M domain rank history & authority score.

        Look up a domain's global Tranco Top-1M rank history (30-day trend) and log-scale
        authority score.

        Credits: 2 per domain (an unranked domain and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seo-domain-rank

        Args:
            domain: Domain name or URL (e.g. `stripe.com`).
        """
        body = {
            "domain": domain,
        }
        return self._client.request("POST", "/v1/seo/domain_rank", json=_drop_none(body))


class LinkedinAds:
    """LinkedIn Ad Library: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        keyword: Optional[str] = None,
        advertiser: Optional[str] = None,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public LinkedIn Ad Library ads by keyword, advertiser, or country.

        Search public LinkedIn Ad Library creatives by keyword, advertiser name, and 2-letter
        ISO country.

        Credits: 2 per call of up to 50 ads (no ads and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-ads-search

        Args:
            keyword: Keyword matched across LinkedIn ad copy.
            advertiser: Optional advertiser or company name filter.
            country: Optional 2-letter ISO country code (e.g. 'US', 'GB', 'DE').
            limit: Maximum ads to return (1-50). (default 24, 1..50)
        """
        body = {
            "keyword": keyword,
            "advertiser": advertiser,
            "country": country,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/linkedin/ads/search", json=_drop_none(body))

    def detail(
        self,
        *,
        ad_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full LinkedIn Ad Library creative and advertiser details by ad ID.

        Fetch complete LinkedIn Ad Library record: advertiser, paid-for-by, ad format, full
        copy, impressions, and creative URLs.

        Credits: 2 (an unknown ad and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-ads-detail

        Args:
            ad_id: Numeric LinkedIn Ad Library ID (e.g. '1650556243') or detail URL.
        """
        body = {
            "ad_id": ad_id,
        }
        return self._client.request("POST", "/v1/linkedin/ads/detail", json=_drop_none(body))


class MetaAds:
    """Meta Ad Library: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        url: Optional[str] = None,
        query: Optional[str] = None,
        page_id: Optional[str] = None,
        search_type: Optional[Union[Literal["keyword_unordered", "keyword_exact_phrase"], str]] = None,
        country: Optional[str] = None,
        active_status: Optional[Union[Literal["active", "inactive", "all"], str]] = None,
        ad_type: Optional[Union[Literal["all", "political_and_issue_ads", "housing_ads", "employment_ads", "credit_ads"], str]] = None,
        media_type: Optional[Union[Literal["all", "image", "meme", "image_and_meme", "video", "none"], str]] = None,
        sort: Optional[Union[Literal["relevance", "total_impressions"], str]] = None,
        start_date_min: Optional[str] = None,
        start_date_max: Optional[str] = None,
        publisher_platforms: Optional[List[Union[Literal["facebook", "instagram", "messenger", "audience_network", "threads"], str]]] = None,
        content_languages: Optional[List[str]] = None,
        limit: Optional[int] = None,
        details: Optional[bool] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Meta Ad Library: ads by keyword, advertiser or pasted URL.

        Up to 300 ads from Meta's public Ad Library in one call.

        Give a pasted Ad Library `url` (any filters Meta accepts are kept), a single-ad link, a
        Facebook page link, a keyword `query` or an advertiser `page_id`. Each ad carries its
        `ad_archive_id` and Library link, the advertiser (page id, name, profile, likes,
        categories), run dates and active flag, the platforms it ran on, the creative (title,
        body, caption, link, call to action, images, videos, carousel cards, display format),
        collation (ads sharing one creative) and, where Meta publishes them, spend, impressions
        and reach. Meta's raw `snapshot` is kept alongside.

        `total_count` is the Ad Library's own match count. Results are read
        in Meta's order, 30 on the first page and 10 per further page;
        `next_cursor` continues exactly where this answer stopped.
        `details: true` adds each ad's "See ad details" panel (advertiser
        card, payer and beneficiary, EU reach with age/gender/country
        breakdowns).

        Billed by pages read (2 credits for the first, 1 per further page) plus 1 per ad
        enriched with details; an empty answer is free.

        Credits: 2 for the first page of up to 30 ads, 1 per further page of 10, and 1 per ad
        with `details` (no ads and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-ads-search

        Args:
            url: An Ad Library URL with its filters, a single-ad link (`/ads/library/?id=…`) or a
                Facebook page link. Exclusive with `query` and `page_id`.
            query: Keywords to find in ad copy and advertiser names.
            page_id: An advertiser's numeric Facebook page id: every ad this page ran (the Ad Library's 'all
                ads from this advertiser' view).
            search_type: With `query`: `keyword_unordered` (any order, the default) or `keyword_exact_phrase`.
            country: Where the ads were shown: `ALL` (default) or a two-letter ISO code such as `US`, `GB`,
                `DE`. EU reach and transparency are reported for EU countries.
            active_status: `active` (Meta's default), `inactive` or `all`.
            ad_type: Ad category; `all` covers every commercial ad.
            media_type: Creative media type.
            sort: `relevance` (Meta's own ranking, the default) or `total_impressions` (most impressions
                first).
            start_date_min: Only ads shown on or after this date.
            start_date_max: Only ads shown on or before this date.
            publisher_platforms: Only ads shown on these platforms.
            content_languages: Only ads whose creative is in these languages (ISO 639-1 codes such as `en`, `es`).
            limit: Most ads to return (1-300). Billed by the Ad Library pages read: the first page holds 30
                ads, each further page 10. (default 30, 1..300)
            details: Add each ad's 'See ad details' panel: the advertiser card (likes, Instagram followers,
                verification), payer and beneficiary, and EU / UK / Brazil transparency (EU reach with
                age, gender and country breakdowns) where the ad has them. One extra call per ad;
                `limit` at most 100. (default false)
            cursor: `next_cursor` of a previous answer for the same search: continues exactly where it
                stopped.
        """
        body = {
            "url": url,
            "query": query,
            "page_id": page_id,
            "search_type": search_type,
            "country": country,
            "active_status": active_status,
            "ad_type": ad_type,
            "media_type": media_type,
            "sort": sort,
            "start_date_min": start_date_min,
            "start_date_max": start_date_max,
            "publisher_platforms": publisher_platforms,
            "content_languages": content_languages,
            "limit": limit,
            "details": details,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/facebook/ads/search", json=_drop_none(body))

    def ad(
        self,
        *,
        ad_archive_id: Optional[str] = None,
        url: Optional[str] = None,
        country: Optional[str] = None,
        details: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Meta Ad Library ad with its 'See ad details' panel.

        One ad by `ad_archive_id` or Ad Library ad link, with its details.

        The search row (advertiser, creative, run dates, platforms) plus the "See ad details"
        panel: the advertiser card (likes, Instagram username and followers, verification,
        category, about text), payer and beneficiary, financial-services disclosures, and the
        EU, UK and Brazil transparency blocks (EU reach, age and gender audience, per-country
        age/gender reach breakdown, location audience) for ads that have them. `country` picks
        which country's transparency Meta answers. An id with no public ad is a 404 and is not
        billed.

        Credits: 3 per ad (an unknown ad and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-ad

        Args:
            ad_archive_id: The ad's Library id (`ad_archive_id`).
            url: An Ad Library ad link: `facebook.com/ads/library/?id=…`.
            country: The country whose transparency to read: `ALL` or a two-letter code. EU reach answers for
                EU countries. (default 'ALL')
            details: Fetch the 'See ad details' panel (on by default). (default true)
        """
        body = {
            "ad_archive_id": ad_archive_id,
            "url": url,
            "country": country,
            "details": details,
        }
        return self._client.request("POST", "/v1/facebook/ads/ad", json=_drop_none(body))

    def page(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A Facebook page link to its Ad Library page id.

        The page id the Ad Library files a Facebook page's ads under.

        Reads the page (`facebook.com/<name>` or `profile.php?id=…`) and returns its Ad Library
        page id, the page name, and the Ad Library link for all of its ads. For pages run from a
        profile, the id in the link is the profile's and differs from this one. This is how to
        name an advertiser by its Facebook page. A link with no Facebook page is a 404.

        Credits: 2 per page link (a link with no Facebook page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-ads-page

        Args:
            url: A Facebook page link: `facebook.com/<name>` or `facebook.com/profile.php?id=<id>`.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/facebook/ads/page", json=_drop_none(body))


class Naver:
    """Naver Search: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaverSearchResponse]":
        """Search Naver organic web results (South Korea #1 search engine).

        Search Naver organic web results with titles, URLs, domains, snippets, and sitelinks.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naver-search

        Args:
            query: Search query (Korean or English, e.g. `서울 호텔`, `python tutorial`).
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
            limit: Maximum organic results to return (1-30, default 15). (default 15, 1..30)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/naver/search", json=_drop_none(body))

    def news(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["relevance", "latest", "oldest"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaverNewsResponse]":
        """Search Naver News articles by keyword and sort order.

        Search Naver News articles with publisher, Naver News link, snippet, and thumbnail.

        Credits: 2 per news page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naver-news

        Args:
            query: News search keyword (Korean or English).
            sort: Article sort order: `relevance` (default), `latest`, or `oldest`. (default 'relevance')
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
            limit: Maximum news articles to return (1-30, default 15). (default 15, 1..30)
        """
        body = {
            "query": query,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/naver/news", json=_drop_none(body))

    def blog(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaverBlogResponse]":
        """Search Naver Blog posts by keyword.

        Search Naver Blog posts with title, URL, author, snippet, and thumbnail.

        Credits: 2 per blog page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naver-blog

        Args:
            query: Blog search keyword (Korean or English).
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
            limit: Maximum blog posts to return (1-30, default 15). (default 15, 1..30)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/naver/blog", json=_drop_none(body))


class Similarweb:
    """Similarweb: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def website(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A website's traffic, engagement, ranks and similar sites (Similarweb).

        What Similarweb shows signed out for one domain, as JSON.

        Global, country and category rank with their 3-month history and the
        neighbouring sites; last month's visits, their change, bounce rate,
        pages per visit and average visit duration (seconds); visits per month
        for the last 3 months (the last month as published, earlier months
        worked back from Similarweb's month-over-month changes, marked
        `derived`); the top 3 marketing channels (signed out, only the first
        carries a share) and the least used one; top 5 countries with share
        and share change; age and gender split; organic/paid search split,
        keyword count and top keywords with CPC; referring, outgoing and
        display-ad sites (Similarweb hides the top few signed out:
        `hidden_top` counts them) with category splits; social networks;
        technology categories; audience interests; 10 similar sites with an
        affinity score; and the company block when Similarweb has one.

        These are Similarweb's estimates for the month in `snapshot_month`. An unknown domain,
        or one Similarweb has no estimate for, is a 404 and is not billed. Usually a few
        seconds; an occasional call takes up to a minute.

        Credits: 10 per domain (a domain without an estimate and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/similarweb-website

        Args:
            domain: Domain or URL, e.g. `github.com` or `https://www.github.com/features`.
        """
        body = {
            "domain": domain,
        }
        return self._client.request("POST", "/v1/similarweb/website", json=_drop_none(body))


class Yahoo:
    """Yahoo: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        region: Optional[Union[t.Region, str]] = None,
        time: Optional[Union[Literal["d", "w", "m"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Yahoo organic web results for a query.

        One page of Yahoo organic results, 7 a page.

        Each result has its position, title, destination `link`, the displayed
        address, the site name, the snippet and the date Yahoo shows for it.
        Ads are left out. `related_searches` carries Yahoo's own suggestions.
        `region` picks the Yahoo country site (`uk`, `de`, `fr` …); `time` keeps
        pages from the past day, week or month. A query with no results answers an empty list
        and is not billed; a failed call is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-search

        Args:
            q: Search query.
            region: Yahoo country site (two-letter code, default 'us'): results in that country's language
                and index.
            time: Only pages from the past day (d), week (w) or month (m).
            page: Result page (7 results a page). (default 1, 1..100)
        """
        body = {
            "q": q,
            "region": region,
            "time": time,
            "page": page,
        }
        return self._client.request("POST", "/v1/yahoo/search", json=_drop_none(body))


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

        One page of Google web results.

        This call can take several seconds. The answer carries the organic
        list, the People Also Ask questions (the
        questions only: answers load on expansion and are not in the DOM), the
        AI Overview text when Google generates one, and related searches.
        `link` is Google's `/goto` redirect unless `resolve=true`, which follows
        each one (one HTTP request per result). `location` (a canonical place
        name such as `Austin,Texas,United States`) or a raw `uule` localizes the
        results to a city; `gl` sets the country the results are for.

        Credits: 7 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-search

        Args:
            q: Search query.
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form),
                which localizes results to that city. Set `gl` to the place's country. Cannot be
                combined with `uule`.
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

        Each suggestion carries its `value`; the
        default `chrome` client adds Google's `type` (`QUERY`, `NAVIGATION`)
        and `relevance` score, and `gws-wiz` adds entity `title`, `description`
        and `thumbnail`. Same request and response names as the standard SERP API `google_autocomplete`; also served at
        `GET /api/v1/search?engine=google_autocomplete`. An empty answer is not
        charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-autocomplete

        Args:
            q: The partial query to complete.
            client: Which Google suggest client's format to return: `chrome` (type + relevance), `firefox`,
                `safari`, `toolbar`, `psy-ab`/`gws-wiz` (entity title, description, thumbnail), or
                `youtube`. (default 'chrome')
            cp: Cursor position inside `q` (0 = start). Google completes the word at the cursor; omitted
                means the end of `q`.
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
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
        color: Optional[Union[t.Color14, str]] = None,
        image_type: Optional[Union[Literal["clipart", "line_drawing", "gif", "face", "photo"], str]] = None,
        time_period: Optional[Union[Literal["last_hour", "last_day", "last_week", "last_month", "last_year"], str]] = None,
        usage_rights: Optional[Union[Literal["creative_commons_licenses", "commercial_or_other_licenses"], str]] = None,
        aspect_ratio: Optional[Union[Literal["square", "tall", "wide", "panoramic"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Images results with original URLs and sizes.

        One page (up to 100) of Google Images results.

        This call can take several seconds. Each image carries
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
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form),
                which localizes results to that city. Set `gl` to the place's country. Cannot be
                combined with `uule`.
            uule: Raw Google `uule` passthrough (`w+...` canonical-name or `a+...` coordinate form), for
                callers that already encode their own. A `w ` whose `+` was decoded to a space is
                accepted. Cannot be combined with `location`.
            page: Result page, 100 images per page. Later pages take longer. (default 1, 1..5)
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

        One page (~10) of Google Videos results.

        This call can take several seconds. Each video carries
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
            gl: Country market (Google `gl`). Results are localized to this country. (default 'us')
            hl: Interface language (Google `hl`). (default 'en')
            location: City-level geo-targeting: a Google canonical place name such as `Austin,Texas,United
                States` (The standard SERP API `location`). Encoded into Google's `uule` (`w+` form),
                which localizes results to that city. Set `gl` to the place's country. Cannot be
                combined with `uule`.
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

    async def patents(
        self,
        *,
        q: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Patents search results.

        One page of Google Patents records with facet counts.

        Title, snippet, priority/filing/grant/publication dates, inventor, assignee and
        publication number per record, plus assignee/inventor/CPC facet counts. `page` is
        0-based. Usually answers in a second or two.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-patents

        Args:
            q: Patent search query.
            page: Result page (0-based). (default 0, 0..99)
        """
        body = {
            "q": q,
            "page": page,
        }
        return await self._client.request("POST", "/v1/google/patents", json=_drop_none(body))

    async def finance(
        self,
        *,
        q: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Finance quote for a ticker.

        Current price and key stats for one security or pair.

        `q` is `TICKER:EXCHANGE` (`TSLA:NASDAQ`, `RY:TSE`, `.INX:INDEXSP`) or
        a crypto/currency pair (`BTC-USD`, `EUR-USD`). The price comes with
        its ISO currency code, the price as printed, and for listed securities
        the day's change and previous close; key stats (open/high/low, market
        cap, P/E, 52-week range, EPS, beta) as Google Finance prints them.
        An unknown symbol is a 404 and is not billed. This call can take
        several seconds.

        Credits: 3 per quote (an unknown symbol and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-finance

        Args:
            q: TICKER:EXCHANGE (TSLA:NASDAQ) or a crypto/currency pair (BTC-USD).
        """
        body = {
            "q": q,
        }
        return await self._client.request("POST", "/v1/google/finance", json=_drop_none(body))

    async def shorts(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Shorts results for a query.

        One page of short-form videos for a query.

        Title, YouTube Shorts link, video id, thumbnail and view count as printed. Pass
        `next_page_token` back as `page_token` for the next page; a later page can repeat a few
        Shorts from an earlier one.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-shorts

        Args:
            q: Shorts search query.
            page_token: Opaque cursor from `next_page_token`.
            gl: Country market. (default 'US')
            hl: Language. (default 'en')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/google/shorts", json=_drop_none(body))

    async def rank(
        self,
        *,
        q: str,
        domain: str,
        page: Optional[int] = None,
        num: Optional[int] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        location: Optional[str] = None,
        uule: Optional[str] = None,
        include_subdomains: Optional[bool] = None,
    ) -> "ApiResponse[t.GoogleRankResponse]":
        """Check a target domain's organic ranking position on Google.

        Check where a target domain ranks organically in Google search results for a query.

        Credits: 7 per rank-check page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-rank

        Args:
            q: Google search query to check rankings for.
            domain: Target domain or URL to locate in organic results (e.g. `stripe.com`,
                `https://docs.stripe.com`).
            page: 1-based Google results page to inspect (1-3, default 1). (default 1, 1..3)
            num: Organic results per page (1-20, default 10). (default 10, 1..20)
            gl: 2-letter country code (default `us`). (default 'us')
            hl: Language code (default `en`). (default 'en')
            location: Optional canonical location name (e.g. `Austin,Texas,United States`) to localize SERP
                rankings.
            uule: Optional raw Google UULE location parameter.
            include_subdomains: Match subdomains of `domain` such as `docs.stripe.com` (default `true`). (default true)
        """
        body = {
            "q": q,
            "domain": domain,
            "page": page,
            "num": num,
            "gl": gl,
            "hl": hl,
            "location": location,
            "uule": uule,
            "include_subdomains": include_subdomains,
        }
        return await self._client.request("POST", "/v1/google/rank", json=_drop_none(body))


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
        """Bing organic web search.

        One page of Bing organic results, up to 35 per request.

        Each result keeps the title, the destination URL (Bing's click tracker is decoded back
        to the destination; an undecodable tracker is returned as-is rather than dropped), the
        display URL and the snippet. `related_searches` carries Bing's own refinement
        suggestions when the page shows them.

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

    async def news(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        count: Optional[int] = None,
        freshness: Optional[Union[Literal["hour", "day", "week", "month"], str]] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing News stories for a query.

        One page of Bing News stories, up to 50 per request.

        Each story has the title, the publisher's link, the source, Bing's date
        text ("3 hours ago", or a date for older stories), the snippet and a
        thumbnail. `freshness` keeps the past hour, day, week or month;
        `sort=date` puts the newest first; `first` pages on. An empty page is
        not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-news

        Args:
            q: Search query.
            first: 1-based card to start from; 11 skips the first ten. (default 1, 1..1000)
            count: Cards to ask for (Bing often answers a few fewer). (default 10, 1..50)
            freshness: Only stories from the past hour, day, week or month.
            sort: `date` puts the newest stories first. (default 'relevance')
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "count": count,
            "freshness": freshness,
            "sort": sort,
            "market": market,
        }
        return await self._client.request("POST", "/v1/bing/news", json=_drop_none(body))

    async def images(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        count: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing Images results with original URLs and sizes.

        One page of Bing Images results, up to 35 per request.

        Each image has the title, the `original` image URL with its width and
        height, Bing's thumbnail, and the page it was found on (`source_url`,
        `source` domain). `first` pages on (36 is the second page of 35);
        consecutive pages can share a few images. An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-images

        Args:
            q: Search query.
            first: 1-based image to start from; 36 is the second page of 35. (default 1, 1..1000)
            count: Images per page (Bing serves up to 35). (default 35, 1..35)
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "count": count,
            "market": market,
        }
        return await self._client.request("POST", "/v1/bing/images", json=_drop_none(body))

    async def videos(
        self,
        *,
        q: str,
        first: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing Videos results with length, views and channel.

        One page of Bing Videos results.

        Each video has the title, the link on its platform, the duration, the view count and
        upload date as Bing shows them, the platform (YouTube, Vimeo, ...), the channel and a
        thumbnail. A video Bing lists twice on the page is returned once. The first page holds
        about 30 videos and later pages about 24; `first` pages on. An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-videos

        Args:
            q: Search query.
            first: 1-based video to start from; the first page holds about 30, later pages about 24.
                (default 1, 1..1000)
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country.
        """
        body = {
            "q": q,
            "first": first,
            "market": market,
        }
        return await self._client.request("POST", "/v1/bing/videos", json=_drop_none(body))

    async def shopping(
        self,
        *,
        q: str,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Bing Shopping offers with price and seller.

        Bing Shopping offers for a product search (one page, about 36).

        Each offer has Bing's offer id, the title, the price as shown and as a number, the
        was-price when the offer is discounted, the seller, the rating and review count when
        Bing shows them, an image and the Bing product page. Shopping answers in fewer markets
        than web search; a market or query with no offers is an empty answer and is not billed.

        Credits: 2 (no offers and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bing-shopping

        Args:
            q: Product search.
            market: Bing `mkt` (`en-US`, `de-DE`). Defaults to `en-US`; without a market Bing would answer
                for the server's own country. Shopping answers in fewer markets than web search.
        """
        body = {
            "q": q,
            "market": market,
        }
        return await self._client.request("POST", "/v1/bing/shopping", json=_drop_none(body))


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

    async def leads(
        self,
        *,
        search_terms: List[str],
        location: str,
        max_results: Optional[int] = None,
        verify_emails: Optional[bool] = None,
        only_with_email: Optional[bool] = None,
        max_emails_per_site: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Business leads with MX-checked emails.

        Google Maps businesses with harvested, MX-checked emails.

        One Maps search per search term in `location`; each business's
        own website (home plus contact/about pages) is harvested for emails and social profile links. Each
        lead carries the Maps row (name, category, phone, website,
        rating, address, coordinates, place id) plus `email`, its
        `email_source` page, `all_emails` with per-address status, and
        the social links found on the site.

        `email_status` is an MX check only: `valid` = the domain has MX
        records and the address is not a generic role inbox;
        `risky-role` = MX records but a role inbox (`info@`, `contact@`,
        …); `invalid` = the domain answered and has no MX records. A
        lookup that failed or timed out is `unverified`, the same as
        `verify_emails` off. It never claims the mailbox itself exists.
        `only_with_email` (default) returns only businesses with an
        email; the counts (`searched`, `with_website`, `with_email`)
        always describe the whole search. A business whose site fails
        or publishes no email is data, not an error; an empty lead list
        is not billed.
        The whole call stops at its time budget; a harvest cut short is
        `meta.partial` and is not billed. A Maps block or a spent budget
        with nothing to return is 503 with `Retry-After`.

        Credits: 6 (a partial or empty result and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-leads

        Args:
            search_terms: Business types to search (one Maps search each).
            location: City or area to search in.
            max_results: Places enriched per search term. (default 10, 1..20)
            verify_emails: MX-check every harvested email domain (tags each address valid / risky-role / invalid).
                Off, or a DNS lookup that failed: `unverified`. (default true)
            only_with_email: Return only businesses with at least one harvested email. (default true)
            max_emails_per_site: Cap on addresses harvested per business site. (default 5, 1..20)
        """
        body = {
            "search_terms": search_terms,
            "location": location,
            "max_results": max_results,
            "verify_emails": verify_emails,
            "only_with_email": only_with_email,
            "max_emails_per_site": max_emails_per_site,
        }
        return await self._client.request("POST", "/v1/maps/leads", json=_drop_none(body))

    async def reviews(
        self,
        *,
        query: Optional[str] = None,
        place_token: Optional[str] = None,
        name: Optional[str] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.MapsReviewsResponse]":
        """Fetch Google Maps place reviews and 1-5 star rating histogram.

        Fetch Google Maps place reviews, 1-5 star distribution, reviewer badges, owner replies,
        and photos.

        Credits: 3 per place (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-reviews

        Args:
            query: Place search query (e.g. `Joe's Pizza Greenwich Village New York`). Optional when
                `place_token` and `name` are supplied.
            place_token: Optional Google Maps `0x...:0x...` place token from `/v1/maps/search`.
            name: Place name paired with `place_token` from `/v1/maps/search`.
            gl: 2-letter country code (default `us`). (default 'us')
            hl: Language code (default `en`). (default 'en')
            limit: Maximum reviews to return (1-50, default 20). (default 20, 1..50)
        """
        body = {
            "query": query,
            "place_token": place_token,
            "name": name,
            "gl": gl,
            "hl": hl,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/maps/reviews", json=_drop_none(body))

    async def photos(
        self,
        *,
        query: Optional[str] = None,
        place_token: Optional[str] = None,
        name: Optional[str] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.MapsPhotosResponse]":
        """Fetch high-resolution Google Maps place and review photos.

        Fetch high-resolution place, Street View, and user-contributed photos for a Google Maps
        place.

        Credits: 3 per place (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/maps-photos

        Args:
            query: Place search query (e.g. `Joe's Pizza Greenwich Village New York`). Optional when
                `place_token` and `name` are supplied.
            place_token: Optional Google Maps `0x...:0x...` place token from `/v1/maps/search`.
            name: Place name paired with `place_token` from `/v1/maps/search`.
            gl: 2-letter country code (default `us`). (default 'us')
            hl: Language code (default `en`). (default 'en')
            limit: Maximum photos to return (1-100, default 30). (default 30, 1..100)
        """
        body = {
            "query": query,
            "place_token": place_token,
            "name": name,
            "gl": gl,
            "hl": hl,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/maps/photos", json=_drop_none(body))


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

    async def trending(
        self,
        *,
        geo: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Searches trending now in a country or region.

        The searches trending now on Google, newest first (about 10).

        Each trend has the search, Google's approximate search volume as shown ("1000+") and as
        a number, when it started, a picture with its source, and the news stories Google links
        to it. `geo` is a country (`US`) or a subdivision (`US-CA`); an unknown one is a 422. An
        empty answer is not billed.

        Credits: 2 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trends-trending

        Args:
            geo: A two-letter country (`US`) or a subdivision (`US-CA`). (default 'US')
            hl: Language for the linked news (`en`, `fr`).
        """
        body = {
            "geo": geo,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/trends/trending", json=_drop_none(body))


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

        One page of Google Shopping cards (~10 per page).

        This call can take several seconds. Each card carries the title, price, merchant and
        condition chips ("Pre-owned"), plus Google's `data-pid`. Google lists the same product
        more than once; the answer dedupes by `data-pid`.

        Credits: 5 (failed requests are free)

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


class AsyncDuckduckgo:
    """DuckDuckGo: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        region: Optional[str] = None,
        safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]] = None,
        time: Optional[Union[Literal["d", "w", "m", "y"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DuckDuckGo web results for a query.

        One page of DuckDuckGo web results: 10 on page 1, about 15 on later pages.

        Each result has its position, title, destination `link`, the address
        DuckDuckGo displays and the snippet. Ads are left out. `region` is
        DuckDuckGo's region code (`us-en`, `de-de`, `wt-wt` for none), with
        `safe_search` and a `time` filter (past day, week, month or year).
        `search_information.has_more` says whether another page follows. An empty
        page is not billed; a failed call is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/duckduckgo-search

        Args:
            q: Search query.
            region: DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for
                no region).
            safe_search: Safe search: 'strict', 'moderate' (DuckDuckGo's default) or 'off'.
            time: Only pages from the past day (d), week (w), month (m) or year (y).
            page: Result page. (default 1, 1..20)
        """
        body = {
            "q": q,
            "region": region,
            "safe_search": safe_search,
            "time": time,
            "page": page,
        }
        return await self._client.request("POST", "/v1/duckduckgo/search", json=_drop_none(body))

    async def news(
        self,
        *,
        q: str,
        region: Optional[str] = None,
        safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]] = None,
        time: Optional[Union[Literal["d", "w", "m"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DuckDuckGo news stories for a query.

        One page (about 30) of DuckDuckGo news stories.

        Each story has its title, `link`, publisher (`source`), snippet, publication `date`
        (UTC) and DuckDuckGo's relative date, and an image when there is one. Filter by
        `region`, `safe_search` and `time` (past day, week or month). An empty page is not
        billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/duckduckgo-news

        Args:
            q: Search query.
            region: DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for
                no region).
            safe_search: Safe search: 'strict', 'moderate' (DuckDuckGo's default) or 'off'.
            time: Only stories from the past day (d), week (w) or month (m).
            page: Result page. (default 1, 1..20)
        """
        body = {
            "q": q,
            "region": region,
            "safe_search": safe_search,
            "time": time,
            "page": page,
        }
        return await self._client.request("POST", "/v1/duckduckgo/news", json=_drop_none(body))

    async def images(
        self,
        *,
        q: str,
        region: Optional[str] = None,
        safe_search: Optional[Union[Literal["strict", "moderate", "off"], str]] = None,
        size: Optional[Union[Literal["Small", "Medium", "Large", "Wallpaper"], str]] = None,
        color: Optional[Union[t.Color, str]] = None,
        type: Optional[Union[Literal["photo", "clipart", "gif", "transparent", "line"], str]] = None,
        layout: Optional[Union[Literal["Square", "Tall", "Wide"], str]] = None,
        license: Optional[Union[Literal["any", "Public", "Share", "ShareCommercially", "Modify", "ModifyCommercially"], str]] = None,
        time: Optional[Union[Literal["d", "w", "m", "y"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """DuckDuckGo image results for a query.

        One page (about 100) of DuckDuckGo image results.

        Each image has its title, full-size `image` URL with width and height, a
        thumbnail, and the page it appears on (`link`). DuckDuckGo's own filters
        apply: `size`, `color`, `type`, `layout`, `license` and `time`, with
        `region` and `safe_search`. An empty page is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/duckduckgo-images

        Args:
            q: Search query.
            region: DuckDuckGo region: 'us-en', 'uk-en', 'de-de', 'fr-fr', 'jp-jp' … ('wt-wt' or empty for
                no region).
            safe_search: Safe search: 'strict' or 'off' ('moderate' is strict for images).
            size: Image size.
            color: 'color' (any colour), 'Monochrome' or a colour.
            type: Image type: photo, clip art, animated GIF, transparent background or line drawing.
            layout: Image shape.
            license: Usage rights the image is published under.
            time: Only images from the past day, week, month or year.
            page: Result page. (default 1, 1..20)
        """
        body = {
            "q": q,
            "region": region,
            "safe_search": safe_search,
            "size": size,
            "color": color,
            "type": type,
            "layout": layout,
            "license": license,
            "time": time,
            "page": page,
        }
        return await self._client.request("POST", "/v1/duckduckgo/images", json=_drop_none(body))


class AsyncGoogleAds:
    """Google Ads Transparency: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def advertisers(
        self,
        *,
        query: str,
        region: Optional[str] = None,
        advertiser_country: Optional[str] = None,
        limit: Optional[int] = None,
        domain_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Ads Transparency: look up advertisers and domains.

        Look up advertisers and website domains in Google Ads Transparency Center.

        Returns matching advertisers (`advertiser_id` `AR...`, name, country, approximate
        creative count range, verification flag and Transparency Center link) and matching
        website domains. Feed an `advertiser_id` or domain into `/v1/google/ads/search` to list
        their creatives. Empty matches are not billed.

        Credits: 1 (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-ads-advertisers

        Args:
            query: Advertiser name or website domain to look up.
            region: Filter matches to ads shown in this country: `ALL` (default) or a two-letter ISO code
                such as `US`, `GB`, `DE`.
            advertiser_country: Filter advertisers by their registered billing country (two-letter ISO code such as
                `US`).
            limit: Maximum advertiser suggestions to return (1-50). (default 10, 1..50)
            domain_limit: Maximum website domain suggestions to return (0-50). (default 10, 0..50)
        """
        body = {
            "query": query,
            "region": region,
            "advertiser_country": advertiser_country,
            "limit": limit,
            "domain_limit": domain_limit,
        }
        return await self._client.request("POST", "/v1/google/ads/advertisers", json=_drop_none(body))

    async def search(
        self,
        *,
        advertiser_id: Optional[str] = None,
        domain: Optional[str] = None,
        url: Optional[str] = None,
        region: Optional[str] = None,
        platform: Optional[Union[Literal["play", "maps", "search", "shopping", "youtube"], str]] = None,
        format: Optional[Union[Literal["text", "image", "video"], str]] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Ads Transparency: list creatives by advertiser, domain or URL.

        Up to 200 ad creatives from Google Ads Transparency Center in one call.

        Target an advertiser by `advertiser_id` (`AR...`), a website `domain`,
        or a pasted `adstransparency.google.com` link. Filter by `region` (ISO
        country code), `platform` (`play`, `maps`, `search`, `shopping`,
        `youtube`), `format` (`text`, `image`, `video`) and `start_date` /
        `end_date`. Each creative carries its `creative_id` (`CR...`),
        advertiser, format, preview image or render script URL, first/last
        shown dates and Transparency Center link. Continue paging with
        `next_cursor`.

        Billed by pages read (2 credits for the first 40 creatives, 1 per further page of 40);
        an empty answer is free.

        Credits: 2 for the first 40 ads, 1 more per further 40 (no ads and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/google-ads-search

        Args:
            advertiser_id: Google Ads Transparency advertiser id (`AR...`), from `/v1/google/ads/advertisers` or an
                advertiser page URL.
            domain: Website domain shown in the ads (e.g. `nike.com`).
            url: A pasted `adstransparency.google.com` advertiser or domain URL; any filters in the link
                are honoured unless overridden below.
            region: Where the ads were shown: `ALL` (default) or a two-letter ISO country code such as `US`,
                `GB`, `DE`.
            platform: Google surface where the ads ran: `play`, `maps`, `search`, `shopping` or `youtube`.
            format: Creative format: `text`, `image` or `video`.
            start_date: Only creatives shown on or after this date (YYYY-MM-DD).
            end_date: Only creatives shown on or before this date (YYYY-MM-DD).
            limit: Maximum creatives to return (1-200). Google returns 40 per page; billed as 2 credits for
                the first page plus 1 per further page. (default 40, 1..200)
            cursor: `next_cursor` from a previous `/v1/google/ads/search` response to continue paging.
        """
        body = {
            "advertiser_id": advertiser_id,
            "domain": domain,
            "url": url,
            "region": region,
            "platform": platform,
            "format": format,
            "start_date": start_date,
            "end_date": end_date,
            "limit": limit,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/google/ads/search", json=_drop_none(body))

    async def creative(
        self,
        *,
        advertiser_id: Optional[str] = None,
        creative_id: Optional[str] = None,
        url: Optional[str] = None,
        region: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Ads Transparency: one creative's full details and EU stats.

        Full transparency record for one Google ad creative.

        Pass `advertiser_id` + `creative_id` (from `/v1/google/ads/search`) or a Transparency
        Center creative `url`. Returns all rendering variations, format, payer/advertiser name,
        category, targeting criteria (demographics, geography, contextual, topic of interest,
        advertiser list), synthetic-media flag, per-region impressions and shown dates, and
        EU/EEA per-platform impression breakdowns where published. An unknown creative id
        returns 404 and is not billed.

        Credits: 2 (an unknown ad and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-ads-creative

        Args:
            advertiser_id: Advertiser id (`AR...`) owning the creative, from `/v1/google/ads/search` or
                `/v1/google/ads/advertisers`.
            creative_id: Creative id (`CR...`) from `/v1/google/ads/search`.
            url: A Transparency Center creative link
                (`adstransparency.google.com/advertiser/AR.../creative/CR...`). Exclusive with
                `advertiser_id` + `creative_id`.
            region: Optional two-letter ISO country code for regional context (e.g. `DE`, `US`).
        """
        body = {
            "advertiser_id": advertiser_id,
            "creative_id": creative_id,
            "url": url,
            "region": region,
        }
        return await self._client.request("POST", "/v1/google/ads/creative", json=_drop_none(body))


class AsyncKeywords:
    """Keyword Research: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def suggest(
        self,
        *,
        query: str,
        source: Optional[Union[Literal["google", "youtube", "amazon", "bing", "duckduckgo", "all"], str]] = None,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        expand: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Multi-engine keyword autocomplete suggestions (Google, YouTube, Amazon, Bing, DDG).

        Fetch keyword autocomplete suggestions across Google, YouTube, Amazon, Bing, and
        DuckDuckGo with optional A-Z expansion.

        Credits: 2 per call of up to 300 keywords, with or without `expand` (an empty answer and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/keywords-suggest

        Args:
            query: Seed keyword or phrase.
            source: Autocomplete engine (`google`, `youtube`, `amazon`, `bing`, `duckduckgo`, or `all`).
                (default 'google')
            gl: 2-letter country code. (default 'us')
            hl: Language code. (default 'en')
            expand: Expand with A-Z suffixes for 80-150+ long-tail keyword ideas. (default false)
            limit: Maximum unique keywords to return (1-300). (default 100, 1..300)
        """
        body = {
            "query": query,
            "source": source,
            "gl": gl,
            "hl": hl,
            "expand": expand,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/keywords/suggest", json=_drop_none(body))

    async def questions(
        self,
        *,
        query: str,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Question, comparison, and commercial-intent keyword ideas.

        Generate informational, commercial, comparison, and transactional keyword ideas from
        Google Autocomplete modifiers.

        Credits: 2 per seed keyword (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/keywords-questions

        Args:
            query: Seed topic or product.
            gl: 2-letter country code. (default 'us')
            hl: Language code. (default 'en')
        """
        body = {
            "query": query,
            "gl": gl,
            "hl": hl,
        }
        return await self._client.request("POST", "/v1/keywords/questions", json=_drop_none(body))

    async def seo_domain_rank(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Global Tranco Top-1M domain rank history & authority score.

        Look up a domain's global Tranco Top-1M rank history (30-day trend) and log-scale
        authority score.

        Credits: 2 per domain (an unranked domain and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seo-domain-rank

        Args:
            domain: Domain name or URL (e.g. `stripe.com`).
        """
        body = {
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/seo/domain_rank", json=_drop_none(body))


class AsyncLinkedinAds:
    """LinkedIn Ad Library: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        keyword: Optional[str] = None,
        advertiser: Optional[str] = None,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public LinkedIn Ad Library ads by keyword, advertiser, or country.

        Search public LinkedIn Ad Library creatives by keyword, advertiser name, and 2-letter
        ISO country.

        Credits: 2 per call of up to 50 ads (no ads and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-ads-search

        Args:
            keyword: Keyword matched across LinkedIn ad copy.
            advertiser: Optional advertiser or company name filter.
            country: Optional 2-letter ISO country code (e.g. 'US', 'GB', 'DE').
            limit: Maximum ads to return (1-50). (default 24, 1..50)
        """
        body = {
            "keyword": keyword,
            "advertiser": advertiser,
            "country": country,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/linkedin/ads/search", json=_drop_none(body))

    async def detail(
        self,
        *,
        ad_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full LinkedIn Ad Library creative and advertiser details by ad ID.

        Fetch complete LinkedIn Ad Library record: advertiser, paid-for-by, ad format, full
        copy, impressions, and creative URLs.

        Credits: 2 (an unknown ad and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-ads-detail

        Args:
            ad_id: Numeric LinkedIn Ad Library ID (e.g. '1650556243') or detail URL.
        """
        body = {
            "ad_id": ad_id,
        }
        return await self._client.request("POST", "/v1/linkedin/ads/detail", json=_drop_none(body))


class AsyncMetaAds:
    """Meta Ad Library: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        url: Optional[str] = None,
        query: Optional[str] = None,
        page_id: Optional[str] = None,
        search_type: Optional[Union[Literal["keyword_unordered", "keyword_exact_phrase"], str]] = None,
        country: Optional[str] = None,
        active_status: Optional[Union[Literal["active", "inactive", "all"], str]] = None,
        ad_type: Optional[Union[Literal["all", "political_and_issue_ads", "housing_ads", "employment_ads", "credit_ads"], str]] = None,
        media_type: Optional[Union[Literal["all", "image", "meme", "image_and_meme", "video", "none"], str]] = None,
        sort: Optional[Union[Literal["relevance", "total_impressions"], str]] = None,
        start_date_min: Optional[str] = None,
        start_date_max: Optional[str] = None,
        publisher_platforms: Optional[List[Union[Literal["facebook", "instagram", "messenger", "audience_network", "threads"], str]]] = None,
        content_languages: Optional[List[str]] = None,
        limit: Optional[int] = None,
        details: Optional[bool] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Meta Ad Library: ads by keyword, advertiser or pasted URL.

        Up to 300 ads from Meta's public Ad Library in one call.

        Give a pasted Ad Library `url` (any filters Meta accepts are kept), a single-ad link, a
        Facebook page link, a keyword `query` or an advertiser `page_id`. Each ad carries its
        `ad_archive_id` and Library link, the advertiser (page id, name, profile, likes,
        categories), run dates and active flag, the platforms it ran on, the creative (title,
        body, caption, link, call to action, images, videos, carousel cards, display format),
        collation (ads sharing one creative) and, where Meta publishes them, spend, impressions
        and reach. Meta's raw `snapshot` is kept alongside.

        `total_count` is the Ad Library's own match count. Results are read
        in Meta's order, 30 on the first page and 10 per further page;
        `next_cursor` continues exactly where this answer stopped.
        `details: true` adds each ad's "See ad details" panel (advertiser
        card, payer and beneficiary, EU reach with age/gender/country
        breakdowns).

        Billed by pages read (2 credits for the first, 1 per further page) plus 1 per ad
        enriched with details; an empty answer is free.

        Credits: 2 for the first page of up to 30 ads, 1 per further page of 10, and 1 per ad
        with `details` (no ads and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-ads-search

        Args:
            url: An Ad Library URL with its filters, a single-ad link (`/ads/library/?id=…`) or a
                Facebook page link. Exclusive with `query` and `page_id`.
            query: Keywords to find in ad copy and advertiser names.
            page_id: An advertiser's numeric Facebook page id: every ad this page ran (the Ad Library's 'all
                ads from this advertiser' view).
            search_type: With `query`: `keyword_unordered` (any order, the default) or `keyword_exact_phrase`.
            country: Where the ads were shown: `ALL` (default) or a two-letter ISO code such as `US`, `GB`,
                `DE`. EU reach and transparency are reported for EU countries.
            active_status: `active` (Meta's default), `inactive` or `all`.
            ad_type: Ad category; `all` covers every commercial ad.
            media_type: Creative media type.
            sort: `relevance` (Meta's own ranking, the default) or `total_impressions` (most impressions
                first).
            start_date_min: Only ads shown on or after this date.
            start_date_max: Only ads shown on or before this date.
            publisher_platforms: Only ads shown on these platforms.
            content_languages: Only ads whose creative is in these languages (ISO 639-1 codes such as `en`, `es`).
            limit: Most ads to return (1-300). Billed by the Ad Library pages read: the first page holds 30
                ads, each further page 10. (default 30, 1..300)
            details: Add each ad's 'See ad details' panel: the advertiser card (likes, Instagram followers,
                verification), payer and beneficiary, and EU / UK / Brazil transparency (EU reach with
                age, gender and country breakdowns) where the ad has them. One extra call per ad;
                `limit` at most 100. (default false)
            cursor: `next_cursor` of a previous answer for the same search: continues exactly where it
                stopped.
        """
        body = {
            "url": url,
            "query": query,
            "page_id": page_id,
            "search_type": search_type,
            "country": country,
            "active_status": active_status,
            "ad_type": ad_type,
            "media_type": media_type,
            "sort": sort,
            "start_date_min": start_date_min,
            "start_date_max": start_date_max,
            "publisher_platforms": publisher_platforms,
            "content_languages": content_languages,
            "limit": limit,
            "details": details,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/facebook/ads/search", json=_drop_none(body))

    async def ad(
        self,
        *,
        ad_archive_id: Optional[str] = None,
        url: Optional[str] = None,
        country: Optional[str] = None,
        details: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Meta Ad Library ad with its 'See ad details' panel.

        One ad by `ad_archive_id` or Ad Library ad link, with its details.

        The search row (advertiser, creative, run dates, platforms) plus the "See ad details"
        panel: the advertiser card (likes, Instagram username and followers, verification,
        category, about text), payer and beneficiary, financial-services disclosures, and the
        EU, UK and Brazil transparency blocks (EU reach, age and gender audience, per-country
        age/gender reach breakdown, location audience) for ads that have them. `country` picks
        which country's transparency Meta answers. An id with no public ad is a 404 and is not
        billed.

        Credits: 3 per ad (an unknown ad and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-ad

        Args:
            ad_archive_id: The ad's Library id (`ad_archive_id`).
            url: An Ad Library ad link: `facebook.com/ads/library/?id=…`.
            country: The country whose transparency to read: `ALL` or a two-letter code. EU reach answers for
                EU countries. (default 'ALL')
            details: Fetch the 'See ad details' panel (on by default). (default true)
        """
        body = {
            "ad_archive_id": ad_archive_id,
            "url": url,
            "country": country,
            "details": details,
        }
        return await self._client.request("POST", "/v1/facebook/ads/ad", json=_drop_none(body))

    async def page(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A Facebook page link to its Ad Library page id.

        The page id the Ad Library files a Facebook page's ads under.

        Reads the page (`facebook.com/<name>` or `profile.php?id=…`) and returns its Ad Library
        page id, the page name, and the Ad Library link for all of its ads. For pages run from a
        profile, the id in the link is the profile's and differs from this one. This is how to
        name an advertiser by its Facebook page. A link with no Facebook page is a 404.

        Credits: 2 per page link (a link with no Facebook page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-ads-page

        Args:
            url: A Facebook page link: `facebook.com/<name>` or `facebook.com/profile.php?id=<id>`.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/facebook/ads/page", json=_drop_none(body))


class AsyncNaver:
    """Naver Search: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaverSearchResponse]":
        """Search Naver organic web results (South Korea #1 search engine).

        Search Naver organic web results with titles, URLs, domains, snippets, and sitelinks.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naver-search

        Args:
            query: Search query (Korean or English, e.g. `서울 호텔`, `python tutorial`).
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
            limit: Maximum organic results to return (1-30, default 15). (default 15, 1..30)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/naver/search", json=_drop_none(body))

    async def news(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["relevance", "latest", "oldest"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaverNewsResponse]":
        """Search Naver News articles by keyword and sort order.

        Search Naver News articles with publisher, Naver News link, snippet, and thumbnail.

        Credits: 2 per news page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naver-news

        Args:
            query: News search keyword (Korean or English).
            sort: Article sort order: `relevance` (default), `latest`, or `oldest`. (default 'relevance')
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
            limit: Maximum news articles to return (1-30, default 15). (default 15, 1..30)
        """
        body = {
            "query": query,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/naver/news", json=_drop_none(body))

    async def blog(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaverBlogResponse]":
        """Search Naver Blog posts by keyword.

        Search Naver Blog posts with title, URL, author, snippet, and thumbnail.

        Credits: 2 per blog page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naver-blog

        Args:
            query: Blog search keyword (Korean or English).
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
            limit: Maximum blog posts to return (1-30, default 15). (default 15, 1..30)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/naver/blog", json=_drop_none(body))


class AsyncSimilarweb:
    """Similarweb: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def website(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A website's traffic, engagement, ranks and similar sites (Similarweb).

        What Similarweb shows signed out for one domain, as JSON.

        Global, country and category rank with their 3-month history and the
        neighbouring sites; last month's visits, their change, bounce rate,
        pages per visit and average visit duration (seconds); visits per month
        for the last 3 months (the last month as published, earlier months
        worked back from Similarweb's month-over-month changes, marked
        `derived`); the top 3 marketing channels (signed out, only the first
        carries a share) and the least used one; top 5 countries with share
        and share change; age and gender split; organic/paid search split,
        keyword count and top keywords with CPC; referring, outgoing and
        display-ad sites (Similarweb hides the top few signed out:
        `hidden_top` counts them) with category splits; social networks;
        technology categories; audience interests; 10 similar sites with an
        affinity score; and the company block when Similarweb has one.

        These are Similarweb's estimates for the month in `snapshot_month`. An unknown domain,
        or one Similarweb has no estimate for, is a 404 and is not billed. Usually a few
        seconds; an occasional call takes up to a minute.

        Credits: 10 per domain (a domain without an estimate and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/similarweb-website

        Args:
            domain: Domain or URL, e.g. `github.com` or `https://www.github.com/features`.
        """
        body = {
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/similarweb/website", json=_drop_none(body))


class AsyncYahoo:
    """Yahoo: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        region: Optional[Union[t.Region, str]] = None,
        time: Optional[Union[Literal["d", "w", "m"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Yahoo organic web results for a query.

        One page of Yahoo organic results, 7 a page.

        Each result has its position, title, destination `link`, the displayed
        address, the site name, the snippet and the date Yahoo shows for it.
        Ads are left out. `related_searches` carries Yahoo's own suggestions.
        `region` picks the Yahoo country site (`uk`, `de`, `fr` …); `time` keeps
        pages from the past day, week or month. A query with no results answers an empty list
        and is not billed; a failed call is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-search

        Args:
            q: Search query.
            region: Yahoo country site (two-letter code, default 'us'): results in that country's language
                and index.
            time: Only pages from the past day (d), week (w) or month (m).
            page: Result page (7 results a page). (default 1, 1..100)
        """
        body = {
            "q": q,
            "region": region,
            "time": time,
            "page": page,
        }
        return await self._client.request("POST", "/v1/yahoo/search", json=_drop_none(body))
