"""Drop-in compatibility shims for effortless migration from SerpApi and Firecrawl."""

from .firecrawl import AsyncFirecrawlApp, FirecrawlApp
from .serpapi import GoogleSearch, get_json

__all__ = ["AsyncFirecrawlApp", "FirecrawlApp", "GoogleSearch", "get_json"]
