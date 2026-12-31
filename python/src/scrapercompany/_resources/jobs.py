"""Jobs and careers resource classes.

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

        One page of Google Jobs cards.

        This call can take several seconds. Each card carries the title, company, location, the
        upstream publisher (`via`), the relative posting age (Google publishes no absolute dates
        here), the employment type, and the apply links with their sources.

        Credits: 4 (failed requests are free)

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
    """LinkedIn: https://scrapercompany.com/linkedin-jobs-api"""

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

        One page (up to 10) of LinkedIn job cards.

        LinkedIn's public job search, no login. Each card carries the job id,
        title, company (+ its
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

        One LinkedIn posting, by `job_id` or a job link.

        LinkedIn's public posting page, no login. Carries the title, company
        (+ numeric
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
        "No longer accepting applications". `hiring_team` lists the people
        LinkedIn shows under "Direct message the job poster" (name, profile
        link).

        The posting's own public page adds, when LinkedIn serves it: exact
        `posted_at` and `expires_at` timestamps, `workplace_type` ("Remote"
        when the poster marked it remote, otherwise empty), `skills`,
        `education`, `experience_months` and the geocoded place (`country`,
        `region`, `city`, `latitude`, `longitude`). A closed posting's page
        redirects away, so those stay empty; `meta.posting_page` says whether
        they were read. An unknown or deleted id is a 404 and is not billed.
        LinkedIn does not show signed-out visitors the off-site apply URL, so
        none is returned.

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

    def profile(
        self,
        *,
        linkedin_url: Optional[str] = None,
        handle: Optional[str] = None,
    ) -> "ApiResponse[t.LinkedInProfileResponse]":
        """A LinkedIn member profile.

        One LinkedIn member profile, by profile link or handle.

        Returns the member's name, headline, location, current role and company, follower and
        connection counts, the About text, work experience, education, skills, recent
        activities, people also viewed, projects, publications, honors and awards, volunteering,
        last-updated timestamp and the canonical profile link. A field the profile does not show
        is null or omitted. A profile that cannot be found is a 404 and is not billed.

        Priced by the source that answered: 10 to 20 credits (20 are held).

        Credits: 10 to 20 per page, depending on how the page was answered; `x-credits-charged`
        shows what a call cost (an unknown page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-profile

        Args:
            linkedin_url: The profile link: `linkedin.com/in/<handle>`.
            handle: The `<handle>` part of `linkedin.com/in/<handle>`.
        """
        body = {
            "linkedin_url": linkedin_url,
            "handle": handle,
        }
        return self._client.request("POST", "/v1/linkedin/profile", json=_drop_none(body))

    def company(
        self,
        *,
        linkedin_url: Optional[str] = None,
        handle: Optional[str] = None,
    ) -> "ApiResponse[t.LinkedInCompanyResponse]":
        """A LinkedIn company page.

        One LinkedIn company page, by page link or handle.

        Returns the company's name, description, website, industry, follower count, employee
        count and range, headquarters and office locations, specialties, featured employees,
        recent updates, similar and affiliated companies, last-updated timestamp and the
        canonical page link. A field the page does not show is null or omitted. A page that
        cannot be found is a 404 and is not billed.

        Priced by the source that answered: 10 to 20 credits (20 are held).

        Credits: 10 to 20 per page, depending on how the page was answered; `x-credits-charged`
        shows what a call cost (an unknown page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-company

        Args:
            linkedin_url: The company page link: `linkedin.com/company/<handle>` (`/school/` and `/showcase/`
                pages work too).
            handle: The `<handle>` part of `linkedin.com/company/<handle>`.
        """
        body = {
            "linkedin_url": linkedin_url,
            "handle": handle,
        }
        return self._client.request("POST", "/v1/linkedin/company", json=_drop_none(body))

    def post(
        self,
        *,
        url: str,
    ) -> "ApiResponse[t.LinkedInPostResponse]":
        """Enrich a public LinkedIn post by URL.

        One public LinkedIn post, by post or feed-update URL.

        Reads a publicly accessible LinkedIn post (`linkedin.com/posts/...` or
        `linkedin.com/feed/update/urn:li:activity:...`) without login. Returns
        the canonical URN and URL, full commentary text, publication timestamp,
        author details (`name`, `headline`, `url`, `profile_picture`, `type`),
        reactions/comments/reposts counts, attached media (`image`, `video`,
        `article`, `document`), hashtags, and visible sample comments when
        present.

        Missing, deleted, or private posts return 404 and are not billed. Invalid or
        non-LinkedIn URLs return 422 and are not billed.

        Credits: 2 per post (a missing, deleted or private post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-post

        Args:
            url: Public LinkedIn post URL (`https://www.linkedin.com/posts/...` or
                `https://www.linkedin.com/feed/update/urn:li:activity:...`).
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/linkedin/post", json=_drop_none(body))

    def employees(
        self,
        *,
        company_name: Optional[str] = None,
        domain: Optional[str] = None,
        linkedin_url: Optional[str] = None,
        title: Optional[str] = None,
        location: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[t.LinkedInEmployeesResponse]":
        """Find employees at a company on LinkedIn.

        Find public LinkedIn employee profiles for a company.

        Supply at least one of `company_name`, `domain`, or `linkedin_url` (canonical HTTPS
        `linkedin.com/company/<slug>` link), and optionally filter by `title`, `location`,
        `limit` (1-50, default 10), and `page` (1-20, default 1).

        Each returned record carries `name`, `title`, `company`, `location`,
        canonical `linkedin_url` (`https://www.linkedin.com/in/<handle>`),
        `headline`, and `snippet`. Non-profile pages (company, job, post, and
        directory links) are excluded and results are deduplicated by profile
        handle.

        An empty result list (no matching profiles found) is not billed.

        Credits: 2 per page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-employees

        Args:
            company_name: Company name to search employees for (e.g. `Stripe`). At least one of `company_name`,
                `domain`, or `linkedin_url` is required.
            domain: Company domain (e.g. `stripe.com`). Used to match employees when `company_name` is
                omitted.
            linkedin_url: Canonical HTTPS LinkedIn company page link (`https://www.linkedin.com/company/<slug>`).
            title: Optional job title or role filter (e.g. `Software Engineer`, `Product Manager`).
            location: Optional city, state, or country filter (e.g. `San Francisco`, `Toronto`).
            limit: Maximum number of employees to return per page (1-50, default 10). (default 10, 1..50)
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
        """
        body = {
            "company_name": company_name,
            "domain": domain,
            "linkedin_url": linkedin_url,
            "title": title,
            "location": location,
            "limit": limit,
            "page": page,
        }
        return self._client.request("POST", "/v1/linkedin/employees", json=_drop_none(body))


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
        """Indeed job search.

        One page (~45) of Indeed job records.

        Each record carries the jobkey, title, company,
        location, salary (verbatim text plus Indeed's extracted min/max and
        period), the relative posting age, the creation date from Indeed's
        epoch, the company's rating, and Indeed's own redirect link.
        Sponsored rows come labelled, not dropped. When the search page cannot
        be read, the same search can come from another source that carries
        fewer fields (for example no verbatim salary text, posting age,
        snippet or sponsored flag). Those fields are then null or false, and
        `meta.fields_unavailable` lists them by name (`salary.text`, `posted`,
        ...) so a null there means "not available", not "none". The key is
        absent when every field could be read.

        Credits: 3 (failed requests are free)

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
        (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee, Personio,
        Pinpoint, Teamtailor, Gem, OracleHCM, Phenom) and reads that ATS's public job board. A
        board URL is parsed without fetching anything; a careers page is read (plus at most two
        linked careers pages) to find the board, and a page that names none falls back to the
        board named after the company's domain on Greenhouse or Ashby, taken only when that ATS
        says the board belongs to the same company.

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

        A job-board URL is parsed without any request. Otherwise the careers page is read
        (direct, every redirect DNS-validated) and scanned for embedded or linked boards —
        links, iframes, the Greenhouse embed script, URLs inside the page's JSON state, a
        Recruitee custom domain's own subdomain — following at most two same-site careers links
        when the first page has none. The board seen most often is `company`; other boards the
        page also linked are `candidates`. A page that names no board (or refuses this client)
        falls back to the board named after the company's domain on Greenhouse or Ashby, taken
        only when that ATS says it belongs to the same company (`meta.board_probes` counts those
        probes). Nothing found is a 422 listing the supported ATSs.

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


class Arbeitnow:
    """Arbeitnow Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        remote_only: Optional[bool] = None,
        tag: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search European and remote tech jobs on Arbeitnow.

        Search Arbeitnow European and remote job listings with keyword, location, tag, and
        remote-only filters.

        Credits: 2 per page of up to 100 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/arbeitnow-jobs

        Args:
            query: Optional keyword matched against title, company, and tags.
            location: Optional city or country substring filter (e.g. 'Berlin', 'Munich', 'Remote').
            remote_only: Return only remote-eligible jobs. (default false)
            tag: Optional job tag filter.
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "location": location,
            "remote_only": remote_only,
            "tag": tag,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/arbeitnow/jobs", json=_drop_none(body))


class Bayt:
    """Bayt Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        country: Optional[Union[t.Country14, str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Bayt.com MENA job listings.

        Search Bayt.com jobs across UAE, Saudi Arabia, Qatar, Egypt, Kuwait and 9 more MENA
        countries.

        Credits: 2 per page of up to 30 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bayt-jobs

        Args:
            query: Job title or keywords (e.g. 'python', 'accountant').
            country: Bayt country or 'international' for all MENA markets. (default 'international')
            page: Result page (1-based, up to 30 jobs per page). (default 1, 1..100)
        """
        body = {
            "query": query,
            "country": country,
            "page": page,
        }
        return self._client.request("POST", "/v1/bayt/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Bayt.com job posting in full.

        Fetch full Bayt.com job description (HTML and plain text), employer, locations, and
        employment type.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bayt-job

        Args:
            url: Full Bayt job URL or relative /en/... path.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/bayt/job", json=_drop_none(body))


class Dice:
    """Dice Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        radius: Optional[int] = None,
        employment_type: Optional[Union[Literal["FULLTIME", "PARTTIME", "CONTRACTS", "THIRD_PARTY"], str]] = None,
        work_from_home: Optional[bool] = None,
        posted_date: Optional[Union[Literal["ONE", "THREE", "SEVEN"], str]] = None,
        employer_type: Optional[str] = None,
        willing_to_sponsor: Optional[bool] = None,
        easy_apply: Optional[bool] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Dice.com US technology job listings.

        Search Dice.com technology jobs with filters for location, remote, employment type, and
        posted date.

        Credits: 2 per page of up to 100 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dice-jobs

        Args:
            query: Keywords, skills, or job title (e.g. 'python', 'machine learning').
            location: US city, state, or ZIP code (e.g. 'New York, NY', 'Austin, TX').
            radius: Search radius in miles around location.
            employment_type: Employment type filter.
            work_from_home: When true, return only remote jobs.
            posted_date: Freshness filter: ONE (today), THREE (last 3 days), or SEVEN (last 7 days).
            employer_type: Optional employer type filter (e.g. 'Direct Hire', 'Recruiter').
            willing_to_sponsor: When true, return only jobs open to work-visa sponsorship.
            easy_apply: When true, return only Easy Apply listings.
            sort: Sort order: 'relevance' or 'date'. (default 'relevance')
            page: Result page (1-based). (default 1, 1..100)
            page_size: Jobs per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "location": location,
            "radius": radius,
            "employment_type": employment_type,
            "work_from_home": work_from_home,
            "posted_date": posted_date,
            "employer_type": employer_type,
            "willing_to_sponsor": willing_to_sponsor,
            "easy_apply": easy_apply,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/dice/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        url: Optional[str] = None,
        job_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Dice.com job posting in full.

        Fetch a single Dice.com job posting with full HTML/text description, salary range, and
        employer info.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dice-job

        Args:
            url: Full Dice job detail URL.
            job_id: Dice job UUID/ID when url is omitted.
        """
        body = {
            "url": url,
            "job_id": job_id,
        }
        return self._client.request("POST", "/v1/dice/job", json=_drop_none(body))


class Himalayas:
    """Himalayas Remote Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        seniority: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HimalayasJobsResponse]":
        """Browse and filter 120,000+ remote jobs with salaries and timezone restrictions on Himalayas.

        Fetch remote job listings from Himalayas.app with offset pagination and
        location/seniority filters.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/himalayas-jobs

        Args:
            query: Optional title, company, or category keyword filter applied to the page.
            location: Optional country/region substring filter on location restrictions (e.g. 'United States',
                'Europe').
            seniority: Optional seniority filter (e.g. 'Senior', 'Mid-level', 'Entry-level').
            offset: Zero-based offset for pagination (multiples of 20). (default 0, 0..100000)
            limit: Maximum jobs to return per page (1-20). (default 20, 1..20)
        """
        body = {
            "query": query,
            "location": location,
            "seniority": seniority,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/himalayas/jobs", json=_drop_none(body))


class HiringCafe:
    """Hiring.Cafe Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: str,
        workplace_type: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HiringCafeJobsResponse]":
        """Search cross-ATS company career-site jobs with salaries and funding data on Hiring.Cafe.

        Search jobs indexed across 40+ ATS platforms on Hiring.Cafe by keyword and workplace
        type.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hiring-cafe-jobs

        Args:
            query: Job title, skill, or keyword to search across 40+ ATS platforms (e.g. 'python', 'machine
                learning', 'account executive').
            workplace_type: Optional workplace filter: 'remote', 'hybrid', or 'onsite'.
            limit: Maximum job listings to return (1-100). (default 50, 1..100)
        """
        body = {
            "query": query,
            "workplace_type": workplace_type,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/hiring_cafe/jobs", json=_drop_none(body))


class Jobicy:
    """Jobicy Remote Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        tag: Optional[str] = None,
        geo: Optional[str] = None,
        industry: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.JobicyJobsResponse]":
        """Search remote jobs with annual salaries, regions and industries on Jobicy.

        Search remote jobs on Jobicy by keyword tag, geographic region, and industry.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jobicy-jobs

        Args:
            tag: Skill or role keyword tag (e.g. `python`, `react`, `devops`, `marketing`).
            geo: Region slug (e.g. `usa`, `europe`, `uk`, `canada`, `apac`, `latam`, `anywhere`).
            industry: Industry slug (e.g. `dev`, `engineering`, `data-science`, `design`, `marketing`,
                `finance`).
            limit: Maximum remote jobs to return (1-50). (default 25, 1..50)
        """
        body = {
            "tag": tag,
            "geo": geo,
            "industry": industry,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/jobicy/jobs", json=_drop_none(body))


class Naukri:
    """Naukri Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        experience: Optional[int] = None,
        freshness_days: Optional[Union[Literal[1, 3, 7, 15, 30], int]] = None,
        work_mode: Optional[Union[Literal["office", "remote", "hybrid"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Naukri.com job search, one page of up to 20 jobs.

        One page (up to 20) of Naukri.com jobs.

        Each row carries the `job_id`, title, company (with its AmbitionBox
        rating and review count when Naukri shows them), the location as
        printed plus the list of places, the work mode when Naukri marks the
        job hybrid or remote, the experience range in years, the salary
        (Naukri's label, and the yearly range in INR when the employer
        discloses it), the skill tags, a description snippet, the posted date
        (Naukri's "3 Days Ago" and an exact UTC timestamp) and the job link.
        `total` is Naukri's own match count; `next_page` is set while more
        remain.

        Give `keywords`, a `location`, or both. An empty page (no matches, or a page past the
        last one) is not billed. A refusal from every exit or a spent time budget is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page, a page past the last one and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/naukri-jobs

        Args:
            keywords: Skills, designations or companies, as typed into Naukri's search box.
            location: City or area, e.g. `bangalore`, `pune`, `delhi ncr`; several cities comma-separated.
            experience: Years of experience: only jobs whose range includes it (Naukri's experience filter).
            freshness_days: Only jobs posted within the last N days.
            work_mode: Only office, remote or hybrid jobs.
            page: Result page, 20 jobs each. A page past the last match is an empty page and is not
                charged. (default 1, 1..150)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "experience": experience,
            "freshness_days": freshness_days,
            "work_mode": work_mode,
            "page": page,
        }
        return self._client.request("POST", "/v1/naukri/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        job_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Naukri.com job posting by id or link.

        One Naukri.com posting in full, by `job_id` or its naukri.com link.

        Everything a search row carries, plus the full description (plain text and sanitized
        HTML), Naukri's highlights, role, role category, department, industry, employment type,
        education asked (UG, PG, doctorate), key skills (the employer's preferred ones first,
        also listed alone in `preferred_skills`), vacancies, applicant and view counts, walk-in
        and consultancy flags, and the company block (name, about text, address, website, logo,
        AmbitionBox rating and reviews, Naukri company page). Recruiter contact details are not
        returned.

        An unknown or expired job is a 404 and is not billed. A refusal from every exit or a
        spent time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naukri-job

        Args:
            job_id: Naukri's numeric job id (`job_id` in a search row).
            url: A naukri.com job link instead of `job_id`.
        """
        body = {
            "job_id": job_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/naukri/job", json=_drop_none(body))


class Naukrigulf:
    """Naukrigulf Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        experience: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaukriGulfJobsResponse]":
        """Search Middle East / Gulf jobs (UAE, Saudi Arabia, Qatar, Kuwait) on Naukrigulf.

        Search Naukrigulf jobs by keyword, Gulf city/country, and experience years.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naukrigulf-jobs

        Args:
            keywords: Job role or skill keywords (e.g. `python`, `finance manager`, `civil engineer`).
            location: Gulf city or country (e.g. `dubai`, `riyadh`, `abu dhabi`, `doha`, `uae`, `saudi
                arabia`).
            experience: Optional years of experience filter (0-40).
            offset: Zero-based pagination offset. (default 0, 0..20000)
            limit: Jobs per page (1-50). (default 25, 1..50)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "experience": experience,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/naukrigulf/jobs", json=_drop_none(body))


class Reed:
    """Reed UK Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: str,
        location: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
        salary_from: Optional[int] = None,
        salary_to: Optional[int] = None,
        remote: Optional[bool] = None,
    ) -> "ApiResponse[t.ReedJobsResponse]":
        """Search UK job listings with salaries on Reed.co.uk.

        Search UK job listings on Reed.co.uk by keyword, location, salary range, and remote
        filter.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reed-jobs

        Args:
            query: Job title, skill, or keyword to search on Reed.co.uk (e.g. 'python', 'accountant',
                'nurse').
            location: Optional UK city, county, or postcode (e.g. 'london', 'manchester', 'edinburgh').
            page: Result page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return per page (1-50). (default 25, 1..50)
            salary_from: Optional minimum annual salary in GBP.
            salary_to: Optional maximum annual salary in GBP.
            remote: When true, filter for work-from-home / remote UK roles. (default false)
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
            "limit": limit,
            "salary_from": salary_from,
            "salary_to": salary_to,
            "remote": remote,
        }
        return self._client.request("POST", "/v1/reed/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        job_id_or_url: str,
    ) -> "ApiResponse[t.ReedJobResponse]":
        """Fetch full UK job details from Reed.co.uk by job ID or URL.

        Fetch complete job description, employer, salary, contract type, and location from
        Reed.co.uk.

        Credits: 2 per job detail lookup (missing jobs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reed-job

        Args:
            job_id_or_url: Numeric Reed job ID (e.g. '57612163') or full reed.co.uk job URL.
        """
        body = {
            "job_id_or_url": job_id_or_url,
        }
        return self._client.request("POST", "/v1/reed/job", json=_drop_none(body))


class Remoteok:
    """RemoteOK Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        tag: Optional[str] = None,
        company: Optional[str] = None,
        min_salary: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.RemoteOkJobsResponse]":
        """Search remote tech and startup jobs with USD salaries and tags on RemoteOK.

        Search live remote tech jobs from RemoteOK by keyword, skill tag, company, and minimum
        salary.

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/remoteok-jobs

        Args:
            query: Optional job title, skill, or company keyword.
            tag: Optional RemoteOK skill tag (e.g. 'python', 'devops', 'react', 'ai', 'design').
            company: Optional company name substring filter.
            min_salary: Optional minimum USD annual salary filter.
            limit: Maximum jobs to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "tag": tag,
            "company": company,
            "min_salary": min_salary,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/remoteok/jobs", json=_drop_none(body))


class Remotive:
    """Remotive Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        company_name: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public remote tech, product, and marketing jobs on Remotive.

        Search remote job listings on Remotive by keyword, category, and company name.

        Credits: 2 per call of up to 100 jobs (no jobs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/remotive-jobs

        Args:
            query: Optional job title or skill keyword (e.g. 'python', 'react', 'product manager').
            category: Optional Remotive category slug (e.g. 'software-dev', 'product', 'marketing', 'data').
            company_name: Optional company name filter.
            limit: Maximum jobs to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "company_name": company_name,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/remotive/jobs", json=_drop_none(body))


class Seek:
    """SEEK Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        where: Optional[str] = None,
        site: Optional[Union[Literal["au", "nz"], str]] = None,
        classification: Optional[str] = None,
        work_type: Optional[Union[Literal["full_time", "part_time", "contract", "casual"], str]] = None,
        salary_min: Optional[int] = None,
        salary_max: Optional[int] = None,
        salary_type: Optional[Union[Literal["annual", "hourly"], str]] = None,
        date_range: Optional[int] = None,
        sort_mode: Optional[Union[Literal["KeywordRelevance", "ListedDate"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search SEEK Australia and New Zealand job listings.

        Search SEEK job listings in Australia (``site="au"``) or New Zealand (``site="nz"``).

        Returns up to 100 structured job listings per page with title, company, location, salary
        label, work types, classification, teaser, bullet points, listing date, and job URL.
        Empty pages are not billed.

        Credits: 2 per page of up to 100 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seek-jobs

        Args:
            keywords: Job title, skills, or keywords to search for.
            where: City, suburb, or region (e.g. 'Sydney', 'Melbourne', 'Auckland').
            site: SEEK country site: 'au' (seek.com.au) or 'nz' (seek.co.nz). (default 'au')
            classification: Optional SEEK classification ID (e.g. '6281' for Information & Communication
                Technology).
            work_type: Employment type filter.
            salary_min: Minimum salary in AUD/NZD.
            salary_max: Maximum salary in AUD/NZD.
            salary_type: Salary period when salary_min or salary_max is set. (default 'annual')
            date_range: Only jobs listed within the last N days (e.g. 1, 3, 7, 14, 31).
            sort_mode: Result order: relevance or newest first. (default 'KeywordRelevance')
            page: Result page (1-based). (default 1, 1..100)
            page_size: Jobs per page (1-100). (default 22, 1..100)
        """
        body = {
            "keywords": keywords,
            "where": where,
            "site": site,
            "classification": classification,
            "work_type": work_type,
            "salary_min": salary_min,
            "salary_max": salary_max,
            "salary_type": salary_type,
            "date_range": date_range,
            "sort_mode": sort_mode,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/seek/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        job_id: str,
        site: Optional[Union[Literal["au", "nz"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one SEEK job posting with full description and company profile.

        Fetch full SEEK job description (HTML and text), salary label, work types, and company
        profile.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seek-job

        Args:
            job_id: Numeric SEEK job ID (e.g. '95908577') or full SEEK job URL.
            site: SEEK country site when passing a bare job ID (auto-detected from URLs). (default 'au')
        """
        body = {
            "job_id": job_id,
            "site": site,
        }
        return self._client.request("POST", "/v1/seek/job", json=_drop_none(body))


class Stepstone:
    """StepStone Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        country: Optional[Union[Literal["de", "at", "be", "nl"], str]] = None,
        radius: Optional[int] = None,
        date_posted: Optional[Union[Literal["24h", "3d", "7d"], str]] = None,
        remote: Optional[Union[Literal["full", "partial"], str]] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """StepStone job search, one page of up to 25 jobs.

        One page (up to 25) of StepStone jobs for keywords and a location.

        Each row carries StepStone's numeric `job_id` (feed it to
        `POST /v1/stepstone/job`), the title, company, location, posting
        and expiry times, the posting link, StepStone's short snippet, the
        salary when one is shown (`estimated: true` marks StepStone's own
        estimate rather than the employer's figure), `home_office`,
        `easy_apply` and StepStone's labels. `match_type` is `main` for a
        job that matched the search and `regional`, `semantic` or
        `recommended` for the broader suggestions StepStone adds to a
        short result list. `total_results` is StepStone's own count; page
        with `page`.

        `country` picks stepstone.de (default), .at, .be or .nl. `radius`
        (km around `location`), `date_posted`, `remote` and `sort` are
        StepStone's own filters. An empty page, including one past the
        last page, is not billed. A refusal or a spent time budget is 503
        with `Retry-After` and is not billed.

        Credits: 2 per page (an empty page, a page past the last one and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/stepstone-jobs

        Args:
            keywords: Job title, skill or company, as typed into StepStone's search.
            location: City, region or postcode (StepStone's "where").
            country: StepStone site: `de` stepstone.de, `at` stepstone.at, `be` stepstone.be, `nl`
                stepstone.nl. (default 'de')
            radius: Search radius around `location` in km (StepStone's default is 30; 100 is the largest it
                accepts). Ignored without `location`.
            date_posted: Only jobs posted within the last 24 hours, 3 days or 7 days.
            remote: Home office: `full` = home office only, `partial` = partly home office.
            sort: StepStone's relevance order, or newest first (`date`). (default 'relevance')
            page: Result page, 25 jobs each. (default 1, 1..100)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "country": country,
            "radius": radius,
            "date_posted": date_posted,
            "remote": remote,
            "sort": sort,
            "page": page,
        }
        return self._client.request("POST", "/v1/stepstone/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        job_id: Optional[str] = None,
        url: Optional[str] = None,
        country: Optional[Union[Literal["de", "at", "be", "nl"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StepStone job posting by id or link.

        One StepStone posting in full, by `job_id` or its link.

        The full description as text and HTML, and split into StepStone's
        own sections where the employer used them (`introduction`, `tasks`,
        `requirements`, `benefits`, `contact`); the schema.org
        `employment_type` (`FULL_TIME`, `PART_TIME`, ...) plus StepStone's
        contract and work type in the site's language; the salary (shown or
        StepStone's estimate, flagged `estimated`); the company with its
        sectors and size; posting and expiry times; and the apply link.

        `apply_url` is the StepStone posting: StepStone runs the apply step
        itself (`easy_apply: true` is its short form), and the employer's
        own application link is not on the public page. `online: false`
        marks a posting StepStone still shows after it went offline. A
        posting StepStone no longer serves, or an unknown id, is a 404 and
        is not billed. A refusal or a spent
        time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 (an unknown or offline posting and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stepstone-job

        Args:
            job_id: StepStone's numeric listing id: `job_id` of a row from `POST /v1/stepstone/jobs`.
            url: A StepStone posting link instead of `job_id` (`…--<id>-inline.html` on
                stepstone.de/.at/.be/.nl); its site sets the country.
            country: StepStone site of `job_id` (default `de`). With `url` it must match the link's site, or
                be left out.
        """
        body = {
            "job_id": job_id,
            "url": url,
            "country": country,
        }
        return self._client.request("POST", "/v1/stepstone/job", json=_drop_none(body))


class Upwork:
    """Upwork Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        url: Optional[str] = None,
        sort: Optional[Union[Literal["recency", "relevance"], str]] = None,
        page: Optional[int] = None,
        job_types: Optional[List[Union[Literal["fixed", "hourly"], str]]] = None,
        experience_levels: Optional[List[Union[Literal["entry", "intermediate", "expert"], str]]] = None,
        min_fixed_budget: Optional[float] = None,
        max_age_days: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Upwork job search, one page of up to 10 jobs.

        One page (up to 10) of Upwork jobs.

        Upwork's own signed-out search page (`/nx/search/jobs/`). Each row carries the job `ciphertext` (its public id) and
        `job_id`, the title with Upwork's match highlighting removed, the
        full description, the payment type (`fixed`/`hourly`) with the
        fixed budget or hourly range, the contractor tier, duration and
        engagement, the skill list, the publish time, and the client
        block Upwork prints on search (country — often null there —
        payment-verified flag, total spent, reviews, feedback). `total`
        is Upwork's own result count; page with `page`.

        Give `query` or an Upwork search `url` (its filters take
        priority). A one-value `job_types`/`experience_levels` rides
        Upwork's own URL filters (verified); several values,
        `min_fixed_budget` and `max_age_days` filter the fetched page
        instead, so a filtered page can return fewer than 10 rows. An
        empty page is not billed. A block or a spent time budget is 503
        with `Retry-After` and is not billed.

        Credits: 2 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/upwork-jobs

        Args:
            query: Job keywords, as typed into Upwork search.
            url: An Upwork jobs search URL instead of `query` (`upwork.com/nx/search/jobs/?…`); its own
                filters take priority.
            sort: Upwork's sort: newest first (`recency`) or Upwork's relevance order. (default 'recency')
            page: Result page, 10 jobs each (Upwork's `page`). (default 1, 1..100)
            job_types: Payment type. One value rides Upwork's `t` filter; both values filter the fetched page.
            experience_levels: Contractor tier. One value rides Upwork's `contractor_tier` filter; several filter the
                fetched page.
            min_fixed_budget: Only fixed-price jobs with a budget of at least this many USD. Filters the fetched page.
            max_age_days: Only jobs published within the last N days. Filters the fetched page.
        """
        body = {
            "query": query,
            "url": url,
            "sort": sort,
            "page": page,
            "job_types": job_types,
            "experience_levels": experience_levels,
            "min_fixed_budget": min_fixed_budget,
            "max_age_days": max_age_days,
        }
        return self._client.request("POST", "/v1/upwork/jobs", json=_drop_none(body))

    def job(
        self,
        *,
        ciphertext: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Upwork job's detail by ciphertext or link.

        One Upwork job in full, by `ciphertext` or its Upwork link.

        The signed-out job page (`/freelance-jobs/apply/<ciphertext>/`, which Upwork redirects
        to `/freelance-jobs/apply/<slug>_<ciphertext>/`). `/jobs/<ciphertext>` is the logged-in
        app and is accepted only as an id, not fetched. The search row plus category and
        category group, the budget currency, the workload and engagement duration in weeks, the
        contract-to-hire flag, and client activity (applicants, hired, interviews).

        The signed-out job page does not embed the job's skill list (the
        payload's skill objects belong to the similar-jobs rail), so
        `skills` is empty here; search rows carry the skills. A closed or
        unknown job is a 404 and is not billed, as is a private listing
        (Upwork shows those to signed-in users only). A block or a spent
        time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 (an unknown job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/upwork-job

        Args:
            ciphertext: Upwork's job ciphertext: `ciphertext` of a row from `POST /v1/upwork/jobs`.
            url: An Upwork job link instead of `ciphertext`: the signed-out `/freelance-jobs/apply/…~02…`
                page, or `/jobs/~02…`.
        """
        body = {
            "ciphertext": ciphertext,
            "url": url,
        }
        return self._client.request("POST", "/v1/upwork/job", json=_drop_none(body))


class WelcomeToTheJungle:
    """Welcome to the Jungle: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        query: Optional[str] = None,
        country_code: Optional[str] = None,
        contract_type: Optional[str] = None,
        remote: Optional[str] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.WttjJobsResponse]":
        """Search European & US startup/tech jobs on Welcome to the Jungle with salaries and remote policies.

        Search Welcome to the Jungle jobs by keyword, country code, contract type, remote
        policy, and language.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wttj-jobs

        Args:
            query: Job title, skill, or company keyword (e.g. `python`, `product manager`, `data
                engineer`).
            country_code: Optional 2-letter ISO country code (e.g. `FR`, `US`, `GB`, `DE`, `ES`).
            contract_type: Optional contract filter: `full_time`, `part_time`, `internship`, `apprenticeship`,
                `freelance`, `temporary`.
            remote: Optional remote policy filter: `fulltime`, `partial`, `punctual`, `no`.
            language: Index locale: `en`, `fr`, `es`, `cs`, or `sk`. (default 'en')
            page: 1-based page number. (default 1, 1..50)
            limit: Jobs per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "country_code": country_code,
            "contract_type": contract_type,
            "remote": remote,
            "language": language,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/wttj/jobs", json=_drop_none(body))


class Wellfound:
    """Wellfound Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        role: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.WellfoundJobsResponse]":
        """Search startup jobs, salaries, equity and company badges on Wellfound.

        Search public startup job listings on Wellfound by role and optional location.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wellfound-jobs

        Args:
            role: Wellfound role name or slug (e.g. 'software-engineer', 'product-manager', 'data-
                scientist'). (default 'software-engineer')
            location: Optional city or region name/slug (e.g. 'san-francisco', 'new-york', 'london'). Omit for
                remote/global listings.
            page: Result page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return per page (1-100). (default 50, 1..100)
        """
        body = {
            "role": role,
            "location": location,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/wellfound/jobs", json=_drop_none(body))


class Xing:
    """Xing Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def jobs(
        self,
        *,
        keywords: str,
        location: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.XingJobsResponse]":
        """Search DACH jobs (Germany, Austria, Switzerland) with EUR salary estimates on Xing.

        Search German, Austrian, and Swiss job listings on Xing by keyword and city.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/xing-jobs

        Args:
            keywords: Job title, skill, or keyword to search on Xing (e.g. 'python', 'devops', 'product
                manager').
            location: Optional DACH city or region (e.g. 'Berlin', 'München', 'Zürich', 'Wien').
            page: Result page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return per page (1-50). (default 25, 1..50)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/xing/jobs", json=_drop_none(body))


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

        One page of Google Jobs cards.

        This call can take several seconds. Each card carries the title, company, location, the
        upstream publisher (`via`), the relative posting age (Google publishes no absolute dates
        here), the employment type, and the apply links with their sources.

        Credits: 4 (failed requests are free)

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
    """LinkedIn: https://scrapercompany.com/linkedin-jobs-api"""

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

        One page (up to 10) of LinkedIn job cards.

        LinkedIn's public job search, no login. Each card carries the job id,
        title, company (+ its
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

        One LinkedIn posting, by `job_id` or a job link.

        LinkedIn's public posting page, no login. Carries the title, company
        (+ numeric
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
        "No longer accepting applications". `hiring_team` lists the people
        LinkedIn shows under "Direct message the job poster" (name, profile
        link).

        The posting's own public page adds, when LinkedIn serves it: exact
        `posted_at` and `expires_at` timestamps, `workplace_type` ("Remote"
        when the poster marked it remote, otherwise empty), `skills`,
        `education`, `experience_months` and the geocoded place (`country`,
        `region`, `city`, `latitude`, `longitude`). A closed posting's page
        redirects away, so those stay empty; `meta.posting_page` says whether
        they were read. An unknown or deleted id is a 404 and is not billed.
        LinkedIn does not show signed-out visitors the off-site apply URL, so
        none is returned.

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

    async def profile(
        self,
        *,
        linkedin_url: Optional[str] = None,
        handle: Optional[str] = None,
    ) -> "ApiResponse[t.LinkedInProfileResponse]":
        """A LinkedIn member profile.

        One LinkedIn member profile, by profile link or handle.

        Returns the member's name, headline, location, current role and company, follower and
        connection counts, the About text, work experience, education, skills, recent
        activities, people also viewed, projects, publications, honors and awards, volunteering,
        last-updated timestamp and the canonical profile link. A field the profile does not show
        is null or omitted. A profile that cannot be found is a 404 and is not billed.

        Priced by the source that answered: 10 to 20 credits (20 are held).

        Credits: 10 to 20 per page, depending on how the page was answered; `x-credits-charged`
        shows what a call cost (an unknown page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-profile

        Args:
            linkedin_url: The profile link: `linkedin.com/in/<handle>`.
            handle: The `<handle>` part of `linkedin.com/in/<handle>`.
        """
        body = {
            "linkedin_url": linkedin_url,
            "handle": handle,
        }
        return await self._client.request("POST", "/v1/linkedin/profile", json=_drop_none(body))

    async def company(
        self,
        *,
        linkedin_url: Optional[str] = None,
        handle: Optional[str] = None,
    ) -> "ApiResponse[t.LinkedInCompanyResponse]":
        """A LinkedIn company page.

        One LinkedIn company page, by page link or handle.

        Returns the company's name, description, website, industry, follower count, employee
        count and range, headquarters and office locations, specialties, featured employees,
        recent updates, similar and affiliated companies, last-updated timestamp and the
        canonical page link. A field the page does not show is null or omitted. A page that
        cannot be found is a 404 and is not billed.

        Priced by the source that answered: 10 to 20 credits (20 are held).

        Credits: 10 to 20 per page, depending on how the page was answered; `x-credits-charged`
        shows what a call cost (an unknown page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-company

        Args:
            linkedin_url: The company page link: `linkedin.com/company/<handle>` (`/school/` and `/showcase/`
                pages work too).
            handle: The `<handle>` part of `linkedin.com/company/<handle>`.
        """
        body = {
            "linkedin_url": linkedin_url,
            "handle": handle,
        }
        return await self._client.request("POST", "/v1/linkedin/company", json=_drop_none(body))

    async def post(
        self,
        *,
        url: str,
    ) -> "ApiResponse[t.LinkedInPostResponse]":
        """Enrich a public LinkedIn post by URL.

        One public LinkedIn post, by post or feed-update URL.

        Reads a publicly accessible LinkedIn post (`linkedin.com/posts/...` or
        `linkedin.com/feed/update/urn:li:activity:...`) without login. Returns
        the canonical URN and URL, full commentary text, publication timestamp,
        author details (`name`, `headline`, `url`, `profile_picture`, `type`),
        reactions/comments/reposts counts, attached media (`image`, `video`,
        `article`, `document`), hashtags, and visible sample comments when
        present.

        Missing, deleted, or private posts return 404 and are not billed. Invalid or
        non-LinkedIn URLs return 422 and are not billed.

        Credits: 2 per post (a missing, deleted or private post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-post

        Args:
            url: Public LinkedIn post URL (`https://www.linkedin.com/posts/...` or
                `https://www.linkedin.com/feed/update/urn:li:activity:...`).
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/linkedin/post", json=_drop_none(body))

    async def employees(
        self,
        *,
        company_name: Optional[str] = None,
        domain: Optional[str] = None,
        linkedin_url: Optional[str] = None,
        title: Optional[str] = None,
        location: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[t.LinkedInEmployeesResponse]":
        """Find employees at a company on LinkedIn.

        Find public LinkedIn employee profiles for a company.

        Supply at least one of `company_name`, `domain`, or `linkedin_url` (canonical HTTPS
        `linkedin.com/company/<slug>` link), and optionally filter by `title`, `location`,
        `limit` (1-50, default 10), and `page` (1-20, default 1).

        Each returned record carries `name`, `title`, `company`, `location`,
        canonical `linkedin_url` (`https://www.linkedin.com/in/<handle>`),
        `headline`, and `snippet`. Non-profile pages (company, job, post, and
        directory links) are excluded and results are deduplicated by profile
        handle.

        An empty result list (no matching profiles found) is not billed.

        Credits: 2 per page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linkedin-employees

        Args:
            company_name: Company name to search employees for (e.g. `Stripe`). At least one of `company_name`,
                `domain`, or `linkedin_url` is required.
            domain: Company domain (e.g. `stripe.com`). Used to match employees when `company_name` is
                omitted.
            linkedin_url: Canonical HTTPS LinkedIn company page link (`https://www.linkedin.com/company/<slug>`).
            title: Optional job title or role filter (e.g. `Software Engineer`, `Product Manager`).
            location: Optional city, state, or country filter (e.g. `San Francisco`, `Toronto`).
            limit: Maximum number of employees to return per page (1-50, default 10). (default 10, 1..50)
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
        """
        body = {
            "company_name": company_name,
            "domain": domain,
            "linkedin_url": linkedin_url,
            "title": title,
            "location": location,
            "limit": limit,
            "page": page,
        }
        return await self._client.request("POST", "/v1/linkedin/employees", json=_drop_none(body))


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
        """Indeed job search.

        One page (~45) of Indeed job records.

        Each record carries the jobkey, title, company,
        location, salary (verbatim text plus Indeed's extracted min/max and
        period), the relative posting age, the creation date from Indeed's
        epoch, the company's rating, and Indeed's own redirect link.
        Sponsored rows come labelled, not dropped. When the search page cannot
        be read, the same search can come from another source that carries
        fewer fields (for example no verbatim salary text, posting age,
        snippet or sponsored flag). Those fields are then null or false, and
        `meta.fields_unavailable` lists them by name (`salary.text`, `posted`,
        ...) so a null there means "not available", not "none". The key is
        absent when every field could be read.

        Credits: 3 (failed requests are free)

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
        (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Workday, Recruitee, Personio,
        Pinpoint, Teamtailor, Gem, OracleHCM, Phenom) and reads that ATS's public job board. A
        board URL is parsed without fetching anything; a careers page is read (plus at most two
        linked careers pages) to find the board, and a page that names none falls back to the
        board named after the company's domain on Greenhouse or Ashby, taken only when that ATS
        says the board belongs to the same company.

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

        A job-board URL is parsed without any request. Otherwise the careers page is read
        (direct, every redirect DNS-validated) and scanned for embedded or linked boards —
        links, iframes, the Greenhouse embed script, URLs inside the page's JSON state, a
        Recruitee custom domain's own subdomain — following at most two same-site careers links
        when the first page has none. The board seen most often is `company`; other boards the
        page also linked are `candidates`. A page that names no board (or refuses this client)
        falls back to the board named after the company's domain on Greenhouse or Ashby, taken
        only when that ATS says it belongs to the same company (`meta.board_probes` counts those
        probes). Nothing found is a 422 listing the supported ATSs.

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


class AsyncArbeitnow:
    """Arbeitnow Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        remote_only: Optional[bool] = None,
        tag: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search European and remote tech jobs on Arbeitnow.

        Search Arbeitnow European and remote job listings with keyword, location, tag, and
        remote-only filters.

        Credits: 2 per page of up to 100 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/arbeitnow-jobs

        Args:
            query: Optional keyword matched against title, company, and tags.
            location: Optional city or country substring filter (e.g. 'Berlin', 'Munich', 'Remote').
            remote_only: Return only remote-eligible jobs. (default false)
            tag: Optional job tag filter.
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "location": location,
            "remote_only": remote_only,
            "tag": tag,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/arbeitnow/jobs", json=_drop_none(body))


class AsyncBayt:
    """Bayt Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        country: Optional[Union[t.Country14, str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Bayt.com MENA job listings.

        Search Bayt.com jobs across UAE, Saudi Arabia, Qatar, Egypt, Kuwait and 9 more MENA
        countries.

        Credits: 2 per page of up to 30 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bayt-jobs

        Args:
            query: Job title or keywords (e.g. 'python', 'accountant').
            country: Bayt country or 'international' for all MENA markets. (default 'international')
            page: Result page (1-based, up to 30 jobs per page). (default 1, 1..100)
        """
        body = {
            "query": query,
            "country": country,
            "page": page,
        }
        return await self._client.request("POST", "/v1/bayt/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Bayt.com job posting in full.

        Fetch full Bayt.com job description (HTML and plain text), employer, locations, and
        employment type.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bayt-job

        Args:
            url: Full Bayt job URL or relative /en/... path.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/bayt/job", json=_drop_none(body))


class AsyncDice:
    """Dice Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        radius: Optional[int] = None,
        employment_type: Optional[Union[Literal["FULLTIME", "PARTTIME", "CONTRACTS", "THIRD_PARTY"], str]] = None,
        work_from_home: Optional[bool] = None,
        posted_date: Optional[Union[Literal["ONE", "THREE", "SEVEN"], str]] = None,
        employer_type: Optional[str] = None,
        willing_to_sponsor: Optional[bool] = None,
        easy_apply: Optional[bool] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Dice.com US technology job listings.

        Search Dice.com technology jobs with filters for location, remote, employment type, and
        posted date.

        Credits: 2 per page of up to 100 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dice-jobs

        Args:
            query: Keywords, skills, or job title (e.g. 'python', 'machine learning').
            location: US city, state, or ZIP code (e.g. 'New York, NY', 'Austin, TX').
            radius: Search radius in miles around location.
            employment_type: Employment type filter.
            work_from_home: When true, return only remote jobs.
            posted_date: Freshness filter: ONE (today), THREE (last 3 days), or SEVEN (last 7 days).
            employer_type: Optional employer type filter (e.g. 'Direct Hire', 'Recruiter').
            willing_to_sponsor: When true, return only jobs open to work-visa sponsorship.
            easy_apply: When true, return only Easy Apply listings.
            sort: Sort order: 'relevance' or 'date'. (default 'relevance')
            page: Result page (1-based). (default 1, 1..100)
            page_size: Jobs per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "location": location,
            "radius": radius,
            "employment_type": employment_type,
            "work_from_home": work_from_home,
            "posted_date": posted_date,
            "employer_type": employer_type,
            "willing_to_sponsor": willing_to_sponsor,
            "easy_apply": easy_apply,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/dice/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        url: Optional[str] = None,
        job_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Dice.com job posting in full.

        Fetch a single Dice.com job posting with full HTML/text description, salary range, and
        employer info.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dice-job

        Args:
            url: Full Dice job detail URL.
            job_id: Dice job UUID/ID when url is omitted.
        """
        body = {
            "url": url,
            "job_id": job_id,
        }
        return await self._client.request("POST", "/v1/dice/job", json=_drop_none(body))


class AsyncHimalayas:
    """Himalayas Remote Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        seniority: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HimalayasJobsResponse]":
        """Browse and filter 120,000+ remote jobs with salaries and timezone restrictions on Himalayas.

        Fetch remote job listings from Himalayas.app with offset pagination and
        location/seniority filters.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/himalayas-jobs

        Args:
            query: Optional title, company, or category keyword filter applied to the page.
            location: Optional country/region substring filter on location restrictions (e.g. 'United States',
                'Europe').
            seniority: Optional seniority filter (e.g. 'Senior', 'Mid-level', 'Entry-level').
            offset: Zero-based offset for pagination (multiples of 20). (default 0, 0..100000)
            limit: Maximum jobs to return per page (1-20). (default 20, 1..20)
        """
        body = {
            "query": query,
            "location": location,
            "seniority": seniority,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/himalayas/jobs", json=_drop_none(body))


class AsyncHiringCafe:
    """Hiring.Cafe Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: str,
        workplace_type: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.HiringCafeJobsResponse]":
        """Search cross-ATS company career-site jobs with salaries and funding data on Hiring.Cafe.

        Search jobs indexed across 40+ ATS platforms on Hiring.Cafe by keyword and workplace
        type.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/hiring-cafe-jobs

        Args:
            query: Job title, skill, or keyword to search across 40+ ATS platforms (e.g. 'python', 'machine
                learning', 'account executive').
            workplace_type: Optional workplace filter: 'remote', 'hybrid', or 'onsite'.
            limit: Maximum job listings to return (1-100). (default 50, 1..100)
        """
        body = {
            "query": query,
            "workplace_type": workplace_type,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/hiring_cafe/jobs", json=_drop_none(body))


class AsyncJobicy:
    """Jobicy Remote Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        tag: Optional[str] = None,
        geo: Optional[str] = None,
        industry: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.JobicyJobsResponse]":
        """Search remote jobs with annual salaries, regions and industries on Jobicy.

        Search remote jobs on Jobicy by keyword tag, geographic region, and industry.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/jobicy-jobs

        Args:
            tag: Skill or role keyword tag (e.g. `python`, `react`, `devops`, `marketing`).
            geo: Region slug (e.g. `usa`, `europe`, `uk`, `canada`, `apac`, `latam`, `anywhere`).
            industry: Industry slug (e.g. `dev`, `engineering`, `data-science`, `design`, `marketing`,
                `finance`).
            limit: Maximum remote jobs to return (1-50). (default 25, 1..50)
        """
        body = {
            "tag": tag,
            "geo": geo,
            "industry": industry,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/jobicy/jobs", json=_drop_none(body))


class AsyncNaukri:
    """Naukri Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        experience: Optional[int] = None,
        freshness_days: Optional[Union[Literal[1, 3, 7, 15, 30], int]] = None,
        work_mode: Optional[Union[Literal["office", "remote", "hybrid"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Naukri.com job search, one page of up to 20 jobs.

        One page (up to 20) of Naukri.com jobs.

        Each row carries the `job_id`, title, company (with its AmbitionBox
        rating and review count when Naukri shows them), the location as
        printed plus the list of places, the work mode when Naukri marks the
        job hybrid or remote, the experience range in years, the salary
        (Naukri's label, and the yearly range in INR when the employer
        discloses it), the skill tags, a description snippet, the posted date
        (Naukri's "3 Days Ago" and an exact UTC timestamp) and the job link.
        `total` is Naukri's own match count; `next_page` is set while more
        remain.

        Give `keywords`, a `location`, or both. An empty page (no matches, or a page past the
        last one) is not billed. A refusal from every exit or a spent time budget is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page, a page past the last one and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/naukri-jobs

        Args:
            keywords: Skills, designations or companies, as typed into Naukri's search box.
            location: City or area, e.g. `bangalore`, `pune`, `delhi ncr`; several cities comma-separated.
            experience: Years of experience: only jobs whose range includes it (Naukri's experience filter).
            freshness_days: Only jobs posted within the last N days.
            work_mode: Only office, remote or hybrid jobs.
            page: Result page, 20 jobs each. A page past the last match is an empty page and is not
                charged. (default 1, 1..150)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "experience": experience,
            "freshness_days": freshness_days,
            "work_mode": work_mode,
            "page": page,
        }
        return await self._client.request("POST", "/v1/naukri/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        job_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Naukri.com job posting by id or link.

        One Naukri.com posting in full, by `job_id` or its naukri.com link.

        Everything a search row carries, plus the full description (plain text and sanitized
        HTML), Naukri's highlights, role, role category, department, industry, employment type,
        education asked (UG, PG, doctorate), key skills (the employer's preferred ones first,
        also listed alone in `preferred_skills`), vacancies, applicant and view counts, walk-in
        and consultancy flags, and the company block (name, about text, address, website, logo,
        AmbitionBox rating and reviews, Naukri company page). Recruiter contact details are not
        returned.

        An unknown or expired job is a 404 and is not billed. A refusal from every exit or a
        spent time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naukri-job

        Args:
            job_id: Naukri's numeric job id (`job_id` in a search row).
            url: A naukri.com job link instead of `job_id`.
        """
        body = {
            "job_id": job_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/naukri/job", json=_drop_none(body))


class AsyncNaukrigulf:
    """Naukrigulf Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        experience: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NaukriGulfJobsResponse]":
        """Search Middle East / Gulf jobs (UAE, Saudi Arabia, Qatar, Kuwait) on Naukrigulf.

        Search Naukrigulf jobs by keyword, Gulf city/country, and experience years.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/naukrigulf-jobs

        Args:
            keywords: Job role or skill keywords (e.g. `python`, `finance manager`, `civil engineer`).
            location: Gulf city or country (e.g. `dubai`, `riyadh`, `abu dhabi`, `doha`, `uae`, `saudi
                arabia`).
            experience: Optional years of experience filter (0-40).
            offset: Zero-based pagination offset. (default 0, 0..20000)
            limit: Jobs per page (1-50). (default 25, 1..50)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "experience": experience,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/naukrigulf/jobs", json=_drop_none(body))


class AsyncReed:
    """Reed UK Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: str,
        location: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
        salary_from: Optional[int] = None,
        salary_to: Optional[int] = None,
        remote: Optional[bool] = None,
    ) -> "ApiResponse[t.ReedJobsResponse]":
        """Search UK job listings with salaries on Reed.co.uk.

        Search UK job listings on Reed.co.uk by keyword, location, salary range, and remote
        filter.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reed-jobs

        Args:
            query: Job title, skill, or keyword to search on Reed.co.uk (e.g. 'python', 'accountant',
                'nurse').
            location: Optional UK city, county, or postcode (e.g. 'london', 'manchester', 'edinburgh').
            page: Result page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return per page (1-50). (default 25, 1..50)
            salary_from: Optional minimum annual salary in GBP.
            salary_to: Optional maximum annual salary in GBP.
            remote: When true, filter for work-from-home / remote UK roles. (default false)
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
            "limit": limit,
            "salary_from": salary_from,
            "salary_to": salary_to,
            "remote": remote,
        }
        return await self._client.request("POST", "/v1/reed/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        job_id_or_url: str,
    ) -> "ApiResponse[t.ReedJobResponse]":
        """Fetch full UK job details from Reed.co.uk by job ID or URL.

        Fetch complete job description, employer, salary, contract type, and location from
        Reed.co.uk.

        Credits: 2 per job detail lookup (missing jobs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reed-job

        Args:
            job_id_or_url: Numeric Reed job ID (e.g. '57612163') or full reed.co.uk job URL.
        """
        body = {
            "job_id_or_url": job_id_or_url,
        }
        return await self._client.request("POST", "/v1/reed/job", json=_drop_none(body))


class AsyncRemoteok:
    """RemoteOK Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        tag: Optional[str] = None,
        company: Optional[str] = None,
        min_salary: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.RemoteOkJobsResponse]":
        """Search remote tech and startup jobs with USD salaries and tags on RemoteOK.

        Search live remote tech jobs from RemoteOK by keyword, skill tag, company, and minimum
        salary.

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/remoteok-jobs

        Args:
            query: Optional job title, skill, or company keyword.
            tag: Optional RemoteOK skill tag (e.g. 'python', 'devops', 'react', 'ai', 'design').
            company: Optional company name substring filter.
            min_salary: Optional minimum USD annual salary filter.
            limit: Maximum jobs to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "tag": tag,
            "company": company,
            "min_salary": min_salary,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/remoteok/jobs", json=_drop_none(body))


class AsyncRemotive:
    """Remotive Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        company_name: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search public remote tech, product, and marketing jobs on Remotive.

        Search remote job listings on Remotive by keyword, category, and company name.

        Credits: 2 per call of up to 100 jobs (no jobs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/remotive-jobs

        Args:
            query: Optional job title or skill keyword (e.g. 'python', 'react', 'product manager').
            category: Optional Remotive category slug (e.g. 'software-dev', 'product', 'marketing', 'data').
            company_name: Optional company name filter.
            limit: Maximum jobs to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "company_name": company_name,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/remotive/jobs", json=_drop_none(body))


class AsyncSeek:
    """SEEK Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        where: Optional[str] = None,
        site: Optional[Union[Literal["au", "nz"], str]] = None,
        classification: Optional[str] = None,
        work_type: Optional[Union[Literal["full_time", "part_time", "contract", "casual"], str]] = None,
        salary_min: Optional[int] = None,
        salary_max: Optional[int] = None,
        salary_type: Optional[Union[Literal["annual", "hourly"], str]] = None,
        date_range: Optional[int] = None,
        sort_mode: Optional[Union[Literal["KeywordRelevance", "ListedDate"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search SEEK Australia and New Zealand job listings.

        Search SEEK job listings in Australia (``site="au"``) or New Zealand (``site="nz"``).

        Returns up to 100 structured job listings per page with title, company, location, salary
        label, work types, classification, teaser, bullet points, listing date, and job URL.
        Empty pages are not billed.

        Credits: 2 per page of up to 100 jobs (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seek-jobs

        Args:
            keywords: Job title, skills, or keywords to search for.
            where: City, suburb, or region (e.g. 'Sydney', 'Melbourne', 'Auckland').
            site: SEEK country site: 'au' (seek.com.au) or 'nz' (seek.co.nz). (default 'au')
            classification: Optional SEEK classification ID (e.g. '6281' for Information & Communication
                Technology).
            work_type: Employment type filter.
            salary_min: Minimum salary in AUD/NZD.
            salary_max: Maximum salary in AUD/NZD.
            salary_type: Salary period when salary_min or salary_max is set. (default 'annual')
            date_range: Only jobs listed within the last N days (e.g. 1, 3, 7, 14, 31).
            sort_mode: Result order: relevance or newest first. (default 'KeywordRelevance')
            page: Result page (1-based). (default 1, 1..100)
            page_size: Jobs per page (1-100). (default 22, 1..100)
        """
        body = {
            "keywords": keywords,
            "where": where,
            "site": site,
            "classification": classification,
            "work_type": work_type,
            "salary_min": salary_min,
            "salary_max": salary_max,
            "salary_type": salary_type,
            "date_range": date_range,
            "sort_mode": sort_mode,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/seek/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        job_id: str,
        site: Optional[Union[Literal["au", "nz"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one SEEK job posting with full description and company profile.

        Fetch full SEEK job description (HTML and text), salary label, work types, and company
        profile.

        Credits: 2 (an unknown or expired job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/seek-job

        Args:
            job_id: Numeric SEEK job ID (e.g. '95908577') or full SEEK job URL.
            site: SEEK country site when passing a bare job ID (auto-detected from URLs). (default 'au')
        """
        body = {
            "job_id": job_id,
            "site": site,
        }
        return await self._client.request("POST", "/v1/seek/job", json=_drop_none(body))


class AsyncStepstone:
    """StepStone Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        keywords: Optional[str] = None,
        location: Optional[str] = None,
        country: Optional[Union[Literal["de", "at", "be", "nl"], str]] = None,
        radius: Optional[int] = None,
        date_posted: Optional[Union[Literal["24h", "3d", "7d"], str]] = None,
        remote: Optional[Union[Literal["full", "partial"], str]] = None,
        sort: Optional[Union[Literal["relevance", "date"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """StepStone job search, one page of up to 25 jobs.

        One page (up to 25) of StepStone jobs for keywords and a location.

        Each row carries StepStone's numeric `job_id` (feed it to
        `POST /v1/stepstone/job`), the title, company, location, posting
        and expiry times, the posting link, StepStone's short snippet, the
        salary when one is shown (`estimated: true` marks StepStone's own
        estimate rather than the employer's figure), `home_office`,
        `easy_apply` and StepStone's labels. `match_type` is `main` for a
        job that matched the search and `regional`, `semantic` or
        `recommended` for the broader suggestions StepStone adds to a
        short result list. `total_results` is StepStone's own count; page
        with `page`.

        `country` picks stepstone.de (default), .at, .be or .nl. `radius`
        (km around `location`), `date_posted`, `remote` and `sort` are
        StepStone's own filters. An empty page, including one past the
        last page, is not billed. A refusal or a spent time budget is 503
        with `Retry-After` and is not billed.

        Credits: 2 per page (an empty page, a page past the last one and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/stepstone-jobs

        Args:
            keywords: Job title, skill or company, as typed into StepStone's search.
            location: City, region or postcode (StepStone's "where").
            country: StepStone site: `de` stepstone.de, `at` stepstone.at, `be` stepstone.be, `nl`
                stepstone.nl. (default 'de')
            radius: Search radius around `location` in km (StepStone's default is 30; 100 is the largest it
                accepts). Ignored without `location`.
            date_posted: Only jobs posted within the last 24 hours, 3 days or 7 days.
            remote: Home office: `full` = home office only, `partial` = partly home office.
            sort: StepStone's relevance order, or newest first (`date`). (default 'relevance')
            page: Result page, 25 jobs each. (default 1, 1..100)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "country": country,
            "radius": radius,
            "date_posted": date_posted,
            "remote": remote,
            "sort": sort,
            "page": page,
        }
        return await self._client.request("POST", "/v1/stepstone/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        job_id: Optional[str] = None,
        url: Optional[str] = None,
        country: Optional[Union[Literal["de", "at", "be", "nl"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One StepStone job posting by id or link.

        One StepStone posting in full, by `job_id` or its link.

        The full description as text and HTML, and split into StepStone's
        own sections where the employer used them (`introduction`, `tasks`,
        `requirements`, `benefits`, `contact`); the schema.org
        `employment_type` (`FULL_TIME`, `PART_TIME`, ...) plus StepStone's
        contract and work type in the site's language; the salary (shown or
        StepStone's estimate, flagged `estimated`); the company with its
        sectors and size; posting and expiry times; and the apply link.

        `apply_url` is the StepStone posting: StepStone runs the apply step
        itself (`easy_apply: true` is its short form), and the employer's
        own application link is not on the public page. `online: false`
        marks a posting StepStone still shows after it went offline. A
        posting StepStone no longer serves, or an unknown id, is a 404 and
        is not billed. A refusal or a spent
        time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 (an unknown or offline posting and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stepstone-job

        Args:
            job_id: StepStone's numeric listing id: `job_id` of a row from `POST /v1/stepstone/jobs`.
            url: A StepStone posting link instead of `job_id` (`…--<id>-inline.html` on
                stepstone.de/.at/.be/.nl); its site sets the country.
            country: StepStone site of `job_id` (default `de`). With `url` it must match the link's site, or
                be left out.
        """
        body = {
            "job_id": job_id,
            "url": url,
            "country": country,
        }
        return await self._client.request("POST", "/v1/stepstone/job", json=_drop_none(body))


class AsyncUpwork:
    """Upwork Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        url: Optional[str] = None,
        sort: Optional[Union[Literal["recency", "relevance"], str]] = None,
        page: Optional[int] = None,
        job_types: Optional[List[Union[Literal["fixed", "hourly"], str]]] = None,
        experience_levels: Optional[List[Union[Literal["entry", "intermediate", "expert"], str]]] = None,
        min_fixed_budget: Optional[float] = None,
        max_age_days: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Upwork job search, one page of up to 10 jobs.

        One page (up to 10) of Upwork jobs.

        Upwork's own signed-out search page (`/nx/search/jobs/`). Each row carries the job `ciphertext` (its public id) and
        `job_id`, the title with Upwork's match highlighting removed, the
        full description, the payment type (`fixed`/`hourly`) with the
        fixed budget or hourly range, the contractor tier, duration and
        engagement, the skill list, the publish time, and the client
        block Upwork prints on search (country — often null there —
        payment-verified flag, total spent, reviews, feedback). `total`
        is Upwork's own result count; page with `page`.

        Give `query` or an Upwork search `url` (its filters take
        priority). A one-value `job_types`/`experience_levels` rides
        Upwork's own URL filters (verified); several values,
        `min_fixed_budget` and `max_age_days` filter the fetched page
        instead, so a filtered page can return fewer than 10 rows. An
        empty page is not billed. A block or a spent time budget is 503
        with `Retry-After` and is not billed.

        Credits: 2 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/upwork-jobs

        Args:
            query: Job keywords, as typed into Upwork search.
            url: An Upwork jobs search URL instead of `query` (`upwork.com/nx/search/jobs/?…`); its own
                filters take priority.
            sort: Upwork's sort: newest first (`recency`) or Upwork's relevance order. (default 'recency')
            page: Result page, 10 jobs each (Upwork's `page`). (default 1, 1..100)
            job_types: Payment type. One value rides Upwork's `t` filter; both values filter the fetched page.
            experience_levels: Contractor tier. One value rides Upwork's `contractor_tier` filter; several filter the
                fetched page.
            min_fixed_budget: Only fixed-price jobs with a budget of at least this many USD. Filters the fetched page.
            max_age_days: Only jobs published within the last N days. Filters the fetched page.
        """
        body = {
            "query": query,
            "url": url,
            "sort": sort,
            "page": page,
            "job_types": job_types,
            "experience_levels": experience_levels,
            "min_fixed_budget": min_fixed_budget,
            "max_age_days": max_age_days,
        }
        return await self._client.request("POST", "/v1/upwork/jobs", json=_drop_none(body))

    async def job(
        self,
        *,
        ciphertext: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Upwork job's detail by ciphertext or link.

        One Upwork job in full, by `ciphertext` or its Upwork link.

        The signed-out job page (`/freelance-jobs/apply/<ciphertext>/`, which Upwork redirects
        to `/freelance-jobs/apply/<slug>_<ciphertext>/`). `/jobs/<ciphertext>` is the logged-in
        app and is accepted only as an id, not fetched. The search row plus category and
        category group, the budget currency, the workload and engagement duration in weeks, the
        contract-to-hire flag, and client activity (applicants, hired, interviews).

        The signed-out job page does not embed the job's skill list (the
        payload's skill objects belong to the similar-jobs rail), so
        `skills` is empty here; search rows carry the skills. A closed or
        unknown job is a 404 and is not billed, as is a private listing
        (Upwork shows those to signed-in users only). A block or a spent
        time budget is 503 with `Retry-After` and is not billed.

        Credits: 2 (an unknown job and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/upwork-job

        Args:
            ciphertext: Upwork's job ciphertext: `ciphertext` of a row from `POST /v1/upwork/jobs`.
            url: An Upwork job link instead of `ciphertext`: the signed-out `/freelance-jobs/apply/…~02…`
                page, or `/jobs/~02…`.
        """
        body = {
            "ciphertext": ciphertext,
            "url": url,
        }
        return await self._client.request("POST", "/v1/upwork/job", json=_drop_none(body))


class AsyncWelcomeToTheJungle:
    """Welcome to the Jungle: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        query: Optional[str] = None,
        country_code: Optional[str] = None,
        contract_type: Optional[str] = None,
        remote: Optional[str] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.WttjJobsResponse]":
        """Search European & US startup/tech jobs on Welcome to the Jungle with salaries and remote policies.

        Search Welcome to the Jungle jobs by keyword, country code, contract type, remote
        policy, and language.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wttj-jobs

        Args:
            query: Job title, skill, or company keyword (e.g. `python`, `product manager`, `data
                engineer`).
            country_code: Optional 2-letter ISO country code (e.g. `FR`, `US`, `GB`, `DE`, `ES`).
            contract_type: Optional contract filter: `full_time`, `part_time`, `internship`, `apprenticeship`,
                `freelance`, `temporary`.
            remote: Optional remote policy filter: `fulltime`, `partial`, `punctual`, `no`.
            language: Index locale: `en`, `fr`, `es`, `cs`, or `sk`. (default 'en')
            page: 1-based page number. (default 1, 1..50)
            limit: Jobs per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "country_code": country_code,
            "contract_type": contract_type,
            "remote": remote,
            "language": language,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/wttj/jobs", json=_drop_none(body))


class AsyncWellfound:
    """Wellfound Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        role: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.WellfoundJobsResponse]":
        """Search startup jobs, salaries, equity and company badges on Wellfound.

        Search public startup job listings on Wellfound by role and optional location.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/wellfound-jobs

        Args:
            role: Wellfound role name or slug (e.g. 'software-engineer', 'product-manager', 'data-
                scientist'). (default 'software-engineer')
            location: Optional city or region name/slug (e.g. 'san-francisco', 'new-york', 'london'). Omit for
                remote/global listings.
            page: Result page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return per page (1-100). (default 50, 1..100)
        """
        body = {
            "role": role,
            "location": location,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/wellfound/jobs", json=_drop_none(body))


class AsyncXing:
    """Xing Jobs: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def jobs(
        self,
        *,
        keywords: str,
        location: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.XingJobsResponse]":
        """Search DACH jobs (Germany, Austria, Switzerland) with EUR salary estimates on Xing.

        Search German, Austrian, and Swiss job listings on Xing by keyword and city.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/xing-jobs

        Args:
            keywords: Job title, skill, or keyword to search on Xing (e.g. 'python', 'devops', 'product
                manager').
            location: Optional DACH city or region (e.g. 'Berlin', 'München', 'Zürich', 'Wien').
            page: Result page number (1-50). (default 1, 1..50)
            limit: Maximum jobs to return per page (1-50). (default 25, 1..50)
        """
        body = {
            "keywords": keywords,
            "location": location,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/xing/jobs", json=_drop_none(body))
