"""Drop-in Firecrawl compatibility shim backed by ScraperCompany ``POST /v1/scrape``.

Migrate in one import line::

    # Before: from firecrawl import FirecrawlApp
    from scrapercompany.compat.firecrawl import FirecrawlApp

    app = FirecrawlApp(api_key="sk_...")
    doc = app.scrape_url("https://example.com", params={"formats": ["markdown"]})
    print(doc["markdown"])
"""

from __future__ import annotations

import os
from typing import Any, Dict, List, Mapping, Optional, Sequence

from .._client import AsyncScraperCompany, ScraperCompany


def _build_scrape_payload(
    url: str,
    params: Optional[Mapping[str, Any]],
    *,
    fmt: str,
    want_screenshot: bool,
    full_page: bool,
) -> Dict[str, Any]:
    opts = dict(params or {})
    body: Dict[str, Any] = {"url": url, "format": fmt}
    if want_screenshot:
        body["screenshot"] = True
        if full_page:
            body["full_page"] = True
    if opts.get("render") is not None:
        body["render"] = bool(opts["render"])
    elif want_screenshot or opts.get("waitFor") is not None or opts.get("wait_for") is not None:
        body["render"] = True
    if opts.get("premium") is not None:
        body["premium"] = bool(opts["premium"])
    if opts.get("country"):
        body["country"] = str(opts["country"])
    wait_for = opts.get("waitFor") if "waitFor" in opts else opts.get("wait_for")
    if isinstance(wait_for, (int, float)):
        body["wait_ms"] = int(wait_for)
    elif isinstance(wait_for, str) and wait_for:
        body["wait_for"] = wait_for
    if opts.get("wait_ms") is not None:
        body["wait_ms"] = int(opts["wait_ms"])
    if opts.get("headers"):
        body["headers"] = dict(opts["headers"])
    timeout = opts.get("timeout")
    if isinstance(timeout, (int, float)) and timeout > 0:
        # Firecrawl accepts milliseconds; ScraperCompany expects seconds.
        body["timeout_s"] = max(1, round(timeout / 1000.0)) if timeout > 300 else int(timeout)
    if opts.get("timeout_s") is not None:
        body["timeout_s"] = int(opts["timeout_s"])
    return body


def _normalize_formats(params: Optional[Mapping[str, Any]], formats: Optional[Sequence[str]]) -> List[str]:
    raw = formats if formats is not None else (params or {}).get("formats")
    if raw is None:
        return ["markdown"]
    if isinstance(raw, str):
        return [raw]
    return [str(x) for x in raw]


