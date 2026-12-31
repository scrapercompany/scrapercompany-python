"""Company registries, B2B intel and government resource classes.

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


class Bbb:
    """BBB: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        location: Optional[str] = None,
        accredited_only: Optional[bool] = None,
        min_rating: Optional[Union[t.MinRating, str]] = None,
        sort: Optional[Union[Literal["Relevance", "Distance", "Rating", "AToZ", "ZToA"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Better Business Bureau (BBB) business directory.

        Search BBB businesses in the US and Canada with ratings, accreditation, phones, and
        categories.

        Credits: 2 per page of up to 50 businesses (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bbb-search

        Args:
            query: Business name, service, or category (e.g. 'plumber', 'roofing').
            location: US or Canadian city, state/province, or postal code (e.g. 'Austin, TX').
            accredited_only: When true, return only BBB Accredited businesses. (default false)
            min_rating: Filter by BBB letter grade.
            sort: Result sort order. (default 'Relevance')
            page: Result page (1-based). (default 1, 1..50)
            page_size: Businesses per page (1-50). (default 15, 1..50)
        """
        body = {
            "query": query,
            "location": location,
            "accredited_only": accredited_only,
            "min_rating": min_rating,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/bbb/search", json=_drop_none(body))

    def business(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full BBB business profile with principals, website, rating, and complaint counts.

        Fetch a complete BBB business profile from its BBB profile URL or path.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bbb-business

        Args:
            url: BBB business profile URL or relative path (e.g. '/us/tx/austin/profile/...').
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/bbb/business", json=_drop_none(body))

    def reviews(
        self,
        *,
        url: Optional[str] = None,
        business_id: Optional[str] = None,
        bbb_id: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read paginated customer reviews for a BBB business.

        Fetch paginated customer reviews and business responses for a BBB business.

        Credits: 2 per page of up to 50 reviews (an empty page, an unknown profile and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/bbb-reviews

        Args:
            url: BBB business profile URL (business_id and bbb_id are extracted automatically).
            business_id: BBB businessId when url is omitted.
            bbb_id: Local BBB bureau ID (bbbId) when url is omitted.
            page: Review page (1-based). (default 1, 1..100)
            page_size: Reviews per page (1-50). (default 10, 1..50)
        """
        body = {
            "url": url,
            "business_id": business_id,
            "bbb_id": bbb_id,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/bbb/reviews", json=_drop_none(body))


class BrazilCnpj:
    """Brazil CNPJ: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def lookup(
        self,
        *,
        cnpj: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Lookup a Brazilian company by 14-digit CNPJ (Receita Federal).

        Look up a Brazilian company by 14-digit CNPJ in Receita Federal, returning status, CNAE
        activity, address, and partners.

        Credits: 2 per company (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/brazil-cnpj-lookup

        Args:
            cnpj: 14-digit Brazilian CNPJ (digits or formatted).
        """
        body = {
            "cnpj": cnpj,
        }
        return self._client.request("POST", "/v1/brazil_cnpj/lookup", json=_drop_none(body))


class BusinessesForSale:
    """Businesses for sale: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def empireflippers_listings(
        self,
        *,
        status: Optional[Union[Literal["for_sale", "sold", "pending_sold"], str]] = None,
        monetization: Optional[str] = None,
        niche: Optional[str] = None,
        query: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
        include_monthly: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Empire Flippers: online businesses for sale or sold.

        One page of Empire Flippers listings, newest first: asking price, monthly and annual
        revenue and net profit, profit margin, the multiple (monthly and annual, on SDE or net
        profit), business model, niche, platforms, MRR and churn for SaaS, age, the seller's
        summary, risks, opportunities, reason for sale, and a link. `sold` lists businesses
        already sold, with the asking price and multiple they were listed at (the sale price is
        not published).

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/empireflippers-listings

        Args:
            status: `for_sale`, `sold` (comparables: asking price and multiple at sale) or `pending_sold`.
                (default 'for_sale')
            monetization: One business model as the marketplace names it: `SaaS`, `eCommerce`, `Amazon FBA`,
                `Subscription`, `Application`, `Display Advertising`, `Affiliate`, `Service`, `Agency`,
                `Newsletter`, `Digital Product`.
            niche: One niche: `Business`, `Technology`, `Health & Fitness`, `Home`.
            query: Words in the title or summary.
            min_price: Lowest asking price in USD.
            max_price: Highest asking price in USD.
            page: Page number. (default 1, 1..200)
            limit: Listings per page. (default 50, 1..200)
            include_monthly: Add each listing's monthly revenue, expenses and profit. (default false)
        """
        body = {
            "status": status,
            "monetization": monetization,
            "niche": niche,
            "query": query,
            "min_price": min_price,
            "max_price": max_price,
            "page": page,
            "limit": limit,
            "include_monthly": include_monthly,
        }
        return self._client.request(
            "POST",
            "/v1/businesses_for_sale/empireflippers",
            json=_drop_none(body),
        )


class CaliforniaBar:
    """California State Bar: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search California State Bar licensed attorneys.

        Search California State Bar attorneys by name or Bar number with license status, city,
        and admission date.

        Credits: 2 per call of up to 100 attorneys (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/california-bar-search

        Args:
            query: Attorney name or California Bar number (e.g. 'Smith', '230000').
            limit: Maximum attorneys to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/california_bar/search", json=_drop_none(body))

    def attorney(
        self,
        *,
        bar_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full California State Bar attorney profile with email and history.

        Fetch complete California State Bar profile: status, email, address, phone, law school,
        and status/disciplinary history.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/california-bar-attorney

        Args:
            bar_number: California State Bar number (e.g. '230000').
        """
        body = {
            "bar_number": bar_number,
        }
        return self._client.request("POST", "/v1/california_bar/attorney", json=_drop_none(body))


class Capterra:
    """Capterra: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Capterra product search.

        Software products matching a name, as Capterra's search lists them.

        Each row carries the `product_id` that `POST /v1/capterra/reviews` takes, the name,
        Capterra's average rating and review count, the short description, logo and links. No
        match is an empty list and is not charged.

        Credits: 2 (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/capterra-search

        Args:
            query: Product or company name, as you would type it into Capterra's search box.
            limit: Most products to return. (default 10, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/capterra/search", json=_drop_none(body))

    def reviews(
        self,
        *,
        product: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Capterra product reviews, 25 a page.

        One page (25) of a product's reviews, newest first, with its ratings.

        The product block carries the overall rating, the review count and the
        ease-of-use, features, customer-support and value-for-money averages.
        Each review carries its overall and detailed ratings (likelihood to
        recommend is 0-10), title, text, pros, cons, reviewer (name, job
        title, industry, company size, time used), incentive and channel, and
        the products considered or switched from. `source` says where the
        review was written: Capterra's page also shows reviews written on G2,
        and labels them. `summary_only` reviews carry a one-paragraph
        `summary` instead of title, pros and cons. An unknown product is a 404
        and a page past the last one is empty; neither is charged.

        Credits: 2 per page of 25 (an unknown product, a page past the last one and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/capterra-reviews

        Args:
            product: The product's Capterra id (`product_id` from `POST /v1/capterra/search`, the number in
                `capterra.com/p/<id>/<name>/`) or its Capterra link.
            page: Review page, 25 reviews each. (default 1, 1..1000)
        """
        body = {
            "product": product,
            "page": page,
        }
        return self._client.request("POST", "/v1/capterra/reviews", json=_drop_none(body))


class Cfpb:
    """CFPB Consumer Complaints: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        company: Optional[str] = None,
        product: Optional[str] = None,
        state: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        has_narrative: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US CFPB consumer complaints against banks, lenders, and fintechs.

        Search US CFPB consumer financial complaints by keyword, company, product, state, and
        date range.

        Credits: 2 per page of up to 100 complaints (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cfpb-search

        Args:
            query: Free-text search term across complaint narratives and metadata.
            company: Exact or partial financial company name (e.g. 'WELLS FARGO & COMPANY', 'EQUIFAX, INC.').
            product: Optional CFPB product category (e.g. 'Credit card', 'Mortgage', 'Checking or savings
                account').
            state: Optional 2-letter US state code (e.g. 'CA', 'NY', 'TX').
            date_from: Optional earliest date received (YYYY-MM-DD).
            date_to: Optional latest date received (YYYY-MM-DD).
            has_narrative: Only return complaints with published consumer narratives. (default false)
            limit: Complaints per page (1-100). (default 20, 1..100)
            offset: Pagination offset (0-9900). (default 0, 0..9900)
        """
        body = {
            "query": query,
            "company": company,
            "product": product,
            "state": state,
            "date_from": date_from,
            "date_to": date_to,
            "has_narrative": has_narrative,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/cfpb/search", json=_drop_none(body))

    def complaint(
        self,
        *,
        complaint_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a single US CFPB consumer complaint record by ID.

        Fetch complete CFPB complaint details including product, issue, consumer narrative, and
        company response.

        Credits: 2 (an unknown complaint and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cfpb-complaint

        Args:
            complaint_id: Numeric CFPB complaint ID (e.g. '9995967') or detail URL.
        """
        body = {
            "complaint_id": complaint_id,
        }
        return self._client.request("POST", "/v1/cfpb/complaint", json=_drop_none(body))


class Clutch:
    """Clutch: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def directory(
        self,
        *,
        category: Optional[str] = None,
        url: Optional[str] = None,
        page: Optional[int] = None,
        min_budget: Optional[str] = None,
        hourly_rate: Optional[str] = None,
        agency_size: Optional[str] = None,
        min_reviews: Optional[int] = None,
        sort_by: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Clutch.co B2B agency directory listings (up to 50 per page).

        One page (up to 50) of B2B agencies from a Clutch.co directory category.

        Give a `category` path (such as ``developers``, ``developers/new-york``,
        ``us/developers``, ``agencies/digital-marketing``, ``seo-firms``) or a full
        Clutch.co directory `url`, plus optional `min_budget`, `hourly_rate`,
        `agency_size`, `min_reviews`, `sort_by`, and `page`. Each row includes
        `provider_id`, `name`, `slug`, `url`, clean decoded `website`, `rating`,
        `review_count`, verification tier, `min_project_size`, `hourly_rate`,
        `employees`, `location`, `services` mix, and `description`.

        Empty pages, unknown categories (404), and 503 refusals are not billed.

        Credits: 2 per page of up to 80 (an empty page, an unknown category and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/clutch-directory

        Args:
            category: Clutch.co directory category path (e.g. 'developers', 'developers/new-york',
                'us/developers', 'agencies/digital-marketing').
            url: A clutch.co directory page URL (alternative to category).
            page: Result page (1-1000, up to 50 agencies per page). (default 1, 1..1000)
            min_budget: Minimum project budget filter (e.g. '10000', '25000', '50000').
            hourly_rate: Hourly rate filter (e.g. '25-49', '50-99', '100-149').
            agency_size: Company size filter (e.g. '10-49', '50-249', '250-999').
            min_reviews: Minimum verified review count.
            sort_by: Optional Clutch.co sort order (e.g. 'reviews', 'rating', 'hourly_rate').
        """
        body = {
            "category": category,
            "url": url,
            "page": page,
            "min_budget": min_budget,
            "hourly_rate": hourly_rate,
            "agency_size": agency_size,
            "min_reviews": min_reviews,
            "sort_by": sort_by,
        }
        return self._client.request("POST", "/v1/clutch/directory", json=_drop_none(body))

    def search(
        self,
        *,
        query: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Clutch.co for matching B2B companies and directory categories.

        Search Clutch.co by keyword or company name.

        Returns matching `companies` (with `slug` to feed into `/v1/clutch/company`
        or `/v1/clutch/reviews`, rating, and review count) and matching directory
        `categories` (with `path` to feed into `/v1/clutch/directory`). Empty
        answers are not billed.

        Credits: 1 (no matches and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clutch-search

        Args:
            query: Agency name, technology, or service keyword.
        """
        body = {
            "query": query,
        }
        return self._client.request("POST", "/v1/clutch/search", json=_drop_none(body))

    def company(
        self,
        *,
        slug: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Clutch.co B2B company profile in full.

        Full profile of one Clutch.co B2B agency by `slug` or profile `url`.

        Includes clean decoded `website`, `phone`, `address`, `founded` year,
        `rating`, `review_count`, verification tier, `min_project_size`,
        `hourly_rate`, `employees`, `locations_summary`, `languages_summary`,
        `timezones_summary`, `social_links`, `certifications`, `service_lines`
        with percentage splits, `industries`, `client_sizes`, and `focus_areas`.
        Unknown companies return 404 and are not billed.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clutch-company

        Args:
            slug: Company slug after /profile/ in a Clutch.co link (e.g. 'bairesdev').
            url: A clutch.co/profile/<slug> URL.
        """
        body = {
            "slug": slug,
            "url": url,
        }
        return self._client.request("POST", "/v1/clutch/company", json=_drop_none(body))

    def reviews(
        self,
        *,
        slug: Optional[str] = None,
        url: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Verified B2B client reviews of a Clutch.co company.

        One page (up to 10) of verified B2B client reviews for a Clutch.co company.

        Give `slug` or profile `url`, plus `page` (1-indexed). Each review carries
        `review_id`, `title`, `date`, overall `rating` and sub-ratings (`quality`,
        `schedule`, `cost`, `willing_to_refer`), `quote`, `summary`, `feedback`,
        `services`, `project_size`, `project_length`, and reviewer details
        (`reviewer_title`, `reviewer_name`, `reviewer_industry`, `reviewer_location`,
        `reviewer_company_size`, `review_type`, `verified`). Empty pages and
        unknown companies (404) are not billed.

        Credits: 2 per page of 10 (an empty page, an unknown company and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/clutch-reviews

        Args:
            slug: Company slug after /profile/ in a Clutch.co link (e.g. 'bairesdev').
            url: A clutch.co/profile/<slug> URL.
            page: Review page (1-500, 10 reviews per page). (default 1, 1..500)
        """
        body = {
            "slug": slug,
            "url": url,
            "page": page,
        }
        return self._client.request("POST", "/v1/clutch/reviews", json=_drop_none(body))


class CmsHospitals:
    """CMS US Hospitals: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        state: Optional[str] = None,
        city: Optional[str] = None,
        hospital_type: Optional[str] = None,
        overall_rating: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CmsHospitalsSearchResponse]":
        """Search 5,400+ US Medicare hospitals with phones, star ratings, ownership and quality metrics.

        Search official US CMS Hospital General Information records by state, name, city, type,
        and rating.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cms-hospitals-search

        Args:
            query: Hospital name keyword (e.g. `Mayo`, `Mount Sinai`, `Memorial`).
            state: 2-letter US state abbreviation (e.g. `NY`, `CA`, `TX`, `FL`).
            city: Optional US city filter (e.g. `Boston`, `Chicago`).
            hospital_type: Optional facility type filter (e.g. `Acute Care`, `Critical Access`, `Childrens`).
            overall_rating: Optional CMS Overall Star Rating filter (1-5).
            offset: Zero-based pagination offset. (default 0, 0..20000)
            limit: Hospitals per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "state": state,
            "city": city,
            "hospital_type": hospital_type,
            "overall_rating": overall_rating,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/cms_hospitals/search", json=_drop_none(body))


class CodeViolations:
    """Code Violations: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        status: Optional[Union[Literal["OPEN", "COMPLIED", "NO ENTRY"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Chicago municipal building code violations.

        Search official Chicago municipal building code violations and inspector comments.

        Credits: 2 per search of up to 100 violations (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/code-violations-search

        Args:
            query: Address, ordinance, or violation keyword.
            status: Optional violation status filter.
            limit: Maximum violations to return (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "status": status,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/code_violations/search", json=_drop_none(body))


class Comexstat:
    """Brazil ComexStat: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def trade(
        self,
        *,
        flow: Optional[Union[Literal["export", "import"], str]] = None,
        period_from: Optional[str] = None,
        period_to: Optional[str] = None,
        details: Optional[List[Union[Literal["country", "economicBlock", "state", "via", "urf", "ncm", "subHeading", "heading", "chapter"], str]]] = None,
        country_ids: Optional[List[str]] = None,
        state_ids: Optional[List[str]] = None,
        ncm_codes: Optional[List[str]] = None,
        heading_codes: Optional[List[str]] = None,
        month_detail: Optional[bool] = None,
        language: Optional[Union[Literal["en", "pt", "es"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Query Brazil import/export trade flows (USD FOB & KG) from ComexStat.

        Query MDIC ComexStat bilateral import/export totals by country, state, NCM/HS code or
        port.

        Credits: 2 per call of up to 500 rows (no rows and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/comexstat-trade

        Args:
            flow: Trade flow direction ('export' or 'import'). (default 'export')
            period_from: Start year-month in YYYY-MM format (e.g. '2026-01'). (default '2026-01')
            period_to: End year-month in YYYY-MM format (e.g. '2026-10'). (default '2026-10')
            details: Breakdown dimensions (default: ['country']).
            country_ids: Optional ComexStat partner country IDs (from /v1/comexstat/metadata).
            state_ids: Optional Brazilian state (UF) IDs.
            ncm_codes: Optional 8-digit NCM commodity codes.
            heading_codes: Optional 4-digit HS heading (SH4) codes.
            month_detail: When true, break down rows by individual month instead of yearly totals. (default false)
            language: Response label language. (default 'en')
            limit: Maximum aggregated rows to return (1-500). (default 50, 1..500)
        """
        body = {
            "flow": flow,
            "period_from": period_from,
            "period_to": period_to,
            "details": details,
            "country_ids": country_ids,
            "state_ids": state_ids,
            "ncm_codes": ncm_codes,
            "heading_codes": heading_codes,
            "month_detail": month_detail,
            "language": language,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/comexstat/trade", json=_drop_none(body))

    def metadata(
        self,
        *,
        filter_name: Optional[Union[Literal["country", "economicBlock", "state", "via", "urf", "ncm", "subHeading", "heading", "chapter"], str]] = None,
        query: Optional[str] = None,
        language: Optional[Union[Literal["en", "pt", "es"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up ComexStat filter codes and latest release date.

        Look up MDIC ComexStat country, state, NCM/HS code or port IDs plus latest data release
        date.

        Credits: 2 per call of up to 200 codes (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/comexstat-metadata

        Args:
            filter_name: Dimension table to look up. (default 'country')
            query: Optional substring filter on code or label (e.g. 'United', 'coffee', '2710').
            language: Label language. (default 'en')
            limit: Maximum filter values to return (1-200). (default 50, 1..200)
        """
        body = {
            "filter_name": filter_name,
            "query": query,
            "language": language,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/comexstat/metadata", json=_drop_none(body))


class CompaniesHouse:
    """Companies House: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search UK Companies House by company name or number.

        Search the UK Companies House register (20 companies per page).

        Credits: 2 per page of 20 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-search

        Args:
            query: UK company name or number.
            page: Result page (1-based, 20 companies per page). (default 1, 1..50)
        """
        body = {
            "query": query,
            "page": page,
        }
        return self._client.request("POST", "/v1/companies_house/search", json=_drop_none(body))

    def company(
        self,
        *,
        company: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a UK company overview from Companies House.

        Fetch a UK company's status, type, incorporation date, registered office address, and
        SIC codes.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-company

        Args:
            company: UK company number (e.g. '09446231') or Companies House URL.
        """
        body = {
            "company": company,
        }
        return self._client.request("POST", "/v1/companies_house/company", json=_drop_none(body))

    def officers(
        self,
        *,
        company: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List directors and secretaries for a UK company.

        Fetch paginated company officers (directors and secretaries) from UK Companies House.

        Credits: 2 per page (an empty page, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-officers

        Args:
            company: UK company number or Companies House URL.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "company": company,
            "page": page,
        }
        return self._client.request("POST", "/v1/companies_house/officers", json=_drop_none(body))

    def filings(
        self,
        *,
        company: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List statutory filing history for a UK company.

        Fetch paginated statutory filings (date, form type, description, and PDF link) from UK
        Companies House.

        Credits: 2 per page (an empty page, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-filings

        Args:
            company: UK company number or Companies House URL.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "company": company,
            "page": page,
        }
        return self._client.request("POST", "/v1/companies_house/filings", json=_drop_none(body))


class CompanyEnrichment:
    """Company Enrichment: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def domain(
        self,
        *,
        company_name: str,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CompanyDomainResponse]":
        """Resolve a company name to its canonical domain and website.

        Resolve a company name to its canonical apex domain, HTTPS website URL, matched company
        name, confidence score (0.0-1.0), optional logo URL, and ranked candidate alternatives.

        Provide an optional two-letter ISO `country` hint (for example `DE`, `FR`,
        `AU`) to prefer regional entities and country-code domains. Social
        networks, directories, and parked domains are filtered out. Returns HTTP
        404 (not billed) when no valid company domain matches.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/company-domain

        Args:
            company_name: Company name to resolve (for example `Stripe`, `Datadog`, `Deutsche Telekom AG`).
            country: Optional ISO 3166-1 alpha-2 country hint (for example `US`, `DE`, `FR`, `AU`) used to
                prefer regional entities and country-code domains.
            limit: Maximum number of alternative candidate domains to return (1-10, default 5). (default 5,
                1..10)
        """
        body = {
            "company_name": company_name,
            "country": country,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/company/domain", json=_drop_none(body))


class Corporate:
    """Corporate: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def layoffs(
        self,
        *,
        state: Optional[str] = None,
        company: Optional[str] = None,
        city: Optional[str] = None,
        since: Optional[str] = None,
        min_employees: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """WARN Act layoff notices (Texas).

        WARN Act layoff notices filed with the Texas Workforce Commission, by company, city,
        date and employees affected.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/corporate-layoffs

        Args:
            state: US state code (currently `TX` — Texas Workforce Commission WARN feed). (default 'TX')
            company: Optional case-insensitive company name filter.
            city: Optional city name filter.
            since: Optional earliest notice date (`YYYY-MM-DD`).
            min_employees: Optional minimum affected employee count.
            limit: Maximum notices to return (1-200). (default 50, 1..200)
        """
        body = {
            "state": state,
            "company": company,
            "city": city,
            "since": since,
            "min_employees": min_employees,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/corporate/layoffs", json=_drop_none(body))

    def naics(
        self,
        *,
        code: Optional[str] = None,
        query: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official US Federal NAICS industry code hierarchy & search.

        Look up official US Federal NAICS industry codes and sub-industries by 2-6 digit code or
        description keyword.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/corporate-naics

        Args:
            code: 2- to 6-digit NAICS industry code (e.g. `54`, `5415`, `541511`). Omit to list all 20
                top-level sectors.
            query: Optional keyword filter on NAICS descriptions.
        """
        body = {
            "code": code,
            "query": query,
        }
        return self._client.request("POST", "/v1/corporate/naics", json=_drop_none(body))


class Domains:
    """Domains: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def intel(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Domain RDAP registration metadata + live DNS / MX / SPF / DMARC.

        Fetch official IANA RDAP registration metadata (registrar, dates, nameservers, DNSSEC)
        and live DNS / MX / SPF / DMARC security records.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domains-intel

        Args:
            domain: Domain name or URL (e.g. `stripe.com`).
        """
        body = {
            "domain": domain,
        }
        return self._client.request("POST", "/v1/domains/intel", json=_drop_none(body))

    def logo(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Company logo, apple-touch-icon, favicon & og:image resolver.

        Resolve high-res company logo, apple-touch-icon, favicon, and og:image URLs for any
        domain.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domains-logo

        Args:
            domain: Domain name or URL (e.g. `stripe.com`).
        """
        body = {
            "domain": domain,
        }
        return self._client.request("POST", "/v1/domains/logo", json=_drop_none(body))


class EmailVerifier:
    """Email Verifier: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def verify(
        self,
        *,
        email: str,
        check_mailbox: Optional[bool] = None,
    ) -> "ApiResponse[t.EmailVerifyResponse]":
        """Verify a single email address (syntax, MX, SPF, DMARC, optional live mailbox check).

        Validate an email address via RFC syntax, DNS MX/SPF/DMARC lookup, disposable/role
        detection and score.

        Set `check_mailbox: true` to run live mailbox-level deliverability verification (holds
        up to 10 credits and settles from actual cost, minimum 2 credits; requires paid
        credits).

        Credits: 2 for DNS-only checks (default `check_mailbox: false`; no mail is sent and the
        mailbox is not confirmed). With `check_mailbox: true`, holds 10 credits and settles at 2
        to 10 credits (`x-credits-charged` shows what a call cost; requires paid credits).
        Failed requests are free.

        Reference: https://scrapercompany.com/docs/reference/email-verify

        Args:
            email: Email address to validate (e.g. 'satya@microsoft.com').
            check_mailbox: Run live mailbox-level deliverability check (holds up to 10 credits, settled from actual
                cost; requires paid credit). Default false runs fast DNS-only check (2 credits).
                (default false)
        """
        body = {
            "email": email,
            "check_mailbox": check_mailbox,
        }
        return self._client.request("POST", "/v1/email/verify", json=_drop_none(body))

    def verify_batch(
        self,
        *,
        emails: List[str],
        check_mailbox: Optional[bool] = None,
    ) -> "ApiResponse[t.EmailVerifyBatchResponse]":
        """Verify up to 100 email addresses (or up to 25 with live mailbox checks).

        Validate up to 100 email addresses with shared per-domain DNS MX/SPF/DMARC caching and
        summary counts.

        Set `check_mailbox: true` to run live mailbox-level deliverability checks for up to 25
        addresses (holds up to 10 credits per email and settles from actual cost, minimum 2
        credits; requires paid credits).

        Credits: 2 for a DNS-only batch of up to 100 emails (default `check_mailbox: false`; no
        mail is sent and no mailbox is confirmed). With `check_mailbox: true` (up to 25 emails),
        holds 10 credits per email and settles at 2 to 10 credits per email (`x-credits-charged`
        shows what a call cost; requires paid credits). Failed requests are free.

        Reference: https://scrapercompany.com/docs/reference/email-verify-batch

        Args:
            emails: List of 1-100 email addresses to validate (max 25 when check_mailbox=true).
            check_mailbox: Run live mailbox-level deliverability checks (max 25 emails; holds up to 10
                credits/email, settled from actual cost; requires paid credit). (default false)
        """
        body = {
            "emails": emails,
            "check_mailbox": check_mailbox,
        }
        return self._client.request("POST", "/v1/email/verify_batch", json=_drop_none(body))


class EpaEcho:
    """EPA ECHO: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def facilities(
        self,
        *,
        name: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        zip_code: Optional[str] = None,
        naics: Optional[str] = None,
        significant_noncompliance_only: Optional[bool] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US EPA-regulated industrial facilities and compliance history.

        Search 1.5M+ US industrial facilities in EPA ECHO by name, city, state, ZIP, NAICS, or
        noncompliance flag.

        Credits: 2 per page of up to 100 facilities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/epa-echo-facilities

        Args:
            name: Facility or operator name substring.
            city: US city name (e.g. 'Boston', 'Houston').
            state: 2-letter US state code (e.g. 'MA', 'TX', 'CA').
            zip_code: 5-digit US ZIP code.
            naics: NAICS industry code prefix (e.g. '325' chemical manufacturing).
            significant_noncompliance_only: When true, return only facilities with quarters in noncompliance. (default false)
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Facilities per page (1-100). (default 20, 1..100)
        """
        body = {
            "name": name,
            "city": city,
            "state": state,
            "zip_code": zip_code,
            "naics": naics,
            "significant_noncompliance_only": significant_noncompliance_only,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/epa_echo/facilities", json=_drop_none(body))

    def facility(
        self,
        *,
        registry_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read an EPA ECHO Detailed Facility Report (DFR) by Registry ID.

        Fetch Detailed Facility Report permits, NAICS classifications, and statute-level
        enforcement summaries.

        Credits: 2 (an unknown facility and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/epa-echo-facility

        Args:
            registry_id: Numeric EPA FRS Registry ID (e.g. '3602345822') or echo.epa.gov DFR URL.
        """
        body = {
            "registry_id": registry_id,
        }
        return self._client.request("POST", "/v1/epa_echo/facility", json=_drop_none(body))


class EstoniaCompanies:
    """Estonia Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Estonian companies in the e-Business Register (Äriregister).

        Search Estonian legal entities by name or registry code in Äriregister.

        Credits: 2 per call of up to 50 companies (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/estonia-companies-search

        Args:
            query: Company name or 8-digit Estonian registry code.
            limit: Maximum companies to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/estonia_companies/search", json=_drop_none(body))

    def company(
        self,
        *,
        reg_code: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Estonian Äriregister company profile by registry code or URL.

        Fetch complete Estonian Äriregister profile: EUID, LEI, legal form, share capital, VAT
        number, address, phone, and website.

        Credits: 2 (an unknown registry code and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/estonia-companies-company

        Args:
            reg_code: Estonian 8-digit registry code (e.g. '17449106') or full ariregister.rik.ee URL.
        """
        body = {
            "reg_code": reg_code,
        }
        return self._client.request("POST", "/v1/estonia_companies/company", json=_drop_none(body))


class EuTed:
    """EU TED: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        buyer_country: Optional[str] = None,
        notice_type: Optional[str] = None,
        cpv: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        expert_query: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search EU TED public procurement tenders.

        Search EU TED procurement tenders by keyword, buyer country, CPV code, or date range.

        Credits: 2 per page of up to 100 notices (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eu-ted-search

        Args:
            query: Full-text search keywords (e.g. 'software', 'solar panels').
            buyer_country: Optional 3-letter ISO country code of contracting authority (e.g. 'DEU', 'FRA', 'ESP').
            notice_type: Optional TED notice type (e.g. 'cn-standard', 'can-standard', 'pin-only').
            cpv: Optional numeric CPV procurement classification code (e.g. '48000000').
            date_from: Optional earliest publication date (YYYY-MM-DD or YYYYMMDD).
            date_to: Optional latest publication date (YYYY-MM-DD or YYYYMMDD).
            expert_query: Optional raw EU TED v3 expert query overriding individual filters.
            page: Result page (1-based). (default 1, 1..100)
            limit: Notices per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "buyer_country": buyer_country,
            "notice_type": notice_type,
            "cpv": cpv,
            "date_from": date_from,
            "date_to": date_to,
            "expert_query": expert_query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/eu_ted/search", json=_drop_none(body))

    def notice(
        self,
        *,
        publication_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one EU TED procurement notice by publication number.

        Fetch full EU TED tender notice metadata, description, and direct HTML/PDF/XML document
        links.

        Credits: 2 (an unknown notice and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eu-ted-notice

        Args:
            publication_number: EU TED publication number (e.g. '370737-2026') or ted.europa.eu notice URL.
        """
        body = {
            "publication_number": publication_number,
        }
        return self._client.request("POST", "/v1/eu_ted/notice", json=_drop_none(body))


class FacebookMarketplace:
    """Facebook Marketplace: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        city: Optional[str] = None,
        url: Optional[str] = None,
        query: Optional[str] = None,
        category: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        sort: Optional[Union[Literal["suggested", "price_ascend", "price_descend", "creation_time_descend", "distance_ascend"], str]] = None,
        availability: Optional[Union[Literal["available", "sold", "all"], str]] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_km: Optional[int] = None,
        results_limit: Optional[int] = None,
        include_details: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Facebook Marketplace listings for a city or a point.

        Marketplace listings for a city, a pasted Marketplace URL, or a point.

        Give a `city` as the place name Facebook uses in its Marketplace
        URLs (`nyc`, `la`, `toronto`, `london_ontario`; `London, Ontario` is
        turned into `london_ontario`), paste a `url` from
        facebook.com/marketplace (a city page, a city category such as
        `/marketplace/toronto/vehicles`, or a city search), or give
        `latitude` and `longitude` alone to search around that point. A city
        Facebook does not recognise is a 404 and is not billed, never
        another city's listings.

        Each listing carries the title, the price with its formatted text and currency, the
        struck-through original price when there is one, city/state, photo, seller name and id,
        live/sold/pending state, category id and delivery types. `sort` is Facebook's own order.

        `include_details` also reads each listing's own page (description,
        all photos, attributes, category name, listing date) for up to 20
        listings; each listing read adds the item price. An empty result is
        not billed. Can take several seconds, longer with details.

        Credits: 2 (no listings and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-marketplace-search

        Args:
            city: The city's name in its facebook.com/marketplace/<name>/ URL: `nyc`, `la`, `toronto`,
                `london_ontario`. An unknown name answers 404.
            url: A facebook.com/marketplace URL instead of `city`: a city page, a city category or a city
                search.
            query: Search words. With a category the category page is searched.
            category: Category from a Marketplace URL, e.g. `vehicles`, `furniture`. Needs a `city` or `url`.
            min_price: Minimum price.
            max_price: Maximum price.
            sort: Facebook's own order: suggested, cheapest, most expensive, newest, or nearest first.
                (default 'suggested')
            availability: Keep available listings, sold ones, or both. (default 'available')
            latitude: Search around this point (with `longitude`, no `city` or `url`).
            longitude: Longitude of the search point.
            radius_km: Search radius around the point, km. (default 65, 1..500)
            results_limit: Maximum listings to return (20 at most with `include_details`). (default 20, 1..100)
            include_details: Also read each listing's own page: description, all photos, attributes, category name,
                listing date. Up to 20 listings; each listing read costs 2 more credits. (default false)
        """
        body = {
            "city": city,
            "url": url,
            "query": query,
            "category": category,
            "min_price": min_price,
            "max_price": max_price,
            "sort": sort,
            "availability": availability,
            "latitude": latitude,
            "longitude": longitude,
            "radius_km": radius_km,
            "results_limit": results_limit,
            "include_details": include_details,
        }
        return self._client.request(
            "POST",
            "/v1/facebook/marketplace/search",
            json=_drop_none(body),
        )

    def item(
        self,
        *,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Facebook Marketplace listing's detail.

        One listing by `listing_id` or its item URL.

        Everything the search card carries, plus the description, every photo, listing
        attributes, the category name and the listing date when Facebook shows them. An unknown,
        removed or private listing is a 404 and is not billed.

        Credits: 2 (an unknown or removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-marketplace-item

        Args:
            listing_id: Marketplace listing id from `POST /v1/facebook/marketplace/search`.
            url: A facebook.com/marketplace/item/<id> link instead of `listing_id`.
        """
        body = {
            "listing_id": listing_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/facebook/marketplace/item", json=_drop_none(body))


class FederalRegister:
    """US Federal Register: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        document_type: Optional[str] = None,
        agency: Optional[str] = None,
        published_from: Optional[str] = None,
        published_to: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Federal Register rules, proposed rules, notices, and executive orders.

        Search US Federal Register regulatory filings by keyword, document type, agency, and
        date range.

        Credits: 2 per page of up to 100 documents (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/federal-register-search

        Args:
            query: Keyword search across Federal Register titles, abstracts, and full text.
            document_type: Optional document type: RULE, PRORULE, NOTICE, or PRESDOCU.
            agency: Optional agency slug (e.g. 'securities-and-exchange-commission', 'environmental-
                protection-agency').
            published_from: Optional earliest publication date (YYYY-MM-DD).
            published_to: Optional latest publication date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Documents per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "document_type": document_type,
            "agency": agency,
            "published_from": published_from,
            "published_to": published_to,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/federal_register/search", json=_drop_none(body))

    def document(
        self,
        *,
        document_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full US Federal Register document metadata by document number.

        Fetch complete Federal Register filing: effective date, comment deadline, CFR
        references, dockets, and URLs.

        Credits: 2 (an unknown document and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/federal-register-document

        Args:
            document_number: Federal Register document number (e.g. '2026-10779') or federalregister.gov URL.
        """
        body = {
            "document_number": document_number,
        }
        return self._client.request("POST", "/v1/federal_register/document", json=_drop_none(body))


class FloridaBar:
    """Florida Bar: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        last_name: Optional[str] = None,
        first_name: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        eligible_only: Optional[bool] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Florida Bar licensed attorneys with firms, phones, and emails.

        Search the Florida Bar Lawyers Directory by name, city, state, and eligibility.

        Credits: 2 per page of up to 50 attorneys (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-bar-search

        Args:
            last_name: Attorney last name.
            first_name: Optional attorney first name.
            city: Optional city filter (e.g. 'Miami', 'Orlando', 'Tampa').
            state: Optional 2-letter US state code (e.g. 'FL', 'NY').
            eligible_only: Return only attorneys eligible to practice law in Florida. (default true)
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Attorneys per page (1-50). (default 25, 1..50)
        """
        body = {
            "last_name": last_name,
            "first_name": first_name,
            "city": city,
            "state": state,
            "eligible_only": eligible_only,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/florida_bar/search", json=_drop_none(body))

    def attorney(
        self,
        *,
        bar_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up a Florida Bar attorney by Bar number.

        Verify Florida Bar license standing, eligibility, firm, address, phone, fax, and email
        by Bar number.

        Credits: 2 (an unknown Bar number and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-bar-attorney

        Args:
            bar_number: Florida Bar number (e.g. '175684').
        """
        body = {
            "bar_number": bar_number,
        }
        return self._client.request("POST", "/v1/florida_bar/attorney", json=_drop_none(body))


class FloridaSunbiz:
    """Florida Sunbiz: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        search_type: Optional[Union[Literal["EntityName", "OfficerRegisteredAgentName", "FEI", "DocumentNumber"], str]] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Florida Sunbiz corporations and LLCs.

        Search Florida Division of Corporations (Sunbiz) entities by name, officer, FEI/EIN, or
        document number.

        Credits: 2 per page of 20 entities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-sunbiz-search

        Args:
            query: Entity name, officer/agent name, FEI/EIN, or document number.
            search_type: Sunbiz index to search. (default 'EntityName')
            cursor: Optional next_cursor path from a previous search page.
        """
        body = {
            "query": query,
            "search_type": search_type,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/florida_sunbiz/search", json=_drop_none(body))

    def entity(
        self,
        *,
        entity: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full Florida Sunbiz entity record.

        Pass `entity` as a Sunbiz detail URL (the `detail_url` of a `POST
        /v1/florida_sunbiz/search` result) or as a document number (`465121`, `P97000024724`).

        Fetch full Florida Sunbiz corporation/LLC details: FEI/EIN, status, addresses,
        registered agent, officers, and annual reports.

        Credits: 2 (an unknown entity and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-sunbiz-entity

        Args:
            entity: Florida Sunbiz document number (e.g. '465121', 'P97000024724') or full Sunbiz detail
                URL.
        """
        body = {
            "entity": entity,
        }
        return self._client.request("POST", "/v1/florida_sunbiz/entity", json=_drop_none(body))


class FloridaUcc:
    """Florida UCC: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        search_type: Optional[Union[Literal["OrganizationDebtorName", "IndividualDebtorName"], str]] = None,
        status: Optional[Union[Literal["filed", "lapsed", "all", "filed_actual", "lapsed_actual", "all_actual"], str]] = None,
        row_number: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Florida UCC debtor lien filings.

        Search Florida UCC-1/UCC-3 debtor lien records by organization or individual debtor
        name.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-ucc-search

        Args:
            query: Debtor organization or individual name.
            search_type: Search organization or individual debtors. (default 'OrganizationDebtorName')
            status: Lien status and name-matching mode. (default 'filed')
            row_number: Optional next_row_number cursor from a previous search page.
        """
        body = {
            "query": query,
            "search_type": search_type,
            "status": status,
            "row_number": row_number,
        }
        return self._client.request("POST", "/v1/florida_ucc/search", json=_drop_none(body))

    def filing(
        self,
        *,
        row_number: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full debtors and secured parties for one Florida UCC filing.

        Fetch complete Florida UCC filing details: UCC number, status, dates, all debtors, and
        all secured parties.

        Credits: 2 (an unknown filing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-ucc-filing

        Args:
            row_number: Florida UCC row_number from Florida UCC search results. (1..)
        """
        body = {
            "row_number": row_number,
        }
        return self._client.request("POST", "/v1/florida_ucc/filing", json=_drop_none(body))


class FmcsaCarriers:
    """FMCSA Carriers: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def fmcsa_search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US DOT / FMCSA trucking carriers and freight brokers by name.

        Search US DOT FMCSA SAFER carriers and freight brokers by company name.

        Credits: 2 per call of up to 100 carriers (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fmcsa-search

        Args:
            query: Carrier or freight broker legal/DBA name to search.
            limit: Maximum carriers to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/fmcsa/search", json=_drop_none(body))

    def fmcsa_carrier(
        self,
        *,
        usdot_number: Optional[str] = None,
        mc_number: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full US FMCSA SAFER Company Snapshot by USDOT or MC/MX number.

        Fetch full FMCSA SAFER Company Snapshot: status, address, phone, power units, drivers,
        cargo, and safety rating.

        Credits: 2 (an unknown USDOT or MC number and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fmcsa-carrier

        Args:
            usdot_number: US DOT number (e.g. '2247505'). Provide either usdot_number or mc_number.
            mc_number: MC, MX, or FF docket number (e.g. 'MC-1515' or '1515'). Provide either usdot_number or
                mc_number.
        """
        body = {
            "usdot_number": usdot_number,
            "mc_number": mc_number,
        }
        return self._client.request("POST", "/v1/fmcsa/carrier", json=_drop_none(body))


class FranceCompanies:
    """France Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        postal_code: Optional[str] = None,
        department: Optional[str] = None,
        naf_code: Optional[str] = None,
        status: Optional[Union[Literal["active", "closed"], str]] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search French companies in INSEE SIRENE & RNE.

        Search 16M+ French companies by name, SIREN, postal code, department, or NAF code.

        Credits: 2 per page of up to 25 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/france-companies-search

        Args:
            query: Company name, SIREN (9 digits), SIRET (14 digits), or executive name.
            postal_code: Optional 5-digit French postal code (e.g. '75001').
            department: Optional French department code (e.g. '75', '69', '2A').
            naf_code: Optional NAF/APE activity code (e.g. '62.01Z').
            status: Optional administrative status filter ('active' or 'closed').
            page: 1-based page number (1-400). (default 1, 1..400)
            per_page: Results per page (1-25). (default 10, 1..25)
        """
        body = {
            "query": query,
            "postal_code": postal_code,
            "department": department,
            "naf_code": naf_code,
            "status": status,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/france_companies/search", json=_drop_none(body))

    def company(
        self,
        *,
        siren: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a French company profile by SIREN, SIRET, or portal URL.

        Fetch full French company details: directors (dirigeants), revenue/net income, VAT,
        headquarters, and establishments.

        Credits: 2 (an unknown SIREN and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/france-companies-company

        Args:
            siren: 9-digit French SIREN, 14-digit SIRET, or annuaire-entreprises.data.gouv.fr URL.
        """
        body = {
            "siren": siren,
        }
        return self._client.request("POST", "/v1/france_companies/company", json=_drop_none(body))


class FranceRge:
    """France RGE: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        department: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search French ADEME RGE certified energy contractors.

        Search the French ADEME RGE registry of certified energy-efficiency contractors by name
        or department.

        Credits: 2 per search of up to 100 contractors (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/france-rge-search

        Args:
            query: Contractor name, trade, or keyword.
            department: Optional postal code prefix / department (e.g. `75`).
            limit: Maximum contractors to return (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "department": department,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/france_rge/search", json=_drop_none(body))


class G2:
    """G2: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def reviews(
        self,
        *,
        product: str,
        page: Optional[int] = None,
        stars: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """G2 reviews for a product.

        The 25 newest G2 reviews for a product.

        Each review has the reviewer's star rating, title, answers, role and
        date; the product's aggregate rating and rating count are null.
        `stars` keeps one star rating (5 = 4.5-5 stars, 4 = 3.5-4, 3 = 2.5-3,
        2 = 1.5-2, 1 = 0-1). Only page 1 is available: a later page is a 422.
        An unknown product is a 404 and a page G2 refuses is a 503, never an
        empty result.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/g2-reviews

        Args:
            product: G2 product slug, product name, or G2 product URL (e.g. 'slack', 'Mailchimp', or
                'https://www.g2.com/products/slack/reviews').
            page: Review page. Only page 1 (the 25 newest reviews) is available; a later page is a 422.
                (default 1, 1..500)
            stars: Only reviews with this star rating: 5 = 4.5-5 stars, 4 = 3.5-4, 3 = 2.5-3, 2 = 1.5-2, 1
                = 0-1. The 25 newest in that rating.
        """
        body = {
            "product": product,
            "page": page,
            "stars": stars,
        }
        return self._client.request("POST", "/v1/g2/reviews", json=_drop_none(body))


class GleifLei:
    """GLEIF LEI: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def gleif_search(
        self,
        *,
        query: Optional[str] = None,
        country: Optional[str] = None,
        status: Optional[Union[Literal["ACTIVE", "INACTIVE"], str]] = None,
        bic: Optional[str] = None,
        isin: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search global legal entities in the GLEIF LEI registry.

        Search 2.8M+ global legal entities across 200+ jurisdictions by name, country, BIC, or
        ISIN.

        Credits: 2 per page of up to 100 entities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/gleif-search

        Args:
            query: Full-text entity name or keyword.
            country: Optional 2-letter ISO country code (e.g. 'US', 'DE', 'GB').
            status: Optional entity status filter ('ACTIVE' or 'INACTIVE').
            bic: Optional SWIFT/BIC code filter.
            isin: Optional 12-character ISIN securities identifier.
            page: 1-based page number (1-500). (default 1, 1..500)
            per_page: Results per page (1-100). (default 10, 1..100)
        """
        body = {
            "query": query,
            "country": country,
            "status": status,
            "bic": bic,
            "isin": isin,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/gleif/search", json=_drop_none(body))

    def gleif_entity(
        self,
        *,
        lei: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full GLEIF LEI record by 20-character LEI or URL.

        Fetch complete GLEIF LEI record: legal/HQ addresses, registration authority ID, legal
        form, BIC, and renewal dates.

        Credits: 2 (an unknown LEI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/gleif-entity

        Args:
            lei: 20-character LEI code (e.g. 'HWUPKR0MPOU8FGXBT394') or search.gleif.org URL.
        """
        body = {
            "lei": lei,
        }
        return self._client.request("POST", "/v1/gleif/entity", json=_drop_none(body))

    def gleif_relationships(
        self,
        *,
        lei: str,
        children_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read corporate parent and subsidiary ownership tree for an LEI.

        Fetch direct parent, ultimate parent, direct children, and ultimate children for a GLEIF
        LEI.

        Credits: 2 per LEI (an unknown LEI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/gleif-relationships

        Args:
            lei: 20-character LEI code or search.gleif.org URL.
            children_limit: Maximum direct/ultimate children to return (1-100). (default 20, 1..100)
        """
        body = {
            "lei": lei,
            "children_limit": children_limit,
        }
        return self._client.request("POST", "/v1/gleif/relationships", json=_drop_none(body))


class GrantsGov:
    """Grants.gov: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        keyword: str,
        opp_statuses: Optional[str] = None,
        limit: Optional[int] = None,
        start_record: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Federal grant opportunities and RFPs.

        Search official Grants.gov federal grant opportunities and forecasted RFPs by keyword.

        Credits: 2 per page of up to 100 opportunities (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/grants-gov-search

        Args:
            keyword: Search keyword for grant opportunities.
            opp_statuses: Pipe-delimited statuses (`forecasted|posted`). (default 'forecasted|posted')
            limit: Maximum opportunities to return (1-50). (default 20, 1..50)
            start_record: 0-based offset. (default 0, 0..5000)
        """
        body = {
            "keyword": keyword,
            "opp_statuses": opp_statuses,
            "limit": limit,
            "start_record": start_record,
        }
        return self._client.request("POST", "/v1/grants_gov/search", json=_drop_none(body))


class GreeceGemi:
    """Greece GEMI: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        city: Optional[str] = None,
        postcode: Optional[str] = None,
        page: Optional[int] = None,
        language: Optional[Union[Literal["en", "el"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Greek companies in GEMI by name, GEMI number, or AFM.

        Search the Greek General Commercial Registry (GEMI) with optional city/postcode filters.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/greece-gemi-search

        Args:
            query: Company name, title, GEMI number, or 9-digit Greek AFM.
            city: Optional Greek city filter.
            postcode: Optional postal code filter.
            page: Result page (1-based). (default 1, 1..100)
            language: Response language ('en' for English/Latin, 'el' for Greek). (default 'en')
        """
        body = {
            "query": query,
            "city": city,
            "postcode": postcode,
            "page": page,
            "language": language,
        }
        return self._client.request("POST", "/v1/greece_gemi/search", json=_drop_none(body))

    def company(
        self,
        *,
        gemi_number: str,
        language: Optional[Union[Literal["en", "el"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Greek GEMI company overview by GEMI number, AFM, or URL.

        Fetch a Greece GEMI company profile: AFM, legal type, status, dates, address, phone,
        email, chamber, and objective.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/greece-gemi-company

        Args:
            gemi_number: Greek GEMI number (e.g. '000237901000'), 9-digit AFM, or businessportal.gr URL.
            language: Response language ('en' or 'el'). (default 'en')
        """
        body = {
            "gemi_number": gemi_number,
            "language": language,
        }
        return self._client.request("POST", "/v1/greece_gemi/company", json=_drop_none(body))

    def persons(
        self,
        *,
        gemi_number: str,
        active_only: Optional[bool] = None,
        language: Optional[Union[Literal["en", "el"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List board members, officers, and shareholders for a Greek GEMI company.

        Fetch Greece GEMI directors, executives, and shareholders with roles, AFM, active
        status, and term dates.

        Credits: 2 per company (no people listed, an unknown company and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/greece-gemi-persons

        Args:
            gemi_number: Greek GEMI number (e.g. '000237901000') or businessportal.gr URL.
            active_only: Return only currently active board members/officers when true. (default false)
            language: Response language ('en' or 'el'). (default 'en')
        """
        body = {
            "gemi_number": gemi_number,
            "active_only": active_only,
            "language": language,
        }
        return self._client.request("POST", "/v1/greece_gemi/persons", json=_drop_none(body))


class Importyeti:
    """US Import Records: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        search_by: Optional[Union[Literal["name", "address"], str]] = None,
        type: Optional[Union[Literal["company", "supplier"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find US importers and their foreign suppliers by name or address.

        One page (10) of companies and suppliers found in US customs bills of lading.

        Each result carries the name, whether it is a company (US importer) or a supplier
        (foreign shipper), country, address, total shipments, most recent shipment date and the
        profile link to pass to /v1/importyeti/profile. Search by name or by address; filter to
        companies or suppliers. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/importyeti-search

        Args:
            q: Company or supplier name, or part of an address when search_by is address. Only the
                first 50 characters are matched.
            search_by: Match q against names (default) or against registered addresses. (default 'name')
            type: Keep only companies (US importers, consignees) or only suppliers (foreign shippers).
                Both when omitted.
            page: Results page, 10 per page (1-14). (default 1, 1..14)
        """
        body = {
            "q": q,
            "search_by": search_by,
            "type": type,
            "page": page,
        }
        return self._client.request("POST", "/v1/importyeti/search", json=_drop_none(body))

    def profile(
        self,
        *,
        url: Optional[str] = None,
        type: Optional[Union[Literal["company", "supplier"], str]] = None,
        slug: Optional[str] = None,
        include_time_series: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A US importer's or foreign supplier's shipment profile.

        One company's or supplier's US import history from customs bills of lading.

        Returns names it ships under, address, website, total and last-12-month shipments, first
        and last shipment dates, estimated shipping spend, FCL and LCL share, average TEU, top
        trading partners (its suppliers for a company, its customers for a supplier) with
        shipment counts, weight and HS codes, HS and HTS codes, port-to-port lanes, carriers,
        notify parties, trademarks and the most recent shipments. Set include_time_series for
        monthly totals. No contact details are returned. An unknown profile is a 404 and is not
        charged.

        Credits: 5 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/importyeti-profile

        Args:
            url: An ImportYeti company or supplier link, e.g. https://www.importyeti.com/company/apple
                (the url a search result carries). Give this or type + slug.
            type: company (a US importer) or supplier (a foreign shipper). Needed with slug.
            slug: The profile's slug, as in a search result's slug field (e.g. hon-hai-precision-
                industrial).
            include_time_series: Also return monthly shipments, weight and TEU since the first recorded shipment.
                (default false)
        """
        body = {
            "url": url,
            "type": type,
            "slug": slug,
            "include_time_series": include_time_series,
        }
        return self._client.request("POST", "/v1/importyeti/profile", json=_drop_none(body))

    def hs_code(
        self,
        *,
        code: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """US imports under one HS code: totals, origins, top importers and suppliers.

        US import shipments recorded under one HS code (2, 4 or 6 digits).

        Returns the code's description, total shipments, weight and TEU, the date range covered,
        the top origin countries, the top importers and suppliers with their shipment counts,
        the US tariff lines under the code and the most recent shipments. An unknown code is a
        404 and is not charged.

        Credits: 3 (an unknown code and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/importyeti-hs-code

        Args:
            code: HS code: 2 digits (chapter), 4 (heading) or 6 (subheading). Dots and spaces are allowed,
                e.g. 8473.30.
        """
        body = {
            "code": code,
        }
        return self._client.request("POST", "/v1/importyeti/hs-code", json=_drop_none(body))


class Nhtsa:
    """NHTSA Vehicles: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def vin(
        self,
        *,
        vin: str,
        model_year: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Decode a vehicle VIN with US DOT NHTSA data.

        Decode any 11-17 character VIN to make, model, year, trim, body class, engine, fuel, and
        assembly plant.

        Credits: 2 (a VIN that does not decode and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nhtsa-vin

        Args:
            vin: 11-17 character VIN (letters/digits, no I/O/Q).
            model_year: Optional model year hint for partial VINs.
        """
        body = {
            "vin": vin,
            "model_year": model_year,
        }
        return self._client.request("POST", "/v1/nhtsa/vin", json=_drop_none(body))

    def recalls(
        self,
        *,
        make: str,
        model: str,
        model_year: int,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch NHTSA vehicle safety recalls by make, model, and year.

        List US DOT NHTSA safety recall campaigns, affected components, consequences, and
        remedies.

        Credits: 2 per call of up to 100 recalls (no recalls and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nhtsa-recalls

        Args:
            make: Vehicle make (e.g. 'Tesla', 'Toyota', 'Ford').
            model: Vehicle model (e.g. 'Model 3', 'Camry', 'F-150').
            model_year: 4-digit model year (e.g. 2023). (1950..2030)
            limit: Maximum recalls to return (1-100). (default 25, 1..100)
        """
        body = {
            "make": make,
            "model": model,
            "model_year": model_year,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/nhtsa/recalls", json=_drop_none(body))

    def complaints(
        self,
        *,
        make: str,
        model: str,
        model_year: int,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch NHTSA consumer defect complaints by make, model, and year.

        List NHTSA consumer defect complaints including crash/fire flags, components, and
        summaries.

        Credits: 2 per call of up to 100 complaints (no complaints and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nhtsa-complaints

        Args:
            make: Vehicle make (e.g. 'Tesla', 'Toyota', 'Ford').
            model: Vehicle model (e.g. 'Model 3', 'Camry', 'F-150').
            model_year: 4-digit model year (e.g. 2023). (1950..2030)
            limit: Maximum complaints to return (1-100). (default 25, 1..100)
        """
        body = {
            "make": make,
            "model": model,
            "model_year": model_year,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/nhtsa/complaints", json=_drop_none(body))


class Northdata:
    """North Data EU Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NorthDataSearchResponse]":
        """Search European companies, register numbers and locations on North Data.

        Search European companies across DE, FR, AT, CH, BE, UK, and more on North Data.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/northdata-search

        Args:
            query: Company name, city, or register number to search on North Data (e.g. 'SAP', 'Siemens',
                'HRB 719915').
            limit: Maximum company matches to return (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/northdata/search", json=_drop_none(body))


class NorwayBrreg:
    """Norway Companies (BRREG): https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        org_form: Optional[str] = None,
        municipality: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Norwegian companies in Brønnøysundregistrene.

        Search Norwegian legal entities in Brønnøysundregistrene by name, organization form, and
        municipality.

        Credits: 2 per page of up to 100 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/norway-brreg-search

        Args:
            query: Company or organization name.
            org_form: Optional Norwegian organization form code (e.g. 'AS', 'ASA', 'ENK', 'NUF').
            municipality: Optional 4-digit Norwegian municipality code (e.g. '0301' for Oslo).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Companies per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "org_form": org_form,
            "municipality": municipality,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/norway_brreg/search", json=_drop_none(body))

    def company(
        self,
        *,
        org_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Norwegian company profile by 9-digit org number or URL.

        Fetch complete Norwegian BRREG company profile: NACE code, employees, share capital, VAT
        status, and addresses.

        Credits: 2 (an unknown organization number and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/norway-brreg-company

        Args:
            org_number: 9-digit Norwegian organisasjonsnummer (e.g. '923609016') or brreg.no URL.
        """
        body = {
            "org_number": org_number,
        }
        return self._client.request("POST", "/v1/norway_brreg/company", json=_drop_none(body))

    def roles(
        self,
        *,
        org_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read CEO, board members, and auditors for a Norwegian company.

        Fetch Brønnøysundregistrene roles (CEO, board chair, directors, auditor) for a 9-digit
        org number.

        Credits: 2 per company (no roles listed, an unknown organization number and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/norway-brreg-roles

        Args:
            org_number: 9-digit Norwegian organisasjonsnummer (e.g. '923609016') or brreg.no URL.
        """
        body = {
            "org_number": org_number,
        }
        return self._client.request("POST", "/v1/norway_brreg/roles", json=_drop_none(body))


class Npi:
    """CMS NPI Registry: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        organization_name: Optional[str] = None,
        taxonomy_description: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        postal_code: Optional[str] = None,
        enumeration_type: Optional[Union[Literal["NPI-1", "NPI-2"], str]] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US doctors, clinicians, and healthcare organizations (CMS NPI).

        Search the US CMS NPPES NPI Registry by name, organization, specialty taxonomy, city,
        state, or ZIP.

        Credits: 2 per page of up to 200 providers (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npi-search

        Args:
            first_name: Individual clinician first name (supports trailing wildcard '*').
            last_name: Individual clinician last name (supports trailing wildcard '*').
            organization_name: Healthcare organization or clinic name.
            taxonomy_description: Medical specialty or taxonomy (e.g. 'Cardiology', 'Dentist', 'Dermatology').
            city: Practice city (e.g. 'Boston', 'Austin').
            state: 2-letter US state code (e.g. 'MA', 'CA', 'NY').
            postal_code: 5-digit ZIP code or prefix (e.g. '02115').
            enumeration_type: 'NPI-1' for individual clinicians or 'NPI-2' for healthcare organizations.
            limit: Providers per page (1-200). (default 20, 1..200)
            skip: Offset for pagination (0-1000). (default 0, 0..1000)
        """
        body = {
            "first_name": first_name,
            "last_name": last_name,
            "organization_name": organization_name,
            "taxonomy_description": taxonomy_description,
            "city": city,
            "state": state,
            "postal_code": postal_code,
            "enumeration_type": enumeration_type,
            "limit": limit,
            "skip": skip,
        }
        return self._client.request("POST", "/v1/npi/search", json=_drop_none(body))

    def provider(
        self,
        *,
        npi: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up a US healthcare provider or organization by 10-digit NPI.

        Fetch full CMS NPI record for one individual clinician or healthcare organization by
        10-digit NPI.

        Credits: 2 (an unknown NPI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npi-provider

        Args:
            npi: 10-digit US National Provider Identifier (NPI).
        """
        body = {
            "npi": npi,
        }
        return self._client.request("POST", "/v1/npi/provider", json=_drop_none(body))


class Openvc:
    """OpenVC Investors: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        investor_list: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search OpenVC venture capital, angel, and family-office investors.

        Search OpenVC investors by keyword or curated list with check sizes, funding stages,
        countries, and theses.

        Credits: 2 per call of up to 100 investors (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openvc-search

        Args:
            query: Keyword to search investors (e.g. 'ai', 'fintech', 'saas').
            investor_list: Optional curated OpenVC list slug when query is omitted (e.g. 'venture-capital-firms',
                'angel-groups', 'family-offices').
            limit: Maximum investors to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "investor_list": investor_list,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/openvc/search", json=_drop_none(body))

    def fund(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full OpenVC investor fund profile and team.

        Fetch full OpenVC investor profile: investor type, check size, stages, countries,
        description, website, and team.

        Credits: 2 (an unknown fund and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openvc-fund

        Args:
            slug: OpenVC fund slug (e.g. 'VentureSouth', '1517 Fund') or full openvc.app/fund/... URL.
        """
        body = {
            "slug": slug,
        }
        return self._client.request("POST", "/v1/openvc/fund", json=_drop_none(body))


class People:
    """People: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        name: Optional[str] = None,
        location: Optional[str] = None,
        title: Optional[str] = None,
        company: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[t.PeopleSearchResponse]":
        """Search public professional profiles by name.

        Find candidate public professional profiles by person name without a company domain.

        Supply either a full `name` (at least first and last name) or both
        `first_name` and `last_name`. Optionally narrow results with `location`,
        `title` (job role keyword), `company` (company name hint), `limit` (1-50,
        default 10), and `page` (1-20, default 1).

        Each candidate carries `full_name`, `first_name`, `last_name`,
        `public_identifier`, canonical `profile_url` and `linkedin_url`
        (`https://www.linkedin.com/in/<handle>`), `headline`, `title`,
        `company` / `company_name`, `location`, `about` (when derivable from the
        snippet), and `snippet`. Non-profile pages are excluded, results are
        deduplicated by profile handle, and only candidates whose name plausibly
        matches the requested first and last name are returned.

        Costs 2 credits when at least one candidate is returned. Empty results, validation
        errors, and upstream failures are not billed.

        Credits: 2 when at least one candidate is returned (empty results, validation errors and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/people-search

        Args:
            first_name: Person's first name (e.g. `Patrick`). Must be paired with `last_name` unless full `name`
                is provided.
            last_name: Person's last name (e.g. `Collison`). Must be paired with `first_name` unless full
                `name` is provided.
            name: Person's full name containing at least first and last name (e.g. `Patrick Collison`).
                Alternative to `first_name` + `last_name`.
            location: Optional city, state, or country filter (e.g. `San Francisco`, `London`).
            title: Optional job title or role keyword (e.g. `CEO`, `Software Engineer`).
            company: Optional company name hint (e.g. `Stripe`, `Microsoft`).
            limit: Maximum number of candidate profiles to return per page (1-50, default 10). (default 10,
                1..50)
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
        """
        body = {
            "first_name": first_name,
            "last_name": last_name,
            "name": name,
            "location": location,
            "title": title,
            "company": company,
            "limit": limit,
            "page": page,
        }
        return self._client.request("POST", "/v1/people/search", json=_drop_none(body))


class PortugalCompanies:
    """Portugal Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Portuguese companies by name or NIPC.

        Search Portuguese companies by company name or 9-digit NIPC/NIF.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/portugal-companies-search

        Args:
            query: Portuguese company name or 9-digit NIPC/NIF.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "query": query,
            "page": page,
        }
        return self._client.request("POST", "/v1/portugal_companies/search", json=_drop_none(body))

    def company(
        self,
        *,
        company: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Portuguese company profile by NIPC, slug, or URL.

        Fetch full Portuguese company registry metadata: NIPC, legal form, share capital, CAE
        codes, and address.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/portugal-companies-company

        Args:
            company: 9-digit Portuguese NIPC/NIF (e.g. '500697256'), Racius slug, or racius.com URL.
        """
        body = {
            "company": company,
        }
        return self._client.request(
            "POST",
            "/v1/portugal_companies/company",
            json=_drop_none(body),
        )


class SingaporeAcra:
    """Singapore ACRA: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        letter: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Singapore ACRA registered companies and UENs.

        Search Singapore ACRA corporate entities by company name with UEN, status, SSIC codes,
        and addresses.

        Credits: 2 per page of up to 100 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/singapore-acra-search

        Args:
            query: Company name keyword or UEN to search.
            letter: Optional A-Z or 'OTHERS' dataset shard override (auto-inferred from query's first
                character when omitted).
            limit: Companies to return per page (1-100). (default 20, 1..100)
            offset: Pagination offset (0-10000). (default 0, 0..10000)
        """
        body = {
            "query": query,
            "letter": letter,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/singapore_acra/search", json=_drop_none(body))

    def company(
        self,
        *,
        uen: str,
        letter: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up a Singapore ACRA corporate entity by UEN.

        Fetch Singapore ACRA company details by UEN (optionally pass first letter of company
        name for 1-call lookup).

        Credits: 2 (an unknown UEN and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/singapore-acra-company

        Args:
            uen: Singapore Unique Entity Number (UEN), e.g. '200809332W'.
            letter: Optional starting letter of the company name for 1-call direct shard lookup (scans all
                shards when omitted).
        """
        body = {
            "uen": uen,
            "letter": letter,
        }
        return self._client.request("POST", "/v1/singapore_acra/company", json=_drop_none(body))


class SwitzerlandZefix:
    """Switzerland Companies (ZEFIX): https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        active_only: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Swiss companies in ZEFIX by name or UID.

        Search Switzerland's Federal Commercial Register (ZEFIX) by company name or CHE UID.

        Credits: 2 per page of up to 100 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/switzerland-zefix-search

        Args:
            query: Swiss company name or UID to search.
            active_only: Only return currently active entities (set false to include dissolved/deleted
                companies). (default true)
            limit: Companies per page (1-100). (default 20, 1..100)
            offset: Pagination offset (0-5000). (default 0, 0..5000)
        """
        body = {
            "query": query,
            "active_only": active_only,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/switzerland_zefix/search", json=_drop_none(body))

    def company(
        self,
        *,
        identifier: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Swiss ZEFIX company profile by EHRAID or CHE UID.

        Fetch complete Swiss ZEFIX company profile: UID, CHID, purpose, address, audit firms,
        and former names.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/switzerland-zefix-company

        Args:
            identifier: ZEFIX numeric EHRAID (e.g. '372098') or Swiss UID (e.g. 'CHE-103.867.266').
        """
        body = {
            "identifier": identifier,
        }
        return self._client.request("POST", "/v1/switzerland_zefix/company", json=_drop_none(body))


class Thomasnet:
    """Industrial Suppliers: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        mode: Optional[Union[Literal["all", "name"], str]] = None,
        area: Optional[str] = None,
        page: Optional[int] = None,
        max_results: Optional[int] = None,
        exclude_ids: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find industrial suppliers by product, service or company name on ThomasNet.

        Suppliers on ThomasNet, in ThomasNet's own relevance order.

        One page (32) by default: name, type with its label, tier, phone,
        website, full address with coordinates, annual-sales range, employee
        range, year founded, the matched heading and brands. Sponsored
        placements are marked (`sponsored`, `sponsoredPosition`) and keep
        their slots. ThomasNet walls page 2 and later behind registration
        (a 503 here, never page 1 repeated); set max_results to collect
        instead (at most 160 per call): the first page of each coverage
        area, deduped, with exclude_ids skipping suppliers you already
        hold. The call stops inside the edge timeout and returns
        `truncated: true` with the suppliers it has; a larger run is the
        same operation on `POST /v1/async/jobs`. An empty page is not
        charged.

        Credits: 22 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/thomasnet-search

        Args:
            query: Product, service or company-name search term.
            mode: 'all' = products/services; 'name' = company names. (default 'all')
            area: Coverage-area code: NA = all of North America, or a region code (NT, GT, CN, CS, DN, UN,
                NO, SO, EP, WP, IL, MI, ON, QC). (default 'NA')
            page: Results page, 32 per page (with max_results, ignored). ThomasNet walls page 2 and later
                behind registration, so a page beyond 1 answers 503. (default 1, 1..500)
            max_results: Collect this many suppliers. Past the first 32 a collection renders each coverage area's
                first page (one render per 32 asked), deduped. It stops at the time budget and sets
                truncated when it could not finish.
            exclude_ids: tgramsId values to skip (max_results only).
        """
        body = {
            "query": query,
            "mode": mode,
            "area": area,
            "page": page,
            "max_results": max_results,
            "exclude_ids": exclude_ids,
        }
        return self._client.request("POST", "/v1/thomasnet/search", json=_drop_none(body))

    def profile(
        self,
        *,
        url: Optional[str] = None,
        slug: Optional[str] = None,
        tgrams_id: Optional[str] = None,
        include_emails: Optional[bool] = None,
        include_families: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One ThomasNet supplier's full company profile.

        Everything ThomasNet publishes about one supplier.

        The search fields plus the company's own description, headings, product families,
        brands, personnel with titles, social profiles, certification totals, products and
        capabilities, news and whitepapers. Set include_emails to also collect the emails the
        supplier publishes on its own website (each with its source page) and emailsStatus. The
        anonymous profile carries certification totals, not the certificate list, and no branch
        locations; both are returned when ThomasNet includes them.

        Credits: 22 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/thomasnet-profile

        Args:
            url: A ThomasNet company profile link, as in a search result's profileUrl. Give this, slug,
                or tgrams_id.
            slug: The profile slug, e.g. siemens-corporation-10035100.
            tgrams_id: The supplier's ThomasNet id (tgramsId), as in a search result.
            include_emails: Also visit the supplier's own website (home, contact and about pages) and return the
                emails published there, each with the page it appears on, plus emailsStatus. Slower;
                nothing is guessed. (default false)
            include_families: Include families, the supplier's product family capability list. (default true)
        """
        body = {
            "url": url,
            "slug": slug,
            "tgrams_id": tgrams_id,
            "include_emails": include_emails,
            "include_families": include_families,
        }
        return self._client.request("POST", "/v1/thomasnet/profile", json=_drop_none(body))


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

        One page (20) of Trustpilot reviews.

        This call can take several seconds. The answer carries the business name, TrustScore,
        total reviews, and each review's rating (1-5), title, body, author and date.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trustpilot-reviews

        Args:
            domain: Company domain, website URL, or Trustpilot review URL (e.g. 'www.spotify.com' or
                'https://www.trustpilot.com/review/www.spotify.com').
            page: Review page. (default 1, 1..500)
        """
        body = {
            "domain": domain,
            "page": page,
        }
        return self._client.request("POST", "/v1/trustpilot/reviews", json=_drop_none(body))


class UkCharities:
    """UK Charity Commission: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search registered charities in England & Wales.

        Search UK Charity Commission records by name, keyword, or charity number.

        Credits: 2 per page of up to 50 charities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-charities-search

        Args:
            query: Charity name, keyword, or charity number.
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Charities per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/uk_charities/search", json=_drop_none(body))

    def charity(
        self,
        *,
        identifier: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full UK charity financials, trustees, and contact info.

        Fetch complete UK Charity Commission overview and contact details by org number, charity
        number, or URL.

        Credits: 2 (an unknown charity and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-charities-charity

        Args:
            identifier: UK Charity Commission organisation number (e.g. '5024327'), charity number (e.g.
                '1147420'), or detail URL.
        """
        body = {
            "identifier": identifier,
        }
        return self._client.request("POST", "/v1/uk_charities/charity", json=_drop_none(body))


class UkContracts:
    """UK Contracts Finder: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        stage: Optional[Union[Literal["planning", "tender", "award"], str]] = None,
        published_from: Optional[str] = None,
        published_to: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search UK Government Contracts Finder OCDS procurement notices.

        Search published UK public-sector tenders, planning notices, and contract awards (OCDS).

        Credits: 2 per page of up to 100 notices (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-contracts-search

        Args:
            query: Optional keyword filter applied to title, description, buyer, and CPV description.
            stage: Optional OCDS procurement stage ('planning', 'tender', or 'award').
            published_from: Optional earliest publication date (YYYY-MM-DD or ISO timestamp).
            published_to: Optional latest publication date (YYYY-MM-DD or ISO timestamp).
            cursor: Pagination cursor returned as next_cursor from a previous call.
            limit: Notices per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "stage": stage,
            "published_from": published_from,
            "published_to": published_to,
            "cursor": cursor,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/uk_contracts/search", json=_drop_none(body))

    def notice(
        self,
        *,
        notice_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full UK Contracts Finder OCDS notice by UUID or URL.

        Fetch full UK Contracts Finder OCDS notice with buyer/supplier parties, contacts, CPV
        codes, and documents.

        Credits: 2 (an unknown notice and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-contracts-notice

        Args:
            notice_id: Notice UUID (e.g. '63fe71d2-7766-4567-9e62-058c7379cf54') or
                contractsfinder.service.gov.uk URL.
        """
        body = {
            "notice_id": notice_id,
        }
        return self._client.request("POST", "/v1/uk_contracts/notice", json=_drop_none(body))


class UsAttorneys:
    """US Attorneys: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        state: Union[Literal["CA", "FL", "NY", "TX", "PA", "OH", "NC", "CO"], str],
        last_name: Optional[str] = None,
        first_name: Optional[str] = None,
        city: Optional[str] = None,
        firm: Optional[str] = None,
        bar_number: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[t.UsAttorneysSearchResponse]":
        """Search US licensed attorneys across CA, FL, NY, TX, PA, OH, NC, and CO state bars.

        Search official US state bar and court registries by state, name, city, firm, or bar
        number.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-attorneys-search

        Args:
            state: Two-letter US state code: CA, FL, NY, TX, PA, OH, NC, or CO.
            last_name: Attorney last name.
            first_name: Attorney first name.
            city: Practice city.
            firm: Law firm or employer name (NY).
            bar_number: State bar / registration number.
            limit: Maximum attorneys to return (1-200). (default 25, 1..200)
            offset: Pagination offset (NY, FL, PA). (default 0, 0..10000)
        """
        body = {
            "state": state,
            "last_name": last_name,
            "first_name": first_name,
            "city": city,
            "firm": firm,
            "bar_number": bar_number,
            "limit": limit,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/us_attorneys/search", json=_drop_none(body))


class UsCongress:
    """US Congress Disclosures: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def disclosures(
        self,
        *,
        year: Optional[int] = None,
        query: Optional[str] = None,
        state: Optional[str] = None,
        filing_type: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.UsCongressDisclosuresResponse]":
        """Search US House financial disclosures and congressional stock trade (PTR) filings.

        Search official US House Clerk financial disclosure filings and Periodic Transaction
        Reports (stock trades).

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-congress-disclosures

        Args:
            year: Filing year (2014-present). Defaults to the current calendar year.
            query: Optional member name substring filter (first or last name, case-insensitive).
            state: Optional 2-letter US state code (e.g. 'CA', 'TX') or full district code (e.g. 'CA11',
                'MO04').
            filing_type: Optional filing type code: 'P' (Periodic Transaction Report / stock trades), 'O'
                (Annual), 'A' (Amendment), 'C' (Candidate), 'W'/'X' (Extension), 'T' (Termination).
            limit: Maximum filings to return (1-250). (default 50, 1..250)
        """
        body = {
            "year": year,
            "query": query,
            "state": state,
            "filing_type": filing_type,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/us_congress/disclosures", json=_drop_none(body))


class UsEntities:
    """US Entities: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        state: Optional[Union[Literal["CO", "NY"], str]] = None,
        query: Optional[str] = None,
        entity_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Secretary of State business entity registries (CO, NY).

        Search official US Secretary of State corporate and LLC registries (Colorado SOS and New
        York DOS).

        Credits: 2 per search of up to 100 entities (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/us-entities-search

        Args:
            state: US state registry (`CO` or `NY`). (default 'CO')
            query: Company name or keyword.
            entity_id: Exact state entity/DOS ID.
            limit: Maximum entities to return (1-100). (default 20, 1..100)
        """
        body = {
            "state": state,
            "query": query,
            "entity_id": entity_id,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/us_entities/search", json=_drop_none(body))


class UsLicenses:
    """US Licenses: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        state: Optional[Union[Literal["TX", "WA", "CO", "CT", "NYC", "CHI"], str]] = None,
        query: Optional[str] = None,
        license_number: Optional[str] = None,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US state contractor & professional license registries (TX, WA, CO, CT, NYC, Chicago).

        Search official US state contractor and professional license registries (Texas,
        Washington, Colorado, Connecticut, New York City and Chicago), one per call.

        Credits: 2 per search of up to 100 licenses (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/us-licenses-search

        Args:
            state: US registry (`TX`, `WA`, `CO`, `CT`, `NYC`, or `CHI`). (default 'TX')
            query: Business name, license type, or keyword.
            license_number: Exact license number.
            city: Optional city filter.
            limit: Maximum licenses to return (1-100). (default 20, 1..100)
        """
        body = {
            "state": state,
            "query": query,
            "license_number": license_number,
            "city": city,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/us_licenses/search", json=_drop_none(body))


class UsNonprofits:
    """US Nonprofits (IRS 990): https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        state: Optional[str] = None,
        ntee_id: Optional[int] = None,
        subsection_code: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US IRS 501(c) tax-exempt nonprofits by name, state, or NTEE code.

        Search 1.8M+ US IRS tax-exempt nonprofits with EIN, city, state, NTEE code, and 501(c)
        subsection.

        Credits: 2 per page of organizations (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-nonprofits-search

        Args:
            query: Nonprofit name, keyword, or EIN.
            state: Optional 2-letter US state code (e.g. 'CA', 'NY', 'DC').
            ntee_id: Optional NTEE major group code (1-10).
            subsection_code: Optional IRS 501(c) subsection code (e.g. 3 for 501(c)(3)).
            page: 0-based page number (0-100). (default 0, 0..100)
        """
        body = {
            "query": query,
            "state": state,
            "ntee_id": ntee_id,
            "subsection_code": subsection_code,
            "page": page,
        }
        return self._client.request("POST", "/v1/us_nonprofits/search", json=_drop_none(body))

    def organization(
        self,
        *,
        ein: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full US nonprofit profile and multi-year IRS Form 990 financials by EIN.

        Fetch the IRS nonprofit profile and Form 990 revenue, expenses, assets, liabilities, and
        filing PDFs by EIN.

        Credits: 2 (an unknown EIN and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-nonprofits-organization

        Args:
            ein: 9-digit US EIN (e.g. '53-0196605' or '530196605') or ProPublica organization URL.
        """
        body = {
            "ein": ein,
        }
        return self._client.request(
            "POST",
            "/v1/us_nonprofits/organization",
            json=_drop_none(body),
        )


class UsPermits:
    """US Permits: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        city: Optional[Union[Literal["NYC", "CHI", "AUS", "SEA", "SF"], str]] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US municipal building permits (NYC, CHI, AUS, SEA, SF).

        Search official municipal building permits across New York City, Chicago, Austin,
        Seattle, and San Francisco.

        Credits: 2 per search of up to 100 permits (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/us-permits-search

        Args:
            city: US city (`NYC`, `CHI`, `AUS`, `SEA`, or `SF`). (default 'AUS')
            query: Work description, street, or contractor keyword.
            limit: Maximum permits to return (1-100). (default 20, 1..100)
        """
        body = {
            "city": city,
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/us_permits/search", json=_drop_none(body))


class Usaspending:
    """USASpending: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def awards(
        self,
        *,
        keyword: str,
        award_types: Optional[List[str]] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Federal contract and grant awards.

        Search official USASpending federal contract and grant awards by keyword and award type.

        Credits: 2 per page of up to 100 awards (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/usaspending-awards

        Args:
            keyword: Search keyword for federal contract/grant awards.
            award_types: Award type codes (default `['A','B','C','D']` for contracts).
            limit: Maximum awards per page (1-50). (default 20, 1..50)
            page: 1-based page number. (default 1, 1..100)
        """
        body = {
            "keyword": keyword,
            "award_types": award_types,
            "limit": limit,
            "page": page,
        }
        return self._client.request("POST", "/v1/usaspending/awards", json=_drop_none(body))


class WebsiteContacts:
    """Website Contacts: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def extract(
        self,
        *,
        url: str,
        verify_emails: Optional[bool] = None,
        max_emails: Optional[int] = None,
        max_phones: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find the emails, phone numbers and social links a business publishes on its website.

        Read a business website's home page and its contact and about pages for the emails,
        phone numbers and social profile links published there.

        Credits: 2 per website (a site with no published contact details and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/website-contacts-extract

        Args:
            url: Public website URL or domain (e.g. 'https://www.python.org' or 'stripe.com').
            verify_emails: Check that each email's domain accepts mail (a DNS MX lookup). (default true)
            max_emails: Maximum emails to return (1-50). (default 20, 1..50)
            max_phones: Maximum phone numbers to return (1-30). (default 10, 1..30)
        """
        body = {
            "url": url,
            "verify_emails": verify_emails,
            "max_emails": max_emails,
            "max_phones": max_phones,
        }
        return self._client.request("POST", "/v1/contacts/extract", json=_drop_none(body))


class Ycombinator:
    """Y Combinator Directory: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def companies(
        self,
        *,
        query: Optional[str] = None,
        batch: Optional[str] = None,
        industry: Optional[str] = None,
        is_hiring: Optional[bool] = None,
        top_company: Optional[bool] = None,
        status: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.YCombinatorCompaniesResponse]":
        """Search Y Combinator startups by keyword, batch, industry, hiring status and stage.

        Search 5,000+ Y Combinator companies via YC's live directory index.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ycombinator-companies

        Args:
            query: Optional search keyword (e.g. 'ai', 'fintech', 'developer tools').
            batch: Optional YC batch filter (e.g. 'Fall 2026', 'Summer 2025', 'W24', 'S23').
            industry: Optional YC industry facet (e.g. 'B2B', 'Fintech', 'Healthcare', 'Consumer').
            is_hiring: Filter to YC startups currently hiring (true/false).
            top_company: Filter to YC Top Companies (true/false).
            status: Optional company status ('Active', 'Public', 'Acquired', 'Inactive').
            page: Result page number (1-100). (default 1, 1..100)
            limit: Maximum YC companies to return per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "batch": batch,
            "industry": industry,
            "is_hiring": is_hiring,
            "top_company": top_company,
            "status": status,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ycombinator/companies", json=_drop_none(body))


class AsyncBbb:
    """BBB: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        location: Optional[str] = None,
        accredited_only: Optional[bool] = None,
        min_rating: Optional[Union[t.MinRating, str]] = None,
        sort: Optional[Union[Literal["Relevance", "Distance", "Rating", "AToZ", "ZToA"], str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Better Business Bureau (BBB) business directory.

        Search BBB businesses in the US and Canada with ratings, accreditation, phones, and
        categories.

        Credits: 2 per page of up to 50 businesses (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bbb-search

        Args:
            query: Business name, service, or category (e.g. 'plumber', 'roofing').
            location: US or Canadian city, state/province, or postal code (e.g. 'Austin, TX').
            accredited_only: When true, return only BBB Accredited businesses. (default false)
            min_rating: Filter by BBB letter grade.
            sort: Result sort order. (default 'Relevance')
            page: Result page (1-based). (default 1, 1..50)
            page_size: Businesses per page (1-50). (default 15, 1..50)
        """
        body = {
            "query": query,
            "location": location,
            "accredited_only": accredited_only,
            "min_rating": min_rating,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/bbb/search", json=_drop_none(body))

    async def business(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full BBB business profile with principals, website, rating, and complaint counts.

        Fetch a complete BBB business profile from its BBB profile URL or path.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bbb-business

        Args:
            url: BBB business profile URL or relative path (e.g. '/us/tx/austin/profile/...').
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/bbb/business", json=_drop_none(body))

    async def reviews(
        self,
        *,
        url: Optional[str] = None,
        business_id: Optional[str] = None,
        bbb_id: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read paginated customer reviews for a BBB business.

        Fetch paginated customer reviews and business responses for a BBB business.

        Credits: 2 per page of up to 50 reviews (an empty page, an unknown profile and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/bbb-reviews

        Args:
            url: BBB business profile URL (business_id and bbb_id are extracted automatically).
            business_id: BBB businessId when url is omitted.
            bbb_id: Local BBB bureau ID (bbbId) when url is omitted.
            page: Review page (1-based). (default 1, 1..100)
            page_size: Reviews per page (1-50). (default 10, 1..50)
        """
        body = {
            "url": url,
            "business_id": business_id,
            "bbb_id": bbb_id,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/bbb/reviews", json=_drop_none(body))


class AsyncBrazilCnpj:
    """Brazil CNPJ: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def lookup(
        self,
        *,
        cnpj: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Lookup a Brazilian company by 14-digit CNPJ (Receita Federal).

        Look up a Brazilian company by 14-digit CNPJ in Receita Federal, returning status, CNAE
        activity, address, and partners.

        Credits: 2 per company (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/brazil-cnpj-lookup

        Args:
            cnpj: 14-digit Brazilian CNPJ (digits or formatted).
        """
        body = {
            "cnpj": cnpj,
        }
        return await self._client.request("POST", "/v1/brazil_cnpj/lookup", json=_drop_none(body))


class AsyncBusinessesForSale:
    """Businesses for sale: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def empireflippers_listings(
        self,
        *,
        status: Optional[Union[Literal["for_sale", "sold", "pending_sold"], str]] = None,
        monetization: Optional[str] = None,
        niche: Optional[str] = None,
        query: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
        include_monthly: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Empire Flippers: online businesses for sale or sold.

        One page of Empire Flippers listings, newest first: asking price, monthly and annual
        revenue and net profit, profit margin, the multiple (monthly and annual, on SDE or net
        profit), business model, niche, platforms, MRR and churn for SaaS, age, the seller's
        summary, risks, opportunities, reason for sale, and a link. `sold` lists businesses
        already sold, with the asking price and multiple they were listed at (the sale price is
        not published).

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/empireflippers-listings

        Args:
            status: `for_sale`, `sold` (comparables: asking price and multiple at sale) or `pending_sold`.
                (default 'for_sale')
            monetization: One business model as the marketplace names it: `SaaS`, `eCommerce`, `Amazon FBA`,
                `Subscription`, `Application`, `Display Advertising`, `Affiliate`, `Service`, `Agency`,
                `Newsletter`, `Digital Product`.
            niche: One niche: `Business`, `Technology`, `Health & Fitness`, `Home`.
            query: Words in the title or summary.
            min_price: Lowest asking price in USD.
            max_price: Highest asking price in USD.
            page: Page number. (default 1, 1..200)
            limit: Listings per page. (default 50, 1..200)
            include_monthly: Add each listing's monthly revenue, expenses and profit. (default false)
        """
        body = {
            "status": status,
            "monetization": monetization,
            "niche": niche,
            "query": query,
            "min_price": min_price,
            "max_price": max_price,
            "page": page,
            "limit": limit,
            "include_monthly": include_monthly,
        }
        return await self._client.request(
            "POST",
            "/v1/businesses_for_sale/empireflippers",
            json=_drop_none(body),
        )


class AsyncCaliforniaBar:
    """California State Bar: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search California State Bar licensed attorneys.

        Search California State Bar attorneys by name or Bar number with license status, city,
        and admission date.

        Credits: 2 per call of up to 100 attorneys (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/california-bar-search

        Args:
            query: Attorney name or California Bar number (e.g. 'Smith', '230000').
            limit: Maximum attorneys to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/california_bar/search", json=_drop_none(body))

    async def attorney(
        self,
        *,
        bar_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full California State Bar attorney profile with email and history.

        Fetch complete California State Bar profile: status, email, address, phone, law school,
        and status/disciplinary history.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/california-bar-attorney

        Args:
            bar_number: California State Bar number (e.g. '230000').
        """
        body = {
            "bar_number": bar_number,
        }
        return await self._client.request("POST", "/v1/california_bar/attorney", json=_drop_none(body))


class AsyncCapterra:
    """Capterra: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Capterra product search.

        Software products matching a name, as Capterra's search lists them.

        Each row carries the `product_id` that `POST /v1/capterra/reviews` takes, the name,
        Capterra's average rating and review count, the short description, logo and links. No
        match is an empty list and is not charged.

        Credits: 2 (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/capterra-search

        Args:
            query: Product or company name, as you would type it into Capterra's search box.
            limit: Most products to return. (default 10, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/capterra/search", json=_drop_none(body))

    async def reviews(
        self,
        *,
        product: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Capterra product reviews, 25 a page.

        One page (25) of a product's reviews, newest first, with its ratings.

        The product block carries the overall rating, the review count and the
        ease-of-use, features, customer-support and value-for-money averages.
        Each review carries its overall and detailed ratings (likelihood to
        recommend is 0-10), title, text, pros, cons, reviewer (name, job
        title, industry, company size, time used), incentive and channel, and
        the products considered or switched from. `source` says where the
        review was written: Capterra's page also shows reviews written on G2,
        and labels them. `summary_only` reviews carry a one-paragraph
        `summary` instead of title, pros and cons. An unknown product is a 404
        and a page past the last one is empty; neither is charged.

        Credits: 2 per page of 25 (an unknown product, a page past the last one and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/capterra-reviews

        Args:
            product: The product's Capterra id (`product_id` from `POST /v1/capterra/search`, the number in
                `capterra.com/p/<id>/<name>/`) or its Capterra link.
            page: Review page, 25 reviews each. (default 1, 1..1000)
        """
        body = {
            "product": product,
            "page": page,
        }
        return await self._client.request("POST", "/v1/capterra/reviews", json=_drop_none(body))


class AsyncCfpb:
    """CFPB Consumer Complaints: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        company: Optional[str] = None,
        product: Optional[str] = None,
        state: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        has_narrative: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US CFPB consumer complaints against banks, lenders, and fintechs.

        Search US CFPB consumer financial complaints by keyword, company, product, state, and
        date range.

        Credits: 2 per page of up to 100 complaints (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cfpb-search

        Args:
            query: Free-text search term across complaint narratives and metadata.
            company: Exact or partial financial company name (e.g. 'WELLS FARGO & COMPANY', 'EQUIFAX, INC.').
            product: Optional CFPB product category (e.g. 'Credit card', 'Mortgage', 'Checking or savings
                account').
            state: Optional 2-letter US state code (e.g. 'CA', 'NY', 'TX').
            date_from: Optional earliest date received (YYYY-MM-DD).
            date_to: Optional latest date received (YYYY-MM-DD).
            has_narrative: Only return complaints with published consumer narratives. (default false)
            limit: Complaints per page (1-100). (default 20, 1..100)
            offset: Pagination offset (0-9900). (default 0, 0..9900)
        """
        body = {
            "query": query,
            "company": company,
            "product": product,
            "state": state,
            "date_from": date_from,
            "date_to": date_to,
            "has_narrative": has_narrative,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/cfpb/search", json=_drop_none(body))

    async def complaint(
        self,
        *,
        complaint_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a single US CFPB consumer complaint record by ID.

        Fetch complete CFPB complaint details including product, issue, consumer narrative, and
        company response.

        Credits: 2 (an unknown complaint and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cfpb-complaint

        Args:
            complaint_id: Numeric CFPB complaint ID (e.g. '9995967') or detail URL.
        """
        body = {
            "complaint_id": complaint_id,
        }
        return await self._client.request("POST", "/v1/cfpb/complaint", json=_drop_none(body))


class AsyncClutch:
    """Clutch: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def directory(
        self,
        *,
        category: Optional[str] = None,
        url: Optional[str] = None,
        page: Optional[int] = None,
        min_budget: Optional[str] = None,
        hourly_rate: Optional[str] = None,
        agency_size: Optional[str] = None,
        min_reviews: Optional[int] = None,
        sort_by: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Clutch.co B2B agency directory listings (up to 50 per page).

        One page (up to 50) of B2B agencies from a Clutch.co directory category.

        Give a `category` path (such as ``developers``, ``developers/new-york``,
        ``us/developers``, ``agencies/digital-marketing``, ``seo-firms``) or a full
        Clutch.co directory `url`, plus optional `min_budget`, `hourly_rate`,
        `agency_size`, `min_reviews`, `sort_by`, and `page`. Each row includes
        `provider_id`, `name`, `slug`, `url`, clean decoded `website`, `rating`,
        `review_count`, verification tier, `min_project_size`, `hourly_rate`,
        `employees`, `location`, `services` mix, and `description`.

        Empty pages, unknown categories (404), and 503 refusals are not billed.

        Credits: 2 per page of up to 80 (an empty page, an unknown category and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/clutch-directory

        Args:
            category: Clutch.co directory category path (e.g. 'developers', 'developers/new-york',
                'us/developers', 'agencies/digital-marketing').
            url: A clutch.co directory page URL (alternative to category).
            page: Result page (1-1000, up to 50 agencies per page). (default 1, 1..1000)
            min_budget: Minimum project budget filter (e.g. '10000', '25000', '50000').
            hourly_rate: Hourly rate filter (e.g. '25-49', '50-99', '100-149').
            agency_size: Company size filter (e.g. '10-49', '50-249', '250-999').
            min_reviews: Minimum verified review count.
            sort_by: Optional Clutch.co sort order (e.g. 'reviews', 'rating', 'hourly_rate').
        """
        body = {
            "category": category,
            "url": url,
            "page": page,
            "min_budget": min_budget,
            "hourly_rate": hourly_rate,
            "agency_size": agency_size,
            "min_reviews": min_reviews,
            "sort_by": sort_by,
        }
        return await self._client.request("POST", "/v1/clutch/directory", json=_drop_none(body))

    async def search(
        self,
        *,
        query: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Clutch.co for matching B2B companies and directory categories.

        Search Clutch.co by keyword or company name.

        Returns matching `companies` (with `slug` to feed into `/v1/clutch/company`
        or `/v1/clutch/reviews`, rating, and review count) and matching directory
        `categories` (with `path` to feed into `/v1/clutch/directory`). Empty
        answers are not billed.

        Credits: 1 (no matches and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clutch-search

        Args:
            query: Agency name, technology, or service keyword.
        """
        body = {
            "query": query,
        }
        return await self._client.request("POST", "/v1/clutch/search", json=_drop_none(body))

    async def company(
        self,
        *,
        slug: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Clutch.co B2B company profile in full.

        Full profile of one Clutch.co B2B agency by `slug` or profile `url`.

        Includes clean decoded `website`, `phone`, `address`, `founded` year,
        `rating`, `review_count`, verification tier, `min_project_size`,
        `hourly_rate`, `employees`, `locations_summary`, `languages_summary`,
        `timezones_summary`, `social_links`, `certifications`, `service_lines`
        with percentage splits, `industries`, `client_sizes`, and `focus_areas`.
        Unknown companies return 404 and are not billed.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/clutch-company

        Args:
            slug: Company slug after /profile/ in a Clutch.co link (e.g. 'bairesdev').
            url: A clutch.co/profile/<slug> URL.
        """
        body = {
            "slug": slug,
            "url": url,
        }
        return await self._client.request("POST", "/v1/clutch/company", json=_drop_none(body))

    async def reviews(
        self,
        *,
        slug: Optional[str] = None,
        url: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Verified B2B client reviews of a Clutch.co company.

        One page (up to 10) of verified B2B client reviews for a Clutch.co company.

        Give `slug` or profile `url`, plus `page` (1-indexed). Each review carries
        `review_id`, `title`, `date`, overall `rating` and sub-ratings (`quality`,
        `schedule`, `cost`, `willing_to_refer`), `quote`, `summary`, `feedback`,
        `services`, `project_size`, `project_length`, and reviewer details
        (`reviewer_title`, `reviewer_name`, `reviewer_industry`, `reviewer_location`,
        `reviewer_company_size`, `review_type`, `verified`). Empty pages and
        unknown companies (404) are not billed.

        Credits: 2 per page of 10 (an empty page, an unknown company and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/clutch-reviews

        Args:
            slug: Company slug after /profile/ in a Clutch.co link (e.g. 'bairesdev').
            url: A clutch.co/profile/<slug> URL.
            page: Review page (1-500, 10 reviews per page). (default 1, 1..500)
        """
        body = {
            "slug": slug,
            "url": url,
            "page": page,
        }
        return await self._client.request("POST", "/v1/clutch/reviews", json=_drop_none(body))


class AsyncCmsHospitals:
    """CMS US Hospitals: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        state: Optional[str] = None,
        city: Optional[str] = None,
        hospital_type: Optional[str] = None,
        overall_rating: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CmsHospitalsSearchResponse]":
        """Search 5,400+ US Medicare hospitals with phones, star ratings, ownership and quality metrics.

        Search official US CMS Hospital General Information records by state, name, city, type,
        and rating.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cms-hospitals-search

        Args:
            query: Hospital name keyword (e.g. `Mayo`, `Mount Sinai`, `Memorial`).
            state: 2-letter US state abbreviation (e.g. `NY`, `CA`, `TX`, `FL`).
            city: Optional US city filter (e.g. `Boston`, `Chicago`).
            hospital_type: Optional facility type filter (e.g. `Acute Care`, `Critical Access`, `Childrens`).
            overall_rating: Optional CMS Overall Star Rating filter (1-5).
            offset: Zero-based pagination offset. (default 0, 0..20000)
            limit: Hospitals per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "state": state,
            "city": city,
            "hospital_type": hospital_type,
            "overall_rating": overall_rating,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/cms_hospitals/search", json=_drop_none(body))


class AsyncCodeViolations:
    """Code Violations: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        status: Optional[Union[Literal["OPEN", "COMPLIED", "NO ENTRY"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Chicago municipal building code violations.

        Search official Chicago municipal building code violations and inspector comments.

        Credits: 2 per search of up to 100 violations (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/code-violations-search

        Args:
            query: Address, ordinance, or violation keyword.
            status: Optional violation status filter.
            limit: Maximum violations to return (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "status": status,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/code_violations/search", json=_drop_none(body))


class AsyncComexstat:
    """Brazil ComexStat: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def trade(
        self,
        *,
        flow: Optional[Union[Literal["export", "import"], str]] = None,
        period_from: Optional[str] = None,
        period_to: Optional[str] = None,
        details: Optional[List[Union[Literal["country", "economicBlock", "state", "via", "urf", "ncm", "subHeading", "heading", "chapter"], str]]] = None,
        country_ids: Optional[List[str]] = None,
        state_ids: Optional[List[str]] = None,
        ncm_codes: Optional[List[str]] = None,
        heading_codes: Optional[List[str]] = None,
        month_detail: Optional[bool] = None,
        language: Optional[Union[Literal["en", "pt", "es"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Query Brazil import/export trade flows (USD FOB & KG) from ComexStat.

        Query MDIC ComexStat bilateral import/export totals by country, state, NCM/HS code or
        port.

        Credits: 2 per call of up to 500 rows (no rows and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/comexstat-trade

        Args:
            flow: Trade flow direction ('export' or 'import'). (default 'export')
            period_from: Start year-month in YYYY-MM format (e.g. '2026-01'). (default '2026-01')
            period_to: End year-month in YYYY-MM format (e.g. '2026-10'). (default '2026-10')
            details: Breakdown dimensions (default: ['country']).
            country_ids: Optional ComexStat partner country IDs (from /v1/comexstat/metadata).
            state_ids: Optional Brazilian state (UF) IDs.
            ncm_codes: Optional 8-digit NCM commodity codes.
            heading_codes: Optional 4-digit HS heading (SH4) codes.
            month_detail: When true, break down rows by individual month instead of yearly totals. (default false)
            language: Response label language. (default 'en')
            limit: Maximum aggregated rows to return (1-500). (default 50, 1..500)
        """
        body = {
            "flow": flow,
            "period_from": period_from,
            "period_to": period_to,
            "details": details,
            "country_ids": country_ids,
            "state_ids": state_ids,
            "ncm_codes": ncm_codes,
            "heading_codes": heading_codes,
            "month_detail": month_detail,
            "language": language,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/comexstat/trade", json=_drop_none(body))

    async def metadata(
        self,
        *,
        filter_name: Optional[Union[Literal["country", "economicBlock", "state", "via", "urf", "ncm", "subHeading", "heading", "chapter"], str]] = None,
        query: Optional[str] = None,
        language: Optional[Union[Literal["en", "pt", "es"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up ComexStat filter codes and latest release date.

        Look up MDIC ComexStat country, state, NCM/HS code or port IDs plus latest data release
        date.

        Credits: 2 per call of up to 200 codes (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/comexstat-metadata

        Args:
            filter_name: Dimension table to look up. (default 'country')
            query: Optional substring filter on code or label (e.g. 'United', 'coffee', '2710').
            language: Label language. (default 'en')
            limit: Maximum filter values to return (1-200). (default 50, 1..200)
        """
        body = {
            "filter_name": filter_name,
            "query": query,
            "language": language,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/comexstat/metadata", json=_drop_none(body))


class AsyncCompaniesHouse:
    """Companies House: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search UK Companies House by company name or number.

        Search the UK Companies House register (20 companies per page).

        Credits: 2 per page of 20 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-search

        Args:
            query: UK company name or number.
            page: Result page (1-based, 20 companies per page). (default 1, 1..50)
        """
        body = {
            "query": query,
            "page": page,
        }
        return await self._client.request("POST", "/v1/companies_house/search", json=_drop_none(body))

    async def company(
        self,
        *,
        company: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a UK company overview from Companies House.

        Fetch a UK company's status, type, incorporation date, registered office address, and
        SIC codes.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-company

        Args:
            company: UK company number (e.g. '09446231') or Companies House URL.
        """
        body = {
            "company": company,
        }
        return await self._client.request("POST", "/v1/companies_house/company", json=_drop_none(body))

    async def officers(
        self,
        *,
        company: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List directors and secretaries for a UK company.

        Fetch paginated company officers (directors and secretaries) from UK Companies House.

        Credits: 2 per page (an empty page, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-officers

        Args:
            company: UK company number or Companies House URL.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "company": company,
            "page": page,
        }
        return await self._client.request("POST", "/v1/companies_house/officers", json=_drop_none(body))

    async def filings(
        self,
        *,
        company: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List statutory filing history for a UK company.

        Fetch paginated statutory filings (date, form type, description, and PDF link) from UK
        Companies House.

        Credits: 2 per page (an empty page, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/companies-house-filings

        Args:
            company: UK company number or Companies House URL.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "company": company,
            "page": page,
        }
        return await self._client.request("POST", "/v1/companies_house/filings", json=_drop_none(body))


class AsyncCompanyEnrichment:
    """Company Enrichment: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def domain(
        self,
        *,
        company_name: str,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CompanyDomainResponse]":
        """Resolve a company name to its canonical domain and website.

        Resolve a company name to its canonical apex domain, HTTPS website URL, matched company
        name, confidence score (0.0-1.0), optional logo URL, and ranked candidate alternatives.

        Provide an optional two-letter ISO `country` hint (for example `DE`, `FR`,
        `AU`) to prefer regional entities and country-code domains. Social
        networks, directories, and parked domains are filtered out. Returns HTTP
        404 (not billed) when no valid company domain matches.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/company-domain

        Args:
            company_name: Company name to resolve (for example `Stripe`, `Datadog`, `Deutsche Telekom AG`).
            country: Optional ISO 3166-1 alpha-2 country hint (for example `US`, `DE`, `FR`, `AU`) used to
                prefer regional entities and country-code domains.
            limit: Maximum number of alternative candidate domains to return (1-10, default 5). (default 5,
                1..10)
        """
        body = {
            "company_name": company_name,
            "country": country,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/company/domain", json=_drop_none(body))


class AsyncCorporate:
    """Corporate: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def layoffs(
        self,
        *,
        state: Optional[str] = None,
        company: Optional[str] = None,
        city: Optional[str] = None,
        since: Optional[str] = None,
        min_employees: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """WARN Act layoff notices (Texas).

        WARN Act layoff notices filed with the Texas Workforce Commission, by company, city,
        date and employees affected.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/corporate-layoffs

        Args:
            state: US state code (currently `TX` — Texas Workforce Commission WARN feed). (default 'TX')
            company: Optional case-insensitive company name filter.
            city: Optional city name filter.
            since: Optional earliest notice date (`YYYY-MM-DD`).
            min_employees: Optional minimum affected employee count.
            limit: Maximum notices to return (1-200). (default 50, 1..200)
        """
        body = {
            "state": state,
            "company": company,
            "city": city,
            "since": since,
            "min_employees": min_employees,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/corporate/layoffs", json=_drop_none(body))

    async def naics(
        self,
        *,
        code: Optional[str] = None,
        query: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official US Federal NAICS industry code hierarchy & search.

        Look up official US Federal NAICS industry codes and sub-industries by 2-6 digit code or
        description keyword.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/corporate-naics

        Args:
            code: 2- to 6-digit NAICS industry code (e.g. `54`, `5415`, `541511`). Omit to list all 20
                top-level sectors.
            query: Optional keyword filter on NAICS descriptions.
        """
        body = {
            "code": code,
            "query": query,
        }
        return await self._client.request("POST", "/v1/corporate/naics", json=_drop_none(body))


class AsyncDomains:
    """Domains: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def intel(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Domain RDAP registration metadata + live DNS / MX / SPF / DMARC.

        Fetch official IANA RDAP registration metadata (registrar, dates, nameservers, DNSSEC)
        and live DNS / MX / SPF / DMARC security records.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domains-intel

        Args:
            domain: Domain name or URL (e.g. `stripe.com`).
        """
        body = {
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/domains/intel", json=_drop_none(body))

    async def logo(
        self,
        *,
        domain: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Company logo, apple-touch-icon, favicon & og:image resolver.

        Resolve high-res company logo, apple-touch-icon, favicon, and og:image URLs for any
        domain.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/domains-logo

        Args:
            domain: Domain name or URL (e.g. `stripe.com`).
        """
        body = {
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/domains/logo", json=_drop_none(body))


class AsyncEmailVerifier:
    """Email Verifier: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def verify(
        self,
        *,
        email: str,
        check_mailbox: Optional[bool] = None,
    ) -> "ApiResponse[t.EmailVerifyResponse]":
        """Verify a single email address (syntax, MX, SPF, DMARC, optional live mailbox check).

        Validate an email address via RFC syntax, DNS MX/SPF/DMARC lookup, disposable/role
        detection and score.

        Set `check_mailbox: true` to run live mailbox-level deliverability verification (holds
        up to 10 credits and settles from actual cost, minimum 2 credits; requires paid
        credits).

        Credits: 2 for DNS-only checks (default `check_mailbox: false`; no mail is sent and the
        mailbox is not confirmed). With `check_mailbox: true`, holds 10 credits and settles at 2
        to 10 credits (`x-credits-charged` shows what a call cost; requires paid credits).
        Failed requests are free.

        Reference: https://scrapercompany.com/docs/reference/email-verify

        Args:
            email: Email address to validate (e.g. 'satya@microsoft.com').
            check_mailbox: Run live mailbox-level deliverability check (holds up to 10 credits, settled from actual
                cost; requires paid credit). Default false runs fast DNS-only check (2 credits).
                (default false)
        """
        body = {
            "email": email,
            "check_mailbox": check_mailbox,
        }
        return await self._client.request("POST", "/v1/email/verify", json=_drop_none(body))

    async def verify_batch(
        self,
        *,
        emails: List[str],
        check_mailbox: Optional[bool] = None,
    ) -> "ApiResponse[t.EmailVerifyBatchResponse]":
        """Verify up to 100 email addresses (or up to 25 with live mailbox checks).

        Validate up to 100 email addresses with shared per-domain DNS MX/SPF/DMARC caching and
        summary counts.

        Set `check_mailbox: true` to run live mailbox-level deliverability checks for up to 25
        addresses (holds up to 10 credits per email and settles from actual cost, minimum 2
        credits; requires paid credits).

        Credits: 2 for a DNS-only batch of up to 100 emails (default `check_mailbox: false`; no
        mail is sent and no mailbox is confirmed). With `check_mailbox: true` (up to 25 emails),
        holds 10 credits per email and settles at 2 to 10 credits per email (`x-credits-charged`
        shows what a call cost; requires paid credits). Failed requests are free.

        Reference: https://scrapercompany.com/docs/reference/email-verify-batch

        Args:
            emails: List of 1-100 email addresses to validate (max 25 when check_mailbox=true).
            check_mailbox: Run live mailbox-level deliverability checks (max 25 emails; holds up to 10
                credits/email, settled from actual cost; requires paid credit). (default false)
        """
        body = {
            "emails": emails,
            "check_mailbox": check_mailbox,
        }
        return await self._client.request("POST", "/v1/email/verify_batch", json=_drop_none(body))


class AsyncEpaEcho:
    """EPA ECHO: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def facilities(
        self,
        *,
        name: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        zip_code: Optional[str] = None,
        naics: Optional[str] = None,
        significant_noncompliance_only: Optional[bool] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US EPA-regulated industrial facilities and compliance history.

        Search 1.5M+ US industrial facilities in EPA ECHO by name, city, state, ZIP, NAICS, or
        noncompliance flag.

        Credits: 2 per page of up to 100 facilities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/epa-echo-facilities

        Args:
            name: Facility or operator name substring.
            city: US city name (e.g. 'Boston', 'Houston').
            state: 2-letter US state code (e.g. 'MA', 'TX', 'CA').
            zip_code: 5-digit US ZIP code.
            naics: NAICS industry code prefix (e.g. '325' chemical manufacturing).
            significant_noncompliance_only: When true, return only facilities with quarters in noncompliance. (default false)
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Facilities per page (1-100). (default 20, 1..100)
        """
        body = {
            "name": name,
            "city": city,
            "state": state,
            "zip_code": zip_code,
            "naics": naics,
            "significant_noncompliance_only": significant_noncompliance_only,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/epa_echo/facilities", json=_drop_none(body))

    async def facility(
        self,
        *,
        registry_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read an EPA ECHO Detailed Facility Report (DFR) by Registry ID.

        Fetch Detailed Facility Report permits, NAICS classifications, and statute-level
        enforcement summaries.

        Credits: 2 (an unknown facility and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/epa-echo-facility

        Args:
            registry_id: Numeric EPA FRS Registry ID (e.g. '3602345822') or echo.epa.gov DFR URL.
        """
        body = {
            "registry_id": registry_id,
        }
        return await self._client.request("POST", "/v1/epa_echo/facility", json=_drop_none(body))


class AsyncEstoniaCompanies:
    """Estonia Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Estonian companies in the e-Business Register (Äriregister).

        Search Estonian legal entities by name or registry code in Äriregister.

        Credits: 2 per call of up to 50 companies (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/estonia-companies-search

        Args:
            query: Company name or 8-digit Estonian registry code.
            limit: Maximum companies to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/estonia_companies/search", json=_drop_none(body))

    async def company(
        self,
        *,
        reg_code: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Estonian Äriregister company profile by registry code or URL.

        Fetch complete Estonian Äriregister profile: EUID, LEI, legal form, share capital, VAT
        number, address, phone, and website.

        Credits: 2 (an unknown registry code and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/estonia-companies-company

        Args:
            reg_code: Estonian 8-digit registry code (e.g. '17449106') or full ariregister.rik.ee URL.
        """
        body = {
            "reg_code": reg_code,
        }
        return await self._client.request("POST", "/v1/estonia_companies/company", json=_drop_none(body))


class AsyncEuTed:
    """EU TED: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        buyer_country: Optional[str] = None,
        notice_type: Optional[str] = None,
        cpv: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        expert_query: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search EU TED public procurement tenders.

        Search EU TED procurement tenders by keyword, buyer country, CPV code, or date range.

        Credits: 2 per page of up to 100 notices (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eu-ted-search

        Args:
            query: Full-text search keywords (e.g. 'software', 'solar panels').
            buyer_country: Optional 3-letter ISO country code of contracting authority (e.g. 'DEU', 'FRA', 'ESP').
            notice_type: Optional TED notice type (e.g. 'cn-standard', 'can-standard', 'pin-only').
            cpv: Optional numeric CPV procurement classification code (e.g. '48000000').
            date_from: Optional earliest publication date (YYYY-MM-DD or YYYYMMDD).
            date_to: Optional latest publication date (YYYY-MM-DD or YYYYMMDD).
            expert_query: Optional raw EU TED v3 expert query overriding individual filters.
            page: Result page (1-based). (default 1, 1..100)
            limit: Notices per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "buyer_country": buyer_country,
            "notice_type": notice_type,
            "cpv": cpv,
            "date_from": date_from,
            "date_to": date_to,
            "expert_query": expert_query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/eu_ted/search", json=_drop_none(body))

    async def notice(
        self,
        *,
        publication_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one EU TED procurement notice by publication number.

        Fetch full EU TED tender notice metadata, description, and direct HTML/PDF/XML document
        links.

        Credits: 2 (an unknown notice and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/eu-ted-notice

        Args:
            publication_number: EU TED publication number (e.g. '370737-2026') or ted.europa.eu notice URL.
        """
        body = {
            "publication_number": publication_number,
        }
        return await self._client.request("POST", "/v1/eu_ted/notice", json=_drop_none(body))


class AsyncFacebookMarketplace:
    """Facebook Marketplace: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        city: Optional[str] = None,
        url: Optional[str] = None,
        query: Optional[str] = None,
        category: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        sort: Optional[Union[Literal["suggested", "price_ascend", "price_descend", "creation_time_descend", "distance_ascend"], str]] = None,
        availability: Optional[Union[Literal["available", "sold", "all"], str]] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_km: Optional[int] = None,
        results_limit: Optional[int] = None,
        include_details: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Facebook Marketplace listings for a city or a point.

        Marketplace listings for a city, a pasted Marketplace URL, or a point.

        Give a `city` as the place name Facebook uses in its Marketplace
        URLs (`nyc`, `la`, `toronto`, `london_ontario`; `London, Ontario` is
        turned into `london_ontario`), paste a `url` from
        facebook.com/marketplace (a city page, a city category such as
        `/marketplace/toronto/vehicles`, or a city search), or give
        `latitude` and `longitude` alone to search around that point. A city
        Facebook does not recognise is a 404 and is not billed, never
        another city's listings.

        Each listing carries the title, the price with its formatted text and currency, the
        struck-through original price when there is one, city/state, photo, seller name and id,
        live/sold/pending state, category id and delivery types. `sort` is Facebook's own order.

        `include_details` also reads each listing's own page (description,
        all photos, attributes, category name, listing date) for up to 20
        listings; each listing read adds the item price. An empty result is
        not billed. Can take several seconds, longer with details.

        Credits: 2 (no listings and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-marketplace-search

        Args:
            city: The city's name in its facebook.com/marketplace/<name>/ URL: `nyc`, `la`, `toronto`,
                `london_ontario`. An unknown name answers 404.
            url: A facebook.com/marketplace URL instead of `city`: a city page, a city category or a city
                search.
            query: Search words. With a category the category page is searched.
            category: Category from a Marketplace URL, e.g. `vehicles`, `furniture`. Needs a `city` or `url`.
            min_price: Minimum price.
            max_price: Maximum price.
            sort: Facebook's own order: suggested, cheapest, most expensive, newest, or nearest first.
                (default 'suggested')
            availability: Keep available listings, sold ones, or both. (default 'available')
            latitude: Search around this point (with `longitude`, no `city` or `url`).
            longitude: Longitude of the search point.
            radius_km: Search radius around the point, km. (default 65, 1..500)
            results_limit: Maximum listings to return (20 at most with `include_details`). (default 20, 1..100)
            include_details: Also read each listing's own page: description, all photos, attributes, category name,
                listing date. Up to 20 listings; each listing read costs 2 more credits. (default false)
        """
        body = {
            "city": city,
            "url": url,
            "query": query,
            "category": category,
            "min_price": min_price,
            "max_price": max_price,
            "sort": sort,
            "availability": availability,
            "latitude": latitude,
            "longitude": longitude,
            "radius_km": radius_km,
            "results_limit": results_limit,
            "include_details": include_details,
        }
        return await self._client.request(
            "POST",
            "/v1/facebook/marketplace/search",
            json=_drop_none(body),
        )

    async def item(
        self,
        *,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Facebook Marketplace listing's detail.

        One listing by `listing_id` or its item URL.

        Everything the search card carries, plus the description, every photo, listing
        attributes, the category name and the listing date when Facebook shows them. An unknown,
        removed or private listing is a 404 and is not billed.

        Credits: 2 (an unknown or removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-marketplace-item

        Args:
            listing_id: Marketplace listing id from `POST /v1/facebook/marketplace/search`.
            url: A facebook.com/marketplace/item/<id> link instead of `listing_id`.
        """
        body = {
            "listing_id": listing_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/facebook/marketplace/item", json=_drop_none(body))


class AsyncFederalRegister:
    """US Federal Register: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        document_type: Optional[str] = None,
        agency: Optional[str] = None,
        published_from: Optional[str] = None,
        published_to: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Federal Register rules, proposed rules, notices, and executive orders.

        Search US Federal Register regulatory filings by keyword, document type, agency, and
        date range.

        Credits: 2 per page of up to 100 documents (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/federal-register-search

        Args:
            query: Keyword search across Federal Register titles, abstracts, and full text.
            document_type: Optional document type: RULE, PRORULE, NOTICE, or PRESDOCU.
            agency: Optional agency slug (e.g. 'securities-and-exchange-commission', 'environmental-
                protection-agency').
            published_from: Optional earliest publication date (YYYY-MM-DD).
            published_to: Optional latest publication date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Documents per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "document_type": document_type,
            "agency": agency,
            "published_from": published_from,
            "published_to": published_to,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/federal_register/search", json=_drop_none(body))

    async def document(
        self,
        *,
        document_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full US Federal Register document metadata by document number.

        Fetch complete Federal Register filing: effective date, comment deadline, CFR
        references, dockets, and URLs.

        Credits: 2 (an unknown document and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/federal-register-document

        Args:
            document_number: Federal Register document number (e.g. '2026-10779') or federalregister.gov URL.
        """
        body = {
            "document_number": document_number,
        }
        return await self._client.request("POST", "/v1/federal_register/document", json=_drop_none(body))


class AsyncFloridaBar:
    """Florida Bar: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        last_name: Optional[str] = None,
        first_name: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        eligible_only: Optional[bool] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Florida Bar licensed attorneys with firms, phones, and emails.

        Search the Florida Bar Lawyers Directory by name, city, state, and eligibility.

        Credits: 2 per page of up to 50 attorneys (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-bar-search

        Args:
            last_name: Attorney last name.
            first_name: Optional attorney first name.
            city: Optional city filter (e.g. 'Miami', 'Orlando', 'Tampa').
            state: Optional 2-letter US state code (e.g. 'FL', 'NY').
            eligible_only: Return only attorneys eligible to practice law in Florida. (default true)
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Attorneys per page (1-50). (default 25, 1..50)
        """
        body = {
            "last_name": last_name,
            "first_name": first_name,
            "city": city,
            "state": state,
            "eligible_only": eligible_only,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/florida_bar/search", json=_drop_none(body))

    async def attorney(
        self,
        *,
        bar_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up a Florida Bar attorney by Bar number.

        Verify Florida Bar license standing, eligibility, firm, address, phone, fax, and email
        by Bar number.

        Credits: 2 (an unknown Bar number and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-bar-attorney

        Args:
            bar_number: Florida Bar number (e.g. '175684').
        """
        body = {
            "bar_number": bar_number,
        }
        return await self._client.request("POST", "/v1/florida_bar/attorney", json=_drop_none(body))


class AsyncFloridaSunbiz:
    """Florida Sunbiz: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        search_type: Optional[Union[Literal["EntityName", "OfficerRegisteredAgentName", "FEI", "DocumentNumber"], str]] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Florida Sunbiz corporations and LLCs.

        Search Florida Division of Corporations (Sunbiz) entities by name, officer, FEI/EIN, or
        document number.

        Credits: 2 per page of 20 entities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-sunbiz-search

        Args:
            query: Entity name, officer/agent name, FEI/EIN, or document number.
            search_type: Sunbiz index to search. (default 'EntityName')
            cursor: Optional next_cursor path from a previous search page.
        """
        body = {
            "query": query,
            "search_type": search_type,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/florida_sunbiz/search", json=_drop_none(body))

    async def entity(
        self,
        *,
        entity: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full Florida Sunbiz entity record.

        Pass `entity` as a Sunbiz detail URL (the `detail_url` of a `POST
        /v1/florida_sunbiz/search` result) or as a document number (`465121`, `P97000024724`).

        Fetch full Florida Sunbiz corporation/LLC details: FEI/EIN, status, addresses,
        registered agent, officers, and annual reports.

        Credits: 2 (an unknown entity and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-sunbiz-entity

        Args:
            entity: Florida Sunbiz document number (e.g. '465121', 'P97000024724') or full Sunbiz detail
                URL.
        """
        body = {
            "entity": entity,
        }
        return await self._client.request("POST", "/v1/florida_sunbiz/entity", json=_drop_none(body))


class AsyncFloridaUcc:
    """Florida UCC: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        search_type: Optional[Union[Literal["OrganizationDebtorName", "IndividualDebtorName"], str]] = None,
        status: Optional[Union[Literal["filed", "lapsed", "all", "filed_actual", "lapsed_actual", "all_actual"], str]] = None,
        row_number: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Florida UCC debtor lien filings.

        Search Florida UCC-1/UCC-3 debtor lien records by organization or individual debtor
        name.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-ucc-search

        Args:
            query: Debtor organization or individual name.
            search_type: Search organization or individual debtors. (default 'OrganizationDebtorName')
            status: Lien status and name-matching mode. (default 'filed')
            row_number: Optional next_row_number cursor from a previous search page.
        """
        body = {
            "query": query,
            "search_type": search_type,
            "status": status,
            "row_number": row_number,
        }
        return await self._client.request("POST", "/v1/florida_ucc/search", json=_drop_none(body))

    async def filing(
        self,
        *,
        row_number: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full debtors and secured parties for one Florida UCC filing.

        Fetch complete Florida UCC filing details: UCC number, status, dates, all debtors, and
        all secured parties.

        Credits: 2 (an unknown filing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/florida-ucc-filing

        Args:
            row_number: Florida UCC row_number from Florida UCC search results. (1..)
        """
        body = {
            "row_number": row_number,
        }
        return await self._client.request("POST", "/v1/florida_ucc/filing", json=_drop_none(body))


class AsyncFmcsaCarriers:
    """FMCSA Carriers: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def fmcsa_search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US DOT / FMCSA trucking carriers and freight brokers by name.

        Search US DOT FMCSA SAFER carriers and freight brokers by company name.

        Credits: 2 per call of up to 100 carriers (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fmcsa-search

        Args:
            query: Carrier or freight broker legal/DBA name to search.
            limit: Maximum carriers to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/fmcsa/search", json=_drop_none(body))

    async def fmcsa_carrier(
        self,
        *,
        usdot_number: Optional[str] = None,
        mc_number: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full US FMCSA SAFER Company Snapshot by USDOT or MC/MX number.

        Fetch full FMCSA SAFER Company Snapshot: status, address, phone, power units, drivers,
        cargo, and safety rating.

        Credits: 2 (an unknown USDOT or MC number and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fmcsa-carrier

        Args:
            usdot_number: US DOT number (e.g. '2247505'). Provide either usdot_number or mc_number.
            mc_number: MC, MX, or FF docket number (e.g. 'MC-1515' or '1515'). Provide either usdot_number or
                mc_number.
        """
        body = {
            "usdot_number": usdot_number,
            "mc_number": mc_number,
        }
        return await self._client.request("POST", "/v1/fmcsa/carrier", json=_drop_none(body))


class AsyncFranceCompanies:
    """France Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        postal_code: Optional[str] = None,
        department: Optional[str] = None,
        naf_code: Optional[str] = None,
        status: Optional[Union[Literal["active", "closed"], str]] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search French companies in INSEE SIRENE & RNE.

        Search 16M+ French companies by name, SIREN, postal code, department, or NAF code.

        Credits: 2 per page of up to 25 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/france-companies-search

        Args:
            query: Company name, SIREN (9 digits), SIRET (14 digits), or executive name.
            postal_code: Optional 5-digit French postal code (e.g. '75001').
            department: Optional French department code (e.g. '75', '69', '2A').
            naf_code: Optional NAF/APE activity code (e.g. '62.01Z').
            status: Optional administrative status filter ('active' or 'closed').
            page: 1-based page number (1-400). (default 1, 1..400)
            per_page: Results per page (1-25). (default 10, 1..25)
        """
        body = {
            "query": query,
            "postal_code": postal_code,
            "department": department,
            "naf_code": naf_code,
            "status": status,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/france_companies/search", json=_drop_none(body))

    async def company(
        self,
        *,
        siren: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a French company profile by SIREN, SIRET, or portal URL.

        Fetch full French company details: directors (dirigeants), revenue/net income, VAT,
        headquarters, and establishments.

        Credits: 2 (an unknown SIREN and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/france-companies-company

        Args:
            siren: 9-digit French SIREN, 14-digit SIRET, or annuaire-entreprises.data.gouv.fr URL.
        """
        body = {
            "siren": siren,
        }
        return await self._client.request("POST", "/v1/france_companies/company", json=_drop_none(body))


class AsyncFranceRge:
    """France RGE: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        department: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search French ADEME RGE certified energy contractors.

        Search the French ADEME RGE registry of certified energy-efficiency contractors by name
        or department.

        Credits: 2 per search of up to 100 contractors (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/france-rge-search

        Args:
            query: Contractor name, trade, or keyword.
            department: Optional postal code prefix / department (e.g. `75`).
            limit: Maximum contractors to return (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "department": department,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/france_rge/search", json=_drop_none(body))


class AsyncG2:
    """G2: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def reviews(
        self,
        *,
        product: str,
        page: Optional[int] = None,
        stars: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """G2 reviews for a product.

        The 25 newest G2 reviews for a product.

        Each review has the reviewer's star rating, title, answers, role and
        date; the product's aggregate rating and rating count are null.
        `stars` keeps one star rating (5 = 4.5-5 stars, 4 = 3.5-4, 3 = 2.5-3,
        2 = 1.5-2, 1 = 0-1). Only page 1 is available: a later page is a 422.
        An unknown product is a 404 and a page G2 refuses is a 503, never an
        empty result.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/g2-reviews

        Args:
            product: G2 product slug, product name, or G2 product URL (e.g. 'slack', 'Mailchimp', or
                'https://www.g2.com/products/slack/reviews').
            page: Review page. Only page 1 (the 25 newest reviews) is available; a later page is a 422.
                (default 1, 1..500)
            stars: Only reviews with this star rating: 5 = 4.5-5 stars, 4 = 3.5-4, 3 = 2.5-3, 2 = 1.5-2, 1
                = 0-1. The 25 newest in that rating.
        """
        body = {
            "product": product,
            "page": page,
            "stars": stars,
        }
        return await self._client.request("POST", "/v1/g2/reviews", json=_drop_none(body))


class AsyncGleifLei:
    """GLEIF LEI: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def gleif_search(
        self,
        *,
        query: Optional[str] = None,
        country: Optional[str] = None,
        status: Optional[Union[Literal["ACTIVE", "INACTIVE"], str]] = None,
        bic: Optional[str] = None,
        isin: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search global legal entities in the GLEIF LEI registry.

        Search 2.8M+ global legal entities across 200+ jurisdictions by name, country, BIC, or
        ISIN.

        Credits: 2 per page of up to 100 entities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/gleif-search

        Args:
            query: Full-text entity name or keyword.
            country: Optional 2-letter ISO country code (e.g. 'US', 'DE', 'GB').
            status: Optional entity status filter ('ACTIVE' or 'INACTIVE').
            bic: Optional SWIFT/BIC code filter.
            isin: Optional 12-character ISIN securities identifier.
            page: 1-based page number (1-500). (default 1, 1..500)
            per_page: Results per page (1-100). (default 10, 1..100)
        """
        body = {
            "query": query,
            "country": country,
            "status": status,
            "bic": bic,
            "isin": isin,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/gleif/search", json=_drop_none(body))

    async def gleif_entity(
        self,
        *,
        lei: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full GLEIF LEI record by 20-character LEI or URL.

        Fetch complete GLEIF LEI record: legal/HQ addresses, registration authority ID, legal
        form, BIC, and renewal dates.

        Credits: 2 (an unknown LEI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/gleif-entity

        Args:
            lei: 20-character LEI code (e.g. 'HWUPKR0MPOU8FGXBT394') or search.gleif.org URL.
        """
        body = {
            "lei": lei,
        }
        return await self._client.request("POST", "/v1/gleif/entity", json=_drop_none(body))

    async def gleif_relationships(
        self,
        *,
        lei: str,
        children_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read corporate parent and subsidiary ownership tree for an LEI.

        Fetch direct parent, ultimate parent, direct children, and ultimate children for a GLEIF
        LEI.

        Credits: 2 per LEI (an unknown LEI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/gleif-relationships

        Args:
            lei: 20-character LEI code or search.gleif.org URL.
            children_limit: Maximum direct/ultimate children to return (1-100). (default 20, 1..100)
        """
        body = {
            "lei": lei,
            "children_limit": children_limit,
        }
        return await self._client.request("POST", "/v1/gleif/relationships", json=_drop_none(body))


class AsyncGrantsGov:
    """Grants.gov: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        keyword: str,
        opp_statuses: Optional[str] = None,
        limit: Optional[int] = None,
        start_record: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Federal grant opportunities and RFPs.

        Search official Grants.gov federal grant opportunities and forecasted RFPs by keyword.

        Credits: 2 per page of up to 100 opportunities (an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/grants-gov-search

        Args:
            keyword: Search keyword for grant opportunities.
            opp_statuses: Pipe-delimited statuses (`forecasted|posted`). (default 'forecasted|posted')
            limit: Maximum opportunities to return (1-50). (default 20, 1..50)
            start_record: 0-based offset. (default 0, 0..5000)
        """
        body = {
            "keyword": keyword,
            "opp_statuses": opp_statuses,
            "limit": limit,
            "start_record": start_record,
        }
        return await self._client.request("POST", "/v1/grants_gov/search", json=_drop_none(body))


class AsyncGreeceGemi:
    """Greece GEMI: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        city: Optional[str] = None,
        postcode: Optional[str] = None,
        page: Optional[int] = None,
        language: Optional[Union[Literal["en", "el"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Greek companies in GEMI by name, GEMI number, or AFM.

        Search the Greek General Commercial Registry (GEMI) with optional city/postcode filters.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/greece-gemi-search

        Args:
            query: Company name, title, GEMI number, or 9-digit Greek AFM.
            city: Optional Greek city filter.
            postcode: Optional postal code filter.
            page: Result page (1-based). (default 1, 1..100)
            language: Response language ('en' for English/Latin, 'el' for Greek). (default 'en')
        """
        body = {
            "query": query,
            "city": city,
            "postcode": postcode,
            "page": page,
            "language": language,
        }
        return await self._client.request("POST", "/v1/greece_gemi/search", json=_drop_none(body))

    async def company(
        self,
        *,
        gemi_number: str,
        language: Optional[Union[Literal["en", "el"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Greek GEMI company overview by GEMI number, AFM, or URL.

        Fetch a Greece GEMI company profile: AFM, legal type, status, dates, address, phone,
        email, chamber, and objective.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/greece-gemi-company

        Args:
            gemi_number: Greek GEMI number (e.g. '000237901000'), 9-digit AFM, or businessportal.gr URL.
            language: Response language ('en' or 'el'). (default 'en')
        """
        body = {
            "gemi_number": gemi_number,
            "language": language,
        }
        return await self._client.request("POST", "/v1/greece_gemi/company", json=_drop_none(body))

    async def persons(
        self,
        *,
        gemi_number: str,
        active_only: Optional[bool] = None,
        language: Optional[Union[Literal["en", "el"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List board members, officers, and shareholders for a Greek GEMI company.

        Fetch Greece GEMI directors, executives, and shareholders with roles, AFM, active
        status, and term dates.

        Credits: 2 per company (no people listed, an unknown company and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/greece-gemi-persons

        Args:
            gemi_number: Greek GEMI number (e.g. '000237901000') or businessportal.gr URL.
            active_only: Return only currently active board members/officers when true. (default false)
            language: Response language ('en' or 'el'). (default 'en')
        """
        body = {
            "gemi_number": gemi_number,
            "active_only": active_only,
            "language": language,
        }
        return await self._client.request("POST", "/v1/greece_gemi/persons", json=_drop_none(body))


class AsyncImportyeti:
    """US Import Records: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        search_by: Optional[Union[Literal["name", "address"], str]] = None,
        type: Optional[Union[Literal["company", "supplier"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find US importers and their foreign suppliers by name or address.

        One page (10) of companies and suppliers found in US customs bills of lading.

        Each result carries the name, whether it is a company (US importer) or a supplier
        (foreign shipper), country, address, total shipments, most recent shipment date and the
        profile link to pass to /v1/importyeti/profile. Search by name or by address; filter to
        companies or suppliers. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/importyeti-search

        Args:
            q: Company or supplier name, or part of an address when search_by is address. Only the
                first 50 characters are matched.
            search_by: Match q against names (default) or against registered addresses. (default 'name')
            type: Keep only companies (US importers, consignees) or only suppliers (foreign shippers).
                Both when omitted.
            page: Results page, 10 per page (1-14). (default 1, 1..14)
        """
        body = {
            "q": q,
            "search_by": search_by,
            "type": type,
            "page": page,
        }
        return await self._client.request("POST", "/v1/importyeti/search", json=_drop_none(body))

    async def profile(
        self,
        *,
        url: Optional[str] = None,
        type: Optional[Union[Literal["company", "supplier"], str]] = None,
        slug: Optional[str] = None,
        include_time_series: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A US importer's or foreign supplier's shipment profile.

        One company's or supplier's US import history from customs bills of lading.

        Returns names it ships under, address, website, total and last-12-month shipments, first
        and last shipment dates, estimated shipping spend, FCL and LCL share, average TEU, top
        trading partners (its suppliers for a company, its customers for a supplier) with
        shipment counts, weight and HS codes, HS and HTS codes, port-to-port lanes, carriers,
        notify parties, trademarks and the most recent shipments. Set include_time_series for
        monthly totals. No contact details are returned. An unknown profile is a 404 and is not
        charged.

        Credits: 5 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/importyeti-profile

        Args:
            url: An ImportYeti company or supplier link, e.g. https://www.importyeti.com/company/apple
                (the url a search result carries). Give this or type + slug.
            type: company (a US importer) or supplier (a foreign shipper). Needed with slug.
            slug: The profile's slug, as in a search result's slug field (e.g. hon-hai-precision-
                industrial).
            include_time_series: Also return monthly shipments, weight and TEU since the first recorded shipment.
                (default false)
        """
        body = {
            "url": url,
            "type": type,
            "slug": slug,
            "include_time_series": include_time_series,
        }
        return await self._client.request("POST", "/v1/importyeti/profile", json=_drop_none(body))

    async def hs_code(
        self,
        *,
        code: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """US imports under one HS code: totals, origins, top importers and suppliers.

        US import shipments recorded under one HS code (2, 4 or 6 digits).

        Returns the code's description, total shipments, weight and TEU, the date range covered,
        the top origin countries, the top importers and suppliers with their shipment counts,
        the US tariff lines under the code and the most recent shipments. An unknown code is a
        404 and is not charged.

        Credits: 3 (an unknown code and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/importyeti-hs-code

        Args:
            code: HS code: 2 digits (chapter), 4 (heading) or 6 (subheading). Dots and spaces are allowed,
                e.g. 8473.30.
        """
        body = {
            "code": code,
        }
        return await self._client.request("POST", "/v1/importyeti/hs-code", json=_drop_none(body))


class AsyncNhtsa:
    """NHTSA Vehicles: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def vin(
        self,
        *,
        vin: str,
        model_year: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Decode a vehicle VIN with US DOT NHTSA data.

        Decode any 11-17 character VIN to make, model, year, trim, body class, engine, fuel, and
        assembly plant.

        Credits: 2 (a VIN that does not decode and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nhtsa-vin

        Args:
            vin: 11-17 character VIN (letters/digits, no I/O/Q).
            model_year: Optional model year hint for partial VINs.
        """
        body = {
            "vin": vin,
            "model_year": model_year,
        }
        return await self._client.request("POST", "/v1/nhtsa/vin", json=_drop_none(body))

    async def recalls(
        self,
        *,
        make: str,
        model: str,
        model_year: int,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch NHTSA vehicle safety recalls by make, model, and year.

        List US DOT NHTSA safety recall campaigns, affected components, consequences, and
        remedies.

        Credits: 2 per call of up to 100 recalls (no recalls and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nhtsa-recalls

        Args:
            make: Vehicle make (e.g. 'Tesla', 'Toyota', 'Ford').
            model: Vehicle model (e.g. 'Model 3', 'Camry', 'F-150').
            model_year: 4-digit model year (e.g. 2023). (1950..2030)
            limit: Maximum recalls to return (1-100). (default 25, 1..100)
        """
        body = {
            "make": make,
            "model": model,
            "model_year": model_year,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/nhtsa/recalls", json=_drop_none(body))

    async def complaints(
        self,
        *,
        make: str,
        model: str,
        model_year: int,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch NHTSA consumer defect complaints by make, model, and year.

        List NHTSA consumer defect complaints including crash/fire flags, components, and
        summaries.

        Credits: 2 per call of up to 100 complaints (no complaints and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/nhtsa-complaints

        Args:
            make: Vehicle make (e.g. 'Tesla', 'Toyota', 'Ford').
            model: Vehicle model (e.g. 'Model 3', 'Camry', 'F-150').
            model_year: 4-digit model year (e.g. 2023). (1950..2030)
            limit: Maximum complaints to return (1-100). (default 25, 1..100)
        """
        body = {
            "make": make,
            "model": model,
            "model_year": model_year,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/nhtsa/complaints", json=_drop_none(body))


class AsyncNorthdata:
    """North Data EU Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.NorthDataSearchResponse]":
        """Search European companies, register numbers and locations on North Data.

        Search European companies across DE, FR, AT, CH, BE, UK, and more on North Data.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/northdata-search

        Args:
            query: Company name, city, or register number to search on North Data (e.g. 'SAP', 'Siemens',
                'HRB 719915').
            limit: Maximum company matches to return (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/northdata/search", json=_drop_none(body))


class AsyncNorwayBrreg:
    """Norway Companies (BRREG): https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        org_form: Optional[str] = None,
        municipality: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Norwegian companies in Brønnøysundregistrene.

        Search Norwegian legal entities in Brønnøysundregistrene by name, organization form, and
        municipality.

        Credits: 2 per page of up to 100 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/norway-brreg-search

        Args:
            query: Company or organization name.
            org_form: Optional Norwegian organization form code (e.g. 'AS', 'ASA', 'ENK', 'NUF').
            municipality: Optional 4-digit Norwegian municipality code (e.g. '0301' for Oslo).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Companies per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "org_form": org_form,
            "municipality": municipality,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/norway_brreg/search", json=_drop_none(body))

    async def company(
        self,
        *,
        org_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Norwegian company profile by 9-digit org number or URL.

        Fetch complete Norwegian BRREG company profile: NACE code, employees, share capital, VAT
        status, and addresses.

        Credits: 2 (an unknown organization number and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/norway-brreg-company

        Args:
            org_number: 9-digit Norwegian organisasjonsnummer (e.g. '923609016') or brreg.no URL.
        """
        body = {
            "org_number": org_number,
        }
        return await self._client.request("POST", "/v1/norway_brreg/company", json=_drop_none(body))

    async def roles(
        self,
        *,
        org_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read CEO, board members, and auditors for a Norwegian company.

        Fetch Brønnøysundregistrene roles (CEO, board chair, directors, auditor) for a 9-digit
        org number.

        Credits: 2 per company (no roles listed, an unknown organization number and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/norway-brreg-roles

        Args:
            org_number: 9-digit Norwegian organisasjonsnummer (e.g. '923609016') or brreg.no URL.
        """
        body = {
            "org_number": org_number,
        }
        return await self._client.request("POST", "/v1/norway_brreg/roles", json=_drop_none(body))


class AsyncNpi:
    """CMS NPI Registry: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        organization_name: Optional[str] = None,
        taxonomy_description: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        postal_code: Optional[str] = None,
        enumeration_type: Optional[Union[Literal["NPI-1", "NPI-2"], str]] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US doctors, clinicians, and healthcare organizations (CMS NPI).

        Search the US CMS NPPES NPI Registry by name, organization, specialty taxonomy, city,
        state, or ZIP.

        Credits: 2 per page of up to 200 providers (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npi-search

        Args:
            first_name: Individual clinician first name (supports trailing wildcard '*').
            last_name: Individual clinician last name (supports trailing wildcard '*').
            organization_name: Healthcare organization or clinic name.
            taxonomy_description: Medical specialty or taxonomy (e.g. 'Cardiology', 'Dentist', 'Dermatology').
            city: Practice city (e.g. 'Boston', 'Austin').
            state: 2-letter US state code (e.g. 'MA', 'CA', 'NY').
            postal_code: 5-digit ZIP code or prefix (e.g. '02115').
            enumeration_type: 'NPI-1' for individual clinicians or 'NPI-2' for healthcare organizations.
            limit: Providers per page (1-200). (default 20, 1..200)
            skip: Offset for pagination (0-1000). (default 0, 0..1000)
        """
        body = {
            "first_name": first_name,
            "last_name": last_name,
            "organization_name": organization_name,
            "taxonomy_description": taxonomy_description,
            "city": city,
            "state": state,
            "postal_code": postal_code,
            "enumeration_type": enumeration_type,
            "limit": limit,
            "skip": skip,
        }
        return await self._client.request("POST", "/v1/npi/search", json=_drop_none(body))

    async def provider(
        self,
        *,
        npi: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up a US healthcare provider or organization by 10-digit NPI.

        Fetch full CMS NPI record for one individual clinician or healthcare organization by
        10-digit NPI.

        Credits: 2 (an unknown NPI and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/npi-provider

        Args:
            npi: 10-digit US National Provider Identifier (NPI).
        """
        body = {
            "npi": npi,
        }
        return await self._client.request("POST", "/v1/npi/provider", json=_drop_none(body))


class AsyncOpenvc:
    """OpenVC Investors: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        investor_list: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search OpenVC venture capital, angel, and family-office investors.

        Search OpenVC investors by keyword or curated list with check sizes, funding stages,
        countries, and theses.

        Credits: 2 per call of up to 100 investors (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openvc-search

        Args:
            query: Keyword to search investors (e.g. 'ai', 'fintech', 'saas').
            investor_list: Optional curated OpenVC list slug when query is omitted (e.g. 'venture-capital-firms',
                'angel-groups', 'family-offices').
            limit: Maximum investors to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "investor_list": investor_list,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/openvc/search", json=_drop_none(body))

    async def fund(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full OpenVC investor fund profile and team.

        Fetch full OpenVC investor profile: investor type, check size, stages, countries,
        description, website, and team.

        Credits: 2 (an unknown fund and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openvc-fund

        Args:
            slug: OpenVC fund slug (e.g. 'VentureSouth', '1517 Fund') or full openvc.app/fund/... URL.
        """
        body = {
            "slug": slug,
        }
        return await self._client.request("POST", "/v1/openvc/fund", json=_drop_none(body))


class AsyncPeople:
    """People: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        name: Optional[str] = None,
        location: Optional[str] = None,
        title: Optional[str] = None,
        company: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[t.PeopleSearchResponse]":
        """Search public professional profiles by name.

        Find candidate public professional profiles by person name without a company domain.

        Supply either a full `name` (at least first and last name) or both
        `first_name` and `last_name`. Optionally narrow results with `location`,
        `title` (job role keyword), `company` (company name hint), `limit` (1-50,
        default 10), and `page` (1-20, default 1).

        Each candidate carries `full_name`, `first_name`, `last_name`,
        `public_identifier`, canonical `profile_url` and `linkedin_url`
        (`https://www.linkedin.com/in/<handle>`), `headline`, `title`,
        `company` / `company_name`, `location`, `about` (when derivable from the
        snippet), and `snippet`. Non-profile pages are excluded, results are
        deduplicated by profile handle, and only candidates whose name plausibly
        matches the requested first and last name are returned.

        Costs 2 credits when at least one candidate is returned. Empty results, validation
        errors, and upstream failures are not billed.

        Credits: 2 when at least one candidate is returned (empty results, validation errors and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/people-search

        Args:
            first_name: Person's first name (e.g. `Patrick`). Must be paired with `last_name` unless full `name`
                is provided.
            last_name: Person's last name (e.g. `Collison`). Must be paired with `first_name` unless full
                `name` is provided.
            name: Person's full name containing at least first and last name (e.g. `Patrick Collison`).
                Alternative to `first_name` + `last_name`.
            location: Optional city, state, or country filter (e.g. `San Francisco`, `London`).
            title: Optional job title or role keyword (e.g. `CEO`, `Software Engineer`).
            company: Optional company name hint (e.g. `Stripe`, `Microsoft`).
            limit: Maximum number of candidate profiles to return per page (1-50, default 10). (default 10,
                1..50)
            page: 1-based results page (1-20, default 1). (default 1, 1..20)
        """
        body = {
            "first_name": first_name,
            "last_name": last_name,
            "name": name,
            "location": location,
            "title": title,
            "company": company,
            "limit": limit,
            "page": page,
        }
        return await self._client.request("POST", "/v1/people/search", json=_drop_none(body))


class AsyncPortugalCompanies:
    """Portugal Companies: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Portuguese companies by name or NIPC.

        Search Portuguese companies by company name or 9-digit NIPC/NIF.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/portugal-companies-search

        Args:
            query: Portuguese company name or 9-digit NIPC/NIF.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "query": query,
            "page": page,
        }
        return await self._client.request("POST", "/v1/portugal_companies/search", json=_drop_none(body))

    async def company(
        self,
        *,
        company: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Portuguese company profile by NIPC, slug, or URL.

        Fetch full Portuguese company registry metadata: NIPC, legal form, share capital, CAE
        codes, and address.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/portugal-companies-company

        Args:
            company: 9-digit Portuguese NIPC/NIF (e.g. '500697256'), Racius slug, or racius.com URL.
        """
        body = {
            "company": company,
        }
        return await self._client.request(
            "POST",
            "/v1/portugal_companies/company",
            json=_drop_none(body),
        )


class AsyncSingaporeAcra:
    """Singapore ACRA: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        letter: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Singapore ACRA registered companies and UENs.

        Search Singapore ACRA corporate entities by company name with UEN, status, SSIC codes,
        and addresses.

        Credits: 2 per page of up to 100 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/singapore-acra-search

        Args:
            query: Company name keyword or UEN to search.
            letter: Optional A-Z or 'OTHERS' dataset shard override (auto-inferred from query's first
                character when omitted).
            limit: Companies to return per page (1-100). (default 20, 1..100)
            offset: Pagination offset (0-10000). (default 0, 0..10000)
        """
        body = {
            "query": query,
            "letter": letter,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/singapore_acra/search", json=_drop_none(body))

    async def company(
        self,
        *,
        uen: str,
        letter: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up a Singapore ACRA corporate entity by UEN.

        Fetch Singapore ACRA company details by UEN (optionally pass first letter of company
        name for 1-call lookup).

        Credits: 2 (an unknown UEN and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/singapore-acra-company

        Args:
            uen: Singapore Unique Entity Number (UEN), e.g. '200809332W'.
            letter: Optional starting letter of the company name for 1-call direct shard lookup (scans all
                shards when omitted).
        """
        body = {
            "uen": uen,
            "letter": letter,
        }
        return await self._client.request("POST", "/v1/singapore_acra/company", json=_drop_none(body))


class AsyncSwitzerlandZefix:
    """Switzerland Companies (ZEFIX): https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        active_only: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Swiss companies in ZEFIX by name or UID.

        Search Switzerland's Federal Commercial Register (ZEFIX) by company name or CHE UID.

        Credits: 2 per page of up to 100 companies (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/switzerland-zefix-search

        Args:
            query: Swiss company name or UID to search.
            active_only: Only return currently active entities (set false to include dissolved/deleted
                companies). (default true)
            limit: Companies per page (1-100). (default 20, 1..100)
            offset: Pagination offset (0-5000). (default 0, 0..5000)
        """
        body = {
            "query": query,
            "active_only": active_only,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/switzerland_zefix/search", json=_drop_none(body))

    async def company(
        self,
        *,
        identifier: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Swiss ZEFIX company profile by EHRAID or CHE UID.

        Fetch complete Swiss ZEFIX company profile: UID, CHID, purpose, address, audit firms,
        and former names.

        Credits: 2 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/switzerland-zefix-company

        Args:
            identifier: ZEFIX numeric EHRAID (e.g. '372098') or Swiss UID (e.g. 'CHE-103.867.266').
        """
        body = {
            "identifier": identifier,
        }
        return await self._client.request("POST", "/v1/switzerland_zefix/company", json=_drop_none(body))


class AsyncThomasnet:
    """Industrial Suppliers: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        mode: Optional[Union[Literal["all", "name"], str]] = None,
        area: Optional[str] = None,
        page: Optional[int] = None,
        max_results: Optional[int] = None,
        exclude_ids: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find industrial suppliers by product, service or company name on ThomasNet.

        Suppliers on ThomasNet, in ThomasNet's own relevance order.

        One page (32) by default: name, type with its label, tier, phone,
        website, full address with coordinates, annual-sales range, employee
        range, year founded, the matched heading and brands. Sponsored
        placements are marked (`sponsored`, `sponsoredPosition`) and keep
        their slots. ThomasNet walls page 2 and later behind registration
        (a 503 here, never page 1 repeated); set max_results to collect
        instead (at most 160 per call): the first page of each coverage
        area, deduped, with exclude_ids skipping suppliers you already
        hold. The call stops inside the edge timeout and returns
        `truncated: true` with the suppliers it has; a larger run is the
        same operation on `POST /v1/async/jobs`. An empty page is not
        charged.

        Credits: 22 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/thomasnet-search

        Args:
            query: Product, service or company-name search term.
            mode: 'all' = products/services; 'name' = company names. (default 'all')
            area: Coverage-area code: NA = all of North America, or a region code (NT, GT, CN, CS, DN, UN,
                NO, SO, EP, WP, IL, MI, ON, QC). (default 'NA')
            page: Results page, 32 per page (with max_results, ignored). ThomasNet walls page 2 and later
                behind registration, so a page beyond 1 answers 503. (default 1, 1..500)
            max_results: Collect this many suppliers. Past the first 32 a collection renders each coverage area's
                first page (one render per 32 asked), deduped. It stops at the time budget and sets
                truncated when it could not finish.
            exclude_ids: tgramsId values to skip (max_results only).
        """
        body = {
            "query": query,
            "mode": mode,
            "area": area,
            "page": page,
            "max_results": max_results,
            "exclude_ids": exclude_ids,
        }
        return await self._client.request("POST", "/v1/thomasnet/search", json=_drop_none(body))

    async def profile(
        self,
        *,
        url: Optional[str] = None,
        slug: Optional[str] = None,
        tgrams_id: Optional[str] = None,
        include_emails: Optional[bool] = None,
        include_families: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One ThomasNet supplier's full company profile.

        Everything ThomasNet publishes about one supplier.

        The search fields plus the company's own description, headings, product families,
        brands, personnel with titles, social profiles, certification totals, products and
        capabilities, news and whitepapers. Set include_emails to also collect the emails the
        supplier publishes on its own website (each with its source page) and emailsStatus. The
        anonymous profile carries certification totals, not the certificate list, and no branch
        locations; both are returned when ThomasNet includes them.

        Credits: 22 (an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/thomasnet-profile

        Args:
            url: A ThomasNet company profile link, as in a search result's profileUrl. Give this, slug,
                or tgrams_id.
            slug: The profile slug, e.g. siemens-corporation-10035100.
            tgrams_id: The supplier's ThomasNet id (tgramsId), as in a search result.
            include_emails: Also visit the supplier's own website (home, contact and about pages) and return the
                emails published there, each with the page it appears on, plus emailsStatus. Slower;
                nothing is guessed. (default false)
            include_families: Include families, the supplier's product family capability list. (default true)
        """
        body = {
            "url": url,
            "slug": slug,
            "tgrams_id": tgrams_id,
            "include_emails": include_emails,
            "include_families": include_families,
        }
        return await self._client.request("POST", "/v1/thomasnet/profile", json=_drop_none(body))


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

        One page (20) of Trustpilot reviews.

        This call can take several seconds. The answer carries the business name, TrustScore,
        total reviews, and each review's rating (1-5), title, body, author and date.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/trustpilot-reviews

        Args:
            domain: Company domain, website URL, or Trustpilot review URL (e.g. 'www.spotify.com' or
                'https://www.trustpilot.com/review/www.spotify.com').
            page: Review page. (default 1, 1..500)
        """
        body = {
            "domain": domain,
            "page": page,
        }
        return await self._client.request("POST", "/v1/trustpilot/reviews", json=_drop_none(body))


class AsyncUkCharities:
    """UK Charity Commission: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search registered charities in England & Wales.

        Search UK Charity Commission records by name, keyword, or charity number.

        Credits: 2 per page of up to 50 charities (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-charities-search

        Args:
            query: Charity name, keyword, or charity number.
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Charities per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/uk_charities/search", json=_drop_none(body))

    async def charity(
        self,
        *,
        identifier: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full UK charity financials, trustees, and contact info.

        Fetch complete UK Charity Commission overview and contact details by org number, charity
        number, or URL.

        Credits: 2 (an unknown charity and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-charities-charity

        Args:
            identifier: UK Charity Commission organisation number (e.g. '5024327'), charity number (e.g.
                '1147420'), or detail URL.
        """
        body = {
            "identifier": identifier,
        }
        return await self._client.request("POST", "/v1/uk_charities/charity", json=_drop_none(body))


class AsyncUkContracts:
    """UK Contracts Finder: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        stage: Optional[Union[Literal["planning", "tender", "award"], str]] = None,
        published_from: Optional[str] = None,
        published_to: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search UK Government Contracts Finder OCDS procurement notices.

        Search published UK public-sector tenders, planning notices, and contract awards (OCDS).

        Credits: 2 per page of up to 100 notices (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-contracts-search

        Args:
            query: Optional keyword filter applied to title, description, buyer, and CPV description.
            stage: Optional OCDS procurement stage ('planning', 'tender', or 'award').
            published_from: Optional earliest publication date (YYYY-MM-DD or ISO timestamp).
            published_to: Optional latest publication date (YYYY-MM-DD or ISO timestamp).
            cursor: Pagination cursor returned as next_cursor from a previous call.
            limit: Notices per page (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "stage": stage,
            "published_from": published_from,
            "published_to": published_to,
            "cursor": cursor,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/uk_contracts/search", json=_drop_none(body))

    async def notice(
        self,
        *,
        notice_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a full UK Contracts Finder OCDS notice by UUID or URL.

        Fetch full UK Contracts Finder OCDS notice with buyer/supplier parties, contacts, CPV
        codes, and documents.

        Credits: 2 (an unknown notice and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/uk-contracts-notice

        Args:
            notice_id: Notice UUID (e.g. '63fe71d2-7766-4567-9e62-058c7379cf54') or
                contractsfinder.service.gov.uk URL.
        """
        body = {
            "notice_id": notice_id,
        }
        return await self._client.request("POST", "/v1/uk_contracts/notice", json=_drop_none(body))


class AsyncUsAttorneys:
    """US Attorneys: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        state: Union[Literal["CA", "FL", "NY", "TX", "PA", "OH", "NC", "CO"], str],
        last_name: Optional[str] = None,
        first_name: Optional[str] = None,
        city: Optional[str] = None,
        firm: Optional[str] = None,
        bar_number: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[t.UsAttorneysSearchResponse]":
        """Search US licensed attorneys across CA, FL, NY, TX, PA, OH, NC, and CO state bars.

        Search official US state bar and court registries by state, name, city, firm, or bar
        number.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-attorneys-search

        Args:
            state: Two-letter US state code: CA, FL, NY, TX, PA, OH, NC, or CO.
            last_name: Attorney last name.
            first_name: Attorney first name.
            city: Practice city.
            firm: Law firm or employer name (NY).
            bar_number: State bar / registration number.
            limit: Maximum attorneys to return (1-200). (default 25, 1..200)
            offset: Pagination offset (NY, FL, PA). (default 0, 0..10000)
        """
        body = {
            "state": state,
            "last_name": last_name,
            "first_name": first_name,
            "city": city,
            "firm": firm,
            "bar_number": bar_number,
            "limit": limit,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/us_attorneys/search", json=_drop_none(body))


class AsyncUsCongress:
    """US Congress Disclosures: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def disclosures(
        self,
        *,
        year: Optional[int] = None,
        query: Optional[str] = None,
        state: Optional[str] = None,
        filing_type: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.UsCongressDisclosuresResponse]":
        """Search US House financial disclosures and congressional stock trade (PTR) filings.

        Search official US House Clerk financial disclosure filings and Periodic Transaction
        Reports (stock trades).

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-congress-disclosures

        Args:
            year: Filing year (2014-present). Defaults to the current calendar year.
            query: Optional member name substring filter (first or last name, case-insensitive).
            state: Optional 2-letter US state code (e.g. 'CA', 'TX') or full district code (e.g. 'CA11',
                'MO04').
            filing_type: Optional filing type code: 'P' (Periodic Transaction Report / stock trades), 'O'
                (Annual), 'A' (Amendment), 'C' (Candidate), 'W'/'X' (Extension), 'T' (Termination).
            limit: Maximum filings to return (1-250). (default 50, 1..250)
        """
        body = {
            "year": year,
            "query": query,
            "state": state,
            "filing_type": filing_type,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/us_congress/disclosures", json=_drop_none(body))


class AsyncUsEntities:
    """US Entities: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        state: Optional[Union[Literal["CO", "NY"], str]] = None,
        query: Optional[str] = None,
        entity_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Secretary of State business entity registries (CO, NY).

        Search official US Secretary of State corporate and LLC registries (Colorado SOS and New
        York DOS).

        Credits: 2 per search of up to 100 entities (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/us-entities-search

        Args:
            state: US state registry (`CO` or `NY`). (default 'CO')
            query: Company name or keyword.
            entity_id: Exact state entity/DOS ID.
            limit: Maximum entities to return (1-100). (default 20, 1..100)
        """
        body = {
            "state": state,
            "query": query,
            "entity_id": entity_id,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/us_entities/search", json=_drop_none(body))


class AsyncUsLicenses:
    """US Licenses: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        state: Optional[Union[Literal["TX", "WA", "CO", "CT", "NYC", "CHI"], str]] = None,
        query: Optional[str] = None,
        license_number: Optional[str] = None,
        city: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US state contractor & professional license registries (TX, WA, CO, CT, NYC, Chicago).

        Search official US state contractor and professional license registries (Texas,
        Washington, Colorado, Connecticut, New York City and Chicago), one per call.

        Credits: 2 per search of up to 100 licenses (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/us-licenses-search

        Args:
            state: US registry (`TX`, `WA`, `CO`, `CT`, `NYC`, or `CHI`). (default 'TX')
            query: Business name, license type, or keyword.
            license_number: Exact license number.
            city: Optional city filter.
            limit: Maximum licenses to return (1-100). (default 20, 1..100)
        """
        body = {
            "state": state,
            "query": query,
            "license_number": license_number,
            "city": city,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/us_licenses/search", json=_drop_none(body))


class AsyncUsNonprofits:
    """US Nonprofits (IRS 990): https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        state: Optional[str] = None,
        ntee_id: Optional[int] = None,
        subsection_code: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US IRS 501(c) tax-exempt nonprofits by name, state, or NTEE code.

        Search 1.8M+ US IRS tax-exempt nonprofits with EIN, city, state, NTEE code, and 501(c)
        subsection.

        Credits: 2 per page of organizations (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-nonprofits-search

        Args:
            query: Nonprofit name, keyword, or EIN.
            state: Optional 2-letter US state code (e.g. 'CA', 'NY', 'DC').
            ntee_id: Optional NTEE major group code (1-10).
            subsection_code: Optional IRS 501(c) subsection code (e.g. 3 for 501(c)(3)).
            page: 0-based page number (0-100). (default 0, 0..100)
        """
        body = {
            "query": query,
            "state": state,
            "ntee_id": ntee_id,
            "subsection_code": subsection_code,
            "page": page,
        }
        return await self._client.request("POST", "/v1/us_nonprofits/search", json=_drop_none(body))

    async def organization(
        self,
        *,
        ein: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full US nonprofit profile and multi-year IRS Form 990 financials by EIN.

        Fetch the IRS nonprofit profile and Form 990 revenue, expenses, assets, liabilities, and
        filing PDFs by EIN.

        Credits: 2 (an unknown EIN and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-nonprofits-organization

        Args:
            ein: 9-digit US EIN (e.g. '53-0196605' or '530196605') or ProPublica organization URL.
        """
        body = {
            "ein": ein,
        }
        return await self._client.request(
            "POST",
            "/v1/us_nonprofits/organization",
            json=_drop_none(body),
        )


class AsyncUsPermits:
    """US Permits: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        city: Optional[Union[Literal["NYC", "CHI", "AUS", "SEA", "SF"], str]] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US municipal building permits (NYC, CHI, AUS, SEA, SF).

        Search official municipal building permits across New York City, Chicago, Austin,
        Seattle, and San Francisco.

        Credits: 2 per search of up to 100 permits (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/us-permits-search

        Args:
            city: US city (`NYC`, `CHI`, `AUS`, `SEA`, or `SF`). (default 'AUS')
            query: Work description, street, or contractor keyword.
            limit: Maximum permits to return (1-100). (default 20, 1..100)
        """
        body = {
            "city": city,
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/us_permits/search", json=_drop_none(body))


class AsyncUsaspending:
    """USASpending: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def awards(
        self,
        *,
        keyword: str,
        award_types: Optional[List[str]] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search US Federal contract and grant awards.

        Search official USASpending federal contract and grant awards by keyword and award type.

        Credits: 2 per page of up to 100 awards (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/usaspending-awards

        Args:
            keyword: Search keyword for federal contract/grant awards.
            award_types: Award type codes (default `['A','B','C','D']` for contracts).
            limit: Maximum awards per page (1-50). (default 20, 1..50)
            page: 1-based page number. (default 1, 1..100)
        """
        body = {
            "keyword": keyword,
            "award_types": award_types,
            "limit": limit,
            "page": page,
        }
        return await self._client.request("POST", "/v1/usaspending/awards", json=_drop_none(body))


class AsyncWebsiteContacts:
    """Website Contacts: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def extract(
        self,
        *,
        url: str,
        verify_emails: Optional[bool] = None,
        max_emails: Optional[int] = None,
        max_phones: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find the emails, phone numbers and social links a business publishes on its website.

        Read a business website's home page and its contact and about pages for the emails,
        phone numbers and social profile links published there.

        Credits: 2 per website (a site with no published contact details and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/website-contacts-extract

        Args:
            url: Public website URL or domain (e.g. 'https://www.python.org' or 'stripe.com').
            verify_emails: Check that each email's domain accepts mail (a DNS MX lookup). (default true)
            max_emails: Maximum emails to return (1-50). (default 20, 1..50)
            max_phones: Maximum phone numbers to return (1-30). (default 10, 1..30)
        """
        body = {
            "url": url,
            "verify_emails": verify_emails,
            "max_emails": max_emails,
            "max_phones": max_phones,
        }
        return await self._client.request("POST", "/v1/contacts/extract", json=_drop_none(body))


class AsyncYcombinator:
    """Y Combinator Directory: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def companies(
        self,
        *,
        query: Optional[str] = None,
        batch: Optional[str] = None,
        industry: Optional[str] = None,
        is_hiring: Optional[bool] = None,
        top_company: Optional[bool] = None,
        status: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.YCombinatorCompaniesResponse]":
        """Search Y Combinator startups by keyword, batch, industry, hiring status and stage.

        Search 5,000+ Y Combinator companies via YC's live directory index.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ycombinator-companies

        Args:
            query: Optional search keyword (e.g. 'ai', 'fintech', 'developer tools').
            batch: Optional YC batch filter (e.g. 'Fall 2026', 'Summer 2025', 'W24', 'S23').
            industry: Optional YC industry facet (e.g. 'B2B', 'Fintech', 'Healthcare', 'Consumer').
            is_hiring: Filter to YC startups currently hiring (true/false).
            top_company: Filter to YC Top Companies (true/false).
            status: Optional company status ('Active', 'Public', 'Acquired', 'Inactive').
            page: Result page number (1-100). (default 1, 1..100)
            limit: Maximum YC companies to return per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "batch": batch,
            "industry": industry,
            "is_hiring": is_hiring,
            "top_company": top_company,
            "status": status,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ycombinator/companies", json=_drop_none(body))
