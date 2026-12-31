"""Web scraping and screenshots resource classes.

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


class WebScraping:
    """Web Scraping: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def scrape(
        self,
        *,
        url: str,
        render: Optional[bool] = None,
        premium: Optional[bool] = None,
        country: Optional[Union[t.CountryMarket, str]] = None,
        wait_for: Optional[str] = None,
        wait_ms: Optional[int] = None,
        block_resources: Optional[bool] = None,
        format: Optional[Union[Literal["html", "markdown", "text"], str]] = None,
        screenshot: Optional[bool] = None,
        full_page: Optional[bool] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout_s: Optional[int] = None,
        session_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Any public web page as HTML, markdown or text.

        Fetch one public URL and return its content with the upstream status.

        By default the page comes back as served; `render=true` runs the page's
        JavaScript and returns the DOM after
        `domcontentloaded`, an optional `wait_for` CSS selector and `wait_ms`,
        with images, media and fonts blocked unless `block_resources=false`, and
        an optional PNG `screenshot`. `format` picks `html`, `markdown` or `text`;
        markdown and text drop scripts, styles, navigation, footers and iframes
        and make every link absolute.

        A request that does not return the page is retried automatically; `premium=true` uses
        the premium network from the first attempt; `country` keeps the request in that country;
        `session_id` keeps the same IP address across requests.

        The answer is a 200 carrying the upstream `status_code`; only a 2xx with non-empty
        `content` is charged (1 credit, 5 with render, 10 with premium, 75 with both). A target
        that refuses every attempt is a 503, an HTTP 402 (pay-per-crawl) is returned as is and
        never retried elsewhere, and private, loopback and cloud-metadata addresses — the URL, a
        redirect or anything a rendered page loads — are refused (422). A `timeout_s` that runs
        out, or a `wait_for` that never appears, is a 503 that says to retry or allow more time.
        All of those are free.

        Credits: 1 for a plain fetch, 5 with `render`, 10 with `premium`, 75 with both. Only a
        2xx page with content is charged: a block, an error page, an empty page and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/scrape

        Args:
            url: The page to fetch: an absolute `http://` or `https://` URL on port 80, 443, 8080 or
                8443. Private, loopback and cloud-metadata addresses, and hosts on the scrape denylist,
                are refused (422), as is any redirect to one; at most 5 redirects are followed.
            render: Run the page's JavaScript and return the DOM after `domcontentloaded` and any
                `wait_for`/`wait_ms`. Needed for pages that build their content with JavaScript. 5
                credits instead of 1. (default false)
            premium: Use the premium network from the first attempt, for sites that block standard requests.
                10 credits (75 with `render`). (default false)
            country: Two-letter country (ISO 3166-1) the request must come from, e.g. `DE`. Only routes
                verified in that country are used; when none is available the answer is a 503.
            wait_for: CSS selector to wait for after `domcontentloaded` (attached to the DOM, visible or not),
                e.g. `#prices .row`. Never appearing within `timeout_s` is a 503 with Retry-After:
                retry, or allow more time. Needs `render`.
            wait_ms: A further fixed wait, in milliseconds (0-10000), after the page and any `wait_for`.
                Needs `render`. (default 0, 0..10000)
            block_resources: Abort image, media and font requests while rendering: faster, and the DOM is the same.
                Set false, with `render`, to load them (for a screenshot that shows images). (default
                true)
            format: `html` (the page as served, or the rendered DOM), `markdown` or `text`. Markdown and
                text drop scripts, styles, `noscript`, SVG, `nav`, `footer` and iframes, and make links
                absolute. A non-HTML text answer (JSON, XML, plain text) comes back as served, with
                `format: raw`. (default 'html')
            screenshot: Add a PNG screenshot (base64, `screenshot`) of the viewport (1440x900). No extra
                credits. Needs `render`. (default false)
            full_page: Screenshot the whole page instead of the viewport. Needs `screenshot`. (default false)
            headers: Headers to send to the target, e.g. `Accept-Language` or a `Cookie` you hold for the
                site. Hop-by-hop headers, `Host`, `Content-Length`, `Proxy-*` and anything named like an
                API-key header (`X-API-Key`) are dropped; `Authorization` and `Cookie` are not sent on
                to another host after a redirect. With `render` they go with the page request only. At
                most 32.
            timeout_s: Seconds the whole request may take, every attempt and redirect included: at most 60, or
                90 with `render`. Running out is a 503 with Retry-After: retry, or allow more time.
                (default 30, 1..90)
            session_id: Keep the same IP address across requests that share this id (letters, digits, `_`, `-`;
                up to 64); ids are scoped to your API key. The IP address changes if it stops working.
        """
        body = {
            "url": url,
            "render": render,
            "premium": premium,
            "country": country,
            "wait_for": wait_for,
            "wait_ms": wait_ms,
            "block_resources": block_resources,
            "format": format,
            "screenshot": screenshot,
            "full_page": full_page,
            "headers": headers,
            "timeout_s": timeout_s,
            "session_id": session_id,
        }
        return self._client.request("POST", "/v1/scrape", json=_drop_none(body))


class Screenshots:
    """Screenshots: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def get(
        self,
        *,
        url: str,
        format: Optional[Union[Literal["png", "jpeg", "webp"], str]] = None,
        quality: Optional[int] = None,
        full_page: Optional[bool] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale: Optional[float] = None,
        wait_until: Optional[Union[Literal["domcontentloaded", "load", "networkidle"], str]] = None,
        wait_for: Optional[str] = None,
        wait_ms: Optional[int] = None,
        selector: Optional[str] = None,
        premium: Optional[bool] = None,
        country: Optional[Union[t.CountryMarket, str]] = None,
        timeout_s: Optional[int] = None,
        session_id: Optional[str] = None,
        response_type: Optional[Union[Literal["image", "json"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screenshot any public web page (query parameters).

        Capture one public URL as it looks to a visitor and return the image.

        The page runs its JavaScript and loads its images, styles and fonts, then is
        waited on until
        `wait_until` (`load` by default) and any `wait_for` selector or `wait_ms`,
        then captured: the viewport (`width` x `height`, 1440 x 900 by default, at
        `scale` 1-3), the whole page (`full_page`), or one element (`selector`).
        `format` is `png`, `jpeg` (or `jpg`) or `webp`, with `quality` for the last
        two. GET takes the same fields as query parameters (`fullPage` is read as
        `full_page`) and the key as `api_key`.

        The default answer is the image itself, with the site's own status in
        `X-Upstream-Status`; `response_type=json` returns it base64-encoded with
        that status and metadata. A refused request is retried automatically;
        `premium=true` uses the premium network from the first attempt, `country`
        loads the page from that country, and `session_id` keeps one IP address.

        1 credit for most pages; 5 for a site that refuses standard requests (the
        capture moves to the fallback network) and with `country`; 75 with
        `premium`. 5 (75) is held while the capture runs, so that
        much must be available; `x-credits-charged` says what was charged. Only a 2xx
        page that produced an image is charged: a non-2xx page is still returned,
        free. A site that
        refuses every attempt, a `timeout_s` that runs out, or a `wait_for` or
        `selector` that never appears is a free 503; private and internal
        addresses are refused (422).

        Credits: 1 for most pages, 5 for a site that refuses standard requests or with
        `country`, 75 with `premium` (5 or 75 held while it runs); a non-2xx page and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/screenshot-get

        Args:
            url: The page to capture: an absolute `http://` or `https://` URL on port 80, 443, 8080 or
                8443. Private, loopback and cloud-metadata addresses, and hosts on the scrape denylist,
                are refused (422), as is any redirect to one.
            format: Image format: `png` (default, lossless), `jpeg` (`jpg` accepted) or `webp`. (default
                'png')
            quality: JPEG or WebP quality, 1-100 (default 80). Not for `png`, which is lossless (422).
            full_page: Capture the whole scrollable page instead of the viewport. Not with `selector`. (default
                false)
            width: Viewport width in CSS pixels, 320-3840 (default 1440). (default 1440, 320..3840)
            height: Viewport height in CSS pixels, 240-2160 (default 900). With `full_page` the image is as
                tall as the page. (default 900, 240..2160)
            scale: Device pixel ratio, 1-3: `2` gives a retina image twice the viewport's size in pixels.
                (default 1, 1..3)
            wait_until: When the page counts as loaded: `domcontentloaded` (HTML parsed), `load` (default:
                images and styles in) or `networkidle` (no requests for 500 ms). `load` and
                `networkidle` are waited for as long as `timeout_s` allows; a page that never settles is
                captured as it stands. (default 'load')
            wait_for: CSS selector to wait for before the capture, e.g. `#prices .row`. Never appearing within
                `timeout_s` is a free 503: retry, or allow more time.
            wait_ms: A further fixed wait, in milliseconds (0-10000), before the capture. (default 0,
                0..10000)
            selector: Capture only the first element matching this CSS selector (waited for until it is
                visible), e.g. `#chart`.
            premium: Use the premium network from the first attempt, for sites that block standard requests.
                75 credits instead of 1-5. (default false)
            country: Two-letter country (ISO 3166-1) the page must be loaded from, e.g. `DE`, for local
                prices, language and consent banners. 5 credits.
            timeout_s: Seconds the whole capture may take, every attempt included: at most 90 (default 45).
                Running out is a free 503 with Retry-After. (default 45, 1..90)
            session_id: Keep the same IP address across requests that share this id (letters, digits, `_`, `-`;
                up to 64); ids are scoped to your API key.
            response_type: `image` (default): the image itself, with the site's status in `X-Upstream-Status`.
                `json`: a JSON object with the image base64-encoded in `image`, plus the status and
                metadata. (default 'image')
        """
        query = {
            "url": url,
            "format": format,
            "quality": quality,
            "full_page": full_page,
            "width": width,
            "height": height,
            "scale": scale,
            "wait_until": wait_until,
            "wait_for": wait_for,
            "wait_ms": wait_ms,
            "selector": selector,
            "premium": premium,
            "country": country,
            "timeout_s": timeout_s,
            "session_id": session_id,
            "response_type": response_type,
        }
        return self._client.request("GET", "/v1/screenshot", params=_drop_none(query))

    def capture(
        self,
        *,
        url: str,
        format: Optional[Union[Literal["png", "jpeg", "webp"], str]] = None,
        quality: Optional[int] = None,
        full_page: Optional[bool] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale: Optional[float] = None,
        wait_until: Optional[Union[Literal["domcontentloaded", "load", "networkidle"], str]] = None,
        wait_for: Optional[str] = None,
        wait_ms: Optional[int] = None,
        selector: Optional[str] = None,
        premium: Optional[bool] = None,
        country: Optional[Union[t.CountryMarket, str]] = None,
        timeout_s: Optional[int] = None,
        session_id: Optional[str] = None,
        response_type: Optional[Union[Literal["image", "json"], str]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screenshot any public web page.

        Capture one public URL as it looks to a visitor and return the image.

        The page runs its JavaScript and loads its images, styles and fonts, then is
        waited on until
        `wait_until` (`load` by default) and any `wait_for` selector or `wait_ms`,
        then captured: the viewport (`width` x `height`, 1440 x 900 by default, at
        `scale` 1-3), the whole page (`full_page`), or one element (`selector`).
        `format` is `png`, `jpeg` (or `jpg`) or `webp`, with `quality` for the last
        two. GET takes the same fields as query parameters (`fullPage` is read as
        `full_page`) and the key as `api_key`.

        The default answer is the image itself, with the site's own status in
        `X-Upstream-Status`; `response_type=json` returns it base64-encoded with
        that status and metadata. A refused request is retried automatically;
        `premium=true` uses the premium network from the first attempt, `country`
        loads the page from that country, and `session_id` keeps one IP address.

        1 credit for most pages; 5 for a site that refuses standard requests (the
        capture moves to the fallback network) and with `country`; 75 with
        `premium`. 5 (75) is held while the capture runs, so that
        much must be available; `x-credits-charged` says what was charged. Only a 2xx
        page that produced an image is charged: a non-2xx page is still returned,
        free. A site that
        refuses every attempt, a `timeout_s` that runs out, or a `wait_for` or
        `selector` that never appears is a free 503; private and internal
        addresses are refused (422).

        Credits: 1 for most pages, 5 for a site that refuses standard requests or with
        `country`, 75 with `premium` (5 or 75 held while it runs); a non-2xx page and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/screenshot

        Args:
            url: The page to capture: an absolute `http://` or `https://` URL on port 80, 443, 8080 or
                8443. Private, loopback and cloud-metadata addresses, and hosts on the scrape denylist,
                are refused (422), as is any redirect to one.
            format: Image format: `png` (default, lossless), `jpeg` (`jpg` accepted) or `webp`. (default
                'png')
            quality: JPEG or WebP quality, 1-100 (default 80). Not for `png`, which is lossless (422).
            full_page: Capture the whole scrollable page instead of the viewport. Not with `selector`. (default
                false)
            width: Viewport width in CSS pixels, 320-3840 (default 1440). (default 1440, 320..3840)
            height: Viewport height in CSS pixels, 240-2160 (default 900). With `full_page` the image is as
                tall as the page. (default 900, 240..2160)
            scale: Device pixel ratio, 1-3: `2` gives a retina image twice the viewport's size in pixels.
                (default 1, 1..3)
            wait_until: When the page counts as loaded: `domcontentloaded` (HTML parsed), `load` (default:
                images and styles in) or `networkidle` (no requests for 500 ms). `load` and
                `networkidle` are waited for as long as `timeout_s` allows; a page that never settles is
                captured as it stands. (default 'load')
            wait_for: CSS selector to wait for before the capture, e.g. `#prices .row`. Never appearing within
                `timeout_s` is a free 503: retry, or allow more time.
            wait_ms: A further fixed wait, in milliseconds (0-10000), before the capture. (default 0,
                0..10000)
            selector: Capture only the first element matching this CSS selector (waited for until it is
                visible), e.g. `#chart`.
            premium: Use the premium network from the first attempt, for sites that block standard requests.
                75 credits instead of 1-5. (default false)
            country: Two-letter country (ISO 3166-1) the page must be loaded from, e.g. `DE`, for local
                prices, language and consent banners. 5 credits.
            timeout_s: Seconds the whole capture may take, every attempt included: at most 90 (default 45).
                Running out is a free 503 with Retry-After. (default 45, 1..90)
            session_id: Keep the same IP address across requests that share this id (letters, digits, `_`, `-`;
                up to 64); ids are scoped to your API key.
            response_type: `image` (default): the image itself, with the site's status in `X-Upstream-Status`.
                `json`: a JSON object with the image base64-encoded in `image`, plus the status and
                metadata. (default 'image')
            headers: Headers to send to the target, e.g. `Accept-Language` or a `Cookie` you hold for the
                site. Hop-by-hop headers, `Host`, `Content-Length`, `Proxy-*` and anything named like an
                API-key header (`X-API-Key`) are dropped; `Authorization` and `Cookie` are not sent on
                to another host after a redirect. With `render` they go with the page request only. At
                most 32.
        """
        body = {
            "url": url,
            "format": format,
            "quality": quality,
            "full_page": full_page,
            "width": width,
            "height": height,
            "scale": scale,
            "wait_until": wait_until,
            "wait_for": wait_for,
            "wait_ms": wait_ms,
            "selector": selector,
            "premium": premium,
            "country": country,
            "timeout_s": timeout_s,
            "session_id": session_id,
            "response_type": response_type,
            "headers": headers,
        }
        return self._client.request("POST", "/v1/screenshot", json=_drop_none(body))


class AsyncWebScraping:
    """Web Scraping: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def scrape(
        self,
        *,
        url: str,
        render: Optional[bool] = None,
        premium: Optional[bool] = None,
        country: Optional[Union[t.CountryMarket, str]] = None,
        wait_for: Optional[str] = None,
        wait_ms: Optional[int] = None,
        block_resources: Optional[bool] = None,
        format: Optional[Union[Literal["html", "markdown", "text"], str]] = None,
        screenshot: Optional[bool] = None,
        full_page: Optional[bool] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout_s: Optional[int] = None,
        session_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Any public web page as HTML, markdown or text.

        Fetch one public URL and return its content with the upstream status.

        By default the page comes back as served; `render=true` runs the page's
        JavaScript and returns the DOM after
        `domcontentloaded`, an optional `wait_for` CSS selector and `wait_ms`,
        with images, media and fonts blocked unless `block_resources=false`, and
        an optional PNG `screenshot`. `format` picks `html`, `markdown` or `text`;
        markdown and text drop scripts, styles, navigation, footers and iframes
        and make every link absolute.

        A request that does not return the page is retried automatically; `premium=true` uses
        the premium network from the first attempt; `country` keeps the request in that country;
        `session_id` keeps the same IP address across requests.

        The answer is a 200 carrying the upstream `status_code`; only a 2xx with non-empty
        `content` is charged (1 credit, 5 with render, 10 with premium, 75 with both). A target
        that refuses every attempt is a 503, an HTTP 402 (pay-per-crawl) is returned as is and
        never retried elsewhere, and private, loopback and cloud-metadata addresses — the URL, a
        redirect or anything a rendered page loads — are refused (422). A `timeout_s` that runs
        out, or a `wait_for` that never appears, is a 503 that says to retry or allow more time.
        All of those are free.

        Credits: 1 for a plain fetch, 5 with `render`, 10 with `premium`, 75 with both. Only a
        2xx page with content is charged: a block, an error page, an empty page and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/scrape

        Args:
            url: The page to fetch: an absolute `http://` or `https://` URL on port 80, 443, 8080 or
                8443. Private, loopback and cloud-metadata addresses, and hosts on the scrape denylist,
                are refused (422), as is any redirect to one; at most 5 redirects are followed.
            render: Run the page's JavaScript and return the DOM after `domcontentloaded` and any
                `wait_for`/`wait_ms`. Needed for pages that build their content with JavaScript. 5
                credits instead of 1. (default false)
            premium: Use the premium network from the first attempt, for sites that block standard requests.
                10 credits (75 with `render`). (default false)
            country: Two-letter country (ISO 3166-1) the request must come from, e.g. `DE`. Only routes
                verified in that country are used; when none is available the answer is a 503.
            wait_for: CSS selector to wait for after `domcontentloaded` (attached to the DOM, visible or not),
                e.g. `#prices .row`. Never appearing within `timeout_s` is a 503 with Retry-After:
                retry, or allow more time. Needs `render`.
            wait_ms: A further fixed wait, in milliseconds (0-10000), after the page and any `wait_for`.
                Needs `render`. (default 0, 0..10000)
            block_resources: Abort image, media and font requests while rendering: faster, and the DOM is the same.
                Set false, with `render`, to load them (for a screenshot that shows images). (default
                true)
            format: `html` (the page as served, or the rendered DOM), `markdown` or `text`. Markdown and
                text drop scripts, styles, `noscript`, SVG, `nav`, `footer` and iframes, and make links
                absolute. A non-HTML text answer (JSON, XML, plain text) comes back as served, with
                `format: raw`. (default 'html')
            screenshot: Add a PNG screenshot (base64, `screenshot`) of the viewport (1440x900). No extra
                credits. Needs `render`. (default false)
            full_page: Screenshot the whole page instead of the viewport. Needs `screenshot`. (default false)
            headers: Headers to send to the target, e.g. `Accept-Language` or a `Cookie` you hold for the
                site. Hop-by-hop headers, `Host`, `Content-Length`, `Proxy-*` and anything named like an
                API-key header (`X-API-Key`) are dropped; `Authorization` and `Cookie` are not sent on
                to another host after a redirect. With `render` they go with the page request only. At
                most 32.
            timeout_s: Seconds the whole request may take, every attempt and redirect included: at most 60, or
                90 with `render`. Running out is a 503 with Retry-After: retry, or allow more time.
                (default 30, 1..90)
            session_id: Keep the same IP address across requests that share this id (letters, digits, `_`, `-`;
                up to 64); ids are scoped to your API key. The IP address changes if it stops working.
        """
        body = {
            "url": url,
            "render": render,
            "premium": premium,
            "country": country,
            "wait_for": wait_for,
            "wait_ms": wait_ms,
            "block_resources": block_resources,
            "format": format,
            "screenshot": screenshot,
            "full_page": full_page,
            "headers": headers,
            "timeout_s": timeout_s,
            "session_id": session_id,
        }
        return await self._client.request("POST", "/v1/scrape", json=_drop_none(body))


class AsyncScreenshots:
    """Screenshots: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def get(
        self,
        *,
        url: str,
        format: Optional[Union[Literal["png", "jpeg", "webp"], str]] = None,
        quality: Optional[int] = None,
        full_page: Optional[bool] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale: Optional[float] = None,
        wait_until: Optional[Union[Literal["domcontentloaded", "load", "networkidle"], str]] = None,
        wait_for: Optional[str] = None,
        wait_ms: Optional[int] = None,
        selector: Optional[str] = None,
        premium: Optional[bool] = None,
        country: Optional[Union[t.CountryMarket, str]] = None,
        timeout_s: Optional[int] = None,
        session_id: Optional[str] = None,
        response_type: Optional[Union[Literal["image", "json"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screenshot any public web page (query parameters).

        Capture one public URL as it looks to a visitor and return the image.

        The page runs its JavaScript and loads its images, styles and fonts, then is
        waited on until
        `wait_until` (`load` by default) and any `wait_for` selector or `wait_ms`,
        then captured: the viewport (`width` x `height`, 1440 x 900 by default, at
        `scale` 1-3), the whole page (`full_page`), or one element (`selector`).
        `format` is `png`, `jpeg` (or `jpg`) or `webp`, with `quality` for the last
        two. GET takes the same fields as query parameters (`fullPage` is read as
        `full_page`) and the key as `api_key`.

        The default answer is the image itself, with the site's own status in
        `X-Upstream-Status`; `response_type=json` returns it base64-encoded with
        that status and metadata. A refused request is retried automatically;
        `premium=true` uses the premium network from the first attempt, `country`
        loads the page from that country, and `session_id` keeps one IP address.

        1 credit for most pages; 5 for a site that refuses standard requests (the
        capture moves to the fallback network) and with `country`; 75 with
        `premium`. 5 (75) is held while the capture runs, so that
        much must be available; `x-credits-charged` says what was charged. Only a 2xx
        page that produced an image is charged: a non-2xx page is still returned,
        free. A site that
        refuses every attempt, a `timeout_s` that runs out, or a `wait_for` or
        `selector` that never appears is a free 503; private and internal
        addresses are refused (422).

        Credits: 1 for most pages, 5 for a site that refuses standard requests or with
        `country`, 75 with `premium` (5 or 75 held while it runs); a non-2xx page and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/screenshot-get

        Args:
            url: The page to capture: an absolute `http://` or `https://` URL on port 80, 443, 8080 or
                8443. Private, loopback and cloud-metadata addresses, and hosts on the scrape denylist,
                are refused (422), as is any redirect to one.
            format: Image format: `png` (default, lossless), `jpeg` (`jpg` accepted) or `webp`. (default
                'png')
            quality: JPEG or WebP quality, 1-100 (default 80). Not for `png`, which is lossless (422).
            full_page: Capture the whole scrollable page instead of the viewport. Not with `selector`. (default
                false)
            width: Viewport width in CSS pixels, 320-3840 (default 1440). (default 1440, 320..3840)
            height: Viewport height in CSS pixels, 240-2160 (default 900). With `full_page` the image is as
                tall as the page. (default 900, 240..2160)
            scale: Device pixel ratio, 1-3: `2` gives a retina image twice the viewport's size in pixels.
                (default 1, 1..3)
            wait_until: When the page counts as loaded: `domcontentloaded` (HTML parsed), `load` (default:
                images and styles in) or `networkidle` (no requests for 500 ms). `load` and
                `networkidle` are waited for as long as `timeout_s` allows; a page that never settles is
                captured as it stands. (default 'load')
            wait_for: CSS selector to wait for before the capture, e.g. `#prices .row`. Never appearing within
                `timeout_s` is a free 503: retry, or allow more time.
            wait_ms: A further fixed wait, in milliseconds (0-10000), before the capture. (default 0,
                0..10000)
            selector: Capture only the first element matching this CSS selector (waited for until it is
                visible), e.g. `#chart`.
            premium: Use the premium network from the first attempt, for sites that block standard requests.
                75 credits instead of 1-5. (default false)
            country: Two-letter country (ISO 3166-1) the page must be loaded from, e.g. `DE`, for local
                prices, language and consent banners. 5 credits.
            timeout_s: Seconds the whole capture may take, every attempt included: at most 90 (default 45).
                Running out is a free 503 with Retry-After. (default 45, 1..90)
            session_id: Keep the same IP address across requests that share this id (letters, digits, `_`, `-`;
                up to 64); ids are scoped to your API key.
            response_type: `image` (default): the image itself, with the site's status in `X-Upstream-Status`.
                `json`: a JSON object with the image base64-encoded in `image`, plus the status and
                metadata. (default 'image')
        """
        query = {
            "url": url,
            "format": format,
            "quality": quality,
            "full_page": full_page,
            "width": width,
            "height": height,
            "scale": scale,
            "wait_until": wait_until,
            "wait_for": wait_for,
            "wait_ms": wait_ms,
            "selector": selector,
            "premium": premium,
            "country": country,
            "timeout_s": timeout_s,
            "session_id": session_id,
            "response_type": response_type,
        }
        return await self._client.request("GET", "/v1/screenshot", params=_drop_none(query))

    async def capture(
        self,
        *,
        url: str,
        format: Optional[Union[Literal["png", "jpeg", "webp"], str]] = None,
        quality: Optional[int] = None,
        full_page: Optional[bool] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale: Optional[float] = None,
        wait_until: Optional[Union[Literal["domcontentloaded", "load", "networkidle"], str]] = None,
        wait_for: Optional[str] = None,
        wait_ms: Optional[int] = None,
        selector: Optional[str] = None,
        premium: Optional[bool] = None,
        country: Optional[Union[t.CountryMarket, str]] = None,
        timeout_s: Optional[int] = None,
        session_id: Optional[str] = None,
        response_type: Optional[Union[Literal["image", "json"], str]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screenshot any public web page.

        Capture one public URL as it looks to a visitor and return the image.

        The page runs its JavaScript and loads its images, styles and fonts, then is
        waited on until
        `wait_until` (`load` by default) and any `wait_for` selector or `wait_ms`,
        then captured: the viewport (`width` x `height`, 1440 x 900 by default, at
        `scale` 1-3), the whole page (`full_page`), or one element (`selector`).
        `format` is `png`, `jpeg` (or `jpg`) or `webp`, with `quality` for the last
        two. GET takes the same fields as query parameters (`fullPage` is read as
        `full_page`) and the key as `api_key`.

        The default answer is the image itself, with the site's own status in
        `X-Upstream-Status`; `response_type=json` returns it base64-encoded with
        that status and metadata. A refused request is retried automatically;
        `premium=true` uses the premium network from the first attempt, `country`
        loads the page from that country, and `session_id` keeps one IP address.

        1 credit for most pages; 5 for a site that refuses standard requests (the
        capture moves to the fallback network) and with `country`; 75 with
        `premium`. 5 (75) is held while the capture runs, so that
        much must be available; `x-credits-charged` says what was charged. Only a 2xx
        page that produced an image is charged: a non-2xx page is still returned,
        free. A site that
        refuses every attempt, a `timeout_s` that runs out, or a `wait_for` or
        `selector` that never appears is a free 503; private and internal
        addresses are refused (422).

        Credits: 1 for most pages, 5 for a site that refuses standard requests or with
        `country`, 75 with `premium` (5 or 75 held while it runs); a non-2xx page and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/screenshot

        Args:
            url: The page to capture: an absolute `http://` or `https://` URL on port 80, 443, 8080 or
                8443. Private, loopback and cloud-metadata addresses, and hosts on the scrape denylist,
                are refused (422), as is any redirect to one.
            format: Image format: `png` (default, lossless), `jpeg` (`jpg` accepted) or `webp`. (default
                'png')
            quality: JPEG or WebP quality, 1-100 (default 80). Not for `png`, which is lossless (422).
            full_page: Capture the whole scrollable page instead of the viewport. Not with `selector`. (default
                false)
            width: Viewport width in CSS pixels, 320-3840 (default 1440). (default 1440, 320..3840)
            height: Viewport height in CSS pixels, 240-2160 (default 900). With `full_page` the image is as
                tall as the page. (default 900, 240..2160)
            scale: Device pixel ratio, 1-3: `2` gives a retina image twice the viewport's size in pixels.
                (default 1, 1..3)
            wait_until: When the page counts as loaded: `domcontentloaded` (HTML parsed), `load` (default:
                images and styles in) or `networkidle` (no requests for 500 ms). `load` and
                `networkidle` are waited for as long as `timeout_s` allows; a page that never settles is
                captured as it stands. (default 'load')
            wait_for: CSS selector to wait for before the capture, e.g. `#prices .row`. Never appearing within
                `timeout_s` is a free 503: retry, or allow more time.
            wait_ms: A further fixed wait, in milliseconds (0-10000), before the capture. (default 0,
                0..10000)
            selector: Capture only the first element matching this CSS selector (waited for until it is
                visible), e.g. `#chart`.
            premium: Use the premium network from the first attempt, for sites that block standard requests.
                75 credits instead of 1-5. (default false)
            country: Two-letter country (ISO 3166-1) the page must be loaded from, e.g. `DE`, for local
                prices, language and consent banners. 5 credits.
            timeout_s: Seconds the whole capture may take, every attempt included: at most 90 (default 45).
                Running out is a free 503 with Retry-After. (default 45, 1..90)
            session_id: Keep the same IP address across requests that share this id (letters, digits, `_`, `-`;
                up to 64); ids are scoped to your API key.
            response_type: `image` (default): the image itself, with the site's status in `X-Upstream-Status`.
                `json`: a JSON object with the image base64-encoded in `image`, plus the status and
                metadata. (default 'image')
            headers: Headers to send to the target, e.g. `Accept-Language` or a `Cookie` you hold for the
                site. Hop-by-hop headers, `Host`, `Content-Length`, `Proxy-*` and anything named like an
                API-key header (`X-API-Key`) are dropped; `Authorization` and `Cookie` are not sent on
                to another host after a redirect. With `render` they go with the page request only. At
                most 32.
        """
        body = {
            "url": url,
            "format": format,
            "quality": quality,
            "full_page": full_page,
            "width": width,
            "height": height,
            "scale": scale,
            "wait_until": wait_until,
            "wait_for": wait_for,
            "wait_ms": wait_ms,
            "selector": selector,
            "premium": premium,
            "country": country,
            "timeout_s": timeout_s,
            "session_id": session_id,
            "response_type": response_type,
            "headers": headers,
        }
        return await self._client.request("POST", "/v1/screenshot", json=_drop_none(body))