def _format_firecrawl_result(
    primary: Mapping[str, Any],
    *,
    primary_fmt: str,
    secondary_html: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    extra_meta = primary.get("meta")
    metadata: Dict[str, Any] = {
        "sourceURL": primary.get("url"),
        "url": primary.get("final_url") or primary.get("url"),
        "statusCode": primary.get("status_code"),
        "contentType": primary.get("content_type"),
    }
    if isinstance(extra_meta, Mapping):
        metadata.update(extra_meta)
    out: Dict[str, Any] = {
        "success": True,
        "metadata": metadata,
        "raw": dict(primary),
    }
    content = primary.get("content")
    if primary_fmt == "markdown":
        out["markdown"] = content
    elif primary_fmt == "html":
        out["html"] = content
    elif primary_fmt == "text":
        out["text"] = content
    if secondary_html is not None:
        out["html"] = secondary_html.get("content")
    if "screenshot" in primary and primary["screenshot"] is not None:
        out["screenshot"] = primary["screenshot"]
    return out


class FirecrawlApp:
    """Drop-in replacement for ``firecrawl.FirecrawlApp``."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        api_url: Optional[str] = None,
        *,
        client: Optional[ScraperCompany] = None,
    ) -> None:
        self._owns_client = client is None
        if client is not None:
            self._client = client
        else:
            key = api_key or os.environ.get("SCRAPERCOMPANY_API_KEY") or os.environ.get("FIRECRAWL_API_KEY")
            self._client = ScraperCompany(api_key=key, base_url=api_url)

    def scrape_url(
        self,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        formats: Optional[Sequence[str]] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """Scrape a URL via ``POST /v1/scrape`` and return a Firecrawl-shaped dict."""
        merged = {**(params or {}), **kwargs}
        fmts = [f.lower() for f in _normalize_formats(merged, formats)]
        want_screenshot = any(f.startswith("screenshot") for f in fmts)
        full_page = "screenshot@fullpage" in fmts or bool(merged.get("full_page"))
        want_md = "markdown" in fmts
        want_html = "html" in fmts or "rawhtml" in fmts
        want_text = "text" in fmts

        primary_fmt = (
            "markdown" if want_md else ("html" if want_html else ("text" if want_text else "markdown"))
        )
        payload = _build_scrape_payload(
            url, merged, fmt=primary_fmt, want_screenshot=want_screenshot, full_page=full_page
        )
        primary_res = self._client.request("POST", "/v1/scrape", json=payload)
        primary_data = primary_res.data if isinstance(primary_res.data, Mapping) else {}

        secondary_html: Optional[Mapping[str, Any]] = None
        if want_md and want_html:
            html_payload = _build_scrape_payload(
                url, merged, fmt="html", want_screenshot=False, full_page=False
            )
            html_res = self._client.request("POST", "/v1/scrape", json=html_payload)
            if isinstance(html_res.data, Mapping):
                secondary_html = html_res.data

        return _format_firecrawl_result(primary_data, primary_fmt=primary_fmt, secondary_html=secondary_html)

    def scrape(
        self,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        formats: Optional[Sequence[str]] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """Alias for :meth:`scrape_url` (Firecrawl v2 naming)."""
        return self.scrape_url(url, params=params, formats=formats, **kwargs)

    def close(self) -> None:
        if self._owns_client:
            self._client.close()


class AsyncFirecrawlApp:
    """Async drop-in replacement for Firecrawl's async client."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        api_url: Optional[str] = None,
        *,
        client: Optional[AsyncScraperCompany] = None,
    ) -> None:
        self._owns_client = client is None
        if client is not None:
            self._client = client
        else:
            key = api_key or os.environ.get("SCRAPERCOMPANY_API_KEY") or os.environ.get("FIRECRAWL_API_KEY")
            self._client = AsyncScraperCompany(api_key=key, base_url=api_url)

    async def scrape_url(
        self,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        formats: Optional[Sequence[str]] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """Async scrape via ``POST /v1/scrape`` returning a Firecrawl-shaped dict."""
        merged = {**(params or {}), **kwargs}
        fmts = [f.lower() for f in _normalize_formats(merged, formats)]
        want_screenshot = any(f.startswith("screenshot") for f in fmts)
        full_page = "screenshot@fullpage" in fmts or bool(merged.get("full_page"))
        want_md = "markdown" in fmts
        want_html = "html" in fmts or "rawhtml" in fmts
        want_text = "text" in fmts

        primary_fmt = (
            "markdown" if want_md else ("html" if want_html else ("text" if want_text else "markdown"))
        )
        payload = _build_scrape_payload(
            url, merged, fmt=primary_fmt, want_screenshot=want_screenshot, full_page=full_page
        )
        primary_res = await self._client.request("POST", "/v1/scrape", json=payload)
        primary_data = primary_res.data if isinstance(primary_res.data, Mapping) else {}

        secondary_html: Optional[Mapping[str, Any]] = None
        if want_md and want_html:
            html_payload = _build_scrape_payload(
                url, merged, fmt="html", want_screenshot=False, full_page=False
            )
            html_res = await self._client.request("POST", "/v1/scrape", json=html_payload)
            if isinstance(html_res.data, Mapping):
                secondary_html = html_res.data

        return _format_firecrawl_result(primary_data, primary_fmt=primary_fmt, secondary_html=secondary_html)

    async def scrape(
        self,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        formats: Optional[Sequence[str]] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        return await self.scrape_url(url, params=params, formats=formats, **kwargs)

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()


__all__ = ["AsyncFirecrawlApp", "FirecrawlApp"]
