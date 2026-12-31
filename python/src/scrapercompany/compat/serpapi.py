"""Drop-in SerpApi compatibility shim backed by ScraperCompany SERP endpoints.

Migrate in one import line::

    # Before: from serpapi import GoogleSearch
    from scrapercompany.compat.serpapi import GoogleSearch

    search = GoogleSearch({"q": "coffee shops austin", "gl": "us", "api_key": "sk_..."})
    results = search.get_dict()
"""

from __future__ import annotations

import os
from typing import Any, Dict, Mapping, Optional

from .._client import ScraperCompany

ENGINE_ROUTES: Dict[str, str] = {
    "google": "/v1/google/search",
    "google_search": "/v1/google/search",
    "google_news": "/v1/news",
    "google_images": "/v1/google/images",
    "google_videos": "/v1/google/videos",
    "google_autocomplete": "/v1/google/autocomplete",
    "google_shopping": "/v1/shopping/search",
    "google_maps": "/v1/maps/search",
    "google_jobs": "/v1/jobs/search",
    "google_hotels": "/v1/serp/google_hotels",
    "google_hotels_property": "/v1/serp/google_hotels_property",
    "google_flights": "/v1/serp/google_flights",
    "google_trends": "/v1/trends/interest",
    "google_finance": "/v1/google/finance",
    "google_patents": "/v1/google/patents",
    "google_shorts": "/v1/google/shorts",
    "bing": "/v1/bing/search",
    "bing_news": "/v1/bing/news",
    "bing_images": "/v1/bing/images",
    "bing_videos": "/v1/bing/videos",
    "bing_shopping": "/v1/bing/shopping",
    "duckduckgo": "/v1/duckduckgo/search",
    "yahoo": "/v1/yahoo/search",
    "naver": "/v1/naver/search",
    "youtube": "/v1/youtube/search",
    "amazon": "/v1/amazon/search",
    "walmart": "/v1/walmart/search",
    "ebay": "/v1/retail/ebay/search",
    "apple_app_store": "/v1/app_store/search",
    "google_play": "/v1/google_play/search",
    "airbnb": "/v1/serp/airbnb",
}


def _translate_params(engine: str, raw: Mapping[str, Any]) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        k: v
        for k, v in raw.items()
        if k not in {"api_key", "engine", "output", "no_cache", "async"} and v is not None
    }
    if engine in ("google", "google_search"):
        if "start" in payload and "page" not in payload:
            try:
                num = int(payload.get("num") or 10)
                start = int(payload.pop("start"))
                payload["page"] = max(1, (start // max(1, num)) + 1)
            except (TypeError, ValueError):
                payload.pop("start", None)
    elif engine == "google_images":
        if "ijn" in payload and "page" not in payload:
            try:
                payload["page"] = int(payload.pop("ijn")) + 1
            except (TypeError, ValueError):
                payload.pop("ijn", None)
    elif engine == "google_news":
        if "topic_token" in payload and "topic" not in payload:
            payload["topic"] = payload.pop("topic_token")
    elif engine == "youtube":
        if "search_query" in payload and "q" not in payload:
            payload["q"] = payload.pop("search_query")
    elif engine in ("amazon", "walmart"):
        if "k" in payload and "q" not in payload:
            payload["q"] = payload.pop("k")
        if "query" in payload and "q" not in payload:
            payload["q"] = payload.pop("query")
    return payload


class GoogleSearch:
    """Drop-in replacement for ``serpapi.GoogleSearch``."""

    def __init__(
        self,
        params: Mapping[str, Any],
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        client: Optional[ScraperCompany] = None,
    ) -> None:
        self.params: Dict[str, Any] = dict(params)
        self._owns_client = client is None
        if client is not None:
            self._client = client
        else:
            key = (
                api_key
                or self.params.get("api_key")
                or os.environ.get("SCRAPERCOMPANY_API_KEY")
                or os.environ.get("SERPAPI_API_KEY")
            )
            self._client = ScraperCompany(api_key=key, base_url=base_url)

    @property
    def engine(self) -> str:
        return str(self.params.get("engine") or "google").strip().lower()

    def get_dict(self) -> Dict[str, Any]:
        """Execute the search and return the parsed JSON response dict."""
        engine = self.engine
        path = ENGINE_ROUTES.get(engine)
        if path is None:
            raise ValueError(
                f"Unsupported SerpApi engine {engine!r}. "
                f"Supported engines: {', '.join(sorted(ENGINE_ROUTES))}"
            )
        payload = _translate_params(engine, self.params)
        try:
            res = self._client.request("POST", path, json=payload)
            return dict(res.data) if isinstance(res.data, Mapping) else {"data": res.data}
        finally:
            if self._owns_client:
                self._client.close()

    def get_json(self) -> Dict[str, Any]:
        """Alias for :meth:`get_dict` (matches serpapi-python)."""
        return self.get_dict()


def get_json(
    params: Mapping[str, Any],
    *,
    api_key: Optional[str] = None,
    base_url: Optional[str] = None,
    client: Optional[ScraperCompany] = None,
) -> Dict[str, Any]:
    """Functional helper matching ``serpapi.search(...)`` / ``get_json(...)``."""
    return GoogleSearch(params, api_key=api_key, base_url=base_url, client=client).get_dict()


__all__ = ["ENGINE_ROUTES", "GoogleSearch", "get_json"]
