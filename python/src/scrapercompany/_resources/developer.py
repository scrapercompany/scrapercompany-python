"""Developer, packages, science and reference resource classes.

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


class Archive:
    """Internet Archive: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        title: Optional[str] = None,
        creator: Optional[str] = None,
        mediatype: Optional[Union[Literal["texts", "movies", "audio", "software", "image", "data", "collection", "web", "opensource"], str]] = None,
        collection: Optional[str] = None,
        language: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        sort: Optional[Union[Literal["relevance", "downloads_desc", "downloads_asc", "date_desc", "date_asc", "title_asc", "title_desc", "creator_asc", "rating_desc"], str]] = None,
        page: Optional[int] = None,
        rows: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search archive.org books, movies, audio, software and more.

        One page of archive.org items matching the filters.

        Each item carries identifier, title, creators, media type, year, language, subjects,
        collections (personal favourites lists are dropped), download counts, average rating,
        and the item, download and thumbnail URLs. Search free text, titles or creators; filter
        by media type, collection, language and year range; sort by relevance, downloads, date,
        title, creator or rating. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/archive-search

        Args:
            query: Free text, or archive.org query syntax (e.g. 'title:(moby dick) AND year:[1900 TO
                1930]').
            title: Match titles only.
            creator: Match creators/authors only.
            mediatype: Keep one media type: texts, movies, audio, software, image, data, collection, web or
                opensource.
            collection: Keep one collection id.
            language: Language code, e.g. eng.
            year_from: Earliest year (inclusive).
            year_to: Latest year (inclusive).
            sort: Result order. (default 'relevance')
            page: Results page. (default 1, 1..10000)
            rows: Results per page (1-100). (default 50, 1..100)
        """
        body = {
            "query": query,
            "title": title,
            "creator": creator,
            "mediatype": mediatype,
            "collection": collection,
            "language": language,
            "year_from": year_from,
            "year_to": year_to,
            "sort": sort,
            "page": page,
            "rows": rows,
        }
        return self._client.request("POST", "/v1/archive/search", json=_drop_none(body))

    def item(
        self,
        *,
        identifier: str,
        include_files: Optional[bool] = None,
        file_formats: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One archive.org item, optionally with download links.

        One archive.org item by identifier or archive.org URL.

        Returns the item record plus its license URL and rights statement when the uploader set
        them (check them before reusing files). With include_files, every file follows with
        format, source, size and a direct download URL, optionally kept to the named formats. An
        unknown identifier is a 404 and is not charged.

        Credits: 2 (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/archive-item

        Args:
            identifier: Item identifier, or its archive.org details, download or metadata URL.
            include_files: Also return the item's files with direct download URLs. (default false)
            file_formats: With include_files, keep only these formats (e.g. EPUB, Text PDF, MP3) or extensions
                (pdf, epub).
        """
        body = {
            "identifier": identifier,
            "include_files": include_files,
            "file_formats": file_formats,
        }
        return self._client.request("POST", "/v1/archive/item", json=_drop_none(body))

    def wayback(
        self,
        *,
        url: str,
        mode: Optional[Union[Literal["available", "snapshots"], str]] = None,
        timestamp: Optional[str] = None,
        limit: Optional[int] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Wayback Machine snapshots of one URL.

        Wayback Machine captures of one URL.

        mode=available answers the closest snapshot (optionally near a timestamp);
        mode=snapshots lists captures oldest first with their snapshot URLs. A URL with no
        snapshot is a 404 and is not charged.

        Credits: 2 (a URL with no snapshot and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/archive-wayback

        Args:
            url: Page URL (scheme optional).
            mode: available: the closest snapshot. snapshots: the capture list, oldest first. (default
                'available')
            timestamp: With mode=available, prefer snapshots near this YYYYMMDDhhmmss time.
            limit: With mode=snapshots, max captures. (default 100, 1..1000)
            year_from: With snapshots, first year.
            year_to: With snapshots, last year.
        """
        body = {
            "url": url,
            "mode": mode,
            "timestamp": timestamp,
            "limit": limit,
            "year_from": year_from,
            "year_to": year_to,
        }
        return self._client.request("POST", "/v1/archive/wayback", json=_drop_none(body))


class Arxiv:
    """arXiv: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        category: Optional[str] = None,
        sort_by: Optional[Union[Literal["relevance", "submitted", "updated"], str]] = None,
        start: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search arXiv scientific preprints by keyword and category.

        Search arXiv research papers with titles, abstracts, authors, categories, DOIs, and PDF
        links.

        Credits: 2 per page of up to 50 papers (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/arxiv-search

        Args:
            query: Search keywords or arXiv field expression (e.g. 'transformer', 'ti:diffusion').
            category: Optional arXiv category filter (e.g. 'cs.AI', 'cs.CL', 'cs.LG', 'q-fin.PM').
            sort_by: Sort order. (default 'relevance')
            start: Zero-based result offset for pagination (0-5000). (default 0, 0..5000)
            limit: Papers per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "category": category,
            "sort_by": sort_by,
            "start": start,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/arxiv/search", json=_drop_none(body))

    def paper(
        self,
        *,
        arxiv_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full arXiv paper metadata by arXiv ID or URL.

        Fetch complete arXiv paper metadata including authors, abstract, categories, DOI, and
        PDF URL.

        Credits: 2 (an unknown paper and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/arxiv-paper

        Args:
            arxiv_id: arXiv ID (e.g. '1706.03762', '2402.05964v2') or arxiv.org URL.
        """
        body = {
            "arxiv_id": arxiv_id,
        }
        return self._client.request("POST", "/v1/arxiv/paper", json=_drop_none(body))


class Clinicaltrials:
    """ClinicalTrials.gov: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        condition: Optional[str] = None,
        intervention: Optional[str] = None,
        sponsor: Optional[str] = None,
        status: Optional[str] = None,
        location: Optional[str] = None,
        page_token: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.ClinicalTrialsSearchResponse]":
        """Search 500,000+ clinical trials by condition, drug/intervention, sponsor and status.

        Search ClinicalTrials.gov v2 studies with sponsor, phase, enrollment, conditions, and
        completion dates.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clinicaltrials-search

        Args:
            condition: Disease or medical condition (e.g. `diabetes`, `lung cancer`, `obesity`).
            intervention: Drug, therapy, device, or intervention name (e.g. `semaglutide`, `pembrolizumab`).
            sponsor: Lead sponsor or pharmaceutical company (e.g. `Pfizer`, `Eli Lilly`, `Novartis`).
            status: Recruitment status filter: `RECRUITING`, `NOT_YET_RECRUITING`, `ACTIVE_NOT_RECRUITING`,
                `COMPLETED`, `TERMINATED`.
            location: Trial site city, state, or country (e.g. `Boston`, `United States`).
            page_token: Cursor token returned by `next_page_token` to fetch the next page.
            limit: Studies per page (1-100). (default 25, 1..100)
        """
        body = {
            "condition": condition,
            "intervention": intervention,
            "sponsor": sponsor,
            "status": status,
            "location": location,
            "page_token": page_token,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/clinicaltrials/search", json=_drop_none(body))

    def study(
        self,
        *,
        nct_id: str,
    ) -> "ApiResponse[t.ClinicalTrialsStudyResponse]":
        """Fetch one ClinicalTrials.gov study record by NCT ID.

        Fetch full protocol summary, eligibility, interventions, sponsor, and status for one NCT
        study.

        Credits: 2 per study lookup (unknown NCT IDs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clinicaltrials-study

        Args:
            nct_id: ClinicalTrials.gov NCT identifier or study URL (e.g. `NCT04280705`).
        """
        body = {
            "nct_id": nct_id,
        }
        return self._client.request("POST", "/v1/clinicaltrials/study", json=_drop_none(body))


class Crossref:
    """CrossRef DOIs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        work_type: Optional[str] = None,
        from_year: Optional[int] = None,
        sort: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CrossRefSearchResponse]":
        """Search 160M+ scholarly works and DOIs with citation counts, authors, journals and funders.

        Search CrossRef scholarly articles, conference papers, and books by keyword, type, and
        year.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crossref-search

        Args:
            query: Bibliographic search keywords, title, or author (e.g. `CRISPR gene editing`).
            work_type: Optional CrossRef type filter (e.g. `journal-article`, `proceedings-article`, `book-
                chapter`, `posted-content`).
            from_year: Optional minimum publication year (e.g. `2022`).
            sort: Sort field: `relevance`, `is-referenced-by-count`, `published`, `updated`, or
                `deposited`. (default 'relevance')
            offset: Zero-based pagination offset. (default 0, 0..10000)
            limit: Works per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "work_type": work_type,
            "from_year": from_year,
            "sort": sort,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/crossref/search", json=_drop_none(body))

    def doi(
        self,
        *,
        doi: str,
    ) -> "ApiResponse[t.CrossRefDoiResponse]":
        """Look up complete bibliographic metadata and citation counts for one DOI.

        Fetch complete CrossRef bibliographic metadata, authors, citations, funders, and
        licenses by DOI.

        Credits: 2 per DOI lookup (unknown DOIs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crossref-doi

        Args:
            doi: Digital Object Identifier (e.g. `10.1038/nature14539`) or `doi.org/...` URL.
        """
        body = {
            "doi": doi,
        }
        return self._client.request("POST", "/v1/crossref/doi", json=_drop_none(body))


class DockerHub:
    """Docker Hub: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public Docker Hub container repositories.

        Search public Docker Hub repositories with pull counts, star counts, and Docker Official
        Image flags.

        Credits: 2 per page of up to 100 repositories (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/dockerhub-search

        Args:
            query: Container image keyword (e.g. 'nginx', 'redis', 'python').
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Repositories per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/dockerhub/search", json=_drop_none(body))

    def repository(
        self,
        *,
        repository: str,
        tags_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Docker Hub repository metadata and recent tags.

        Fetch Docker Hub repository pull count, stars, last updated timestamp, and recent
        published tags.

        Credits: 2 (an unknown repository and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dockerhub-repository

        Args:
            repository: Repository name (e.g. 'nginx', 'bitnami/redis') or hub.docker.com URL.
            tags_limit: Maximum recent image tags to include (0-50). (default 10, 0..50)
        """
        body = {
            "repository": repository,
            "tags_limit": tags_limit,
        }
        return self._client.request("POST", "/v1/dockerhub/repository", json=_drop_none(body))


class Email:
    """Email: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def disposable(
        self,
        *,
        email_or_domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Disposable / throwaway email and free webmail checker.

        Check an email address or domain against 11,000+ known disposable providers and major
        free webmail domains.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/email-disposable

        Args:
            email_or_domain: Email address or domain name to check against 11,000+ known disposable domains.
        """
        body = {
            "email_or_domain": email_or_domain,
        }
        return self._client.request("POST", "/v1/email/disposable", json=_drop_none(body))


class FirefoxAddons:
    """Firefox Add-ons: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        addon_type: Optional[str] = None,
        category: Optional[str] = None,
        sort: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.FirefoxAddonsSearchResponse]":
        """Search 40,000+ Firefox extensions with daily active users, ratings, authors and support links.

        Search the official Mozilla Firefox Add-ons directory by keyword, type, category, and
        sort order.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/firefox-addons-search

        Args:
            query: Extension keyword (e.g. `adblock`, `password`, `vpn`, `ai`).
            addon_type: Add-on type: `extension`, `statictheme`, `dictionary`, or `language`. (default
                'extension')
            category: Optional AMO category slug (e.g. `privacy-security`, `web-development`, `shopping`).
            sort: Sort order: `users`, `relevance`, `rating`, `hotness`, `downloads`, `updated`, or
                `created`. (default 'users')
            page: 1-based page number. (default 1, 1..100)
            limit: Add-ons per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "addon_type": addon_type,
            "category": category,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/firefox_addons/search", json=_drop_none(body))


class Geo:
    """Geo: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def ip(
        self,
        *,
        ip: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """IPv4/IPv6 geolocation, timezone, ISP, and ASN lookup.

        Look up geolocation, timezone, ISP, and ASN metadata for any public IPv4 or IPv6
        address.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-ip

        Args:
            ip: Public IPv4 or IPv6 address (e.g. `8.8.8.8`).
        """
        body = {
            "ip": ip,
        }
        return self._client.request("POST", "/v1/geo/ip", json=_drop_none(body))

    def weather(
        self,
        *,
        city: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        country_code: Optional[str] = None,
        days: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Global current weather and up to 16-day forecast.

        Fetch live current weather and multi-day forecast for any city or lat/lon worldwide.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-weather

        Args:
            city: City name (e.g. `Tokyo`, `London`, `New York`).
            latitude: Latitude (optional when `city` is provided).
            longitude: Longitude (optional when `city` is provided).
            country_code: Optional ISO alpha-2 country code to disambiguate city names.
            days: Number of forecast days (1-16). (default 7, 1..16)
        """
        body = {
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "country_code": country_code,
            "days": days,
        }
        return self._client.request("POST", "/v1/geo/weather", json=_drop_none(body))

    def air_quality(
        self,
        *,
        city: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Global live US/EU Air Quality Index (AQI) and pollutants.

        Fetch live US AQI, European AQI, PM2.5, PM10, CO, NO2, SO2, and ozone readings
        worldwide.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-air-quality

        Args:
            city: City name (e.g. `London`, `Los Angeles`).
            latitude: Latitude (optional when `city` is provided).
            longitude: Longitude (optional when `city` is provided).
            country_code: Optional ISO alpha-2 country code.
        """
        body = {
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "country_code": country_code,
        }
        return self._client.request("POST", "/v1/geo/air_quality", json=_drop_none(body))

    def zipcode(
        self,
        *,
        postal_code: str,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Postal / ZIP code lookup across 60+ countries.

        Look up city, state, and coordinates for postal/ZIP codes across 60+ countries.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-zipcode

        Args:
            postal_code: Postal or ZIP code (e.g. `90210`, `SW1A`, `75001`).
            country_code: ISO 3166-1 alpha-2 country code (defaults to `US`). (default 'US')
        """
        body = {
            "postal_code": postal_code,
            "country_code": country_code,
        }
        return self._client.request("POST", "/v1/geo/zipcode", json=_drop_none(body))

    def airports(
        self,
        *,
        iata: Optional[str] = None,
        icao: Optional[str] = None,
        query: Optional[str] = None,
        country_code: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 70,000+ global airports by IATA, ICAO, city, or country.

        Search global airports by IATA, ICAO, name/city substring, or country code.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-airports

        Args:
            iata: 3-letter IATA airport code (e.g. `JFK`, `LHR`).
            icao: 4-letter ICAO airport code (e.g. `KJFK`).
            query: Airport name or city substring.
            country_code: ISO alpha-2 country filter.
            limit: Maximum results (1-100). (default 25, 1..100)
        """
        body = {
            "iata": iata,
            "icao": icao,
            "query": query,
            "country_code": country_code,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/geo/airports", json=_drop_none(body))

    def timezone(
        self,
        *,
        timezone_id: Optional[str] = None,
        city: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Current local time, UTC offset, and DST status by timezone or city.

        Return current local ISO timestamp, UTC offset, and DST status for any IANA timezone or
        city.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-timezone

        Args:
            timezone_id: IANA timezone identifier (e.g. `America/New_York`, `Asia/Tokyo`).
            city: City name (resolved automatically to its IANA timezone).
        """
        body = {
            "timezone_id": timezone_id,
            "city": city,
        }
        return self._client.request("POST", "/v1/geo/timezone", json=_drop_none(body))


class Github:
    """GitHub: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["stars", "forks", "updated", "help-wanted-issues"], str]] = None,
        order: Optional[Union[Literal["desc", "asc"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public GitHub repositories.

        Search public GitHub repositories by query, sort order, and page.

        Credits: 2 per page of up to 30 repositories (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/github-search

        Args:
            query: GitHub search query (supports qualifiers like 'language:python stars:>1000').
            sort: Optional sort field ('stars', 'forks', 'updated', or 'help-wanted-issues').
            order: Sort direction ('desc' or 'asc'). (default 'desc')
            page: 1-based page number (1-34). (default 1, 1..34)
            limit: Repositories per page (1-30). (default 20, 1..30)
        """
        body = {
            "query": query,
            "sort": sort,
            "order": order,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/github/search", json=_drop_none(body))

    def repo(
        self,
        *,
        repo: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full metadata for one public GitHub repository.

        Fetch complete metadata for a GitHub repository by owner/repo or URL.

        Credits: 2 (an unknown repository and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-repo

        Args:
            repo: Repository 'owner/repo' (e.g. 'fastapi/fastapi') or github.com repository URL.
        """
        body = {
            "repo": repo,
        }
        return self._client.request("POST", "/v1/github/repo", json=_drop_none(body))

    def user(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public GitHub user or organization profile.

        Fetch a public GitHub user or organization profile by username or URL.

        Credits: 2 (an unknown user or organization and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-user

        Args:
            username: GitHub username (e.g. 'tiangolo') or github.com profile URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/github/user", json=_drop_none(body))

    def trending(
        self,
        *,
        language: Optional[str] = None,
        since: Optional[Union[Literal["daily", "weekly", "monthly"], str]] = None,
        spoken_language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch trending GitHub repositories by language and timeframe.

        Fetch GitHub Trending repositories for a language and daily/weekly/monthly timeframe.

        Credits: 2 per trending list (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-trending

        Args:
            language: Optional programming language slug (e.g. 'python', 'typescript', 'rust').
            since: Trending window ('daily', 'weekly', or 'monthly'). (default 'daily')
            spoken_language: Optional ISO spoken language code (e.g. 'en', 'zh').
        """
        body = {
            "language": language,
            "since": since,
            "spoken_language": spoken_language,
        }
        return self._client.request("POST", "/v1/github/trending", json=_drop_none(body))

    def orgs(
        self,
        *,
        query: Optional[str] = None,
        created_after: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Discover GitHub organizations by keyword and date.

        Discover public GitHub organizations filtered by keyword and creation date.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-orgs

        Args:
            query: Optional organization keyword.
            created_after: ISO date filter (`YYYY-MM-DD`).
            limit: Maximum organizations to return (1-50). (default 20, 1..50)
            page: 1-based page number. (default 1, 1..20)
        """
        body = {
            "query": query,
            "created_after": created_after,
            "limit": limit,
            "page": page,
        }
        return self._client.request("POST", "/v1/github/orgs", json=_drop_none(body))


class HackerNews:
    """Hacker News: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        tag: Optional[Union[Literal["story", "comment", "front_page", "ask_hn", "show_hn", "job", "poll"], str]] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        author: Optional[str] = None,
        min_points: Optional[int] = None,
        min_comments: Optional[int] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Hacker News stories, comments, Ask HN, Show HN, jobs, or front page.

        Search Hacker News by keyword, tag, author, points, and comments sorted by relevance or
        date.

        Credits: 2 per page of up to 100 items (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hacker-news-search

        Args:
            query: Full-text search query (omit to list front page or latest by tag).
            tag: Content filter tag ('story', 'comment', 'front_page', 'ask_hn', 'show_hn', 'job',
                'poll'). (default 'story')
            sort: Sort order ('relevance' or 'date'). (default 'relevance')
            author: Optional Hacker News username filter.
            min_points: Optional minimum score/points filter.
            min_comments: Optional minimum comment count filter.
            page: 1-based page number (1-50). (default 1, 1..50)
            per_page: Results per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "tag": tag,
            "sort": sort,
            "author": author,
            "min_points": min_points,
            "min_comments": min_comments,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/hacker_news/search", json=_drop_none(body))

    def item(
        self,
        *,
        item_id: str,
        max_comments: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Hacker News story, job, or comment with its comment tree.

        Fetch a Hacker News item by ID or URL along with flattened nested comments.

        Credits: 2 per item with its comments (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hacker-news-item

        Args:
            item_id: Numeric Hacker News item ID (e.g. '8863') or news.ycombinator.com/item URL.
            max_comments: Maximum flattened comments to return (0-1000). (default 200, 0..1000)
        """
        body = {
            "item_id": item_id,
            "max_comments": max_comments,
        }
        return self._client.request("POST", "/v1/hacker_news/item", json=_drop_none(body))

    def user(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Hacker News user profile and karma.

        Fetch a Hacker News user's karma, bio, and submission/comment counts.

        Credits: 2 (an unknown user and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hacker-news-user

        Args:
            username: Hacker News username (e.g. 'pg') or news.ycombinator.com/user URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/hacker_news/user", json=_drop_none(body))


class Huggingface:
    """Hugging Face Hub: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def models(
        self,
        *,
        query: Optional[str] = None,
        pipeline_tag: Optional[str] = None,
        author: Optional[str] = None,
        sort: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HuggingFaceModelsResponse]":
        """Search 1M+ AI models on Hugging Face Hub with downloads, likes, pipeline tags and trending scores.

        Search open-source AI models on Hugging Face Hub by keyword, task pipeline, author, and
        sort order.

        Credits: 2 per models search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/huggingface-models

        Args:
            query: Search keyword or model family (e.g. `llama`, `qwen`, `whisper`, `flux`).
            pipeline_tag: Task pipeline filter (e.g. `text-generation`, `feature-extraction`, `text-to-image`).
            author: Organization or user namespace (e.g. `meta-llama`, `Qwen`, `openai`).
            sort: Sort metric: `downloads`, `likes`, `lastModified`, or `trendingScore`. (default
                'downloads')
            limit: Maximum models to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "pipeline_tag": pipeline_tag,
            "author": author,
            "sort": sort,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/huggingface/models", json=_drop_none(body))

    def datasets(
        self,
        *,
        query: Optional[str] = None,
        author: Optional[str] = None,
        sort: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HuggingFaceDatasetsResponse]":
        """Search open-source AI datasets on Hugging Face Hub with downloads, likes and tags.

        Search AI datasets on Hugging Face Hub by keyword, author, and sort order.

        Credits: 2 per datasets search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/huggingface-datasets

        Args:
            query: Dataset search keyword (e.g. `fineweb`, `gsm8k`, `code`, `medical`).
            author: Organization or user namespace (e.g. `HuggingFaceFW`, `allenai`).
            sort: Sort metric: `downloads`, `likes`, `lastModified`, or `trendingScore`. (default
                'downloads')
            limit: Maximum datasets to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "author": author,
            "sort": sort,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/huggingface/datasets", json=_drop_none(body))


class Nominatim:
    """OpenStreetMap Nominatim: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        country_codes: Optional[str] = None,
        language: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Forward-geocode addresses and places via OpenStreetMap Nominatim.

        Convert an address, landmark, or city query into latitude/longitude, bounding box, and
        structured address.

        Credits: 2 per call of up to 40 places (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nominatim-search

        Args:
            query: Free-form address, landmark, or city name (e.g. 'Eiffel Tower', '1600 Amphitheatre
                Pkwy').
            country_codes: Optional comma-separated 2-letter ISO country codes (e.g. 'us,ca', 'fr').
            language: Preferred response language. (default 'en')
            limit: Maximum places to return (1-40). (default 10, 1..40)
        """
        body = {
            "query": query,
            "country_codes": country_codes,
            "language": language,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/nominatim/search", json=_drop_none(body))

    def reverse(
        self,
        *,
        latitude: float,
        longitude: float,
        zoom: Optional[int] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Reverse-geocode coordinates into a structured OpenStreetMap address.

        Convert latitude and longitude coordinates into a structured street address, city,
        postcode, and OSM link.

        Credits: 2 (coordinates with no address and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nominatim-reverse

        Args:
            latitude: Latitude in decimal degrees (-90 to 90). (-90..90)
            longitude: Longitude in decimal degrees (-180 to 180). (-180..180)
            zoom: Address granularity zoom level (3=country, 10=city, 18=building). (default 18, 0..18)
            language: Preferred response language. (default 'en')
        """
        body = {
            "latitude": latitude,
            "longitude": longitude,
            "zoom": zoom,
            "language": language,
        }
        return self._client.request("POST", "/v1/nominatim/reverse", json=_drop_none(body))


class Npm:
    """npm Registry: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search npm Registry packages by keyword, author, or scope.

        Search npm packages with monthly/weekly downloads, dependents, publisher, and quality
        scores.

        Credits: 2 per page of up to 100 packages (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npm-search

        Args:
            query: Search keyword, package name, or scope (e.g. 'express', 'react', '@types').
            limit: Packages per page (1-100). (default 20, 1..100)
            offset: Result offset for pagination (0-5000). (default 0, 0..5000)
        """
        body = {
            "query": query,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/npm/search", json=_drop_none(body))

    def package(
        self,
        *,
        package: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full npm package metadata and monthly downloads.

        Fetch latest npm package metadata, dependencies, maintainers, repository URL, and
        last-month downloads.

        Credits: 2 (an unknown package and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npm-package

        Args:
            package: npm package name (e.g. 'express', '@types/node') or npmjs.com URL.
        """
        body = {
            "package": package,
        }
        return self._client.request("POST", "/v1/npm/package", json=_drop_none(body))


class Nuget:
    """NuGet: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        prerelease: Optional[bool] = None,
        skip: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search .NET / C# packages on the NuGet gallery.

        Search NuGet packages with total downloads, verified publisher flag, authors, tags, and
        project links.

        Credits: 2 per page of up to 100 packages (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nuget-search

        Args:
            query: Package ID or keyword (e.g. 'Newtonsoft.Json', 'Serilog', 'Dapper').
            prerelease: Include prerelease versions in results. (default false)
            skip: Zero-based result offset for pagination (0-5000). (default 0, 0..5000)
            limit: Packages per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "prerelease": prerelease,
            "skip": skip,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/nuget/search", json=_drop_none(body))


class Nvd:
    """NVD CVE: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        severity: Optional[Union[Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"], str]] = None,
        cwe_id: Optional[str] = None,
        cpe_name: Optional[str] = None,
        has_kev: Optional[bool] = None,
        limit: Optional[int] = None,
        start_index: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search NIST NVD CVE vulnerability records.

        Search 430,000+ NIST NVD CVEs by keyword, CVSS severity, CWE ID, CPE name, or CISA KEV
        status.

        Credits: 2 per page of up to 100 CVEs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nvd-search

        Args:
            query: Keyword search across CVE descriptions (e.g. 'openssl', 'kubernetes').
            severity: Optional CVSS v3 severity filter.
            cwe_id: Optional CWE weakness ID (e.g. 'CWE-79', 'CWE-89').
            cpe_name: Optional CPE 2.3 product string.
            has_kev: When true, return only CVEs listed in CISA's Known Exploited Vulnerabilities catalog.
                (default false)
            limit: CVEs per page (1-100). (default 20, 1..100)
            start_index: 0-based offset for pagination (0-10000). (default 0, 0..10000)
        """
        body = {
            "query": query,
            "severity": severity,
            "cwe_id": cwe_id,
            "cpe_name": cpe_name,
            "has_kev": has_kev,
            "limit": limit,
            "start_index": start_index,
        }
        return self._client.request("POST", "/v1/nvd/search", json=_drop_none(body))

    def cve(
        self,
        *,
        cve_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full details for a single CVE by ID or URL.

        Fetch complete NIST NVD record for one CVE including CVSS score/vector, CWEs, affected
        CPEs, and references.

        Credits: 2 (an unknown CVE and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nvd-cve

        Args:
            cve_id: CVE identifier (e.g. 'CVE-2024-3094') or nvd.nist.gov URL.
        """
        body = {
            "cve_id": cve_id,
        }
        return self._client.request("POST", "/v1/nvd/cve", json=_drop_none(body))


class Nws:
    """NWS Weather: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def forecast(
        self,
        *,
        latitude: float,
        longitude: float,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch official NOAA / NWS 7-day weather forecast.

        Fetch official NOAA / National Weather Service 7-day forecast periods for a US latitude
        and longitude.

        Credits: 2 per forecast (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nws-forecast

        Args:
            latitude: US latitude in decimal degrees. (18..72)
            longitude: US longitude in decimal degrees. (-180..-64)
        """
        body = {
            "latitude": latitude,
            "longitude": longitude,
        }
        return self._client.request("POST", "/v1/nws/forecast", json=_drop_none(body))


class Openalex:
    """OpenAlex: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def works(
        self,
        *,
        query: Optional[str] = None,
        cites: Optional[str] = None,
        author_id: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        open_access: Optional[bool] = None,
        work_type: Optional[str] = None,
        sort: Optional[Union[Literal["relevance", "cited_by_count", "publication_date"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 260M+ academic papers, preprints, and citation graphs.

        Search OpenAlex academic works by keyword, citing graph (`cites`), or `author_id`.

        Give `query` (e.g. ``attention is all you need``), `cites` (OpenAlex work ID
        such as ``W2626778328`` to list papers citing it), or `author_id` (such as
        ``A5108093963``), with optional `year_from`/`year_to`, `open_access`,
        `work_type`, `sort` (`relevance`, `cited_by_count`, `publication_date`),
        `page`, and `page_size` (1-50). Each work carries `openalex_id`, `doi`,
        `title`, reconstructed `abstract`, `authors` with institutions & ORCID,
        `venue`, `pdf_url`, `is_open_access`, `cited_by_count`, `counts_by_year`,
        `topics`, and `keywords`. Empty pages are not billed.

        Credits: 2 per page for a filter-only list (cites, author_id); 11 per page with a
        keyword query (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-works

        Args:
            query: Search keywords across titles, abstracts, and full text.
            cites: OpenAlex work ID (e.g. 'W2626778328') to list papers citing it.
            author_id: OpenAlex author ID (e.g. 'A5108093963') to list their works.
            year_from: Earliest publication year.
            year_to: Latest publication year.
            open_access: Filter to open-access papers only when true.
            work_type: Optional work type filter: article, preprint, book, dataset, review.
            sort: Sort order: relevance, cited_by_count, or publication_date. (default 'relevance')
            page: Result page (1-200). (default 1, 1..200)
            page_size: Works per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "cites": cites,
            "author_id": author_id,
            "year_from": year_from,
            "year_to": year_to,
            "open_access": open_access,
            "work_type": work_type,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/openalex/works", json=_drop_none(body))

    def work(
        self,
        *,
        work_id: Optional[str] = None,
        doi: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One academic paper in full by OpenAlex ID, DOI, or PMID.

        Full OpenAlex work record by `work_id` (`W2626778328`), `doi`, or `url`.

        Includes reconstructed `abstract`, `authors` with affiliations and ORCID,
        `venue` and `biblio`, open-access `locations` and PDF links, `cited_by_count`,
        `counts_by_year`, `referenced_works`, `related_works`, `funders`, and
        `topics`. Unknown works return 404 and are not billed.

        Credits: 2 (an unknown work or DOI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-work

        Args:
            work_id: OpenAlex work ID (e.g. 'W2626778328') or 'pmid:<num>'.
            doi: DOI string (e.g. '10.48550/arXiv.1706.03762').
            url: An openalex.org/W... or doi.org/... URL.
        """
        body = {
            "work_id": work_id,
            "doi": doi,
            "url": url,
        }
        return self._client.request("POST", "/v1/openalex/work", json=_drop_none(body))

    def authors(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["relevance", "cited_by_count", "works_count"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 100M+ researchers and academics on OpenAlex.

        Search OpenAlex authors by name.

        Returns `author_id` (feed it to `/v1/openalex/author` or
        `/v1/openalex/works`), `orcid`, `name`, `works_count`, `cited_by_count`,
        `h_index`, `i10_index`, `institutions`, and top `topics`. Empty pages are
        not billed.

        Credits: 11 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-authors

        Args:
            query: Researcher name to search.
            sort: Sort order: relevance, cited_by_count, or works_count. (default 'relevance')
            page: Result page (1-200). (default 1, 1..200)
            page_size: Authors per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/openalex/authors", json=_drop_none(body))

    def author(
        self,
        *,
        author_id: Optional[str] = None,
        orcid: Optional[str] = None,
        url: Optional[str] = None,
        include_works: Optional[bool] = None,
        works_limit: Optional[int] = None,
        works_sort: Optional[Union[Literal["cited_by_count", "publication_date"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One researcher profile with h-index, citation history, and top papers.

        Full OpenAlex researcher profile by `author_id` (`A5108093963`), `orcid`, or `url`.

        Returns `h_index`, `i10_index`, `two_year_mean_citedness`, `works_count`,
        `cited_by_count`, `counts_by_year`, `institutions`, historical
        `affiliations`, `topics`, and (by default) their top `works`. Unknown
        authors return 404 and are not billed.

        Credits: 2 (an unknown author or ORCID and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-author

        Args:
            author_id: OpenAlex author ID (e.g. 'A5108093963').
            orcid: ORCID identifier (e.g. '0000-0002-9322-3515').
            url: An openalex.org/A... or orcid.org/... URL.
            include_works: Include the author's top works alongside their profile. (default true)
            works_limit: Number of top works to include (1-50). (default 20, 1..50)
            works_sort: Sort order for included works: cited_by_count or publication_date. (default
                'cited_by_count')
        """
        body = {
            "author_id": author_id,
            "orcid": orcid,
            "url": url,
            "include_works": include_works,
            "works_limit": works_limit,
            "works_sort": works_sort,
        }
        return self._client.request("POST", "/v1/openalex/author", json=_drop_none(body))


class Orcid:
    """ORCID: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        affiliation: Optional[str] = None,
        limit: Optional[int] = None,
        start: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search ORCID researchers by name, topic, or institution.

        Search 20M+ global researchers in ORCID with names, public emails, and institutional
        affiliations.

        Credits: 2 per page of up to 100 researchers (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/orcid-search

        Args:
            query: Researcher name, topic, keyword, or Solr expression.
            affiliation: Optional university or institution affiliation filter (e.g. 'MIT', 'Stanford').
            limit: Researchers per page (1-100). (default 20, 1..100)
            start: 0-based result offset (0-10000). (default 0, 0..10000)
        """
        body = {
            "query": query,
            "affiliation": affiliation,
            "limit": limit,
            "start": start,
        }
        return self._client.request("POST", "/v1/orcid/search", json=_drop_none(body))

    def profile(
        self,
        *,
        orcid_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full ORCID researcher profile by ORCID iD or URL.

        Fetch complete public ORCID researcher profile: biography, emails, keywords,
        employments, educations, and works.

        Credits: 2 (an unknown ORCID iD and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/orcid-profile

        Args:
            orcid_id: 16-character ORCID iD (e.g. '0000-0002-1825-0097') or orcid.org URL.
        """
        body = {
            "orcid_id": orcid_id,
        }
        return self._client.request("POST", "/v1/orcid/profile", json=_drop_none(body))


class Packagist:
    """Packagist: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        tag: Optional[str] = None,
        package_type: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search PHP / Composer packages on Packagist.

        Search Packagist Composer packages with download totals, favers, and GitHub links.

        Credits: 2 per page of up to 100 packages (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/packagist-search

        Args:
            query: Package keyword or vendor name (e.g. 'laravel', 'symfony', 'guzzle').
            tag: Optional Packagist tag filter.
            package_type: Optional Composer package type (e.g. 'library', 'symfony-bundle', 'wordpress-plugin').
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Packages per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "tag": tag,
            "package_type": package_type,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/packagist/search", json=_drop_none(body))

    def package(
        self,
        *,
        package: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Packagist PHP package metadata and GitHub metrics.

        Fetch Packagist package downloads (total/monthly/daily), maintainers, latest version,
        and GitHub stars.

        Credits: 2 (an unknown package and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/packagist-package

        Args:
            package: Composer 'vendor/package' name (e.g. 'laravel/framework') or packagist.org URL.
        """
        body = {
            "package": package,
        }
        return self._client.request("POST", "/v1/packagist/package", json=_drop_none(body))


class Pubmed:
    """PubMed: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        term: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["relevance", "pub_date", "author", "journal"], str]] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """PubMed search: one page of full article records.

        One page of full PubMed records for a query, in PubMed's own ranking.

        Each article carries the title, the labelled abstract (`abstract_sections`, plus the
        joined `abstract`), authors with affiliations and ORCID, the journal block,
        `doi`/`pmcid`, publication types, MeSH terms and the canonical article `link`.

        `term` is PubMed's query language verbatim (field tags, MeSH,
        booleans); `query_translation` in the answer is PubMed's own
        expansion of it. `total` is the full match count; `next_page` is set
        while more remain. An empty result is a normal empty page and is not
        charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pubmed-search

        Args:
            term: PubMed query, in PubMed's own syntax: words, phrases, field tags (`cancer[Title]`,
                `"cold water"[MeSH]`), and AND/OR/NOT all pass through verbatim.
            page: Result page, from 1. (default 1, 1..1000)
            page_size: Records per page; each is a full PubMed record. (default 10, 1..100)
            sort: Result order. (default 'relevance')
            date_from: Earliest publication date: YYYY, YYYY/MM or YYYY/MM/DD.
            date_to: Latest publication date, same formats as `date_from`.
        """
        body = {
            "term": term,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "date_from": date_from,
            "date_to": date_to,
        }
        return self._client.request("POST", "/v1/pubmed/search", json=_drop_none(body))

    def article(
        self,
        *,
        pmid: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One PubMed article record by PMID or article URL.

        One PubMed record by `pmid` or article `url`.

        Carries everything `POST /v1/pubmed/search`
        returns per article: labelled abstract sections and the joined
        abstract, authors (name parts, ORCID, affiliations), journal (title,
        ISO abbreviation, ISSN, volume, issue, publication date), `doi`,
        `pmcid` and `pii`, publication types, MeSH descriptors with major-
        topic flags and qualifiers, keywords, languages, the received /
        accepted / published `history`, `reference_count` and any conflict-
        of-interest statement. An unknown PMID is a 404 and is not charged.

        This is the record the article page shows.

        Credits: 2 (an unknown PMID and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pubmed-article

        Args:
            pmid: PubMed id, e.g. `39879231`: the number in a PubMed article URL or `pmid` from `POST
                /v1/pubmed/search`.
            url: A PubMed article link instead of `pmid`: `pubmed.ncbi.nlm.nih.gov/<pmid>/`.
        """
        body = {
            "pmid": pmid,
            "url": url,
        }
        return self._client.request("POST", "/v1/pubmed/article", json=_drop_none(body))


class Reference:
    """Reference: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def universities(
        self,
        *,
        name: Optional[str] = None,
        country: Optional[str] = None,
        domain: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 10,000+ global universities by name, country, or domain.

        Search global universities by name, country, or email/web domain.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reference-universities

        Args:
            name: University name substring (e.g. `Stanford`, `Oxford`).
            country: Country name or ISO alpha-2 code (e.g. `US`, `United Kingdom`).
            domain: University email/web domain substring (e.g. `mit.edu`).
            limit: Maximum results (1-100). (default 25, 1..100)
        """
        body = {
            "name": name,
            "country": country,
            "domain": domain,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/reference/universities", json=_drop_none(body))


class StackExchange:
    """Stack Exchange: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        site: Optional[str] = None,
        tagged: Optional[str] = None,
        sort: Optional[Union[Literal["relevance", "votes", "activity", "creation"], str]] = None,
        accepted: Optional[bool] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Stack Overflow and Stack Exchange questions.

        Search questions on Stack Overflow or any Stack Exchange site by keyword, tags, and sort
        order.

        Credits: 2 per page of up to 50 questions (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stackexchange-search

        Args:
            query: Free-text search query (e.g. 'python asyncio').
            site: Stack Exchange site slug (e.g. 'stackoverflow', 'serverfault', 'superuser', 'stats').
                (default 'stackoverflow')
            tagged: Optional semicolon-separated tags (e.g. 'python;asyncio').
            sort: Sort order. (default 'relevance')
            accepted: Optional filter for questions with an accepted answer.
            page: 1-based page number (1-25). (default 1, 1..25)
            limit: Questions per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "site": site,
            "tagged": tagged,
            "sort": sort,
            "accepted": accepted,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/stackexchange/search", json=_drop_none(body))

    def question(
        self,
        *,
        question_id: int,
        site: Optional[str] = None,
        answers_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Stack Exchange question with body and top answers.

        Fetch full Stack Overflow / Stack Exchange question details along with top-voted
        answers.

        Credits: 2 (an unknown question and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stackexchange-question

        Args:
            question_id: Numeric Stack Exchange question ID (e.g. 11227809). (1..)
            site: Stack Exchange site slug. (default 'stackoverflow')
            answers_limit: Maximum top-voted answers to include (0-30). (default 10, 0..30)
        """
        body = {
            "question_id": question_id,
            "site": site,
            "answers_limit": answers_limit,
        }
        return self._client.request("POST", "/v1/stackexchange/question", json=_drop_none(body))

    def user(
        self,
        *,
        user_id: int,
        site: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Stack Overflow / Stack Exchange user profile.

        Fetch public Stack Overflow / Stack Exchange developer profile, reputation, badges, and
        website.

        Credits: 2 (an unknown user and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stackexchange-user

        Args:
            user_id: Numeric Stack Exchange user ID (e.g. 22656). (1..)
            site: Stack Exchange site slug. (default 'stackoverflow')
        """
        body = {
            "user_id": user_id,
            "site": site,
        }
        return self._client.request("POST", "/v1/stackexchange/user", json=_drop_none(body))


class TechStack:
    """Tech Stack & RDAP: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def analyze(
        self,
        *,
        url_or_domain: str,
        include_rdap: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Detect website technologies, headers, DNS verifications and RDAP registration.

        Fingerprint 60+ web technologies (CMS, frameworks, analytics, CDN, payments) plus DNS
        and RDAP.

        Credits: 2 per site scan (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tech-stack-analyze

        Args:
            url_or_domain: Domain name (e.g. 'stripe.com') or full website URL (e.g. 'https://stripe.com').
            include_rdap: When true, also query authoritative WHOIS/RDAP domain registration data. (default true)
        """
        body = {
            "url_or_domain": url_or_domain,
            "include_rdap": include_rdap,
        }
        return self._client.request("POST", "/v1/tech_stack/analyze", json=_drop_none(body))

    def rdap(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up authoritative WHOIS/RDAP domain registration data.

        Fetch registrar, registration/expiration dates, domain age, nameservers and DNSSEC via
        RDAP.

        Credits: 2 per domain lookup (an unregistered domain and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tech-stack-rdap

        Args:
            domain: Domain name or URL to look up in RDAP (e.g. 'openai.com').
        """
        body = {
            "domain": domain,
        }
        return self._client.request("POST", "/v1/tech_stack/rdap", json=_drop_none(body))


class Telecom:
    """Telecom: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def phone(
        self,
        *,
        phone: str,
        default_country_dial: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """ITU-T E.164 phone number validation, country & line-type parser.

        Normalize and validate an international phone number to ITU-T E.164 with country and
        line-type classification.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/telecom-phone

        Args:
            phone: Phone number in international or local format (e.g. `+1 (415) 555-2671`).
            default_country_dial: Optional default ITU country calling code (e.g. `1`, `44`) when `phone` has no `+`
                prefix.
        """
        body = {
            "phone": phone,
            "default_country_dial": default_country_dial,
        }
        return self._client.request("POST", "/v1/telecom/phone", json=_drop_none(body))


class VscodeMarketplace:
    """VS Code Marketplace: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        sort_by: Optional[Union[Literal["relevance", "installs", "rating", "updated", "published", "trending"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search VS Code Marketplace extensions by keyword, category, and sort order.

        Search Visual Studio Code extensions with install counts, ratings, publisher domains,
        versions, and repo links.

        Credits: 2 per page of up to 100 extensions (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vscode-marketplace-search

        Args:
            query: Search keyword (e.g. 'python', 'copilot', 'linter').
            category: Optional category (e.g. 'Programming Languages', 'AI', 'Themes', 'Debuggers').
            sort_by: Sort order. (default 'installs')
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Extensions per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "sort_by": sort_by,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/vscode_marketplace/search", json=_drop_none(body))

    def extension(
        self,
        *,
        extension_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full VS Code Marketplace extension metadata by publisher.name ID.

        Fetch complete VS Code extension profile: installs, average rating, publisher
        verification, version, and GitHub link.

        Credits: 2 (an unknown extension and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vscode-marketplace-extension

        Args:
            extension_id: Extension ID 'publisher.name' (e.g. 'ms-python.python') or Marketplace URL.
        """
        body = {
            "extension_id": extension_id,
        }
        return self._client.request(
            "POST",
            "/v1/vscode_marketplace/extension",
            json=_drop_none(body),
        )


class Weather:
    """Weather: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def forecast(
        self,
        *,
        lat: float,
        lon: float,
        hours: Optional[int] = None,
        days: Optional[int] = None,
        units: Optional[Union[Literal["metric", "imperial"], str]] = None,
        tz: Optional[str] = None,
        source: Optional[Union[Literal["auto", "met_norway", "nws"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Free weather forecast for any point on Earth.

        Current conditions, an hourly forecast (48 hours by default) and a
        daily forecast (7 days by default, up to 10) for any coordinates:
        temperature, feels-like, precipitation and its probability (where the
        source has one), wind speed and direction, humidity, cloud cover and a
        simple condition code (`clear`, `mostly_clear`, `partly_cloudy`,
        `cloudy`, `fog`, `light_rain`, `rain`, `heavy_rain`, `sleet`, `snow`,
        `thunderstorm`).

        Free: 0 credits. Data from MET Norway (CC BY 4.0, global) and the NOAA
        National Weather Service (US, public domain); every answer carries
        `attribution` and `license`, and showing the attribution is a condition
        of the MET Norway licence. Coordinates are rounded to 2 decimals (about
        1 km) and answers are cached until the source's next update (at least
        10 minutes): `cached`, `fetched_at` and `expires_at` say which you got.
        Limits: your plan's per-minute limit, 1,000 calls an hour per account
        and 200 an hour for points not recently asked for.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/weather-forecast

        Args:
            lat: Latitude, WGS84. (-90..90)
            lon: Longitude, WGS84. (-180..180)
            hours: Hourly rows to return (MET Norway has about 60 hours of hourly steps, NWS 7 days).
                (default 48, 0..168)
            days: Daily rows to return, today first. (default 7, 1..10)
            units: metric: °C, km/h, mm. imperial: °F, mph, in. (default 'metric')
            tz: IANA time zone that groups hours into days (America/Toronto). Default: NWS's zone for US
                points, else the nearest major city's within 100 km, else an offset from the longitude.
            source: auto: NWS for US points when it answers, MET Norway everywhere else and as the fallback.
                (default 'auto')
        """
        query = {
            "lat": lat,
            "lon": lon,
            "hours": hours,
            "days": days,
            "units": units,
            "tz": tz,
            "source": source,
        }
        return self._client.request("GET", "/v1/weather/forecast", params=_drop_none(query))


class Wikipedia:
    """Wikipedia: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        language: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Wikipedia articles in any language edition.

        Search Wikipedia articles with snippets, word counts, page IDs, and canonical URLs.

        Credits: 2 per page of up to 50 articles (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wikipedia-search

        Args:
            query: Search keyword or topic (e.g. 'artificial intelligence', 'Marie Curie').
            language: Wikipedia language subdomain (e.g. 'en', 'de', 'fr', 'es', 'ja'). (default 'en')
            offset: Zero-based offset for pagination (0-5000). (default 0, 0..5000)
            limit: Articles per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "language": language,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/wikipedia/search", json=_drop_none(body))

    def article(
        self,
        *,
        page: str,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a structured Wikipedia article summary and Wikidata ID.

        Fetch a Wikipedia article's summary extract, description, Wikidata QID, coordinates, and
        images.

        Credits: 2 (an unknown article and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wikipedia-article

        Args:
            page: Wikipedia page title (e.g. 'Python (programming language)') or full wikipedia.org URL.
            language: Wikipedia language subdomain (ignored when a full URL is provided). (default 'en')
        """
        body = {
            "page": page,
            "language": language,
        }
        return self._client.request("POST", "/v1/wikipedia/article", json=_drop_none(body))


class Wordpress:
    """WordPress Plugins: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def plugins(
        self,
        *,
        query: Optional[str] = None,
        browse: Optional[str] = None,
        tag: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.WordPressPluginsResponse]":
        """Search 60,000+ WordPress.org plugins with active installs, ratings, authors and support metrics.

        Search or browse the official WordPress.org Plugin Directory.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wordpress-plugins

        Args:
            query: Plugin search keyword (e.g. `woocommerce`, `seo`, `analytics`).
            browse: Browse feed when `query`/`tag` omitted: `popular`, `featured`, `new`, `updated`, `top-
                rated`.
            tag: WordPress.org plugin tag slug (e.g. `ecommerce`, `ai`, `security`).
            page: 1-based page number. (default 1, 1..100)
            limit: Plugins per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "browse": browse,
            "tag": tag,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/wordpress/plugins", json=_drop_none(body))


class AsyncArchive:
    """Internet Archive: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        title: Optional[str] = None,
        creator: Optional[str] = None,
        mediatype: Optional[Union[Literal["texts", "movies", "audio", "software", "image", "data", "collection", "web", "opensource"], str]] = None,
        collection: Optional[str] = None,
        language: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        sort: Optional[Union[Literal["relevance", "downloads_desc", "downloads_asc", "date_desc", "date_asc", "title_asc", "title_desc", "creator_asc", "rating_desc"], str]] = None,
        page: Optional[int] = None,
        rows: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search archive.org books, movies, audio, software and more.

        One page of archive.org items matching the filters.

        Each item carries identifier, title, creators, media type, year, language, subjects,
        collections (personal favourites lists are dropped), download counts, average rating,
        and the item, download and thumbnail URLs. Search free text, titles or creators; filter
        by media type, collection, language and year range; sort by relevance, downloads, date,
        title, creator or rating. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/archive-search

        Args:
            query: Free text, or archive.org query syntax (e.g. 'title:(moby dick) AND year:[1900 TO
                1930]').
            title: Match titles only.
            creator: Match creators/authors only.
            mediatype: Keep one media type: texts, movies, audio, software, image, data, collection, web or
                opensource.
            collection: Keep one collection id.
            language: Language code, e.g. eng.
            year_from: Earliest year (inclusive).
            year_to: Latest year (inclusive).
            sort: Result order. (default 'relevance')
            page: Results page. (default 1, 1..10000)
            rows: Results per page (1-100). (default 50, 1..100)
        """
        body = {
            "query": query,
            "title": title,
            "creator": creator,
            "mediatype": mediatype,
            "collection": collection,
            "language": language,
            "year_from": year_from,
            "year_to": year_to,
            "sort": sort,
            "page": page,
            "rows": rows,
        }
        return await self._client.request("POST", "/v1/archive/search", json=_drop_none(body))

    async def item(
        self,
        *,
        identifier: str,
        include_files: Optional[bool] = None,
        file_formats: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One archive.org item, optionally with download links.

        One archive.org item by identifier or archive.org URL.

        Returns the item record plus its license URL and rights statement when the uploader set
        them (check them before reusing files). With include_files, every file follows with
        format, source, size and a direct download URL, optionally kept to the named formats. An
        unknown identifier is a 404 and is not charged.

        Credits: 2 (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/archive-item

        Args:
            identifier: Item identifier, or its archive.org details, download or metadata URL.
            include_files: Also return the item's files with direct download URLs. (default false)
            file_formats: With include_files, keep only these formats (e.g. EPUB, Text PDF, MP3) or extensions
                (pdf, epub).
        """
        body = {
            "identifier": identifier,
            "include_files": include_files,
            "file_formats": file_formats,
        }
        return await self._client.request("POST", "/v1/archive/item", json=_drop_none(body))

    async def wayback(
        self,
        *,
        url: str,
        mode: Optional[Union[Literal["available", "snapshots"], str]] = None,
        timestamp: Optional[str] = None,
        limit: Optional[int] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Wayback Machine snapshots of one URL.

        Wayback Machine captures of one URL.

        mode=available answers the closest snapshot (optionally near a timestamp);
        mode=snapshots lists captures oldest first with their snapshot URLs. A URL with no
        snapshot is a 404 and is not charged.

        Credits: 2 (a URL with no snapshot and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/archive-wayback

        Args:
            url: Page URL (scheme optional).
            mode: available: the closest snapshot. snapshots: the capture list, oldest first. (default
                'available')
            timestamp: With mode=available, prefer snapshots near this YYYYMMDDhhmmss time.
            limit: With mode=snapshots, max captures. (default 100, 1..1000)
            year_from: With snapshots, first year.
            year_to: With snapshots, last year.
        """
        body = {
            "url": url,
            "mode": mode,
            "timestamp": timestamp,
            "limit": limit,
            "year_from": year_from,
            "year_to": year_to,
        }
        return await self._client.request("POST", "/v1/archive/wayback", json=_drop_none(body))


class AsyncArxiv:
    """arXiv: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        category: Optional[str] = None,
        sort_by: Optional[Union[Literal["relevance", "submitted", "updated"], str]] = None,
        start: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search arXiv scientific preprints by keyword and category.

        Search arXiv research papers with titles, abstracts, authors, categories, DOIs, and PDF
        links.

        Credits: 2 per page of up to 50 papers (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/arxiv-search

        Args:
            query: Search keywords or arXiv field expression (e.g. 'transformer', 'ti:diffusion').
            category: Optional arXiv category filter (e.g. 'cs.AI', 'cs.CL', 'cs.LG', 'q-fin.PM').
            sort_by: Sort order. (default 'relevance')
            start: Zero-based result offset for pagination (0-5000). (default 0, 0..5000)
            limit: Papers per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "category": category,
            "sort_by": sort_by,
            "start": start,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/arxiv/search", json=_drop_none(body))

    async def paper(
        self,
        *,
        arxiv_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full arXiv paper metadata by arXiv ID or URL.

        Fetch complete arXiv paper metadata including authors, abstract, categories, DOI, and
        PDF URL.

        Credits: 2 (an unknown paper and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/arxiv-paper

        Args:
            arxiv_id: arXiv ID (e.g. '1706.03762', '2402.05964v2') or arxiv.org URL.
        """
        body = {
            "arxiv_id": arxiv_id,
        }
        return await self._client.request("POST", "/v1/arxiv/paper", json=_drop_none(body))


class AsyncClinicaltrials:
    """ClinicalTrials.gov: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        condition: Optional[str] = None,
        intervention: Optional[str] = None,
        sponsor: Optional[str] = None,
        status: Optional[str] = None,
        location: Optional[str] = None,
        page_token: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.ClinicalTrialsSearchResponse]":
        """Search 500,000+ clinical trials by condition, drug/intervention, sponsor and status.

        Search ClinicalTrials.gov v2 studies with sponsor, phase, enrollment, conditions, and
        completion dates.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clinicaltrials-search

        Args:
            condition: Disease or medical condition (e.g. `diabetes`, `lung cancer`, `obesity`).
            intervention: Drug, therapy, device, or intervention name (e.g. `semaglutide`, `pembrolizumab`).
            sponsor: Lead sponsor or pharmaceutical company (e.g. `Pfizer`, `Eli Lilly`, `Novartis`).
            status: Recruitment status filter: `RECRUITING`, `NOT_YET_RECRUITING`, `ACTIVE_NOT_RECRUITING`,
                `COMPLETED`, `TERMINATED`.
            location: Trial site city, state, or country (e.g. `Boston`, `United States`).
            page_token: Cursor token returned by `next_page_token` to fetch the next page.
            limit: Studies per page (1-100). (default 25, 1..100)
        """
        body = {
            "condition": condition,
            "intervention": intervention,
            "sponsor": sponsor,
            "status": status,
            "location": location,
            "page_token": page_token,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/clinicaltrials/search", json=_drop_none(body))

    async def study(
        self,
        *,
        nct_id: str,
    ) -> "ApiResponse[t.ClinicalTrialsStudyResponse]":
        """Fetch one ClinicalTrials.gov study record by NCT ID.

        Fetch full protocol summary, eligibility, interventions, sponsor, and status for one NCT
        study.

        Credits: 2 per study lookup (unknown NCT IDs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clinicaltrials-study

        Args:
            nct_id: ClinicalTrials.gov NCT identifier or study URL (e.g. `NCT04280705`).
        """
        body = {
            "nct_id": nct_id,
        }
        return await self._client.request("POST", "/v1/clinicaltrials/study", json=_drop_none(body))


class AsyncCrossref:
    """CrossRef DOIs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        work_type: Optional[str] = None,
        from_year: Optional[int] = None,
        sort: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CrossRefSearchResponse]":
        """Search 160M+ scholarly works and DOIs with citation counts, authors, journals and funders.

        Search CrossRef scholarly articles, conference papers, and books by keyword, type, and
        year.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crossref-search

        Args:
            query: Bibliographic search keywords, title, or author (e.g. `CRISPR gene editing`).
            work_type: Optional CrossRef type filter (e.g. `journal-article`, `proceedings-article`, `book-
                chapter`, `posted-content`).
            from_year: Optional minimum publication year (e.g. `2022`).
            sort: Sort field: `relevance`, `is-referenced-by-count`, `published`, `updated`, or
                `deposited`. (default 'relevance')
            offset: Zero-based pagination offset. (default 0, 0..10000)
            limit: Works per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "work_type": work_type,
            "from_year": from_year,
            "sort": sort,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/crossref/search", json=_drop_none(body))

    async def doi(
        self,
        *,
        doi: str,
    ) -> "ApiResponse[t.CrossRefDoiResponse]":
        """Look up complete bibliographic metadata and citation counts for one DOI.

        Fetch complete CrossRef bibliographic metadata, authors, citations, funders, and
        licenses by DOI.

        Credits: 2 per DOI lookup (unknown DOIs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crossref-doi

        Args:
            doi: Digital Object Identifier (e.g. `10.1038/nature14539`) or `doi.org/...` URL.
        """
        body = {
            "doi": doi,
        }
        return await self._client.request("POST", "/v1/crossref/doi", json=_drop_none(body))


class AsyncDockerHub:
    """Docker Hub: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public Docker Hub container repositories.

        Search public Docker Hub repositories with pull counts, star counts, and Docker Official
        Image flags.

        Credits: 2 per page of up to 100 repositories (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/dockerhub-search

        Args:
            query: Container image keyword (e.g. 'nginx', 'redis', 'python').
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Repositories per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/dockerhub/search", json=_drop_none(body))

    async def repository(
        self,
        *,
        repository: str,
        tags_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Docker Hub repository metadata and recent tags.

        Fetch Docker Hub repository pull count, stars, last updated timestamp, and recent
        published tags.

        Credits: 2 (an unknown repository and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dockerhub-repository

        Args:
            repository: Repository name (e.g. 'nginx', 'bitnami/redis') or hub.docker.com URL.
            tags_limit: Maximum recent image tags to include (0-50). (default 10, 0..50)
        """
        body = {
            "repository": repository,
            "tags_limit": tags_limit,
        }
        return await self._client.request("POST", "/v1/dockerhub/repository", json=_drop_none(body))


class AsyncEmail:
    """Email: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def disposable(
        self,
        *,
        email_or_domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Disposable / throwaway email and free webmail checker.

        Check an email address or domain against 11,000+ known disposable providers and major
        free webmail domains.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/email-disposable

        Args:
            email_or_domain: Email address or domain name to check against 11,000+ known disposable domains.
        """
        body = {
            "email_or_domain": email_or_domain,
        }
        return await self._client.request("POST", "/v1/email/disposable", json=_drop_none(body))


class AsyncFirefoxAddons:
    """Firefox Add-ons: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        addon_type: Optional[str] = None,
        category: Optional[str] = None,
        sort: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.FirefoxAddonsSearchResponse]":
        """Search 40,000+ Firefox extensions with daily active users, ratings, authors and support links.

        Search the official Mozilla Firefox Add-ons directory by keyword, type, category, and
        sort order.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/firefox-addons-search

        Args:
            query: Extension keyword (e.g. `adblock`, `password`, `vpn`, `ai`).
            addon_type: Add-on type: `extension`, `statictheme`, `dictionary`, or `language`. (default
                'extension')
            category: Optional AMO category slug (e.g. `privacy-security`, `web-development`, `shopping`).
            sort: Sort order: `users`, `relevance`, `rating`, `hotness`, `downloads`, `updated`, or
                `created`. (default 'users')
            page: 1-based page number. (default 1, 1..100)
            limit: Add-ons per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "addon_type": addon_type,
            "category": category,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/firefox_addons/search", json=_drop_none(body))


class AsyncGeo:
    """Geo: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def ip(
        self,
        *,
        ip: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """IPv4/IPv6 geolocation, timezone, ISP, and ASN lookup.

        Look up geolocation, timezone, ISP, and ASN metadata for any public IPv4 or IPv6
        address.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-ip

        Args:
            ip: Public IPv4 or IPv6 address (e.g. `8.8.8.8`).
        """
        body = {
            "ip": ip,
        }
        return await self._client.request("POST", "/v1/geo/ip", json=_drop_none(body))

    async def weather(
        self,
        *,
        city: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        country_code: Optional[str] = None,
        days: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Global current weather and up to 16-day forecast.

        Fetch live current weather and multi-day forecast for any city or lat/lon worldwide.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-weather

        Args:
            city: City name (e.g. `Tokyo`, `London`, `New York`).
            latitude: Latitude (optional when `city` is provided).
            longitude: Longitude (optional when `city` is provided).
            country_code: Optional ISO alpha-2 country code to disambiguate city names.
            days: Number of forecast days (1-16). (default 7, 1..16)
        """
        body = {
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "country_code": country_code,
            "days": days,
        }
        return await self._client.request("POST", "/v1/geo/weather", json=_drop_none(body))

    async def air_quality(
        self,
        *,
        city: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Global live US/EU Air Quality Index (AQI) and pollutants.

        Fetch live US AQI, European AQI, PM2.5, PM10, CO, NO2, SO2, and ozone readings
        worldwide.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-air-quality

        Args:
            city: City name (e.g. `London`, `Los Angeles`).
            latitude: Latitude (optional when `city` is provided).
            longitude: Longitude (optional when `city` is provided).
            country_code: Optional ISO alpha-2 country code.
        """
        body = {
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "country_code": country_code,
        }
        return await self._client.request("POST", "/v1/geo/air_quality", json=_drop_none(body))

    async def zipcode(
        self,
        *,
        postal_code: str,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Postal / ZIP code lookup across 60+ countries.

        Look up city, state, and coordinates for postal/ZIP codes across 60+ countries.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-zipcode

        Args:
            postal_code: Postal or ZIP code (e.g. `90210`, `SW1A`, `75001`).
            country_code: ISO 3166-1 alpha-2 country code (defaults to `US`). (default 'US')
        """
        body = {
            "postal_code": postal_code,
            "country_code": country_code,
        }
        return await self._client.request("POST", "/v1/geo/zipcode", json=_drop_none(body))

    async def airports(
        self,
        *,
        iata: Optional[str] = None,
        icao: Optional[str] = None,
        query: Optional[str] = None,
        country_code: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 70,000+ global airports by IATA, ICAO, city, or country.

        Search global airports by IATA, ICAO, name/city substring, or country code.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-airports

        Args:
            iata: 3-letter IATA airport code (e.g. `JFK`, `LHR`).
            icao: 4-letter ICAO airport code (e.g. `KJFK`).
            query: Airport name or city substring.
            country_code: ISO alpha-2 country filter.
            limit: Maximum results (1-100). (default 25, 1..100)
        """
        body = {
            "iata": iata,
            "icao": icao,
            "query": query,
            "country_code": country_code,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/geo/airports", json=_drop_none(body))

    async def timezone(
        self,
        *,
        timezone_id: Optional[str] = None,
        city: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Current local time, UTC offset, and DST status by timezone or city.

        Return current local ISO timestamp, UTC offset, and DST status for any IANA timezone or
        city.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geo-timezone

        Args:
            timezone_id: IANA timezone identifier (e.g. `America/New_York`, `Asia/Tokyo`).
            city: City name (resolved automatically to its IANA timezone).
        """
        body = {
            "timezone_id": timezone_id,
            "city": city,
        }
        return await self._client.request("POST", "/v1/geo/timezone", json=_drop_none(body))


class AsyncGithub:
    """GitHub: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["stars", "forks", "updated", "help-wanted-issues"], str]] = None,
        order: Optional[Union[Literal["desc", "asc"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public GitHub repositories.

        Search public GitHub repositories by query, sort order, and page.

        Credits: 2 per page of up to 30 repositories (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/github-search

        Args:
            query: GitHub search query (supports qualifiers like 'language:python stars:>1000').
            sort: Optional sort field ('stars', 'forks', 'updated', or 'help-wanted-issues').
            order: Sort direction ('desc' or 'asc'). (default 'desc')
            page: 1-based page number (1-34). (default 1, 1..34)
            limit: Repositories per page (1-30). (default 20, 1..30)
        """
        body = {
            "query": query,
            "sort": sort,
            "order": order,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/github/search", json=_drop_none(body))

    async def repo(
        self,
        *,
        repo: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full metadata for one public GitHub repository.

        Fetch complete metadata for a GitHub repository by owner/repo or URL.

        Credits: 2 (an unknown repository and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-repo

        Args:
            repo: Repository 'owner/repo' (e.g. 'fastapi/fastapi') or github.com repository URL.
        """
        body = {
            "repo": repo,
        }
        return await self._client.request("POST", "/v1/github/repo", json=_drop_none(body))

    async def user(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public GitHub user or organization profile.

        Fetch a public GitHub user or organization profile by username or URL.

        Credits: 2 (an unknown user or organization and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-user

        Args:
            username: GitHub username (e.g. 'tiangolo') or github.com profile URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/github/user", json=_drop_none(body))

    async def trending(
        self,
        *,
        language: Optional[str] = None,
        since: Optional[Union[Literal["daily", "weekly", "monthly"], str]] = None,
        spoken_language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch trending GitHub repositories by language and timeframe.

        Fetch GitHub Trending repositories for a language and daily/weekly/monthly timeframe.

        Credits: 2 per trending list (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-trending

        Args:
            language: Optional programming language slug (e.g. 'python', 'typescript', 'rust').
            since: Trending window ('daily', 'weekly', or 'monthly'). (default 'daily')
            spoken_language: Optional ISO spoken language code (e.g. 'en', 'zh').
        """
        body = {
            "language": language,
            "since": since,
            "spoken_language": spoken_language,
        }
        return await self._client.request("POST", "/v1/github/trending", json=_drop_none(body))

    async def orgs(
        self,
        *,
        query: Optional[str] = None,
        created_after: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Discover GitHub organizations by keyword and date.

        Discover public GitHub organizations filtered by keyword and creation date.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/github-orgs

        Args:
            query: Optional organization keyword.
            created_after: ISO date filter (`YYYY-MM-DD`).
            limit: Maximum organizations to return (1-50). (default 20, 1..50)
            page: 1-based page number. (default 1, 1..20)
        """
        body = {
            "query": query,
            "created_after": created_after,
            "limit": limit,
            "page": page,
        }
        return await self._client.request("POST", "/v1/github/orgs", json=_drop_none(body))


class AsyncHackerNews:
    """Hacker News: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        tag: Optional[Union[Literal["story", "comment", "front_page", "ask_hn", "show_hn", "job", "poll"], str]] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        author: Optional[str] = None,
        min_points: Optional[int] = None,
        min_comments: Optional[int] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Hacker News stories, comments, Ask HN, Show HN, jobs, or front page.

        Search Hacker News by keyword, tag, author, points, and comments sorted by relevance or
        date.

        Credits: 2 per page of up to 100 items (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hacker-news-search

        Args:
            query: Full-text search query (omit to list front page or latest by tag).
            tag: Content filter tag ('story', 'comment', 'front_page', 'ask_hn', 'show_hn', 'job',
                'poll'). (default 'story')
            sort: Sort order ('relevance' or 'date'). (default 'relevance')
            author: Optional Hacker News username filter.
            min_points: Optional minimum score/points filter.
            min_comments: Optional minimum comment count filter.
            page: 1-based page number (1-50). (default 1, 1..50)
            per_page: Results per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "tag": tag,
            "sort": sort,
            "author": author,
            "min_points": min_points,
            "min_comments": min_comments,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/hacker_news/search", json=_drop_none(body))

    async def item(
        self,
        *,
        item_id: str,
        max_comments: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Hacker News story, job, or comment with its comment tree.

        Fetch a Hacker News item by ID or URL along with flattened nested comments.

        Credits: 2 per item with its comments (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hacker-news-item

        Args:
            item_id: Numeric Hacker News item ID (e.g. '8863') or news.ycombinator.com/item URL.
            max_comments: Maximum flattened comments to return (0-1000). (default 200, 0..1000)
        """
        body = {
            "item_id": item_id,
            "max_comments": max_comments,
        }
        return await self._client.request("POST", "/v1/hacker_news/item", json=_drop_none(body))

    async def user(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Hacker News user profile and karma.

        Fetch a Hacker News user's karma, bio, and submission/comment counts.

        Credits: 2 (an unknown user and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hacker-news-user

        Args:
            username: Hacker News username (e.g. 'pg') or news.ycombinator.com/user URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/hacker_news/user", json=_drop_none(body))


class AsyncHuggingface:
    """Hugging Face Hub: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def models(
        self,
        *,
        query: Optional[str] = None,
        pipeline_tag: Optional[str] = None,
        author: Optional[str] = None,
        sort: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HuggingFaceModelsResponse]":
        """Search 1M+ AI models on Hugging Face Hub with downloads, likes, pipeline tags and trending scores.

        Search open-source AI models on Hugging Face Hub by keyword, task pipeline, author, and
        sort order.

        Credits: 2 per models search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/huggingface-models

        Args:
            query: Search keyword or model family (e.g. `llama`, `qwen`, `whisper`, `flux`).
            pipeline_tag: Task pipeline filter (e.g. `text-generation`, `feature-extraction`, `text-to-image`).
            author: Organization or user namespace (e.g. `meta-llama`, `Qwen`, `openai`).
            sort: Sort metric: `downloads`, `likes`, `lastModified`, or `trendingScore`. (default
                'downloads')
            limit: Maximum models to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "pipeline_tag": pipeline_tag,
            "author": author,
            "sort": sort,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/huggingface/models", json=_drop_none(body))

    async def datasets(
        self,
        *,
        query: Optional[str] = None,
        author: Optional[str] = None,
        sort: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HuggingFaceDatasetsResponse]":
        """Search open-source AI datasets on Hugging Face Hub with downloads, likes and tags.

        Search AI datasets on Hugging Face Hub by keyword, author, and sort order.

        Credits: 2 per datasets search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/huggingface-datasets

        Args:
            query: Dataset search keyword (e.g. `fineweb`, `gsm8k`, `code`, `medical`).
            author: Organization or user namespace (e.g. `HuggingFaceFW`, `allenai`).
            sort: Sort metric: `downloads`, `likes`, `lastModified`, or `trendingScore`. (default
                'downloads')
            limit: Maximum datasets to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "author": author,
            "sort": sort,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/huggingface/datasets", json=_drop_none(body))


class AsyncNominatim:
    """OpenStreetMap Nominatim: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        country_codes: Optional[str] = None,
        language: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Forward-geocode addresses and places via OpenStreetMap Nominatim.

        Convert an address, landmark, or city query into latitude/longitude, bounding box, and
        structured address.

        Credits: 2 per call of up to 40 places (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nominatim-search

        Args:
            query: Free-form address, landmark, or city name (e.g. 'Eiffel Tower', '1600 Amphitheatre
                Pkwy').
            country_codes: Optional comma-separated 2-letter ISO country codes (e.g. 'us,ca', 'fr').
            language: Preferred response language. (default 'en')
            limit: Maximum places to return (1-40). (default 10, 1..40)
        """
        body = {
            "query": query,
            "country_codes": country_codes,
            "language": language,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/nominatim/search", json=_drop_none(body))

    async def reverse(
        self,
        *,
        latitude: float,
        longitude: float,
        zoom: Optional[int] = None,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Reverse-geocode coordinates into a structured OpenStreetMap address.

        Convert latitude and longitude coordinates into a structured street address, city,
        postcode, and OSM link.

        Credits: 2 (coordinates with no address and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nominatim-reverse

        Args:
            latitude: Latitude in decimal degrees (-90 to 90). (-90..90)
            longitude: Longitude in decimal degrees (-180 to 180). (-180..180)
            zoom: Address granularity zoom level (3=country, 10=city, 18=building). (default 18, 0..18)
            language: Preferred response language. (default 'en')
        """
        body = {
            "latitude": latitude,
            "longitude": longitude,
            "zoom": zoom,
            "language": language,
        }
        return await self._client.request("POST", "/v1/nominatim/reverse", json=_drop_none(body))


class AsyncNpm:
    """npm Registry: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search npm Registry packages by keyword, author, or scope.

        Search npm packages with monthly/weekly downloads, dependents, publisher, and quality
        scores.

        Credits: 2 per page of up to 100 packages (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npm-search

        Args:
            query: Search keyword, package name, or scope (e.g. 'express', 'react', '@types').
            limit: Packages per page (1-100). (default 20, 1..100)
            offset: Result offset for pagination (0-5000). (default 0, 0..5000)
        """
        body = {
            "query": query,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/npm/search", json=_drop_none(body))

    async def package(
        self,
        *,
        package: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full npm package metadata and monthly downloads.

        Fetch latest npm package metadata, dependencies, maintainers, repository URL, and
        last-month downloads.

        Credits: 2 (an unknown package and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npm-package

        Args:
            package: npm package name (e.g. 'express', '@types/node') or npmjs.com URL.
        """
        body = {
            "package": package,
        }
        return await self._client.request("POST", "/v1/npm/package", json=_drop_none(body))


class AsyncNuget:
    """NuGet: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        prerelease: Optional[bool] = None,
        skip: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search .NET / C# packages on the NuGet gallery.

        Search NuGet packages with total downloads, verified publisher flag, authors, tags, and
        project links.

        Credits: 2 per page of up to 100 packages (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nuget-search

        Args:
            query: Package ID or keyword (e.g. 'Newtonsoft.Json', 'Serilog', 'Dapper').
            prerelease: Include prerelease versions in results. (default false)
            skip: Zero-based result offset for pagination (0-5000). (default 0, 0..5000)
            limit: Packages per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "prerelease": prerelease,
            "skip": skip,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/nuget/search", json=_drop_none(body))


class AsyncNvd:
    """NVD CVE: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        severity: Optional[Union[Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"], str]] = None,
        cwe_id: Optional[str] = None,
        cpe_name: Optional[str] = None,
        has_kev: Optional[bool] = None,
        limit: Optional[int] = None,
        start_index: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search NIST NVD CVE vulnerability records.

        Search 430,000+ NIST NVD CVEs by keyword, CVSS severity, CWE ID, CPE name, or CISA KEV
        status.

        Credits: 2 per page of up to 100 CVEs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nvd-search

        Args:
            query: Keyword search across CVE descriptions (e.g. 'openssl', 'kubernetes').
            severity: Optional CVSS v3 severity filter.
            cwe_id: Optional CWE weakness ID (e.g. 'CWE-79', 'CWE-89').
            cpe_name: Optional CPE 2.3 product string.
            has_kev: When true, return only CVEs listed in CISA's Known Exploited Vulnerabilities catalog.
                (default false)
            limit: CVEs per page (1-100). (default 20, 1..100)
            start_index: 0-based offset for pagination (0-10000). (default 0, 0..10000)
        """
        body = {
            "query": query,
            "severity": severity,
            "cwe_id": cwe_id,
            "cpe_name": cpe_name,
            "has_kev": has_kev,
            "limit": limit,
            "start_index": start_index,
        }
        return await self._client.request("POST", "/v1/nvd/search", json=_drop_none(body))

    async def cve(
        self,
        *,
        cve_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full details for a single CVE by ID or URL.

        Fetch complete NIST NVD record for one CVE including CVSS score/vector, CWEs, affected
        CPEs, and references.

        Credits: 2 (an unknown CVE and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nvd-cve

        Args:
            cve_id: CVE identifier (e.g. 'CVE-2024-3094') or nvd.nist.gov URL.
        """
        body = {
            "cve_id": cve_id,
        }
        return await self._client.request("POST", "/v1/nvd/cve", json=_drop_none(body))


class AsyncNws:
    """NWS Weather: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def forecast(
        self,
        *,
        latitude: float,
        longitude: float,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch official NOAA / NWS 7-day weather forecast.

        Fetch official NOAA / National Weather Service 7-day forecast periods for a US latitude
        and longitude.

        Credits: 2 per forecast (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nws-forecast

        Args:
            latitude: US latitude in decimal degrees. (18..72)
            longitude: US longitude in decimal degrees. (-180..-64)
        """
        body = {
            "latitude": latitude,
            "longitude": longitude,
        }
        return await self._client.request("POST", "/v1/nws/forecast", json=_drop_none(body))


class AsyncOpenalex:
    """OpenAlex: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def works(
        self,
        *,
        query: Optional[str] = None,
        cites: Optional[str] = None,
        author_id: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        open_access: Optional[bool] = None,
        work_type: Optional[str] = None,
        sort: Optional[Union[Literal["relevance", "cited_by_count", "publication_date"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 260M+ academic papers, preprints, and citation graphs.

        Search OpenAlex academic works by keyword, citing graph (`cites`), or `author_id`.

        Give `query` (e.g. ``attention is all you need``), `cites` (OpenAlex work ID
        such as ``W2626778328`` to list papers citing it), or `author_id` (such as
        ``A5108093963``), with optional `year_from`/`year_to`, `open_access`,
        `work_type`, `sort` (`relevance`, `cited_by_count`, `publication_date`),
        `page`, and `page_size` (1-50). Each work carries `openalex_id`, `doi`,
        `title`, reconstructed `abstract`, `authors` with institutions & ORCID,
        `venue`, `pdf_url`, `is_open_access`, `cited_by_count`, `counts_by_year`,
        `topics`, and `keywords`. Empty pages are not billed.

        Credits: 2 per page for a filter-only list (cites, author_id); 11 per page with a
        keyword query (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-works

        Args:
            query: Search keywords across titles, abstracts, and full text.
            cites: OpenAlex work ID (e.g. 'W2626778328') to list papers citing it.
            author_id: OpenAlex author ID (e.g. 'A5108093963') to list their works.
            year_from: Earliest publication year.
            year_to: Latest publication year.
            open_access: Filter to open-access papers only when true.
            work_type: Optional work type filter: article, preprint, book, dataset, review.
            sort: Sort order: relevance, cited_by_count, or publication_date. (default 'relevance')
            page: Result page (1-200). (default 1, 1..200)
            page_size: Works per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "cites": cites,
            "author_id": author_id,
            "year_from": year_from,
            "year_to": year_to,
            "open_access": open_access,
            "work_type": work_type,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/openalex/works", json=_drop_none(body))

    async def work(
        self,
        *,
        work_id: Optional[str] = None,
        doi: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One academic paper in full by OpenAlex ID, DOI, or PMID.

        Full OpenAlex work record by `work_id` (`W2626778328`), `doi`, or `url`.

        Includes reconstructed `abstract`, `authors` with affiliations and ORCID,
        `venue` and `biblio`, open-access `locations` and PDF links, `cited_by_count`,
        `counts_by_year`, `referenced_works`, `related_works`, `funders`, and
        `topics`. Unknown works return 404 and are not billed.

        Credits: 2 (an unknown work or DOI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-work

        Args:
            work_id: OpenAlex work ID (e.g. 'W2626778328') or 'pmid:<num>'.
            doi: DOI string (e.g. '10.48550/arXiv.1706.03762').
            url: An openalex.org/W... or doi.org/... URL.
        """
        body = {
            "work_id": work_id,
            "doi": doi,
            "url": url,
        }
        return await self._client.request("POST", "/v1/openalex/work", json=_drop_none(body))

    async def authors(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["relevance", "cited_by_count", "works_count"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 100M+ researchers and academics on OpenAlex.

        Search OpenAlex authors by name.

        Returns `author_id` (feed it to `/v1/openalex/author` or
        `/v1/openalex/works`), `orcid`, `name`, `works_count`, `cited_by_count`,
        `h_index`, `i10_index`, `institutions`, and top `topics`. Empty pages are
        not billed.

        Credits: 11 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-authors

        Args:
            query: Researcher name to search.
            sort: Sort order: relevance, cited_by_count, or works_count. (default 'relevance')
            page: Result page (1-200). (default 1, 1..200)
            page_size: Authors per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/openalex/authors", json=_drop_none(body))

    async def author(
        self,
        *,
        author_id: Optional[str] = None,
        orcid: Optional[str] = None,
        url: Optional[str] = None,
        include_works: Optional[bool] = None,
        works_limit: Optional[int] = None,
        works_sort: Optional[Union[Literal["cited_by_count", "publication_date"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One researcher profile with h-index, citation history, and top papers.

        Full OpenAlex researcher profile by `author_id` (`A5108093963`), `orcid`, or `url`.

        Returns `h_index`, `i10_index`, `two_year_mean_citedness`, `works_count`,
        `cited_by_count`, `counts_by_year`, `institutions`, historical
        `affiliations`, `topics`, and (by default) their top `works`. Unknown
        authors return 404 and are not billed.

        Credits: 2 (an unknown author or ORCID and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openalex-author

        Args:
            author_id: OpenAlex author ID (e.g. 'A5108093963').
            orcid: ORCID identifier (e.g. '0000-0002-9322-3515').
            url: An openalex.org/A... or orcid.org/... URL.
            include_works: Include the author's top works alongside their profile. (default true)
            works_limit: Number of top works to include (1-50). (default 20, 1..50)
            works_sort: Sort order for included works: cited_by_count or publication_date. (default
                'cited_by_count')
        """
        body = {
            "author_id": author_id,
            "orcid": orcid,
            "url": url,
            "include_works": include_works,
            "works_limit": works_limit,
            "works_sort": works_sort,
        }
        return await self._client.request("POST", "/v1/openalex/author", json=_drop_none(body))


class AsyncOrcid:
    """ORCID: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        affiliation: Optional[str] = None,
        limit: Optional[int] = None,
        start: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search ORCID researchers by name, topic, or institution.

        Search 20M+ global researchers in ORCID with names, public emails, and institutional
        affiliations.

        Credits: 2 per page of up to 100 researchers (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/orcid-search

        Args:
            query: Researcher name, topic, keyword, or Solr expression.
            affiliation: Optional university or institution affiliation filter (e.g. 'MIT', 'Stanford').
            limit: Researchers per page (1-100). (default 20, 1..100)
            start: 0-based result offset (0-10000). (default 0, 0..10000)
        """
        body = {
            "query": query,
            "affiliation": affiliation,
            "limit": limit,
            "start": start,
        }
        return await self._client.request("POST", "/v1/orcid/search", json=_drop_none(body))

    async def profile(
        self,
        *,
        orcid_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full ORCID researcher profile by ORCID iD or URL.

        Fetch complete public ORCID researcher profile: biography, emails, keywords,
        employments, educations, and works.

        Credits: 2 (an unknown ORCID iD and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/orcid-profile

        Args:
            orcid_id: 16-character ORCID iD (e.g. '0000-0002-1825-0097') or orcid.org URL.
        """
        body = {
            "orcid_id": orcid_id,
        }
        return await self._client.request("POST", "/v1/orcid/profile", json=_drop_none(body))


class AsyncPackagist:
    """Packagist: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        tag: Optional[str] = None,
        package_type: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search PHP / Composer packages on Packagist.

        Search Packagist Composer packages with download totals, favers, and GitHub links.

        Credits: 2 per page of up to 100 packages (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/packagist-search

        Args:
            query: Package keyword or vendor name (e.g. 'laravel', 'symfony', 'guzzle').
            tag: Optional Packagist tag filter.
            package_type: Optional Composer package type (e.g. 'library', 'symfony-bundle', 'wordpress-plugin').
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Packages per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "tag": tag,
            "package_type": package_type,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/packagist/search", json=_drop_none(body))

    async def package(
        self,
        *,
        package: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Packagist PHP package metadata and GitHub metrics.

        Fetch Packagist package downloads (total/monthly/daily), maintainers, latest version,
        and GitHub stars.

        Credits: 2 (an unknown package and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/packagist-package

        Args:
            package: Composer 'vendor/package' name (e.g. 'laravel/framework') or packagist.org URL.
        """
        body = {
            "package": package,
        }
        return await self._client.request("POST", "/v1/packagist/package", json=_drop_none(body))


class AsyncPubmed:
    """PubMed: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        term: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["relevance", "pub_date", "author", "journal"], str]] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """PubMed search: one page of full article records.

        One page of full PubMed records for a query, in PubMed's own ranking.

        Each article carries the title, the labelled abstract (`abstract_sections`, plus the
        joined `abstract`), authors with affiliations and ORCID, the journal block,
        `doi`/`pmcid`, publication types, MeSH terms and the canonical article `link`.

        `term` is PubMed's query language verbatim (field tags, MeSH,
        booleans); `query_translation` in the answer is PubMed's own
        expansion of it. `total` is the full match count; `next_page` is set
        while more remain. An empty result is a normal empty page and is not
        charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pubmed-search

        Args:
            term: PubMed query, in PubMed's own syntax: words, phrases, field tags (`cancer[Title]`,
                `"cold water"[MeSH]`), and AND/OR/NOT all pass through verbatim.
            page: Result page, from 1. (default 1, 1..1000)
            page_size: Records per page; each is a full PubMed record. (default 10, 1..100)
            sort: Result order. (default 'relevance')
            date_from: Earliest publication date: YYYY, YYYY/MM or YYYY/MM/DD.
            date_to: Latest publication date, same formats as `date_from`.
        """
        body = {
            "term": term,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "date_from": date_from,
            "date_to": date_to,
        }
        return await self._client.request("POST", "/v1/pubmed/search", json=_drop_none(body))

    async def article(
        self,
        *,
        pmid: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One PubMed article record by PMID or article URL.

        One PubMed record by `pmid` or article `url`.

        Carries everything `POST /v1/pubmed/search`
        returns per article: labelled abstract sections and the joined
        abstract, authors (name parts, ORCID, affiliations), journal (title,
        ISO abbreviation, ISSN, volume, issue, publication date), `doi`,
        `pmcid` and `pii`, publication types, MeSH descriptors with major-
        topic flags and qualifiers, keywords, languages, the received /
        accepted / published `history`, `reference_count` and any conflict-
        of-interest statement. An unknown PMID is a 404 and is not charged.

        This is the record the article page shows.

        Credits: 2 (an unknown PMID and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pubmed-article

        Args:
            pmid: PubMed id, e.g. `39879231`: the number in a PubMed article URL or `pmid` from `POST
                /v1/pubmed/search`.
            url: A PubMed article link instead of `pmid`: `pubmed.ncbi.nlm.nih.gov/<pmid>/`.
        """
        body = {
            "pmid": pmid,
            "url": url,
        }
        return await self._client.request("POST", "/v1/pubmed/article", json=_drop_none(body))


class AsyncReference:
    """Reference: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def universities(
        self,
        *,
        name: Optional[str] = None,
        country: Optional[str] = None,
        domain: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search 10,000+ global universities by name, country, or domain.

        Search global universities by name, country, or email/web domain.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reference-universities

        Args:
            name: University name substring (e.g. `Stanford`, `Oxford`).
            country: Country name or ISO alpha-2 code (e.g. `US`, `United Kingdom`).
            domain: University email/web domain substring (e.g. `mit.edu`).
            limit: Maximum results (1-100). (default 25, 1..100)
        """
        body = {
            "name": name,
            "country": country,
            "domain": domain,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/reference/universities", json=_drop_none(body))


class AsyncStackExchange:
    """Stack Exchange: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        site: Optional[str] = None,
        tagged: Optional[str] = None,
        sort: Optional[Union[Literal["relevance", "votes", "activity", "creation"], str]] = None,
        accepted: Optional[bool] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Stack Overflow and Stack Exchange questions.

        Search questions on Stack Overflow or any Stack Exchange site by keyword, tags, and sort
        order.

        Credits: 2 per page of up to 50 questions (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stackexchange-search

        Args:
            query: Free-text search query (e.g. 'python asyncio').
            site: Stack Exchange site slug (e.g. 'stackoverflow', 'serverfault', 'superuser', 'stats').
                (default 'stackoverflow')
            tagged: Optional semicolon-separated tags (e.g. 'python;asyncio').
            sort: Sort order. (default 'relevance')
            accepted: Optional filter for questions with an accepted answer.
            page: 1-based page number (1-25). (default 1, 1..25)
            limit: Questions per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "site": site,
            "tagged": tagged,
            "sort": sort,
            "accepted": accepted,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/stackexchange/search", json=_drop_none(body))

    async def question(
        self,
        *,
        question_id: int,
        site: Optional[str] = None,
        answers_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Stack Exchange question with body and top answers.

        Fetch full Stack Overflow / Stack Exchange question details along with top-voted
        answers.

        Credits: 2 (an unknown question and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stackexchange-question

        Args:
            question_id: Numeric Stack Exchange question ID (e.g. 11227809). (1..)
            site: Stack Exchange site slug. (default 'stackoverflow')
            answers_limit: Maximum top-voted answers to include (0-30). (default 10, 0..30)
        """
        body = {
            "question_id": question_id,
            "site": site,
            "answers_limit": answers_limit,
        }
        return await self._client.request("POST", "/v1/stackexchange/question", json=_drop_none(body))

    async def user(
        self,
        *,
        user_id: int,
        site: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Stack Overflow / Stack Exchange user profile.

        Fetch public Stack Overflow / Stack Exchange developer profile, reputation, badges, and
        website.

        Credits: 2 (an unknown user and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stackexchange-user

        Args:
            user_id: Numeric Stack Exchange user ID (e.g. 22656). (1..)
            site: Stack Exchange site slug. (default 'stackoverflow')
        """
        body = {
            "user_id": user_id,
            "site": site,
        }
        return await self._client.request("POST", "/v1/stackexchange/user", json=_drop_none(body))


class AsyncTechStack:
    """Tech Stack & RDAP: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def analyze(
        self,
        *,
        url_or_domain: str,
        include_rdap: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Detect website technologies, headers, DNS verifications and RDAP registration.

        Fingerprint 60+ web technologies (CMS, frameworks, analytics, CDN, payments) plus DNS
        and RDAP.

        Credits: 2 per site scan (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tech-stack-analyze

        Args:
            url_or_domain: Domain name (e.g. 'stripe.com') or full website URL (e.g. 'https://stripe.com').
            include_rdap: When true, also query authoritative WHOIS/RDAP domain registration data. (default true)
        """
        body = {
            "url_or_domain": url_or_domain,
            "include_rdap": include_rdap,
        }
        return await self._client.request("POST", "/v1/tech_stack/analyze", json=_drop_none(body))

    async def rdap(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up authoritative WHOIS/RDAP domain registration data.

        Fetch registrar, registration/expiration dates, domain age, nameservers and DNSSEC via
        RDAP.

        Credits: 2 per domain lookup (an unregistered domain and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tech-stack-rdap

        Args:
            domain: Domain name or URL to look up in RDAP (e.g. 'openai.com').
        """
        body = {
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/tech_stack/rdap", json=_drop_none(body))


class AsyncTelecom:
    """Telecom: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def phone(
        self,
        *,
        phone: str,
        default_country_dial: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """ITU-T E.164 phone number validation, country & line-type parser.

        Normalize and validate an international phone number to ITU-T E.164 with country and
        line-type classification.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/telecom-phone

        Args:
            phone: Phone number in international or local format (e.g. `+1 (415) 555-2671`).
            default_country_dial: Optional default ITU country calling code (e.g. `1`, `44`) when `phone` has no `+`
                prefix.
        """
        body = {
            "phone": phone,
            "default_country_dial": default_country_dial,
        }
        return await self._client.request("POST", "/v1/telecom/phone", json=_drop_none(body))


class AsyncVscodeMarketplace:
    """VS Code Marketplace: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        sort_by: Optional[Union[Literal["relevance", "installs", "rating", "updated", "published", "trending"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search VS Code Marketplace extensions by keyword, category, and sort order.

        Search Visual Studio Code extensions with install counts, ratings, publisher domains,
        versions, and repo links.

        Credits: 2 per page of up to 100 extensions (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vscode-marketplace-search

        Args:
            query: Search keyword (e.g. 'python', 'copilot', 'linter').
            category: Optional category (e.g. 'Programming Languages', 'AI', 'Themes', 'Debuggers').
            sort_by: Sort order. (default 'installs')
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Extensions per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "sort_by": sort_by,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/vscode_marketplace/search", json=_drop_none(body))

    async def extension(
        self,
        *,
        extension_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full VS Code Marketplace extension metadata by publisher.name ID.

        Fetch complete VS Code extension profile: installs, average rating, publisher
        verification, version, and GitHub link.

        Credits: 2 (an unknown extension and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vscode-marketplace-extension

        Args:
            extension_id: Extension ID 'publisher.name' (e.g. 'ms-python.python') or Marketplace URL.
        """
        body = {
            "extension_id": extension_id,
        }
        return await self._client.request(
            "POST",
            "/v1/vscode_marketplace/extension",
            json=_drop_none(body),
        )


class AsyncWeather:
    """Weather: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def forecast(
        self,
        *,
        lat: float,
        lon: float,
        hours: Optional[int] = None,
        days: Optional[int] = None,
        units: Optional[Union[Literal["metric", "imperial"], str]] = None,
        tz: Optional[str] = None,
        source: Optional[Union[Literal["auto", "met_norway", "nws"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Free weather forecast for any point on Earth.

        Current conditions, an hourly forecast (48 hours by default) and a
        daily forecast (7 days by default, up to 10) for any coordinates:
        temperature, feels-like, precipitation and its probability (where the
        source has one), wind speed and direction, humidity, cloud cover and a
        simple condition code (`clear`, `mostly_clear`, `partly_cloudy`,
        `cloudy`, `fog`, `light_rain`, `rain`, `heavy_rain`, `sleet`, `snow`,
        `thunderstorm`).

        Free: 0 credits. Data from MET Norway (CC BY 4.0, global) and the NOAA
        National Weather Service (US, public domain); every answer carries
        `attribution` and `license`, and showing the attribution is a condition
        of the MET Norway licence. Coordinates are rounded to 2 decimals (about
        1 km) and answers are cached until the source's next update (at least
        10 minutes): `cached`, `fetched_at` and `expires_at` say which you got.
        Limits: your plan's per-minute limit, 1,000 calls an hour per account
        and 200 an hour for points not recently asked for.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/weather-forecast

        Args:
            lat: Latitude, WGS84. (-90..90)
            lon: Longitude, WGS84. (-180..180)
            hours: Hourly rows to return (MET Norway has about 60 hours of hourly steps, NWS 7 days).
                (default 48, 0..168)
            days: Daily rows to return, today first. (default 7, 1..10)
            units: metric: °C, km/h, mm. imperial: °F, mph, in. (default 'metric')
            tz: IANA time zone that groups hours into days (America/Toronto). Default: NWS's zone for US
                points, else the nearest major city's within 100 km, else an offset from the longitude.
            source: auto: NWS for US points when it answers, MET Norway everywhere else and as the fallback.
                (default 'auto')
        """
        query = {
            "lat": lat,
            "lon": lon,
            "hours": hours,
            "days": days,
            "units": units,
            "tz": tz,
            "source": source,
        }
        return await self._client.request("GET", "/v1/weather/forecast", params=_drop_none(query))


class AsyncWikipedia:
    """Wikipedia: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        language: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Wikipedia articles in any language edition.

        Search Wikipedia articles with snippets, word counts, page IDs, and canonical URLs.

        Credits: 2 per page of up to 50 articles (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wikipedia-search

        Args:
            query: Search keyword or topic (e.g. 'artificial intelligence', 'Marie Curie').
            language: Wikipedia language subdomain (e.g. 'en', 'de', 'fr', 'es', 'ja'). (default 'en')
            offset: Zero-based offset for pagination (0-5000). (default 0, 0..5000)
            limit: Articles per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "language": language,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/wikipedia/search", json=_drop_none(body))

    async def article(
        self,
        *,
        page: str,
        language: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a structured Wikipedia article summary and Wikidata ID.

        Fetch a Wikipedia article's summary extract, description, Wikidata QID, coordinates, and
        images.

        Credits: 2 (an unknown article and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wikipedia-article

        Args:
            page: Wikipedia page title (e.g. 'Python (programming language)') or full wikipedia.org URL.
            language: Wikipedia language subdomain (ignored when a full URL is provided). (default 'en')
        """
        body = {
            "page": page,
            "language": language,
        }
        return await self._client.request("POST", "/v1/wikipedia/article", json=_drop_none(body))


class AsyncWordpress:
    """WordPress Plugins: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def plugins(
        self,
        *,
        query: Optional[str] = None,
        browse: Optional[str] = None,
        tag: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.WordPressPluginsResponse]":
        """Search 60,000+ WordPress.org plugins with active installs, ratings, authors and support metrics.

        Search or browse the official WordPress.org Plugin Directory.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wordpress-plugins

        Args:
            query: Plugin search keyword (e.g. `woocommerce`, `seo`, `analytics`).
            browse: Browse feed when `query`/`tag` omitted: `popular`, `featured`, `new`, `updated`, `top-
                rated`.
            tag: WordPress.org plugin tag slug (e.g. `ecommerce`, `ai`, `security`).
            page: 1-based page number. (default 1, 1..100)
            limit: Plugins per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "browse": browse,
            "tag": tag,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/wordpress/plugins", json=_drop_none(body))
