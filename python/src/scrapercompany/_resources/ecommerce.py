"""E-commerce, retail and marketplaces resource classes.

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


class Amazon:
    """Amazon: https://scrapercompany.com/amazon-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevanceblender", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank"], str]] = None,
        min_rating: Optional[float] = None,
        domain: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amazon product search.

        One page (~48) of Amazon search results.

        Prices follow the point of sale Amazon picks for the request — a Canadian one answers
        CAD — so `price_text` keeps the display string verbatim and `currency` carries the
        best-effort guess from its symbol. Sponsored rows come labelled in `sponsored` rather
        than dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..20)
            sort: Amazon's own `s=` sort value; omit for Amazon's default. - `relevanceblender`: Featured
                (Amazon's default ranking) - `price-asc-rank`: Price: low to high - `price-desc-rank`:
                Price: high to low - `review-rank`: Avg. customer review - `date-desc-rank`: Newest
                arrivals Deprecated alias: `relevanceblanks` is accepted and treated as
                `relevanceblender`.
            min_rating: Amazon's customer-rating filter (0..4.5).
            domain: Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`,
                `amazon.co.jp`, `amazon.ca`) or 2-letter country code (`us`, `uk`, `de`, `fr`, `it`,
                `es`, `ca`, `jp`, `au`, `in`, etc.). Defaults to `amazon.com`.
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
            "min_rating": min_rating,
            "domain": domain,
        }
        return self._client.request("POST", "/v1/amazon/search", json=_drop_none(body))

    def reviews(
        self,
        *,
        asin: str,
        domain: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A product's histogram and featured reviews.

        A product's ratings histogram and featured reviews.

        The `/product-reviews` list requires sign-in, so the answer is the product page's own
        reviews widget: the 5→1 histogram, the global ratings count, and the featured reviews
        (title, rating, date, author, body, "Verified Purchase", helpful votes). An answer with
        the histogram but no reviews is returned free: the route is billed for reviews.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-reviews

        Args:
            asin: Amazon's 10-character product id: `asin` of a result from `POST /v1/amazon/search`, or
                the code after `/dp/` in an amazon.com link.
            domain: Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`) or 2-letter
                country code. Defaults to `amazon.com`.
        """
        body = {
            "asin": asin,
            "domain": domain,
        }
        return self._client.request("POST", "/v1/amazon/reviews", json=_drop_none(body))

    def bestsellers(
        self,
        *,
        category: Optional[str] = None,
        list_type: Optional[Union[Literal["bestsellers", "new-releases", "movers-and-shakers", "most-wished-for"], str]] = None,
        url: Optional[str] = None,
        domain: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amazon Best Sellers & New Releases charts.

        Ranked products from Amazon Best Sellers, New Releases, Movers & Shakers, or Most Wished
        For across 22 Amazon storefronts.

        Supply a `category` slug (e.g. `electronics`, `books`, `home-garden`) or a
        full Amazon chart `url`, and optional `domain` (`amazon.com`, `amazon.co.uk`,
        `amazon.de`, etc.).

        Credits: 2 per chart page (an empty chart and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-bestsellers

        Args:
            category: Category slug (e.g. `electronics`, `books`, `home-garden`, `beauty`, `toys-and-games`,
                `kitchen`). Omit for the store's top-level chart.
            list_type: Amazon chart type: `bestsellers`, `new-releases`, `movers-and-shakers`, or `most-wished-
                for`. (default 'bestsellers')
            url: Optional full Amazon Best Sellers / New Releases URL (overrides `category`, `list_type`,
                and `domain`).
            domain: Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`,
                `amazon.co.jp`) or 2-letter country code. Defaults to `amazon.com`.
            page: Chart page (1 or 2). (default 1, 1..2)
        """
        body = {
            "category": category,
            "list_type": list_type,
            "url": url,
            "domain": domain,
            "page": page,
        }
        return self._client.request("POST", "/v1/amazon/bestsellers", json=_drop_none(body))


class Walmart:
    """Walmart: https://scrapercompany.com/walmart-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["best_match", "price_low", "price_high", "rating", "best_seller", "new"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Walmart product search.

        One page (~40) of Walmart search results.

        Each item carries name, brand, price with currency, rating, review count, and the item
        id the reviews call keys off. Sponsored items come labelled in `sponsored` rather than
        dropped. `brand` is null when Walmart's search listing leaves it out, which since
        December 2026 is most items; /v1/walmart/product returns it.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..50)
            sort: Walmart's own `sort=` value; omit for Walmart's default. - `best_match`: Best match
                (Walmart's default) - `price_low`: Price: low to high - `price_high`: Price: high to low
                - `rating`: Highest customer rating - `best_seller`: Best sellers - `new`: Newest
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/walmart/search", json=_drop_none(body))

    def reviews(
        self,
        *,
        item_id: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevancy", "most-helpful", "most-recent", "highest-rating", "lowest-rating"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of Walmart reviews with the summary.

        One page (10) of Walmart reviews for an item.

        The answer carries the review list (rating, title, text, date normalized from Walmart's
        M/D/YYYY, the "Verified Purchase" badge) plus the summary: average, total, per-star
        counts and percentages, recommended percentage, and Walmart's own `next_page` url.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-reviews

        Args:
            item_id: Numeric item id returned by `POST /v1/walmart/search`.
            page: Review page. (default 1, 1..100)
            sort: Walmart's own review sort. - `relevancy`: Most relevant (Walmart's default) - `most-
                helpful`: Most helpful - `most-recent`: Newest first - `highest-rating`: Highest rating
                first - `lowest-rating`: Lowest rating first (default 'relevancy')
        """
        body = {
            "item_id": item_id,
            "page": page,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/walmart/reviews", json=_drop_none(body))

    def product(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Walmart product: price, seller, stock, specs and variants.

        One Walmart item by `item_id` or walmart.com/ip/ link.

        Title, brand, model, UPC, category path, price with was-price and list price, rollback
        and clearance flags, availability, rating and review count, the seller of the main offer
        (name, type, rating, Walmart fulfilled), how many other sellers offer it, shipping,
        pickup and delivery options with dates, return policy, images, description, highlights,
        specifications, and the variants (size, color, platform) with each one's item id, price
        and stock. An unknown item is a 404 and is not billed.

        Credits: 2 (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-product

        Args:
            item_id: Walmart's item id: the number at the end of a walmart.com/ip/ link, or `item_id` from
                `POST /v1/walmart/search`.
            url: A walmart.com/ip/ product link instead of `item_id`.
        """
        body = {
            "item_id": item_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/walmart/product", json=_drop_none(body))

    def sellers(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Every seller's offer for one Walmart product.

        All offers for one item ("compare all sellers"), cheapest first with shipping.

        Per offer: seller id, name, type and rating, Walmart fulfilled, condition, price and
        was-price, availability, shipping price and delivery date, order limit, pickup, and the
        return policy. An item sold by one seller answers that one offer. An unknown item is a
        404 and is not billed; no offers is not billed.

        Credits: 2 (an unknown item, no offers and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-sellers

        Args:
            item_id: Walmart's item id: the number at the end of a walmart.com/ip/ link, or `item_id` from
                `POST /v1/walmart/search`.
            url: A walmart.com/ip/ product link instead of `item_id`.
        """
        body = {
            "item_id": item_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/walmart/sellers", json=_drop_none(body))


class Shopify:
    """Shopify: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def store_check(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Is this a public Shopify store.

        Whether an address publishes a Shopify catalog.

        `password_protected` is set only when the shop identity document is a
        public Shopify catalog and the catalog then answers 401 or redirects
        to the password page. A 401 on the identity document itself is 422 and
        is not billed. An address that is not a public https URL is 422. An
        address that cannot be reached is 503 with Retry-After.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-store-check

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/store/check",
            json=_drop_none(body),
        )

    def store(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify store identity.

        Name, domain, currency, country and published product and collection counts. A
        password-protected store and an address that is not Shopify are 422 and are not billed.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-store

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return self._client.request("POST", "/v1/retail/shopify/store", json=_drop_none(body))

    def store_profile(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify store profile and published contacts.

        Theme, installed storefront apps, policy links, menus, and the business emails, phones
        and social profiles the store publishes on its homepage or contact page. Lists are empty
        when the store publishes none. Personal names from structured data are not returned.

        Credits: 14 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-store-profile

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/store/profile",
            json=_drop_none(body),
        )

    def products(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify products, one page.

        One page of the public product catalog. Prices are the store's own currency. `quantity`
        is present only when the store publishes a stock count; this list feed does not. A page
        keeps at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. Price and stock still use every variant. Past
        25,000 products the walk continues through collection feeds. When another page exists,
        `next_cursor` is the cursor for it. An empty page is not billed.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/retail/shopify/products", json=_drop_none(body))

    def product(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Shopify product.

        One product, with every variant and image, plus barcodes and selling plans when the
        store publishes them. List pages cap variants at 100 and images at 25 and report
        `variants_omitted` and `images_omitted`; this route does not. An unknown handle is 404
        and is not billed. Repeated lookups of the same product are served from a 15-minute
        cache.

        Credits: 2 (an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-product

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Product handle, or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/detail",
            json=_drop_none(body),
        )

    def products_batch(
        self,
        *,
        store: str,
        handles: List[str],
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Several Shopify products.

        Up to 50 products. A repeated handle is read once. Each found
        product is billed at 2 credits. A missing handle is a per-row
        `not_found` and is not billed. A handle that could not be read is a
        per-row `unavailable` and is not billed. When every handle is missing
        the call is not billed. When every handle is unavailable, the call is
        503.

        Credits: 2 per product found (missing and unreadable handles and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-batch

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handles: Product handles, at most 50.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handles": handles,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/batch",
            json=_drop_none(body),
        )

    def product_search(
        self,
        *,
        store: str,
        q: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        mode: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search a Shopify catalog.

        Search the store's catalog through the suggest feed. Both modes cost 2 credits. A result
        keeps at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. An empty result is not billed.

        Credits: 2 in either mode (an empty result and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-product-search

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            q: Search words.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            mode: full and suggest both read the suggest feed. An empty result is free. (default 'full')
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "q": q,
            "mode": mode,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/search",
            json=_drop_none(body),
        )

    def products_on_sale(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify products currently on sale.

        Products on this page whose compare-at price is higher than the current price. A page
        keeps at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists, `next_cursor` is the
        cursor for it. A page with none is an empty list and is not billed.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-on-sale

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/on-sale",
            json=_drop_none(body),
        )

    def products_new(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Newest Shopify products.

        The catalog sorted newest first (`created-descending`). A page keeps
        at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists,
        `next_cursor` is the cursor for it.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-new

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/new-arrivals",
            json=_drop_none(body),
        )

    def products_best(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Best-selling Shopify products.

        The catalog in the store's best-selling order. A page keeps at most
        100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists,
        `next_cursor` is the cursor for it.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-best

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/best-sellers",
            json=_drop_none(body),
        )

    def recommendations(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Products recommended alongside one product.

        The store's own related products for one handle. A result keeps at
        most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. An unknown handle is 404.
        A `variants` value that is not a list on that product is 503 and is
        not billed. An empty recommendation list is not billed.

        Credits: 2 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-recommendations

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Product handle, or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/recommendations",
            json=_drop_none(body),
        )

    def inventory(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Published stock for one Shopify product.

        Variant availability. `quantity` is null when the store does not publish a count, and
        `low_stock` is true only when a published count is between 1 and 5. Repeated lookups are
        cached for 15 minutes.

        Credits: 2 (an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-inventory

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Product handle, or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/inventory",
            json=_drop_none(body),
        )

    def reviews(
        self,
        *,
        store: str,
        product: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        max_reviews: Optional[int] = None,
        min_rating: Optional[float] = None,
        max_rating: Optional[float] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Reviews on a Shopify product.

        Reviews from Judge.me or the store's own product-review markup on the product page, or
        from schema.org Review markup when neither is present. Reviewer emails are removed.
        Names are not returned. No widget and no reviews is an empty list and is not billed. A
        widget this route cannot read is 422 and is not billed. An unknown product is 404.

        Credits: 9 for the product page, plus 2 for each further page of 20 reviews read (the
        default `max_reviews` of 50 holds at most 13). No reviews, an unknown product and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/shopify-reviews

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            product: Product handle or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            max_reviews: How many reviews to return. The first page costs 9 credits and each further page of 20
                costs 2. Default 50 holds 13. (default 50, 1..500)
            min_rating: Keep reviews at or above this rating.
            max_rating: Keep reviews at or below this rating.
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "product": product,
            "max_reviews": max_reviews,
            "min_rating": min_rating,
            "max_rating": max_rating,
            "cursor": cursor,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/products/reviews",
            json=_drop_none(body),
        )

    def collections(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify collections.

        One page of published collections. When the page is full, `next_page` is the next page
        number. An empty page is not billed.

        Credits: 4 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-collections

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Collections on this page. (default 50, 1..50)
            page: 1-based page. (default 1, 1..10000)
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/collections",
            json=_drop_none(body),
        )

    def collection_products(
        self,
        *,
        store: str,
        collection: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Products in a Shopify collection.

        One page of products in a collection. A page keeps at most 100
        variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists,
        `next_cursor` is the cursor for it. An unknown collection is 404
        and is not billed.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-collection-products

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            collection: Collection handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "collection": collection,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/collections/products",
            json=_drop_none(body),
        )

    def suggestions(
        self,
        *,
        store: str,
        q: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify search suggestions.

        The store's suggest feed for a query. A result keeps at most 100
        variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. An empty result is not billed.

        Credits: 2 (an empty result and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-suggestions

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            q: Search words.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "q": q,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/search/suggestions",
            json=_drop_none(body),
        )

    def sitemap(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify store sitemap.

        Locations in the store's sitemap index. An empty sitemap is not billed.

        Credits: 9 (an empty sitemap and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-sitemap

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/store/sitemap",
            json=_drop_none(body),
        )

    def catalog_stats(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        max_pages: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify catalog counts.

        Products seen, vendors and the price span across `max_pages` catalog pages (at most 5).
        Each page costs 9 credits. An empty scan is not billed.

        Credits: 9 per catalog page scanned (`max_pages` 1-5, so at most 45); an empty scan and
        failed requests are free

        Reference: https://scrapercompany.com/docs/reference/shopify-catalog-stats

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            max_pages: Catalog pages to scan. Each page costs 9 credits. (default 1, 1..5)
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "max_pages": max_pages,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/store/catalog-stats",
            json=_drop_none(body),
        )

    def pages(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify pages.

        Published pages. An empty list is not billed.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-pages

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Pages to return. (default 50, 1..250)
            page: 1-based page. (default 1, 1..1000)
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
        }
        return self._client.request("POST", "/v1/retail/shopify/pages", json=_drop_none(body))

    def page(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Shopify page.

        One page by handle. An unknown handle is 404.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-page

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Page handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/pages/detail",
            json=_drop_none(body),
        )

    def blogs(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify blogs.

        Blogs named in the store's sitemap. An empty list is not billed.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-blogs

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return self._client.request("POST", "/v1/retail/shopify/blogs", json=_drop_none(body))

    def articles(
        self,
        *,
        store: str,
        blog: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Articles in a Shopify blog.

        Articles from the blog's Atom feed, including the store's byline. An unknown blog is
        404.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-articles

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            blog: Blog handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "blog": blog,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/blogs/articles",
            json=_drop_none(body),
        )

    def article(
        self,
        *,
        store: str,
        blog: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Shopify article.

        One article by handle. An unknown article is 404.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-article

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            blog: Blog handle.
            handle: Article handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "blog": blog,
            "handle": handle,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/blogs/article",
            json=_drop_none(body),
        )

    def stores_search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        ships_to: Optional[str] = None,
        ships_from: Optional[bool] = None,
        store_country: Optional[str] = None,
        price_min: Optional[float] = None,
        price_max: Optional[float] = None,
        on_sale: Optional[bool] = None,
        in_stock: Optional[bool] = None,
        min_rating: Optional[float] = None,
        has_email: Optional[bool] = None,
        has_phone: Optional[bool] = None,
        detail: Optional[str] = None,
        enrich_website: Optional[str] = None,
        skip_seen_list: Optional[Union[List[str], str]] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        max_pages_scanned: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find Shopify merchants.

        Merchants that sell what you describe. `detail=full` (the default)
        includes published business contacts and costs 5 credits per store;
        `detail=light` costs 1. Any non-empty page costs at least 5 credits.
        Visiting a merchant's own site (`enrich_website`) costs 14 credits only
        when it finds a new email or phone. An empty page is not billed. When
        the byte budget cuts the scan short, `truncated` is true, `exhausted`
        is false, and `next_cursor` resumes the page in progress. When the
        next upstream cursor cannot be kept whole, `paging_stopped` is true,
        `exhausted` is true, and `next_cursor` is absent. When discovery does
        not answer, the call is 503 with Retry-After and is not billed.

        Credits: 5 per store with `detail: full` (the default), 1 per store with `detail:
        light`, and at least 5 for any page with stores; plus 14 for each `enrich_website` visit
        that finds a new email or phone. An empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/shopify-stores-search

        Args:
            query: Words a shopper would type. Required unless category is set.
            category: Top-level category name or id: women, men, accessories, beauty, home, electronics,
                luggage, toys, pet, fitness, baby, food, sporting goods, arts and crafts.
            ships_to: ISO country the product ships to.
            ships_from: Prefer merchants that ship from ships_to. (default false)
            store_country: Keep merchants whose published address is in this country. Merchants with no published
                country are left out.
            price_min: Minimum sample-product price.
            price_max: Maximum sample-product price.
            on_sale: Only products the merchant marks on sale. (default false)
            in_stock: Only products the merchant marks in stock. (default false)
            min_rating: Minimum average product rating.
            has_email: Keep merchants that publish an email. (default false)
            has_phone: Keep merchants that publish a phone. (default false)
            detail: full reads each merchant's contacts. light returns the search card only and costs 1
                credit per store instead of 5. (default 'full')
            enrich_website: off, missing_email, or all. Visits the merchant's own site for more contacts and costs
                14 credits only when a new email or phone is found. (default 'off')
            skip_seen_list: Handles to skip on this call. At most 10000 handles, each at most 200 characters. A
                saved list name is not available and is refused.
            limit: Merchants to return. (default 25, 1..100)
            cursor: Opaque cursor from a previous page.
            max_pages_scanned: Discovery pages to scan. A one-store result is charged 5 credits, which covers 5 pages,
                or 3 when each store's contacts are read. The scan stops there and returns a cursor.
                (default 25, 1..25)
            market: Market code echoed on the answer. It does not change the currency the store publishes.
        """
        body = {
            "query": query,
            "category": category,
            "ships_to": ships_to,
            "ships_from": ships_from,
            "store_country": store_country,
            "price_min": price_min,
            "price_max": price_max,
            "on_sale": on_sale,
            "in_stock": in_stock,
            "min_rating": min_rating,
            "has_email": has_email,
            "has_phone": has_phone,
            "detail": detail,
            "enrich_website": enrich_website,
            "skip_seen_list": skip_seen_list,
            "limit": limit,
            "cursor": cursor,
            "max_pages_scanned": max_pages_scanned,
            "market": market,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/stores/search",
            json=_drop_none(body),
        )

    def stores_lookup(
        self,
        *,
        stores: List[str],
        enrich_website: Optional[str] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up Shopify merchants.

        Merchant records for up to 50 handles, merchant-page URLs or domains. A repeated handle
        is read once. Each store found costs 5 credits. An unknown handle is a per-row 404. A
        reference that is not a handle or a domain is 422. When the byte budget cuts the lookup
        short, `truncated` is true and handles not yet read are omitted. When none are found the
        call is not billed. When discovery does not answer, the call is 503 with Retry-After and
        is not billed.

        Credits: 5 per store found, plus 14 for each `enrich_website` visit that finds a new
        email or phone (unknown handles, unfinished rows and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-stores-lookup

        Args:
            stores: Handles, merchant-page URLs, or domains. At most 50. An unknown handle is a per-row 404
                and is not billed.
            enrich_website: off, missing_email, or all. Costs 14 credits only when the merchant's site adds an email
                or phone. (default 'off')
            market: Market code echoed on the answer. It does not change the currency the store publishes.
        """
        body = {
            "stores": stores,
            "enrich_website": enrich_website,
            "market": market,
        }
        return self._client.request(
            "POST",
            "/v1/retail/shopify/stores/lookup",
            json=_drop_none(body),
        )


class GooglePlay:
    """Google Play: https://scrapercompany.com/google-play-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def app(
        self,
        *,
        app_id: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's Google Play listing.

        One app's Play Store listing.

        No login needed. The answer carries title, developer (name, Play's developer id, email,
        website), rating with ratings and review counts and the 1-5 star histogram, installs
        (Play's text, the minimum and Play's unrounded count), price, ads and in-app purchases,
        content rating, genre, release and update dates (Play's text verbatim plus ISO UTC from
        its epoch), version and minimum Android when the listing states them, description,
        what's new, icon, header, screenshots, video and the data-safety highlights. `gl` sets
        the storefront (currency, country histogram), `hl` the language. An unknown package is a
        404 and is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-app

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/google_play/app", json=_drop_none(body))

    def reviews(
        self,
        *,
        app_id: str,
        sort: Optional[Union[Literal["most_relevant", "newest", "rating"], str]] = None,
        rating: Optional[int] = None,
        count: Optional[int] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's Google Play reviews.

        One page of an app's Google Play reviews.

        `sort` is Play's order (`most_relevant`,
        `newest`, `rating`), `rating` keeps one star level, `count` sets the
        page size (up to 200). Each review: id, author name and avatar, stars,
        text, date (ISO UTC from Play's epoch), thumbs-up count, the app
        version it was written against, and the developer's reply with its
        date. Pass `next_page_token` back as `page_token` (same app_id, sort
        and rating) for the next page; it is absent on the last page. One page
        is one charge; an empty page is free; an unknown package is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-reviews

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            sort: Play's own review order. - `most_relevant`: Most relevant (Play's default order) -
                `newest`: Newest first - `rating`: Play's rating order (measured: 5-star reviews first)
                (default 'most_relevant')
            rating: Only reviews with this many stars (Play's own star filter). Omit for all.
            count: Reviews per page, 1..200. One page is one billed call whatever its size. (default 40,
                1..200)
            page_token: `next_page_token` from the previous page of the same app_id, sort and rating. Omit for
                the first page.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "sort": sort,
            "rating": rating,
            "count": count,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/google_play/reviews", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Play app search.

        One Play Store search page: up to ~30 apps in Play's order.

        Each app: `app_id` (the package for
        `/v1/google_play/app` and `/reviews`), title, developer, rating,
        price, genre, installs text, description, icon and link. A
        navigational query ("spotify") puts Play's featured card first,
        flagged `featured`. Play serves no second page (its own next-page
        token is empty). An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-search

        Args:
            q: Search query, as typed in the Play Store.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "q": q,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/google_play/search", json=_drop_none(body))


class AppStore:
    """Apple App Store: https://scrapercompany.com/app-store-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def charts(
        self,
        *,
        country: Optional[str] = None,
        chart: Optional[Union[Literal["top-free", "top-paid"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Apple App Store top free/paid charts.

        Fetch ranked Apple App Store top-free or top-paid app charts by country.

        Credits: 2 per chart of up to 100 apps (an empty chart and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-charts

        Args:
            country: 2-letter App Store country code. (default 'us')
            chart: Chart type (`top-free` or `top-paid`). (default 'top-free')
            limit: Number of ranked apps to return (1-100). (default 25, 1..100)
        """
        body = {
            "country": country,
            "chart": chart,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/appstore/charts", json=_drop_none(body))

    def app(
        self,
        *,
        app_id: Optional[str] = None,
        bundle_id: Optional[str] = None,
        country: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's App Store record with rating histogram.

        One app's record from Apple's public iTunes lookup API.

        By numeric `app_id` or by `bundle_id`, in one storefront (`country`).
        The answer carries name, developer and seller, price with currency,
        the all-time and current-version rating and counts, version, release
        notes, release and update dates (Apple's ISO), size in bytes, minimum
        iOS, genres, content rating and advisories, description, icon,
        screenshots and languages, plus the 1-5 star `histogram`; if the
        histogram cannot be read the record still answers and
        `meta.histogram_error` says why.
        An app missing from the storefront is a 404 and is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-app

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            bundle_id: Bundle id instead of `app_id`, e.g. `com.spotify.client` (the iTunes lookup's
                `bundleId`).
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
        """
        body = {
            "app_id": app_id,
            "bundle_id": bundle_id,
            "country": country,
        }
        return self._client.request("POST", "/v1/app_store/app", json=_drop_none(body))

    def reviews(
        self,
        *,
        app_id: str,
        country: Optional[Union[t.Country, str]] = None,
        sort: Optional[Union[Literal["most_helpful", "most_recent", "most_favorable", "most_critical"], str]] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's App Store reviews.

        One page (up to 20, Apple's cap) of written App Store reviews.

        `sort`: `most_helpful` (the App Store page's order),
        `most_recent`, `most_favorable`, `most_critical`. Each review: id,
        title, text, stars, author, date (Apple's ISO), whether it was edited,
        and the developer's response with its date. Page with `offset` =
        the previous answer's `next_offset` (absent on the last page). Ratings
        without text are not reviews and never appear here. An empty page is
        free; an unknown app is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-reviews

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            sort: Apple's own review order. - `most_helpful`: Most helpful (the App Store page's own
                order) - `most_recent`: Newest first - `most_favorable`: Most favorable first -
                `most_critical`: Most critical first (default 'most_helpful')
            offset: Reviews to skip: 0 for the first page, then the previous answer's `next_offset` (steps
                of 20). (default 0, 0..50000)
        """
        body = {
            "app_id": app_id,
            "country": country,
            "sort": sort,
            "offset": offset,
        }
        return self._client.request("POST", "/v1/app_store/reviews", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
        country: Optional[Union[t.Country, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """App Store app search via the iTunes Search API.

        Apps matching `q` in one storefront, from Apple's iTunes Search API.

        One call, up to `limit` apps (Apple caps it at 200 and may answer a
        few fewer). Each app: `app_id` (for `/v1/app_store/app` and
        `/reviews`), bundle id, title, developer, rating and count, price,
        primary genre, version, last update, icon and App Store URL. No
        paging: the API has no offset. An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-search

        Args:
            q: Search term.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            limit: Apps to return, 1..200 (Apple's own cap; it may answer a few fewer). One page, no
                offset. (default 50, 1..200)
        """
        body = {
            "q": q,
            "country": country,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/app_store/search", json=_drop_none(body))


class Alibaba1688:
    """1688: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["price_asc", "price_desc", "sales"], str]] = None,
        min_price_cny: Optional[float] = None,
        max_price_cny: Optional[float] = None,
        province: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """1688.com wholesale products by keyword.

        One page (up to 60) of 1688.com products for a keyword.

        Each product carries its price in yuan, quantity price tiers, minimum order quantity,
        units sold, repeat-buyer rate, image, province and city, and the supplier: company,
        business type (manufacturer or wholesaler), verified years, factory badges and service
        scores. Sponsored products are flagged with ``is_ad``. Sort by price or sales, or filter
        by price range or province. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/alibaba1688-search

        Args:
            q: Search keyword. Chinese finds the most products; English matches products whose titles
                contain the English words.
            page: 1-based results page. Only the first 2,000 results can be paged through. (default 1,
                1..2000)
            page_size: Products per page (1-60). (default 20, 1..60)
            sort: Sort order: price_asc (cheapest first), price_desc, or sales (best recent sellers
                first). Default: the site's relevance order. Sorted pages carry no sponsored products.
            min_price_cny: Lowest price in Chinese yuan (CNY).
            max_price_cny: Highest price in Chinese yuan (CNY). The filter uses the site's lowest listed price, so
                a product priced per variant can show a higher price; sponsored products can fall
                outside the range.
            province: Only suppliers in this mainland China province, in English or Chinese, e.g. 'Guangdong',
                'Zhejiang' or '浙江'.
        """
        body = {
            "q": q,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "min_price_cny": min_price_cny,
            "max_price_cny": max_price_cny,
            "province": province,
        }
        return self._client.request("POST", "/v1/1688/search", json=_drop_none(body))

    def product(
        self,
        *,
        url: Optional[str] = None,
        offer_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One 1688.com product's prices, variants and supplier.

        One 1688.com product by link or offer id.

        Returns the price range and quantity price tiers in yuan, minimum order quantity, stock,
        every variant with its options, stock, image, weight and package size, the product
        attributes, images, ships-from place, dispatch time, rating, category and the supplier.
        A product that no longer exists is a 404 and is not charged.

        Credits: 12 (a removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/alibaba1688-product

        Args:
            url: A 1688.com product link, e.g. https://detail.1688.com/offer/1057376718563.html.
            offer_id: The product's numeric offer id (the digits in its link). Give this or url.
        """
        body = {
            "url": url,
            "offer_id": offer_id,
        }
        return self._client.request("POST", "/v1/1688/product", json=_drop_none(body))


class Autoscout24:
    """Autoscout24: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        url: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """AutoScout24 European vehicles by make and model.

        One AutoScout24 search page (up to 20 vehicles).

        Each vehicle carries price and currency, condition, make, model, version, mileage, first
        registration, power, fuel, transmission, seller, location and photos. Pass a search URL
        or make/model.

        Credits: 2 per page (an empty page, an unknown make or model and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/autoscout24-search

        Args:
            url: An AutoScout24 search URL (any country site); overrides make/model.
            make: Vehicle make slug, e.g. 'bmw'. Needed unless url is given.
            model: Model group slug, e.g. '3-series'.
            limit: Maximum vehicles to return (one page). (default 20, 1..20)
        """
        body = {
            "url": url,
            "make": make,
            "model": model,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/autoscout24/search", json=_drop_none(body))

    def detail(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One AutoScout24 listing's full details.

        One AutoScout24 listing: price and tax treatment, full description, equipment by
        category, dimensions, seller phones and location, availability, warranty and photos.

        Credits: 2 (a removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/autoscout24-detail

        Args:
            url: An AutoScout24 listing URL on a country site: /offers/ on .com, or that site's own
                listing path (/angebote/, /offres/, /annunci/, ...).
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/autoscout24/detail", json=_drop_none(body))


class Autotrader:
    """Autotrader: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        url: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        zip: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """AutoTrader US vehicles by make, model and ZIP.

        One AutoTrader search page (up to 25 vehicles).

        Each vehicle carries VIN, condition, price, year, make, model, mileage, colors, engine,
        transmission, drivetrain, fuel economy, photo and dealer location. Pass a search URL or
        make/model with a ZIP.

        Credits: 2 per page (an empty page, an unknown make or model and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/autotrader-search

        Args:
            url: An AutoTrader search URL; overrides the make/model/zip fields.
            make: Vehicle make slug, e.g. 'honda'. Needed unless url is given.
            model: Vehicle model slug, e.g. 'civic'.
            zip: 5-digit US ZIP code for the search area.
            limit: Maximum vehicles to return (one page). (default 25, 1..25)
        """
        body = {
            "url": url,
            "make": make,
            "model": model,
            "zip": zip,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/autotrader/search", json=_drop_none(body))


class Cargurus:
    """CarGurus: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        zip_code: str,
        distance: Optional[int] = None,
        entity_id: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        body_type: Optional[str] = None,
        condition: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_year: Optional[int] = None,
        max_year: Optional[int] = None,
        max_mileage: Optional[int] = None,
        sort: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """CarGurus US vehicle listings search.

        One page (up to 48) of CarGurus US vehicle listings.

        Give a 5-digit US `zip_code`, optional `make`/`model` or CarGurus
        `entity_id` (`m7` Toyota, `d292` Camry), `body_type`, `condition`
        (`used`, `new`, `all`), price/year/mileage caps, and `sort`. Each listing
        carries `listing_id` (feed it to `/v1/cargurus/listing`), title, year,
        make, model, trim, VIN, price, expected price, deal rating & score, days
        on market, mileage, powertrain, MPG, options, seller info, and photo.

        Empty pages and 503 refusals are not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cargurus-search

        Args:
            zip_code: 5-digit US ZIP code for distance search.
            distance: Search radius in miles (10-500). (default 50, 10..500)
            entity_id: Explicit CarGurus make ('m7') or model ('d292') entity id.
            make: Vehicle make name (e.g. 'Toyota', 'Honda', 'BMW').
            model: Vehicle model name (e.g. 'Camry', 'CR-V', 'Model 3').
            body_type: Body type filter: sedan, suv, truck, coupe, hatchback, minivan, convertible, wagon, van.
            condition: Inventory condition: used, new, or all. (default 'used')
            min_price: Minimum price in USD.
            max_price: Maximum price in USD.
            min_year: Minimum model year.
            max_year: Maximum model year.
            max_mileage: Maximum mileage.
            sort: Sort order: best_match, price_asc, price_desc, mileage_asc, distance. (default
                'best_match')
            page: Result page (1-50). (default 1, 1..50)
            page_size: Listings per page (1-48). (default 24, 1..48)
        """
        body = {
            "zip_code": zip_code,
            "distance": distance,
            "entity_id": entity_id,
            "make": make,
            "model": model,
            "body_type": body_type,
            "condition": condition,
            "min_price": min_price,
            "max_price": max_price,
            "min_year": min_year,
            "max_year": max_year,
            "max_mileage": max_mileage,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/cargurus/search", json=_drop_none(body))

    def listing(
        self,
        *,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One CarGurus vehicle listing in full.

        Full details for one CarGurus listing by `listing_id` or `url`.

        Includes full specs, dealer description, vehicle history (accidents and owners), listing
        price history, NCAP safety ratings, fee/tax details, seller address & rating, and all
        photos. Removed or unknown listings return 404 and are not billed.

        Credits: 2 (an unavailable listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cargurus-listing

        Args:
            listing_id: Numeric CarGurus listing_id from /v1/cargurus/search.
            url: A cargurus.com vehicle detail URL containing listingId.
        """
        body = {
            "listing_id": listing_id,
            "url": url,
        }
        return self._client.request("POST", "/v1/cargurus/listing", json=_drop_none(body))


class Craigslist:
    """Craigslist: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        city: str,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Craigslist search results for a city.

        One page of Craigslist results (up to about 350).

        Title, view URL, price and neighbourhood for each result.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/craigslist-search

        Args:
            city: Craigslist city subdomain, e.g. newyork.
            query: Search keywords.
            limit: Maximum listings to return. One Craigslist page holds up to about 350; the default
                returns all of them. (default 400, 1..400)
        """
        body = {
            "city": city,
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/craigslist/search", json=_drop_none(body))


class Ebay:
    """eBay: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        market: Optional[str] = None,
        page: Optional[int] = None,
        sort: Optional[str] = None,
        condition: Optional[str] = None,
        buying_format: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """eBay search: one page of listings.

        One page (up to 60) of eBay listings on the market's eBay site.

        Each listing carries the price (or price range) in the site's currency, the crossed-out
        price, auction bids and time left, best offer, delivery cost, item location, units sold,
        watchers and the seller with their feedback. Sold listings are not offered: eBay sends a
        signed-out visitor to its sign-in page for them.

        Credits: 8 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ebay-search

        Args:
            q: Search terms, as typed into eBay.
            market: Which eBay site: US (ebay.com), GB, DE, AU, CA, FR, IT or ES. Prices are in that site's
                currency. (default 'US')
            page: Result page. (default 1, 1..100)
            sort: best_match, price_low, price_high, newly_listed or ending_soonest. (default
                'best_match')
            condition: new or used.
            buying_format: auction or buy_it_now.
            min_price: Minimum price.
            max_price: Maximum price.
        """
        body = {
            "q": q,
            "market": market,
            "page": page,
            "sort": sort,
            "condition": condition,
            "buying_format": buying_format,
            "min_price": min_price,
            "max_price": max_price,
        }
        return self._client.request("POST", "/v1/retail/ebay/search", json=_drop_none(body))


class Etsy:
    """Etsy: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Etsy search results.

        One Etsy search page (48).

        Listing id, URL, title, image, brand, price and currency. A search can take up to 90 s.

        Credits: 17 per page (48 listings at limit 48; an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/etsy-search

        Args:
            q: Search keywords.
            limit: Maximum listings (one search page). (default 48, 1..48)
        """
        body = {
            "q": q,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/etsy/search", json=_drop_none(body))


class Homedepot:
    """Home Depot: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        store_id: Optional[str] = None,
        zip_code: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Home Depot products for a search or category, 24 a page.

        One page of Home Depot products for a `query` or a `category`.

        Each row has the `item_id` (feed it to `/v1/homedepot/product` or
        `/v1/homedepot/stock`), title, brand, model, store SKU, link, price,
        was-price, discount, clearance price, special-buy flag, rating, review
        count, image, and whether pickup and delivery are offered. Give
        `store_id` for that store's prices. A search Home Depot sends to a
        category is followed there (`search_information.redirected_to`). An empty
        page is not billed; a failed call is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-search

        Args:
            query: What to search for, as typed in Home Depot's search box: 'cordless drill', 'hammer',
                '2x4 lumber'.
            category: A Home Depot category link (https://www.homedepot.com/b/Appliances-
                Refrigerators/N-5yc1vZc3pi) or its N- code.
            store_id: Home Depot store number for store prices (from POST /v1/homedepot/stores), e.g. '6175'.
            zip_code: US ZIP code for delivery availability, e.g. '10001'.
            page: Result page. (default 1, 1..84)
            page_size: Products per page (1-48). (default 24, 1..48)
        """
        body = {
            "query": query,
            "category": category,
            "store_id": store_id,
            "zip_code": zip_code,
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/homedepot/search", json=_drop_none(body))

    def product(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
        store_id: Optional[str] = None,
        zip_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Home Depot product with store price and shelf stock.

        One product in full by `item_id` or link.

        Title, brand, model, store SKU, price, was-price, discount, clearance,
        rating, review count, description, highlights, specifications, images,
        availability, and every fulfillment option: in-store pickup with the
        store's shelf quantity, ship to store, and delivery with dates. Give
        `store_id` (and `zip_code`) for that store's price and stock. An unknown
        item is a 404 and is not billed.

        Credits: 2 (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-product

        Args:
            item_id: The 9-digit item id (the number at the end of a product link, or `item_id` from a
                search).
            url: A homedepot.com/p/ product link instead of `item_id`.
            store_id: Store number for the store price and its shelf stock.
            zip_code: US ZIP code for delivery options and dates.
        """
        body = {
            "item_id": item_id,
            "url": url,
            "store_id": store_id,
            "zip_code": zip_code,
        }
        return self._client.request("POST", "/v1/homedepot/product", json=_drop_none(body))

    def stock(
        self,
        *,
        zip_code: str,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
        radius: Optional[int] = None,
        max_stores: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A Home Depot product's price and shelf stock in stores near a ZIP.

        One product checked in the nearest stores to a ZIP code.

        For each store (nearest first, up to `max_stores`): its id, name, city, phone and
        distance, the store's price and clearance price, and whether the shelf has it with the
        quantity Home Depot shows for in-store pickup (`sold_in_store` is false where the store
        does not carry it). A summary counts stores in stock and total units. An unknown item or
        ZIP is a 404 and is not billed; no store in range is an empty answer, not billed.

        Credits: 3 (an unknown item or ZIP and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-stock

        Args:
            zip_code: US ZIP code to search stores around.
            item_id: The 9-digit item id.
            url: A homedepot.com/p/ product link instead of `item_id`.
            radius: Search radius in miles. (default 25, 1..100)
            max_stores: Nearest stores to check (1-20). (default 10, 1..20)
        """
        body = {
            "item_id": item_id,
            "url": url,
            "zip_code": zip_code,
            "radius": radius,
            "max_stores": max_stores,
        }
        return self._client.request("POST", "/v1/homedepot/stock", json=_drop_none(body))

    def stores(
        self,
        *,
        place: str,
        radius: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Home Depot stores near a ZIP code or address.

        Stores near a place, nearest first: store id (for `store_id`), name, address, phone,
        distance, coordinates, hours and services. An unknown place is a 404 and is not billed.

        Credits: 1 (an unknown place and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-stores

        Args:
            place: A US ZIP code or an address, e.g. '10001' or 'Atlanta, GA'.
            radius: Search radius in miles. (default 50, 1..200)
            limit: Stores to return, nearest first. (default 10, 1..50)
        """
        body = {
            "place": place,
            "radius": radius,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/homedepot/stores", json=_drop_none(body))

    def reviews(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "oldest", "highest_rating", "lowest_rating", "most_helpful", "with_photos"], str]] = None,
        page: Optional[int] = None,
        rating: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a Home Depot product's reviews with the rating histogram.

        Ten reviews a page for one product, newest first by default.

        Each review has its rating, title, text, date, the reviewer's display
        name and location as shown on the site, whether they recommend it,
        helpful votes, badges (such as verified purchaser), photo links, replies
        from the brand, and `reviewed_item_id`: Home Depot pools reviews across a
        product's sizes and colors, so a review may be for a sibling item.
        `summary` has the average rating, the review count, recommend counts and
        the 1-5 star histogram; with `rating` set it counts only that star
        level. Page with `page` while `search_information.has_more` is true. An
        unknown item is a 404 and is not billed; an empty page is not billed.

        Credits: 2 per page (an unknown item, an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-reviews

        Args:
            item_id: The 9-digit item id (the number at the end of a product link, or `item_id` from a
                search).
            url: A homedepot.com/p/ product link instead of `item_id`.
            sort: Review order: newest (default), oldest, highest_rating, lowest_rating, most_helpful, or
                with_photos (reviews with photos first). (default 'newest')
            page: Review page, 10 reviews a page. (default 1, 1..500)
            rating: Only reviews with this star rating (1-5).
        """
        body = {
            "item_id": item_id,
            "url": url,
            "sort": sort,
            "page": page,
            "rating": rating,
        }
        return self._client.request("POST", "/v1/homedepot/reviews", json=_drop_none(body))


class Idealo:
    """Idealo: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        domain: Optional[Union[Literal["idealo.at", "idealo.co.uk", "idealo.de", "idealo.es", "idealo.fr", "idealo.it"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Idealo price comparison: one page of products.

        One page of Idealo search results (idealo.de, .at, .fr, .it, .es, .co.uk).

        Each product carries Idealo's lowest offer price ("from"), the number
        of merchant offers and the product's Idealo page. Prices are in the
        domain's currency and usually exclude shipping. `product_id` feeds
        `POST /v1/retail/idealo/offers` for the per-merchant offers. A query
        with no match is an empty list and is not billed.

        Credits: 13 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/idealo-search

        Args:
            q: Search terms, as typed into Idealo's search box.
            domain: Idealo country site. Prices are in that site's currency: EUR on
                idealo.de/.at/.fr/.it/.es, GBP on idealo.co.uk. (default 'idealo.de')
        """
        body = {
            "domain": domain,
            "q": q,
        }
        return self._client.request("POST", "/v1/retail/idealo/search", json=_drop_none(body))

    def offers(
        self,
        *,
        product_id: str,
        domain: Optional[Union[Literal["idealo.at", "idealo.co.uk", "idealo.de", "idealo.es", "idealo.fr", "idealo.it"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Idealo per-merchant offers for one product.

        The merchant offers on one Idealo product page.

        One row per merchant: its name, Idealo's shop id and its price in the domain's currency,
        in Idealo's own order (the first page of offers). An unknown `product_id` is a 404 and
        is not billed; a product with no current offers is an empty list and is not billed.

        Credits: 13 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/idealo-offers

        Args:
            product_id: Idealo's numeric product id: `product_id` of a result from `POST
                /v1/retail/idealo/search`.
            domain: Idealo country site. Prices are in that site's currency: EUR on
                idealo.de/.at/.fr/.it/.es, GBP on idealo.co.uk. (default 'idealo.de')
        """
        body = {
            "domain": domain,
            "product_id": product_id,
        }
        return self._client.request("POST", "/v1/retail/idealo/offers", json=_drop_none(body))


class Karrot:
    """Karrot: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        region: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Karrot second-hand search by region.

        One page (60) of Karrot second-hand products.

        Name, URL, image, price and currency for each product.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/karrot-search

        Args:
            query: Search keywords.
            region: Karrot region segment, e.g. ca or uk. (default 'ca')
            limit: Maximum listings (one search page). (default 60, 1..60)
        """
        body = {
            "query": query,
            "region": region,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/karrot/search", json=_drop_none(body))


class Kickstarter:
    """Kickstarter: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        sort: Optional[str] = None,
        state: Optional[str] = None,
        category_id: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.KickstarterSearchResponse]":
        """Search Kickstarter crowdfunding projects with funding totals, backers and deadlines.

        Search live and successful crowdfunding campaigns on Kickstarter by keyword, sort, and
        state.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kickstarter-search

        Args:
            query: Optional keyword search (e.g. 'smartwatch', 'coffee', '3d printer').
            sort: Sort order: 'magic', 'popularity', 'newest', 'end_date', 'most_funded', or
                'most_backed'. (default 'magic')
            state: Optional campaign state: 'live' or 'successful'.
            category_id: Optional Kickstarter numeric category ID.
            page: Result page number (1-100). (default 1, 1..100)
            limit: Maximum campaigns to return per page (1-50). (default 12, 1..50)
        """
        body = {
            "query": query,
            "sort": sort,
            "state": state,
            "category_id": category_id,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/kickstarter/search", json=_drop_none(body))


class Kijiji:
    """Kijiji: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        url: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Kijiji search results for a search URL.

        One page of Kijiji ads for a search URL.

        Title, URL, price, location, image and posted time for each ad.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kijiji-search

        Args:
            url: A www.kijiji.ca search URL.
            limit: Maximum listings to return. (default 40, 1..100)
        """
        body = {
            "url": url,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/kijiji/search", json=_drop_none(body))


class Kleinanzeigen:
    """Kleinanzeigen.de: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.KleinanzeigenSearchResponse]":
        """Search Germany's #1 classifieds marketplace (Kleinanzeigen.de) with EUR prices, locations and shipping.

        Search Kleinanzeigen.de ads by keyword, min/max EUR price, and page.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kleinanzeigen-search

        Args:
            query: Search keyword in German or English (e.g. `iphone`, `fahrrad`, `bmw`, `wohnung`).
            min_price: Optional minimum price in EUR.
            max_price: Optional maximum price in EUR.
            page: 1-based page number. (default 1, 1..50)
            limit: Ads per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "min_price": min_price,
            "max_price": max_price,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/kleinanzeigen/search", json=_drop_none(body))


class OpenFoodFacts:
    """Open Food Facts: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        brand: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.OpenFoodFactsSearchResponse]":
        """Search 3.5M+ packaged food products with barcodes, Nutri-Score, allergens and nutrition facts.

        Search Open Food Facts grocery and CPG products by keyword, category, and brand.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openfoodfacts-search

        Args:
            query: Product keyword search (e.g. `nutella`, `oat milk`, `protein bar`).
            category: Optional category tag filter (e.g. `chocolates`, `beverages`, `cereals`).
            brand: Optional brand name filter (e.g. `ferrero`, `nestle`, `danone`).
            page: 1-based page number. (default 1, 1..100)
            limit: Products per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "brand": brand,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/openfoodfacts/search", json=_drop_none(body))

    def product(
        self,
        *,
        barcode: str,
    ) -> "ApiResponse[t.OpenFoodFactsProductResponse]":
        """Look up one packaged food product by EAN/UPC barcode.

        Fetch complete brand, ingredients, allergens, Nutri-Score, and per-100g nutrition for
        one barcode.

        Credits: 2 per barcode lookup (unknown barcodes and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openfoodfacts-product

        Args:
            barcode: EAN-13, EAN-8, or UPC barcode digits (e.g. `3017620422003`).
        """
        body = {
            "barcode": barcode,
        }
        return self._client.request("POST", "/v1/openfoodfacts/product", json=_drop_none(body))


class Pricecharting:
    """PriceCharting: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search PriceCharting trading card & collectible prices.

        Search PriceCharting for Pokemon, sports card, TCG, and retro game ungraded and graded
        prices.

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pricecharting-search

        Args:
            query: Card or collectible search query.
            limit: Maximum products to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/pricecharting/search", json=_drop_none(body))


class Recalls:
    """Product Recalls: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        source: Optional[Union[Literal["cpsc", "fda", "nhtsa", "canada"], str]] = None,
        query: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        year: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search official product recalls (CPSC, FDA, NHTSA and Health Canada).

        Official safety recalls from one authority per call: CPSC (consumer products), FDA
        (food, drugs, devices), NHTSA (vehicles, by make, model and year) or Health Canada.

        Credits: 2 per search of up to 100 recalls (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/recalls-search

        Args:
            source: Recall authority (`cpsc`, `fda`, `nhtsa`, or `canada`). (default 'cpsc')
            query: Product keyword (for `cpsc` or `fda`).
            make: Vehicle make (required for `nhtsa`).
            model: Vehicle model (required for `nhtsa`).
            year: Vehicle model year (required for `nhtsa`).
            limit: Maximum recalls to return (1-100). (default 20, 1..100)
        """
        body = {
            "source": source,
            "query": query,
            "make": make,
            "model": model,
            "year": year,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/recalls/search", json=_drop_none(body))


class Resy:
    """Resy: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_meters: Optional[int] = None,
        day: Optional[str] = None,
        party_size: Optional[int] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resy restaurant search with optional reservation slots.

        Search Resy venues near a geo point by keyword/cuisine, with optional real-time
        reservation slot previews when ``day`` is supplied.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/resy-search

        Args:
            query: Search keyword or cuisine (e.g. 'pizza', 'sushi', 'italian').
            latitude: Center latitude for venue search. (default 40.7128, -90..90)
            longitude: Center longitude for venue search. (default -74.006, -180..180)
            radius_meters: Search radius in meters (default 16100 ~= 10 miles). (default 16100, 500..100000)
            day: Optional dining date (YYYY-MM-DD) to include live reservation slots.
            party_size: Party size when 'day' is supplied. (default 2, 1..20)
            page: 1-based results page (1-50). (default 1, 1..50)
            per_page: Venues per page (max 50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "latitude": latitude,
            "longitude": longitude,
            "radius_meters": radius_meters,
            "day": day,
            "party_size": party_size,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/resy/search", json=_drop_none(body))

    def venue(
        self,
        *,
        venue_id: Optional[int] = None,
        url_slug: Optional[str] = None,
        location: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resy restaurant profile and contact details.

        Fetch full details for one Resy venue by ``venue_id`` or ``url_slug`` + ``location``.

        Credits: 2 (an unknown restaurant and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/resy-venue

        Args:
            venue_id: Numeric Resy venue id (e.g. 6194). Supply either venue_id or url_slug + location.
            url_slug: Resy venue slug (e.g. 'carbone') or full Resy venue URL.
            location: Resy city code (e.g. 'ny', 'chi', 'sf', 'la') when passing url_slug.
        """
        body = {
            "venue_id": venue_id,
            "url_slug": url_slug,
            "location": location,
        }
        return self._client.request("POST", "/v1/resy/venue", json=_drop_none(body))

    def availability(
        self,
        *,
        venue_id: int,
        day: str,
        party_size: Optional[int] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resy real-time reservation slots for one venue.

        Fetch available reservation time slots for one Resy venue on a date and party size.

        Credits: 2 (a day with no open tables and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/resy-availability

        Args:
            venue_id: Numeric Resy venue id (from /v1/resy/search or /v1/resy/venue). (1..2147483647)
            day: Reservation date (YYYY-MM-DD).
            party_size: Number of guests (1-20). (default 2, 1..20)
            latitude: Optional latitude. (default 0.0, -90..90)
            longitude: Optional longitude. (default 0.0, -180..180)
        """
        body = {
            "venue_id": venue_id,
            "day": day,
            "party_size": party_size,
            "latitude": latitude,
            "longitude": longitude,
        }
        return self._client.request("POST", "/v1/resy/availability", json=_drop_none(body))


class Reverb:
    """Reverb: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        make: Optional[str] = None,
        condition: Optional[Union[Literal["brand-new", "b-stock", "mint", "excellent", "very-good", "good", "fair", "poor", "non-functioning"], str]] = None,
        price_min: Optional[float] = None,
        price_max: Optional[float] = None,
        sort: Optional[Union[Literal["price|asc", "price|desc", "published_at|desc", "published_at|asc"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search musical instruments, guitars, synths and pro audio on Reverb.

        Search Reverb listings by keyword, make, condition, price range and sort order.

        Credits: 2 per page of up to 50 listings (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reverb-search

        Args:
            query: Gear search keyword (e.g. 'fender stratocaster', 'moog sub 37', 'neumann u87').
            make: Optional manufacturer filter (e.g. 'Fender', 'Gibson', 'Roland').
            condition: Optional Reverb condition slug.
            price_min: Optional minimum price.
            price_max: Optional maximum price.
            sort: Optional sort order.
            page: 1-based results page (1-50). (default 1, 1..50)
            limit: Listings per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "make": make,
            "condition": condition,
            "price_min": price_min,
            "price_max": price_max,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/reverb/search", json=_drop_none(body))

    def listing(
        self,
        *,
        url_or_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full details for a Reverb musical instrument listing.

        Fetch complete specs, price, shipping, seller shop info and photos for a Reverb listing
        ID or URL.

        Credits: 2 (an unknown listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reverb-listing

        Args:
            url_or_id: Numeric Reverb listing ID (e.g. '66395528') or full https://reverb.com/item/... URL.
        """
        body = {
            "url_or_id": url_or_id,
        }
        return self._client.request("POST", "/v1/reverb/listing", json=_drop_none(body))


class Subito:
    """Subito.it Italy: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        ad_type: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.SubitoSearchResponse]":
        """Search Italy's #1 classifieds, cars & real estate marketplace (Subito.it) with EUR prices and geo.

        Search Subito.it listings by keyword, category, ad type, and price range.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/subito-search

        Args:
            query: Search keywords (e.g. `iphone`, `fiat 500`, `vespa`, `appartamento`).
            category: Optional category (`cars`, `motorcycles`, `real_estate`, `phones`, `computers`,
                `electronics`, `furniture`, `bikes`, `jobs`) or numeric Subito category ID.
            ad_type: Listing type: `s` (for sale), `u` (for rent), `k` (wanted), `h` (rent wanted). (default
                's')
            min_price: Optional minimum price in EUR.
            max_price: Optional maximum price in EUR.
            offset: Zero-based pagination offset. (default 0, 0..20000)
            limit: Ads per page (1-35). (default 30, 1..35)
        """
        body = {
            "query": query,
            "category": category,
            "ad_type": ad_type,
            "min_price": min_price,
            "max_price": max_price,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/subito/search", json=_drop_none(body))


class Target:
    """Target: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        zip_code: Optional[str] = None,
        store_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Target search: one page of products priced at a store.

        One page (up to 24) of Target products.

        Target prices by store, so every price is the one for `store_id` /
        `zip_code` (defaults: store 3991, ZIP 10001, New York), echoed in
        `search_parameters`. Each product carries the current and regular
        price, brand, rating, image and link. Stock status is not reported.

        Credits: 6 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/target-search

        Args:
            q: Search terms, as typed into target.com.
            zip_code: US ZIP code the price is quoted for (Target prices by store). Default 10001, New York.
                (default '10001')
            store_id: Target store id the price is quoted for; pair it with its ZIP (`store_id` and `zip_code`
                of a store from `POST /v1/retail/target/stores`). Default 3991, a New York store.
                (default '3991')
        """
        body = {
            "q": q,
            "zip_code": zip_code,
            "store_id": store_id,
        }
        return self._client.request("POST", "/v1/retail/target/search", json=_drop_none(body))

    def stores(
        self,
        *,
        zip_code: Optional[str] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
        within_miles: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Target stores near a ZIP: the store ids prices use.

        Target stores near a US ZIP (or a place such as `Chicago, IL`), nearest first, with the
        `store_id` and `zip_code` the Target search and product routes price at, the address,
        distance, phone, today's hours and whether the store is open now. No store in range is
        an empty list and is not charged; a place Target cannot find is a 422.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/target-stores

        Args:
            zip_code: US ZIP code to search around.
            query: A place instead of a ZIP, e.g. `Chicago, IL`.
            limit: Most stores returned, nearest first. (default 10, 1..20)
            within_miles: Search radius in miles. (default 50, 1..500)
        """
        body = {
            "zip_code": zip_code,
            "query": query,
            "limit": limit,
            "within_miles": within_miles,
        }
        return self._client.request("POST", "/v1/retail/target/stores", json=_drop_none(body))

    def product(
        self,
        *,
        tcin: str,
        zip_code: Optional[str] = None,
        store_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Target product by TCIN, priced at a store.

        One Target product by TCIN: title, brand, current and regular price at `store_id` /
        `zip_code`, UPC, rating, image and link.

        An unknown TCIN is a 404 and is not billed.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/target-product

        Args:
            tcin: Target's numeric item id (TCIN): `tcin` of a result from `POST
                /v1/retail/target/search`, or the number after `A-` in a target.com link.
            zip_code: US ZIP code the price is quoted for (Target prices by store). Default 10001, New York.
                (default '10001')
            store_id: Target store id the price is quoted for; pair it with its ZIP (`store_id` and `zip_code`
                of a store from `POST /v1/retail/target/stores`). Default 3991, a New York store.
                (default '3991')
        """
        body = {
            "tcin": tcin,
            "zip_code": zip_code,
            "store_id": store_id,
        }
        return self._client.request("POST", "/v1/retail/target/product", json=_drop_none(body))


class Tcgplayer:
    """TCGplayer: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """TCGplayer marketplace search: market price and supply.

        One page (up to 24) of TCGplayer products.

        Each product carries TCGplayer's market price, the lowest live listing (with and without
        shipping), the number of live listings, and the cheapest listing's quantity and seller.
        That is marketplace supply, not one store's stock. A query with no match is an empty
        list and is not billed.

        Credits: 13 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tcgplayer-search

        Args:
            q: Product name to search for (cards, sealed boxes, packs), across every game TCGplayer
                lists.
            size: Results on the page, 1-24. (default 24, 1..24)
        """
        body = {
            "q": q,
            "size": size,
        }
        return self._client.request("POST", "/v1/retail/tcgplayer/search", json=_drop_none(body))

    def product(
        self,
        *,
        product_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TCGplayer product's market price per printing.

        One TCGplayer product: name, set, product line and the market and listed-median price
        for each printing (Normal, Foil, ...).

        `market_price` is the Normal printing's, or the first printing that has
        one. An unknown `product_id` is a 404 and is not billed.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tcgplayer-product

        Args:
            product_id: TCGplayer's numeric product id: `product_id` of a result from `POST
                /v1/retail/tcgplayer/search`, or the number in a tcgplayer.com product link.
        """
        body = {
            "product_id": product_id,
        }
        return self._client.request("POST", "/v1/retail/tcgplayer/product", json=_drop_none(body))


class Ubereats:
    """Ubereats: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        city_slug: str,
        category: Optional[str] = None,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Uber Eats store listings by city and optional category.

        Fetch Uber Eats restaurant and store listings for a city slug and optional category.

        Credits: 2 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ubereats-search

        Args:
            city_slug: Uber Eats city slug (e.g. 'chicago-il', 'toronto-on', 'london').
            category: Optional cuisine/category slug (e.g. 'pizza', 'sushi', 'burgers').
            country: Optional 2-letter country path prefix for non-US cities (e.g. 'ca', 'gb', 'au').
            limit: Maximum stores to return (1-100). (default 20, 1..100)
        """
        body = {
            "city_slug": city_slug,
            "category": category,
            "country": country,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/ubereats/search", json=_drop_none(body))


class Vinted:
    """Vinted: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        country: Optional[Union[Literal["us", "uk", "fr", "de", "es", "it", "nl", "pl"], str]] = None,
        price_from: Optional[float] = None,
        price_to: Optional[float] = None,
        order: Optional[Union[Literal["relevance", "newest_first", "price_low_to_high", "price_high_to_low"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search secondhand fashion listings on Vinted across US and Europe.

        Search Vinted listings by keyword, country storefront, price range and sort order.

        Credits: 2 per page of up to 96 listings (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vinted-search

        Args:
            query: Fashion keyword or brand (e.g. 'nike', 'patagonia fleece', 'carhartt jacket').
            country: Vinted storefront country code. (default 'us')
            price_from: Optional minimum listing price.
            price_to: Optional maximum listing price.
            order: Optional sort order.
            page: 1-based results page (1-50). (default 1, 1..50)
            limit: Listings per page (1-60). (default 25, 1..60)
        """
        body = {
            "query": query,
            "country": country,
            "price_from": price_from,
            "price_to": price_to,
            "order": order,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/vinted/search", json=_drop_none(body))

    def item(
        self,
        *,
        url_or_id: str,
        country: Optional[Union[Literal["us", "uk", "fr", "de", "es", "it", "nl", "pl"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full details for a Vinted fashion item by URL or ID.

        Fetch complete price, brand, condition, description and photo for a Vinted item.

        Credits: 2 (an unknown listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vinted-item

        Args:
            url_or_id: Full Vinted item URL (https://www.vinted.com/items/...) or numeric item ID.
            country: Storefront country code when passing a bare numeric ID. (default 'us')
        """
        body = {
            "url_or_id": url_or_id,
            "country": country,
        }
        return self._client.request("POST", "/v1/vinted/item", json=_drop_none(body))


class Zalando:
    """Zalando: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        market: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Zalando search: one page of products.

        One page (24) of Zalando products on the market's Zalando site.

        Each product carries the price shown, the regular price and the amount off, the
        currency, brand, category, image and link; `total_results` is the search's result count.

        Credits: 5 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zalando-search

        Args:
            q: Search terms, as typed into Zalando.
            market: Which Zalando site: GB (zalando.co.uk), DE, FR, IT, NL, ES, PL or SE. Prices are in that
                site's currency. (default 'GB')
            page: Result page. (default 1, 1..50)
        """
        body = {
            "q": q,
            "market": market,
            "page": page,
        }
        return self._client.request("POST", "/v1/retail/zalando/search", json=_drop_none(body))


class AsyncAmazon:
    """Amazon: https://scrapercompany.com/amazon-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevanceblender", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank"], str]] = None,
        min_rating: Optional[float] = None,
        domain: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amazon product search.

        One page (~48) of Amazon search results.

        Prices follow the point of sale Amazon picks for the request — a Canadian one answers
        CAD — so `price_text` keeps the display string verbatim and `currency` carries the
        best-effort guess from its symbol. Sponsored rows come labelled in `sponsored` rather
        than dropped.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..20)
            sort: Amazon's own `s=` sort value; omit for Amazon's default. - `relevanceblender`: Featured
                (Amazon's default ranking) - `price-asc-rank`: Price: low to high - `price-desc-rank`:
                Price: high to low - `review-rank`: Avg. customer review - `date-desc-rank`: Newest
                arrivals Deprecated alias: `relevanceblanks` is accepted and treated as
                `relevanceblender`.
            min_rating: Amazon's customer-rating filter (0..4.5).
            domain: Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`,
                `amazon.co.jp`, `amazon.ca`) or 2-letter country code (`us`, `uk`, `de`, `fr`, `it`,
                `es`, `ca`, `jp`, `au`, `in`, etc.). Defaults to `amazon.com`.
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
            "min_rating": min_rating,
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/amazon/search", json=_drop_none(body))

    async def reviews(
        self,
        *,
        asin: str,
        domain: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A product's histogram and featured reviews.

        A product's ratings histogram and featured reviews.

        The `/product-reviews` list requires sign-in, so the answer is the product page's own
        reviews widget: the 5→1 histogram, the global ratings count, and the featured reviews
        (title, rating, date, author, body, "Verified Purchase", helpful votes). An answer with
        the histogram but no reviews is returned free: the route is billed for reviews.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-reviews

        Args:
            asin: Amazon's 10-character product id: `asin` of a result from `POST /v1/amazon/search`, or
                the code after `/dp/` in an amazon.com link.
            domain: Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`) or 2-letter
                country code. Defaults to `amazon.com`.
        """
        body = {
            "asin": asin,
            "domain": domain,
        }
        return await self._client.request("POST", "/v1/amazon/reviews", json=_drop_none(body))

    async def bestsellers(
        self,
        *,
        category: Optional[str] = None,
        list_type: Optional[Union[Literal["bestsellers", "new-releases", "movers-and-shakers", "most-wished-for"], str]] = None,
        url: Optional[str] = None,
        domain: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Amazon Best Sellers & New Releases charts.

        Ranked products from Amazon Best Sellers, New Releases, Movers & Shakers, or Most Wished
        For across 22 Amazon storefronts.

        Supply a `category` slug (e.g. `electronics`, `books`, `home-garden`) or a
        full Amazon chart `url`, and optional `domain` (`amazon.com`, `amazon.co.uk`,
        `amazon.de`, etc.).

        Credits: 2 per chart page (an empty chart and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/amazon-bestsellers

        Args:
            category: Category slug (e.g. `electronics`, `books`, `home-garden`, `beauty`, `toys-and-games`,
                `kitchen`). Omit for the store's top-level chart.
            list_type: Amazon chart type: `bestsellers`, `new-releases`, `movers-and-shakers`, or `most-wished-
                for`. (default 'bestsellers')
            url: Optional full Amazon Best Sellers / New Releases URL (overrides `category`, `list_type`,
                and `domain`).
            domain: Amazon storefront domain (e.g. `amazon.com`, `amazon.co.uk`, `amazon.de`,
                `amazon.co.jp`) or 2-letter country code. Defaults to `amazon.com`.
            page: Chart page (1 or 2). (default 1, 1..2)
        """
        body = {
            "category": category,
            "list_type": list_type,
            "url": url,
            "domain": domain,
            "page": page,
        }
        return await self._client.request("POST", "/v1/amazon/bestsellers", json=_drop_none(body))


class AsyncWalmart:
    """Walmart: https://scrapercompany.com/walmart-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["best_match", "price_low", "price_high", "rating", "best_seller", "new"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Walmart product search.

        One page (~40) of Walmart search results.

        Each item carries name, brand, price with currency, rating, review count, and the item
        id the reviews call keys off. Sponsored items come labelled in `sponsored` rather than
        dropped. `brand` is null when Walmart's search listing leaves it out, which since
        December 2026 is most items; /v1/walmart/product returns it.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-search

        Args:
            q: Search query.
            page: Result page. (default 1, 1..50)
            sort: Walmart's own `sort=` value; omit for Walmart's default. - `best_match`: Best match
                (Walmart's default) - `price_low`: Price: low to high - `price_high`: Price: high to low
                - `rating`: Highest customer rating - `best_seller`: Best sellers - `new`: Newest
        """
        body = {
            "q": q,
            "page": page,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/walmart/search", json=_drop_none(body))

    async def reviews(
        self,
        *,
        item_id: str,
        page: Optional[int] = None,
        sort: Optional[Union[Literal["relevancy", "most-helpful", "most-recent", "highest-rating", "lowest-rating"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of Walmart reviews with the summary.

        One page (10) of Walmart reviews for an item.

        The answer carries the review list (rating, title, text, date normalized from Walmart's
        M/D/YYYY, the "Verified Purchase" badge) plus the summary: average, total, per-star
        counts and percentages, recommended percentage, and Walmart's own `next_page` url.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-reviews

        Args:
            item_id: Numeric item id returned by `POST /v1/walmart/search`.
            page: Review page. (default 1, 1..100)
            sort: Walmart's own review sort. - `relevancy`: Most relevant (Walmart's default) - `most-
                helpful`: Most helpful - `most-recent`: Newest first - `highest-rating`: Highest rating
                first - `lowest-rating`: Lowest rating first (default 'relevancy')
        """
        body = {
            "item_id": item_id,
            "page": page,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/walmart/reviews", json=_drop_none(body))

    async def product(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Walmart product: price, seller, stock, specs and variants.

        One Walmart item by `item_id` or walmart.com/ip/ link.

        Title, brand, model, UPC, category path, price with was-price and list price, rollback
        and clearance flags, availability, rating and review count, the seller of the main offer
        (name, type, rating, Walmart fulfilled), how many other sellers offer it, shipping,
        pickup and delivery options with dates, return policy, images, description, highlights,
        specifications, and the variants (size, color, platform) with each one's item id, price
        and stock. An unknown item is a 404 and is not billed.

        Credits: 2 (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-product

        Args:
            item_id: Walmart's item id: the number at the end of a walmart.com/ip/ link, or `item_id` from
                `POST /v1/walmart/search`.
            url: A walmart.com/ip/ product link instead of `item_id`.
        """
        body = {
            "item_id": item_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/walmart/product", json=_drop_none(body))

    async def sellers(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Every seller's offer for one Walmart product.

        All offers for one item ("compare all sellers"), cheapest first with shipping.

        Per offer: seller id, name, type and rating, Walmart fulfilled, condition, price and
        was-price, availability, shipping price and delivery date, order limit, pickup, and the
        return policy. An item sold by one seller answers that one offer. An unknown item is a
        404 and is not billed; no offers is not billed.

        Credits: 2 (an unknown item, no offers and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/walmart-sellers

        Args:
            item_id: Walmart's item id: the number at the end of a walmart.com/ip/ link, or `item_id` from
                `POST /v1/walmart/search`.
            url: A walmart.com/ip/ product link instead of `item_id`.
        """
        body = {
            "item_id": item_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/walmart/sellers", json=_drop_none(body))


class AsyncShopify:
    """Shopify: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def store_check(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Is this a public Shopify store.

        Whether an address publishes a Shopify catalog.

        `password_protected` is set only when the shop identity document is a
        public Shopify catalog and the catalog then answers 401 or redirects
        to the password page. A 401 on the identity document itself is 422 and
        is not billed. An address that is not a public https URL is 422. An
        address that cannot be reached is 503 with Retry-After.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-store-check

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/store/check",
            json=_drop_none(body),
        )

    async def store(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify store identity.

        Name, domain, currency, country and published product and collection counts. A
        password-protected store and an address that is not Shopify are 422 and are not billed.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-store

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return await self._client.request("POST", "/v1/retail/shopify/store", json=_drop_none(body))

    async def store_profile(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify store profile and published contacts.

        Theme, installed storefront apps, policy links, menus, and the business emails, phones
        and social profiles the store publishes on its homepage or contact page. Lists are empty
        when the store publishes none. Personal names from structured data are not returned.

        Credits: 14 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-store-profile

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/store/profile",
            json=_drop_none(body),
        )

    async def products(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify products, one page.

        One page of the public product catalog. Prices are the store's own currency. `quantity`
        is present only when the store publishes a stock count; this list feed does not. A page
        keeps at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. Price and stock still use every variant. Past
        25,000 products the walk continues through collection feeds. When another page exists,
        `next_cursor` is the cursor for it. An empty page is not billed.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/retail/shopify/products", json=_drop_none(body))

    async def product(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Shopify product.

        One product, with every variant and image, plus barcodes and selling plans when the
        store publishes them. List pages cap variants at 100 and images at 25 and report
        `variants_omitted` and `images_omitted`; this route does not. An unknown handle is 404
        and is not billed. Repeated lookups of the same product are served from a 15-minute
        cache.

        Credits: 2 (an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-product

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Product handle, or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/detail",
            json=_drop_none(body),
        )

    async def products_batch(
        self,
        *,
        store: str,
        handles: List[str],
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Several Shopify products.

        Up to 50 products. A repeated handle is read once. Each found
        product is billed at 2 credits. A missing handle is a per-row
        `not_found` and is not billed. A handle that could not be read is a
        per-row `unavailable` and is not billed. When every handle is missing
        the call is not billed. When every handle is unavailable, the call is
        503.

        Credits: 2 per product found (missing and unreadable handles and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-batch

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handles: Product handles, at most 50.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handles": handles,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/batch",
            json=_drop_none(body),
        )

    async def product_search(
        self,
        *,
        store: str,
        q: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        mode: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search a Shopify catalog.

        Search the store's catalog through the suggest feed. Both modes cost 2 credits. A result
        keeps at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. An empty result is not billed.

        Credits: 2 in either mode (an empty result and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-product-search

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            q: Search words.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            mode: full and suggest both read the suggest feed. An empty result is free. (default 'full')
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "q": q,
            "mode": mode,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/search",
            json=_drop_none(body),
        )

    async def products_on_sale(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify products currently on sale.

        Products on this page whose compare-at price is higher than the current price. A page
        keeps at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists, `next_cursor` is the
        cursor for it. A page with none is an empty list and is not billed.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-on-sale

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/on-sale",
            json=_drop_none(body),
        )

    async def products_new(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Newest Shopify products.

        The catalog sorted newest first (`created-descending`). A page keeps
        at most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists,
        `next_cursor` is the cursor for it.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-new

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/new-arrivals",
            json=_drop_none(body),
        )

    async def products_best(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Best-selling Shopify products.

        The catalog in the store's best-selling order. A page keeps at most
        100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists,
        `next_cursor` is the cursor for it.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-products-best

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/best-sellers",
            json=_drop_none(body),
        )

    async def recommendations(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Products recommended alongside one product.

        The store's own related products for one handle. A result keeps at
        most 100 variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. An unknown handle is 404.
        A `variants` value that is not a list on that product is 503 and is
        not billed. An empty recommendation list is not billed.

        Credits: 2 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-recommendations

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Product handle, or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/recommendations",
            json=_drop_none(body),
        )

    async def inventory(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Published stock for one Shopify product.

        Variant availability. `quantity` is null when the store does not publish a count, and
        `low_stock` is true only when a published count is between 1 and 5. Repeated lookups are
        cached for 15 minutes.

        Credits: 2 (an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-inventory

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Product handle, or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/inventory",
            json=_drop_none(body),
        )

    async def reviews(
        self,
        *,
        store: str,
        product: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        max_reviews: Optional[int] = None,
        min_rating: Optional[float] = None,
        max_rating: Optional[float] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Reviews on a Shopify product.

        Reviews from Judge.me or the store's own product-review markup on the product page, or
        from schema.org Review markup when neither is present. Reviewer emails are removed.
        Names are not returned. No widget and no reviews is an empty list and is not billed. A
        widget this route cannot read is 422 and is not billed. An unknown product is 404.

        Credits: 9 for the product page, plus 2 for each further page of 20 reviews read (the
        default `max_reviews` of 50 holds at most 13). No reviews, an unknown product and failed
        requests are free

        Reference: https://scrapercompany.com/docs/reference/shopify-reviews

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            product: Product handle or a product URL on this store.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            max_reviews: How many reviews to return. The first page costs 9 credits and each further page of 20
                costs 2. Default 50 holds 13. (default 50, 1..500)
            min_rating: Keep reviews at or above this rating.
            max_rating: Keep reviews at or below this rating.
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "product": product,
            "max_reviews": max_reviews,
            "min_rating": min_rating,
            "max_rating": max_rating,
            "cursor": cursor,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/products/reviews",
            json=_drop_none(body),
        )

    async def collections(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify collections.

        One page of published collections. When the page is full, `next_page` is the next page
        number. An empty page is not billed.

        Credits: 4 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-collections

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Collections on this page. (default 50, 1..50)
            page: 1-based page. (default 1, 1..10000)
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/collections",
            json=_drop_none(body),
        )

    async def collection_products(
        self,
        *,
        store: str,
        collection: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Products in a Shopify collection.

        One page of products in a collection. A page keeps at most 100
        variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. When another page exists,
        `next_cursor` is the cursor for it. An unknown collection is 404
        and is not billed.

        Credits: 3 with `limit` 50 or less (the default), 9 for a larger page (an empty page and
        failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-collection-products

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            collection: Collection handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Products on this page. 50 or fewer costs 3 credits; a larger page costs 9. (default 50,
                1..250)
            page: 1-based page, when not using cursor. (default 1, 1..10000)
            cursor: Opaque cursor from a previous page.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "collection": collection,
            "limit": limit,
            "page": page,
            "cursor": cursor,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/collections/products",
            json=_drop_none(body),
        )

    async def suggestions(
        self,
        *,
        store: str,
        q: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify search suggestions.

        The store's suggest feed for a query. A result keeps at most 100
        variants and 25 images per product. `variants_omitted` and
        `images_omitted` count what was left off. An empty result is not billed.

        Credits: 2 (an empty result and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-suggestions

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            q: Search words.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "q": q,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/search/suggestions",
            json=_drop_none(body),
        )

    async def sitemap(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify store sitemap.

        Locations in the store's sitemap index. An empty sitemap is not billed.

        Credits: 9 (an empty sitemap and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-sitemap

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/store/sitemap",
            json=_drop_none(body),
        )

    async def catalog_stats(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        max_pages: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify catalog counts.

        Products seen, vendors and the price span across `max_pages` catalog pages (at most 5).
        Each page costs 9 credits. An empty scan is not billed.

        Credits: 9 per catalog page scanned (`max_pages` 1-5, so at most 45); an empty scan and
        failed requests are free

        Reference: https://scrapercompany.com/docs/reference/shopify-catalog-stats

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            max_pages: Catalog pages to scan. Each page costs 9 credits. (default 1, 1..5)
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "max_pages": max_pages,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/store/catalog-stats",
            json=_drop_none(body),
        )

    async def pages(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify pages.

        Published pages. An empty list is not billed.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-pages

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
            limit: Pages to return. (default 50, 1..250)
            page: 1-based page. (default 1, 1..1000)
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "limit": limit,
            "page": page,
        }
        return await self._client.request("POST", "/v1/retail/shopify/pages", json=_drop_none(body))

    async def page(
        self,
        *,
        store: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Shopify page.

        One page by handle. An unknown handle is 404.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-page

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            handle: Page handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "handle": handle,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/pages/detail",
            json=_drop_none(body),
        )

    async def blogs(
        self,
        *,
        store: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Shopify blogs.

        Blogs named in the store's sitemap. An empty list is not billed.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-blogs

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
        }
        return await self._client.request("POST", "/v1/retail/shopify/blogs", json=_drop_none(body))

    async def articles(
        self,
        *,
        store: str,
        blog: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Articles in a Shopify blog.

        Articles from the blog's Atom feed, including the store's byline. An unknown blog is
        404.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-articles

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            blog: Blog handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "blog": blog,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/blogs/articles",
            json=_drop_none(body),
        )

    async def article(
        self,
        *,
        store: str,
        blog: str,
        handle: str,
        market: Optional[str] = None,
        locale: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Shopify article.

        One article by handle. An unknown article is 404.

        Credits: 3 (an empty list, an unknown handle and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-article

        Args:
            store: Public store address, a domain or an https URL (allbirds.com).
            blog: Blog handle.
            handle: Article handle.
            market: Market code echoed on the answer. It does not change the currency the store publishes.
            locale: Locale path prefix the store publishes, such as en or en-ca.
        """
        body = {
            "store": store,
            "market": market,
            "locale": locale,
            "blog": blog,
            "handle": handle,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/blogs/article",
            json=_drop_none(body),
        )

    async def stores_search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        ships_to: Optional[str] = None,
        ships_from: Optional[bool] = None,
        store_country: Optional[str] = None,
        price_min: Optional[float] = None,
        price_max: Optional[float] = None,
        on_sale: Optional[bool] = None,
        in_stock: Optional[bool] = None,
        min_rating: Optional[float] = None,
        has_email: Optional[bool] = None,
        has_phone: Optional[bool] = None,
        detail: Optional[str] = None,
        enrich_website: Optional[str] = None,
        skip_seen_list: Optional[Union[List[str], str]] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        max_pages_scanned: Optional[int] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Find Shopify merchants.

        Merchants that sell what you describe. `detail=full` (the default)
        includes published business contacts and costs 5 credits per store;
        `detail=light` costs 1. Any non-empty page costs at least 5 credits.
        Visiting a merchant's own site (`enrich_website`) costs 14 credits only
        when it finds a new email or phone. An empty page is not billed. When
        the byte budget cuts the scan short, `truncated` is true, `exhausted`
        is false, and `next_cursor` resumes the page in progress. When the
        next upstream cursor cannot be kept whole, `paging_stopped` is true,
        `exhausted` is true, and `next_cursor` is absent. When discovery does
        not answer, the call is 503 with Retry-After and is not billed.

        Credits: 5 per store with `detail: full` (the default), 1 per store with `detail:
        light`, and at least 5 for any page with stores; plus 14 for each `enrich_website` visit
        that finds a new email or phone. An empty page and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/shopify-stores-search

        Args:
            query: Words a shopper would type. Required unless category is set.
            category: Top-level category name or id: women, men, accessories, beauty, home, electronics,
                luggage, toys, pet, fitness, baby, food, sporting goods, arts and crafts.
            ships_to: ISO country the product ships to.
            ships_from: Prefer merchants that ship from ships_to. (default false)
            store_country: Keep merchants whose published address is in this country. Merchants with no published
                country are left out.
            price_min: Minimum sample-product price.
            price_max: Maximum sample-product price.
            on_sale: Only products the merchant marks on sale. (default false)
            in_stock: Only products the merchant marks in stock. (default false)
            min_rating: Minimum average product rating.
            has_email: Keep merchants that publish an email. (default false)
            has_phone: Keep merchants that publish a phone. (default false)
            detail: full reads each merchant's contacts. light returns the search card only and costs 1
                credit per store instead of 5. (default 'full')
            enrich_website: off, missing_email, or all. Visits the merchant's own site for more contacts and costs
                14 credits only when a new email or phone is found. (default 'off')
            skip_seen_list: Handles to skip on this call. At most 10000 handles, each at most 200 characters. A
                saved list name is not available and is refused.
            limit: Merchants to return. (default 25, 1..100)
            cursor: Opaque cursor from a previous page.
            max_pages_scanned: Discovery pages to scan. A one-store result is charged 5 credits, which covers 5 pages,
                or 3 when each store's contacts are read. The scan stops there and returns a cursor.
                (default 25, 1..25)
            market: Market code echoed on the answer. It does not change the currency the store publishes.
        """
        body = {
            "query": query,
            "category": category,
            "ships_to": ships_to,
            "ships_from": ships_from,
            "store_country": store_country,
            "price_min": price_min,
            "price_max": price_max,
            "on_sale": on_sale,
            "in_stock": in_stock,
            "min_rating": min_rating,
            "has_email": has_email,
            "has_phone": has_phone,
            "detail": detail,
            "enrich_website": enrich_website,
            "skip_seen_list": skip_seen_list,
            "limit": limit,
            "cursor": cursor,
            "max_pages_scanned": max_pages_scanned,
            "market": market,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/stores/search",
            json=_drop_none(body),
        )

    async def stores_lookup(
        self,
        *,
        stores: List[str],
        enrich_website: Optional[str] = None,
        market: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up Shopify merchants.

        Merchant records for up to 50 handles, merchant-page URLs or domains. A repeated handle
        is read once. Each store found costs 5 credits. An unknown handle is a per-row 404. A
        reference that is not a handle or a domain is 422. When the byte budget cuts the lookup
        short, `truncated` is true and handles not yet read are omitted. When none are found the
        call is not billed. When discovery does not answer, the call is 503 with Retry-After and
        is not billed.

        Credits: 5 per store found, plus 14 for each `enrich_website` visit that finds a new
        email or phone (unknown handles, unfinished rows and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/shopify-stores-lookup

        Args:
            stores: Handles, merchant-page URLs, or domains. At most 50. An unknown handle is a per-row 404
                and is not billed.
            enrich_website: off, missing_email, or all. Costs 14 credits only when the merchant's site adds an email
                or phone. (default 'off')
            market: Market code echoed on the answer. It does not change the currency the store publishes.
        """
        body = {
            "stores": stores,
            "enrich_website": enrich_website,
            "market": market,
        }
        return await self._client.request(
            "POST",
            "/v1/retail/shopify/stores/lookup",
            json=_drop_none(body),
        )


class AsyncGooglePlay:
    """Google Play: https://scrapercompany.com/google-play-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def app(
        self,
        *,
        app_id: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's Google Play listing.

        One app's Play Store listing.

        No login needed. The answer carries title, developer (name, Play's developer id, email,
        website), rating with ratings and review counts and the 1-5 star histogram, installs
        (Play's text, the minimum and Play's unrounded count), price, ads and in-app purchases,
        content rating, genre, release and update dates (Play's text verbatim plus ISO UTC from
        its epoch), version and minimum Android when the listing states them, description,
        what's new, icon, header, screenshots, video and the data-safety highlights. `gl` sets
        the storefront (currency, country histogram), `hl` the language. An unknown package is a
        404 and is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-app

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/google_play/app", json=_drop_none(body))

    async def reviews(
        self,
        *,
        app_id: str,
        sort: Optional[Union[Literal["most_relevant", "newest", "rating"], str]] = None,
        rating: Optional[int] = None,
        count: Optional[int] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's Google Play reviews.

        One page of an app's Google Play reviews.

        `sort` is Play's order (`most_relevant`,
        `newest`, `rating`), `rating` keeps one star level, `count` sets the
        page size (up to 200). Each review: id, author name and avatar, stars,
        text, date (ISO UTC from Play's epoch), thumbs-up count, the app
        version it was written against, and the developer's reply with its
        date. Pass `next_page_token` back as `page_token` (same app_id, sort
        and rating) for the next page; it is absent on the last page. One page
        is one charge; an empty page is free; an unknown package is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-reviews

        Args:
            app_id: Android package name, e.g. `com.spotify.music`: the `id=` value of a Play Store URL
                (`play.google.com/store/apps/details?id=…`) or `app_id` from `POST
                /v1/google_play/search`.
            sort: Play's own review order. - `most_relevant`: Most relevant (Play's default order) -
                `newest`: Newest first - `rating`: Play's rating order (measured: 5-star reviews first)
                (default 'most_relevant')
            rating: Only reviews with this many stars (Play's own star filter). Omit for all.
            count: Reviews per page, 1..200. One page is one billed call whatever its size. (default 40,
                1..200)
            page_token: `next_page_token` from the previous page of the same app_id, sort and rating. Omit for
                the first page.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "app_id": app_id,
            "sort": sort,
            "rating": rating,
            "count": count,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/google_play/reviews", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
        hl: Optional[str] = None,
        gl: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Google Play app search.

        One Play Store search page: up to ~30 apps in Play's order.

        Each app: `app_id` (the package for
        `/v1/google_play/app` and `/reviews`), title, developer, rating,
        price, genre, installs text, description, icon and link. A
        navigational query ("spotify") puts Play's featured card first,
        flagged `featured`. Play serves no second page (its own next-page
        token is empty). An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/google-play-search

        Args:
            q: Search query, as typed in the Play Store.
            hl: Language of the listing text (Play's `hl`), e.g. `en`, `fr`. (default 'en')
            gl: Storefront country (Play's `gl`): sets the price currency and the country's rating
                histogram. (default 'us')
        """
        body = {
            "q": q,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/google_play/search", json=_drop_none(body))


class AsyncAppStore:
    """Apple App Store: https://scrapercompany.com/app-store-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def charts(
        self,
        *,
        country: Optional[str] = None,
        chart: Optional[Union[Literal["top-free", "top-paid"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Apple App Store top free/paid charts.

        Fetch ranked Apple App Store top-free or top-paid app charts by country.

        Credits: 2 per chart of up to 100 apps (an empty chart and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-charts

        Args:
            country: 2-letter App Store country code. (default 'us')
            chart: Chart type (`top-free` or `top-paid`). (default 'top-free')
            limit: Number of ranked apps to return (1-100). (default 25, 1..100)
        """
        body = {
            "country": country,
            "chart": chart,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/appstore/charts", json=_drop_none(body))

    async def app(
        self,
        *,
        app_id: Optional[str] = None,
        bundle_id: Optional[str] = None,
        country: Optional[Union[t.Country, str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One app's App Store record with rating histogram.

        One app's record from Apple's public iTunes lookup API.

        By numeric `app_id` or by `bundle_id`, in one storefront (`country`).
        The answer carries name, developer and seller, price with currency,
        the all-time and current-version rating and counts, version, release
        notes, release and update dates (Apple's ISO), size in bytes, minimum
        iOS, genres, content rating and advisories, description, icon,
        screenshots and languages, plus the 1-5 star `histogram`; if the
        histogram cannot be read the record still answers and
        `meta.histogram_error` says why.
        An app missing from the storefront is a 404 and is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-app

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            bundle_id: Bundle id instead of `app_id`, e.g. `com.spotify.client` (the iTunes lookup's
                `bundleId`).
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
        """
        body = {
            "app_id": app_id,
            "bundle_id": bundle_id,
            "country": country,
        }
        return await self._client.request("POST", "/v1/app_store/app", json=_drop_none(body))

    async def reviews(
        self,
        *,
        app_id: str,
        country: Optional[Union[t.Country, str]] = None,
        sort: Optional[Union[Literal["most_helpful", "most_recent", "most_favorable", "most_critical"], str]] = None,
        offset: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of an app's App Store reviews.

        One page (up to 20, Apple's cap) of written App Store reviews.

        `sort`: `most_helpful` (the App Store page's order),
        `most_recent`, `most_favorable`, `most_critical`. Each review: id,
        title, text, stars, author, date (Apple's ISO), whether it was edited,
        and the developer's response with its date. Page with `offset` =
        the previous answer's `next_offset` (absent on the last page). Ratings
        without text are not reviews and never appear here. An empty page is
        free; an unknown app is a 404.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-reviews

        Args:
            app_id: Numeric App Store id, e.g. `324684580`: the number after `id` in an apps.apple.com URL
                (`apps.apple.com/us/app/spotify-…/id324684580`) or `app_id` from `POST
                /v1/app_store/search`. An `id` prefix is accepted.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            sort: Apple's own review order. - `most_helpful`: Most helpful (the App Store page's own
                order) - `most_recent`: Newest first - `most_favorable`: Most favorable first -
                `most_critical`: Most critical first (default 'most_helpful')
            offset: Reviews to skip: 0 for the first page, then the previous answer's `next_offset` (steps
                of 20). (default 0, 0..50000)
        """
        body = {
            "app_id": app_id,
            "country": country,
            "sort": sort,
            "offset": offset,
        }
        return await self._client.request("POST", "/v1/app_store/reviews", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
        country: Optional[Union[t.Country, str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """App Store app search via the iTunes Search API.

        Apps matching `q` in one storefront, from Apple's iTunes Search API.

        One call, up to `limit` apps (Apple caps it at 200 and may answer a
        few fewer). Each app: `app_id` (for `/v1/app_store/app` and
        `/reviews`), bundle id, title, developer, rating and count, price,
        primary genre, version, last update, icon and App Store URL. No
        paging: the API has no offset. An empty answer is not charged.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/app-store-search

        Args:
            q: Search term.
            country: App Store storefront, two letters (`us`, `gb`, `jp`). Price, currency and ratings are
                per storefront. (default 'us')
            limit: Apps to return, 1..200 (Apple's own cap; it may answer a few fewer). One page, no
                offset. (default 50, 1..200)
        """
        body = {
            "q": q,
            "country": country,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/app_store/search", json=_drop_none(body))


class AsyncAlibaba1688:
    """1688: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal["price_asc", "price_desc", "sales"], str]] = None,
        min_price_cny: Optional[float] = None,
        max_price_cny: Optional[float] = None,
        province: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """1688.com wholesale products by keyword.

        One page (up to 60) of 1688.com products for a keyword.

        Each product carries its price in yuan, quantity price tiers, minimum order quantity,
        units sold, repeat-buyer rate, image, province and city, and the supplier: company,
        business type (manufacturer or wholesaler), verified years, factory badges and service
        scores. Sponsored products are flagged with ``is_ad``. Sort by price or sales, or filter
        by price range or province. An empty page is not charged.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/alibaba1688-search

        Args:
            q: Search keyword. Chinese finds the most products; English matches products whose titles
                contain the English words.
            page: 1-based results page. Only the first 2,000 results can be paged through. (default 1,
                1..2000)
            page_size: Products per page (1-60). (default 20, 1..60)
            sort: Sort order: price_asc (cheapest first), price_desc, or sales (best recent sellers
                first). Default: the site's relevance order. Sorted pages carry no sponsored products.
            min_price_cny: Lowest price in Chinese yuan (CNY).
            max_price_cny: Highest price in Chinese yuan (CNY). The filter uses the site's lowest listed price, so
                a product priced per variant can show a higher price; sponsored products can fall
                outside the range.
            province: Only suppliers in this mainland China province, in English or Chinese, e.g. 'Guangdong',
                'Zhejiang' or '浙江'.
        """
        body = {
            "q": q,
            "page": page,
            "page_size": page_size,
            "sort": sort,
            "min_price_cny": min_price_cny,
            "max_price_cny": max_price_cny,
            "province": province,
        }
        return await self._client.request("POST", "/v1/1688/search", json=_drop_none(body))

    async def product(
        self,
        *,
        url: Optional[str] = None,
        offer_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One 1688.com product's prices, variants and supplier.

        One 1688.com product by link or offer id.

        Returns the price range and quantity price tiers in yuan, minimum order quantity, stock,
        every variant with its options, stock, image, weight and package size, the product
        attributes, images, ships-from place, dispatch time, rating, category and the supplier.
        A product that no longer exists is a 404 and is not charged.

        Credits: 12 (a removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/alibaba1688-product

        Args:
            url: A 1688.com product link, e.g. https://detail.1688.com/offer/1057376718563.html.
            offer_id: The product's numeric offer id (the digits in its link). Give this or url.
        """
        body = {
            "url": url,
            "offer_id": offer_id,
        }
        return await self._client.request("POST", "/v1/1688/product", json=_drop_none(body))


class AsyncAutoscout24:
    """Autoscout24: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        url: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """AutoScout24 European vehicles by make and model.

        One AutoScout24 search page (up to 20 vehicles).

        Each vehicle carries price and currency, condition, make, model, version, mileage, first
        registration, power, fuel, transmission, seller, location and photos. Pass a search URL
        or make/model.

        Credits: 2 per page (an empty page, an unknown make or model and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/autoscout24-search

        Args:
            url: An AutoScout24 search URL (any country site); overrides make/model.
            make: Vehicle make slug, e.g. 'bmw'. Needed unless url is given.
            model: Model group slug, e.g. '3-series'.
            limit: Maximum vehicles to return (one page). (default 20, 1..20)
        """
        body = {
            "url": url,
            "make": make,
            "model": model,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/autoscout24/search", json=_drop_none(body))

    async def detail(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One AutoScout24 listing's full details.

        One AutoScout24 listing: price and tax treatment, full description, equipment by
        category, dimensions, seller phones and location, availability, warranty and photos.

        Credits: 2 (a removed listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/autoscout24-detail

        Args:
            url: An AutoScout24 listing URL on a country site: /offers/ on .com, or that site's own
                listing path (/angebote/, /offres/, /annunci/, ...).
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/autoscout24/detail", json=_drop_none(body))


class AsyncAutotrader:
    """Autotrader: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        url: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        zip: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """AutoTrader US vehicles by make, model and ZIP.

        One AutoTrader search page (up to 25 vehicles).

        Each vehicle carries VIN, condition, price, year, make, model, mileage, colors, engine,
        transmission, drivetrain, fuel economy, photo and dealer location. Pass a search URL or
        make/model with a ZIP.

        Credits: 2 per page (an empty page, an unknown make or model and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/autotrader-search

        Args:
            url: An AutoTrader search URL; overrides the make/model/zip fields.
            make: Vehicle make slug, e.g. 'honda'. Needed unless url is given.
            model: Vehicle model slug, e.g. 'civic'.
            zip: 5-digit US ZIP code for the search area.
            limit: Maximum vehicles to return (one page). (default 25, 1..25)
        """
        body = {
            "url": url,
            "make": make,
            "model": model,
            "zip": zip,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/autotrader/search", json=_drop_none(body))


class AsyncCargurus:
    """CarGurus: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        zip_code: str,
        distance: Optional[int] = None,
        entity_id: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        body_type: Optional[str] = None,
        condition: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        min_year: Optional[int] = None,
        max_year: Optional[int] = None,
        max_mileage: Optional[int] = None,
        sort: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """CarGurus US vehicle listings search.

        One page (up to 48) of CarGurus US vehicle listings.

        Give a 5-digit US `zip_code`, optional `make`/`model` or CarGurus
        `entity_id` (`m7` Toyota, `d292` Camry), `body_type`, `condition`
        (`used`, `new`, `all`), price/year/mileage caps, and `sort`. Each listing
        carries `listing_id` (feed it to `/v1/cargurus/listing`), title, year,
        make, model, trim, VIN, price, expected price, deal rating & score, days
        on market, mileage, powertrain, MPG, options, seller info, and photo.

        Empty pages and 503 refusals are not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cargurus-search

        Args:
            zip_code: 5-digit US ZIP code for distance search.
            distance: Search radius in miles (10-500). (default 50, 10..500)
            entity_id: Explicit CarGurus make ('m7') or model ('d292') entity id.
            make: Vehicle make name (e.g. 'Toyota', 'Honda', 'BMW').
            model: Vehicle model name (e.g. 'Camry', 'CR-V', 'Model 3').
            body_type: Body type filter: sedan, suv, truck, coupe, hatchback, minivan, convertible, wagon, van.
            condition: Inventory condition: used, new, or all. (default 'used')
            min_price: Minimum price in USD.
            max_price: Maximum price in USD.
            min_year: Minimum model year.
            max_year: Maximum model year.
            max_mileage: Maximum mileage.
            sort: Sort order: best_match, price_asc, price_desc, mileage_asc, distance. (default
                'best_match')
            page: Result page (1-50). (default 1, 1..50)
            page_size: Listings per page (1-48). (default 24, 1..48)
        """
        body = {
            "zip_code": zip_code,
            "distance": distance,
            "entity_id": entity_id,
            "make": make,
            "model": model,
            "body_type": body_type,
            "condition": condition,
            "min_price": min_price,
            "max_price": max_price,
            "min_year": min_year,
            "max_year": max_year,
            "max_mileage": max_mileage,
            "sort": sort,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/cargurus/search", json=_drop_none(body))

    async def listing(
        self,
        *,
        listing_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One CarGurus vehicle listing in full.

        Full details for one CarGurus listing by `listing_id` or `url`.

        Includes full specs, dealer description, vehicle history (accidents and owners), listing
        price history, NCAP safety ratings, fee/tax details, seller address & rating, and all
        photos. Removed or unknown listings return 404 and are not billed.

        Credits: 2 (an unavailable listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/cargurus-listing

        Args:
            listing_id: Numeric CarGurus listing_id from /v1/cargurus/search.
            url: A cargurus.com vehicle detail URL containing listingId.
        """
        body = {
            "listing_id": listing_id,
            "url": url,
        }
        return await self._client.request("POST", "/v1/cargurus/listing", json=_drop_none(body))


class AsyncCraigslist:
    """Craigslist: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        city: str,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Craigslist search results for a city.

        One page of Craigslist results (up to about 350).

        Title, view URL, price and neighbourhood for each result.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/craigslist-search

        Args:
            city: Craigslist city subdomain, e.g. newyork.
            query: Search keywords.
            limit: Maximum listings to return. One Craigslist page holds up to about 350; the default
                returns all of them. (default 400, 1..400)
        """
        body = {
            "city": city,
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/craigslist/search", json=_drop_none(body))


class AsyncEbay:
    """eBay: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        market: Optional[str] = None,
        page: Optional[int] = None,
        sort: Optional[str] = None,
        condition: Optional[str] = None,
        buying_format: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """eBay search: one page of listings.

        One page (up to 60) of eBay listings on the market's eBay site.

        Each listing carries the price (or price range) in the site's currency, the crossed-out
        price, auction bids and time left, best offer, delivery cost, item location, units sold,
        watchers and the seller with their feedback. Sold listings are not offered: eBay sends a
        signed-out visitor to its sign-in page for them.

        Credits: 8 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ebay-search

        Args:
            q: Search terms, as typed into eBay.
            market: Which eBay site: US (ebay.com), GB, DE, AU, CA, FR, IT or ES. Prices are in that site's
                currency. (default 'US')
            page: Result page. (default 1, 1..100)
            sort: best_match, price_low, price_high, newly_listed or ending_soonest. (default
                'best_match')
            condition: new or used.
            buying_format: auction or buy_it_now.
            min_price: Minimum price.
            max_price: Maximum price.
        """
        body = {
            "q": q,
            "market": market,
            "page": page,
            "sort": sort,
            "condition": condition,
            "buying_format": buying_format,
            "min_price": min_price,
            "max_price": max_price,
        }
        return await self._client.request("POST", "/v1/retail/ebay/search", json=_drop_none(body))


class AsyncEtsy:
    """Etsy: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Etsy search results.

        One Etsy search page (48).

        Listing id, URL, title, image, brand, price and currency. A search can take up to 90 s.

        Credits: 17 per page (48 listings at limit 48; an empty page and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/etsy-search

        Args:
            q: Search keywords.
            limit: Maximum listings (one search page). (default 48, 1..48)
        """
        body = {
            "q": q,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/etsy/search", json=_drop_none(body))


class AsyncHomedepot:
    """Home Depot: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        store_id: Optional[str] = None,
        zip_code: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Home Depot products for a search or category, 24 a page.

        One page of Home Depot products for a `query` or a `category`.

        Each row has the `item_id` (feed it to `/v1/homedepot/product` or
        `/v1/homedepot/stock`), title, brand, model, store SKU, link, price,
        was-price, discount, clearance price, special-buy flag, rating, review
        count, image, and whether pickup and delivery are offered. Give
        `store_id` for that store's prices. A search Home Depot sends to a
        category is followed there (`search_information.redirected_to`). An empty
        page is not billed; a failed call is 503 with
        `Retry-After` and is not billed.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-search

        Args:
            query: What to search for, as typed in Home Depot's search box: 'cordless drill', 'hammer',
                '2x4 lumber'.
            category: A Home Depot category link (https://www.homedepot.com/b/Appliances-
                Refrigerators/N-5yc1vZc3pi) or its N- code.
            store_id: Home Depot store number for store prices (from POST /v1/homedepot/stores), e.g. '6175'.
            zip_code: US ZIP code for delivery availability, e.g. '10001'.
            page: Result page. (default 1, 1..84)
            page_size: Products per page (1-48). (default 24, 1..48)
        """
        body = {
            "query": query,
            "category": category,
            "store_id": store_id,
            "zip_code": zip_code,
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/homedepot/search", json=_drop_none(body))

    async def product(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
        store_id: Optional[str] = None,
        zip_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Home Depot product with store price and shelf stock.

        One product in full by `item_id` or link.

        Title, brand, model, store SKU, price, was-price, discount, clearance,
        rating, review count, description, highlights, specifications, images,
        availability, and every fulfillment option: in-store pickup with the
        store's shelf quantity, ship to store, and delivery with dates. Give
        `store_id` (and `zip_code`) for that store's price and stock. An unknown
        item is a 404 and is not billed.

        Credits: 2 (an unknown item and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-product

        Args:
            item_id: The 9-digit item id (the number at the end of a product link, or `item_id` from a
                search).
            url: A homedepot.com/p/ product link instead of `item_id`.
            store_id: Store number for the store price and its shelf stock.
            zip_code: US ZIP code for delivery options and dates.
        """
        body = {
            "item_id": item_id,
            "url": url,
            "store_id": store_id,
            "zip_code": zip_code,
        }
        return await self._client.request("POST", "/v1/homedepot/product", json=_drop_none(body))

    async def stock(
        self,
        *,
        zip_code: str,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
        radius: Optional[int] = None,
        max_stores: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A Home Depot product's price and shelf stock in stores near a ZIP.

        One product checked in the nearest stores to a ZIP code.

        For each store (nearest first, up to `max_stores`): its id, name, city, phone and
        distance, the store's price and clearance price, and whether the shelf has it with the
        quantity Home Depot shows for in-store pickup (`sold_in_store` is false where the store
        does not carry it). A summary counts stores in stock and total units. An unknown item or
        ZIP is a 404 and is not billed; no store in range is an empty answer, not billed.

        Credits: 3 (an unknown item or ZIP and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-stock

        Args:
            zip_code: US ZIP code to search stores around.
            item_id: The 9-digit item id.
            url: A homedepot.com/p/ product link instead of `item_id`.
            radius: Search radius in miles. (default 25, 1..100)
            max_stores: Nearest stores to check (1-20). (default 10, 1..20)
        """
        body = {
            "item_id": item_id,
            "url": url,
            "zip_code": zip_code,
            "radius": radius,
            "max_stores": max_stores,
        }
        return await self._client.request("POST", "/v1/homedepot/stock", json=_drop_none(body))

    async def stores(
        self,
        *,
        place: str,
        radius: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Home Depot stores near a ZIP code or address.

        Stores near a place, nearest first: store id (for `store_id`), name, address, phone,
        distance, coordinates, hours and services. An unknown place is a 404 and is not billed.

        Credits: 1 (an unknown place and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-stores

        Args:
            place: A US ZIP code or an address, e.g. '10001' or 'Atlanta, GA'.
            radius: Search radius in miles. (default 50, 1..200)
            limit: Stores to return, nearest first. (default 10, 1..50)
        """
        body = {
            "place": place,
            "radius": radius,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/homedepot/stores", json=_drop_none(body))

    async def reviews(
        self,
        *,
        item_id: Optional[str] = None,
        url: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "oldest", "highest_rating", "lowest_rating", "most_helpful", "with_photos"], str]] = None,
        page: Optional[int] = None,
        rating: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a Home Depot product's reviews with the rating histogram.

        Ten reviews a page for one product, newest first by default.

        Each review has its rating, title, text, date, the reviewer's display
        name and location as shown on the site, whether they recommend it,
        helpful votes, badges (such as verified purchaser), photo links, replies
        from the brand, and `reviewed_item_id`: Home Depot pools reviews across a
        product's sizes and colors, so a review may be for a sibling item.
        `summary` has the average rating, the review count, recommend counts and
        the 1-5 star histogram; with `rating` set it counts only that star
        level. Page with `page` while `search_information.has_more` is true. An
        unknown item is a 404 and is not billed; an empty page is not billed.

        Credits: 2 per page (an unknown item, an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/homedepot-reviews

        Args:
            item_id: The 9-digit item id (the number at the end of a product link, or `item_id` from a
                search).
            url: A homedepot.com/p/ product link instead of `item_id`.
            sort: Review order: newest (default), oldest, highest_rating, lowest_rating, most_helpful, or
                with_photos (reviews with photos first). (default 'newest')
            page: Review page, 10 reviews a page. (default 1, 1..500)
            rating: Only reviews with this star rating (1-5).
        """
        body = {
            "item_id": item_id,
            "url": url,
            "sort": sort,
            "page": page,
            "rating": rating,
        }
        return await self._client.request("POST", "/v1/homedepot/reviews", json=_drop_none(body))


class AsyncIdealo:
    """Idealo: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        domain: Optional[Union[Literal["idealo.at", "idealo.co.uk", "idealo.de", "idealo.es", "idealo.fr", "idealo.it"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Idealo price comparison: one page of products.

        One page of Idealo search results (idealo.de, .at, .fr, .it, .es, .co.uk).

        Each product carries Idealo's lowest offer price ("from"), the number
        of merchant offers and the product's Idealo page. Prices are in the
        domain's currency and usually exclude shipping. `product_id` feeds
        `POST /v1/retail/idealo/offers` for the per-merchant offers. A query
        with no match is an empty list and is not billed.

        Credits: 13 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/idealo-search

        Args:
            q: Search terms, as typed into Idealo's search box.
            domain: Idealo country site. Prices are in that site's currency: EUR on
                idealo.de/.at/.fr/.it/.es, GBP on idealo.co.uk. (default 'idealo.de')
        """
        body = {
            "domain": domain,
            "q": q,
        }
        return await self._client.request("POST", "/v1/retail/idealo/search", json=_drop_none(body))

    async def offers(
        self,
        *,
        product_id: str,
        domain: Optional[Union[Literal["idealo.at", "idealo.co.uk", "idealo.de", "idealo.es", "idealo.fr", "idealo.it"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Idealo per-merchant offers for one product.

        The merchant offers on one Idealo product page.

        One row per merchant: its name, Idealo's shop id and its price in the domain's currency,
        in Idealo's own order (the first page of offers). An unknown `product_id` is a 404 and
        is not billed; a product with no current offers is an empty list and is not billed.

        Credits: 13 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/idealo-offers

        Args:
            product_id: Idealo's numeric product id: `product_id` of a result from `POST
                /v1/retail/idealo/search`.
            domain: Idealo country site. Prices are in that site's currency: EUR on
                idealo.de/.at/.fr/.it/.es, GBP on idealo.co.uk. (default 'idealo.de')
        """
        body = {
            "domain": domain,
            "product_id": product_id,
        }
        return await self._client.request("POST", "/v1/retail/idealo/offers", json=_drop_none(body))


class AsyncKarrot:
    """Karrot: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        region: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Karrot second-hand search by region.

        One page (60) of Karrot second-hand products.

        Name, URL, image, price and currency for each product.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/karrot-search

        Args:
            query: Search keywords.
            region: Karrot region segment, e.g. ca or uk. (default 'ca')
            limit: Maximum listings (one search page). (default 60, 1..60)
        """
        body = {
            "query": query,
            "region": region,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/karrot/search", json=_drop_none(body))


class AsyncKickstarter:
    """Kickstarter: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        sort: Optional[str] = None,
        state: Optional[str] = None,
        category_id: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.KickstarterSearchResponse]":
        """Search Kickstarter crowdfunding projects with funding totals, backers and deadlines.

        Search live and successful crowdfunding campaigns on Kickstarter by keyword, sort, and
        state.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kickstarter-search

        Args:
            query: Optional keyword search (e.g. 'smartwatch', 'coffee', '3d printer').
            sort: Sort order: 'magic', 'popularity', 'newest', 'end_date', 'most_funded', or
                'most_backed'. (default 'magic')
            state: Optional campaign state: 'live' or 'successful'.
            category_id: Optional Kickstarter numeric category ID.
            page: Result page number (1-100). (default 1, 1..100)
            limit: Maximum campaigns to return per page (1-50). (default 12, 1..50)
        """
        body = {
            "query": query,
            "sort": sort,
            "state": state,
            "category_id": category_id,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/kickstarter/search", json=_drop_none(body))


class AsyncKijiji:
    """Kijiji: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        url: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Kijiji search results for a search URL.

        One page of Kijiji ads for a search URL.

        Title, URL, price, location, image and posted time for each ad.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kijiji-search

        Args:
            url: A www.kijiji.ca search URL.
            limit: Maximum listings to return. (default 40, 1..100)
        """
        body = {
            "url": url,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/kijiji/search", json=_drop_none(body))


class AsyncKleinanzeigen:
    """Kleinanzeigen.de: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.KleinanzeigenSearchResponse]":
        """Search Germany's #1 classifieds marketplace (Kleinanzeigen.de) with EUR prices, locations and shipping.

        Search Kleinanzeigen.de ads by keyword, min/max EUR price, and page.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kleinanzeigen-search

        Args:
            query: Search keyword in German or English (e.g. `iphone`, `fahrrad`, `bmw`, `wohnung`).
            min_price: Optional minimum price in EUR.
            max_price: Optional maximum price in EUR.
            page: 1-based page number. (default 1, 1..50)
            limit: Ads per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "min_price": min_price,
            "max_price": max_price,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/kleinanzeigen/search", json=_drop_none(body))


class AsyncOpenFoodFacts:
    """Open Food Facts: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        brand: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.OpenFoodFactsSearchResponse]":
        """Search 3.5M+ packaged food products with barcodes, Nutri-Score, allergens and nutrition facts.

        Search Open Food Facts grocery and CPG products by keyword, category, and brand.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openfoodfacts-search

        Args:
            query: Product keyword search (e.g. `nutella`, `oat milk`, `protein bar`).
            category: Optional category tag filter (e.g. `chocolates`, `beverages`, `cereals`).
            brand: Optional brand name filter (e.g. `ferrero`, `nestle`, `danone`).
            page: 1-based page number. (default 1, 1..100)
            limit: Products per page (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "brand": brand,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/openfoodfacts/search", json=_drop_none(body))

    async def product(
        self,
        *,
        barcode: str,
    ) -> "ApiResponse[t.OpenFoodFactsProductResponse]":
        """Look up one packaged food product by EAN/UPC barcode.

        Fetch complete brand, ingredients, allergens, Nutri-Score, and per-100g nutrition for
        one barcode.

        Credits: 2 per barcode lookup (unknown barcodes and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/openfoodfacts-product

        Args:
            barcode: EAN-13, EAN-8, or UPC barcode digits (e.g. `3017620422003`).
        """
        body = {
            "barcode": barcode,
        }
        return await self._client.request("POST", "/v1/openfoodfacts/product", json=_drop_none(body))


class AsyncPricecharting:
    """PriceCharting: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search PriceCharting trading card & collectible prices.

        Search PriceCharting for Pokemon, sports card, TCG, and retro game ungraded and graded
        prices.

        Credits: 2 per search (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pricecharting-search

        Args:
            query: Card or collectible search query.
            limit: Maximum products to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/pricecharting/search", json=_drop_none(body))


class AsyncRecalls:
    """Product Recalls: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        source: Optional[Union[Literal["cpsc", "fda", "nhtsa", "canada"], str]] = None,
        query: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        year: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search official product recalls (CPSC, FDA, NHTSA and Health Canada).

        Official safety recalls from one authority per call: CPSC (consumer products), FDA
        (food, drugs, devices), NHTSA (vehicles, by make, model and year) or Health Canada.

        Credits: 2 per search of up to 100 recalls (an empty answer and failed requests are
        free)

        Reference: https://scrapercompany.com/docs/reference/recalls-search

        Args:
            source: Recall authority (`cpsc`, `fda`, `nhtsa`, or `canada`). (default 'cpsc')
            query: Product keyword (for `cpsc` or `fda`).
            make: Vehicle make (required for `nhtsa`).
            model: Vehicle model (required for `nhtsa`).
            year: Vehicle model year (required for `nhtsa`).
            limit: Maximum recalls to return (1-100). (default 20, 1..100)
        """
        body = {
            "source": source,
            "query": query,
            "make": make,
            "model": model,
            "year": year,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/recalls/search", json=_drop_none(body))


class AsyncResy:
    """Resy: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_meters: Optional[int] = None,
        day: Optional[str] = None,
        party_size: Optional[int] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resy restaurant search with optional reservation slots.

        Search Resy venues near a geo point by keyword/cuisine, with optional real-time
        reservation slot previews when ``day`` is supplied.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/resy-search

        Args:
            query: Search keyword or cuisine (e.g. 'pizza', 'sushi', 'italian').
            latitude: Center latitude for venue search. (default 40.7128, -90..90)
            longitude: Center longitude for venue search. (default -74.006, -180..180)
            radius_meters: Search radius in meters (default 16100 ~= 10 miles). (default 16100, 500..100000)
            day: Optional dining date (YYYY-MM-DD) to include live reservation slots.
            party_size: Party size when 'day' is supplied. (default 2, 1..20)
            page: 1-based results page (1-50). (default 1, 1..50)
            per_page: Venues per page (max 50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "latitude": latitude,
            "longitude": longitude,
            "radius_meters": radius_meters,
            "day": day,
            "party_size": party_size,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/resy/search", json=_drop_none(body))

    async def venue(
        self,
        *,
        venue_id: Optional[int] = None,
        url_slug: Optional[str] = None,
        location: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resy restaurant profile and contact details.

        Fetch full details for one Resy venue by ``venue_id`` or ``url_slug`` + ``location``.

        Credits: 2 (an unknown restaurant and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/resy-venue

        Args:
            venue_id: Numeric Resy venue id (e.g. 6194). Supply either venue_id or url_slug + location.
            url_slug: Resy venue slug (e.g. 'carbone') or full Resy venue URL.
            location: Resy city code (e.g. 'ny', 'chi', 'sf', 'la') when passing url_slug.
        """
        body = {
            "venue_id": venue_id,
            "url_slug": url_slug,
            "location": location,
        }
        return await self._client.request("POST", "/v1/resy/venue", json=_drop_none(body))

    async def availability(
        self,
        *,
        venue_id: int,
        day: str,
        party_size: Optional[int] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Resy real-time reservation slots for one venue.

        Fetch available reservation time slots for one Resy venue on a date and party size.

        Credits: 2 (a day with no open tables and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/resy-availability

        Args:
            venue_id: Numeric Resy venue id (from /v1/resy/search or /v1/resy/venue). (1..2147483647)
            day: Reservation date (YYYY-MM-DD).
            party_size: Number of guests (1-20). (default 2, 1..20)
            latitude: Optional latitude. (default 0.0, -90..90)
            longitude: Optional longitude. (default 0.0, -180..180)
        """
        body = {
            "venue_id": venue_id,
            "day": day,
            "party_size": party_size,
            "latitude": latitude,
            "longitude": longitude,
        }
        return await self._client.request("POST", "/v1/resy/availability", json=_drop_none(body))


class AsyncReverb:
    """Reverb: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        make: Optional[str] = None,
        condition: Optional[Union[Literal["brand-new", "b-stock", "mint", "excellent", "very-good", "good", "fair", "poor", "non-functioning"], str]] = None,
        price_min: Optional[float] = None,
        price_max: Optional[float] = None,
        sort: Optional[Union[Literal["price|asc", "price|desc", "published_at|desc", "published_at|asc"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search musical instruments, guitars, synths and pro audio on Reverb.

        Search Reverb listings by keyword, make, condition, price range and sort order.

        Credits: 2 per page of up to 50 listings (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reverb-search

        Args:
            query: Gear search keyword (e.g. 'fender stratocaster', 'moog sub 37', 'neumann u87').
            make: Optional manufacturer filter (e.g. 'Fender', 'Gibson', 'Roland').
            condition: Optional Reverb condition slug.
            price_min: Optional minimum price.
            price_max: Optional maximum price.
            sort: Optional sort order.
            page: 1-based results page (1-50). (default 1, 1..50)
            limit: Listings per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "make": make,
            "condition": condition,
            "price_min": price_min,
            "price_max": price_max,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/reverb/search", json=_drop_none(body))

    async def listing(
        self,
        *,
        url_or_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full details for a Reverb musical instrument listing.

        Fetch complete specs, price, shipping, seller shop info and photos for a Reverb listing
        ID or URL.

        Credits: 2 (an unknown listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/reverb-listing

        Args:
            url_or_id: Numeric Reverb listing ID (e.g. '66395528') or full https://reverb.com/item/... URL.
        """
        body = {
            "url_or_id": url_or_id,
        }
        return await self._client.request("POST", "/v1/reverb/listing", json=_drop_none(body))


class AsyncSubito:
    """Subito.it Italy: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        ad_type: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.SubitoSearchResponse]":
        """Search Italy's #1 classifieds, cars & real estate marketplace (Subito.it) with EUR prices and geo.

        Search Subito.it listings by keyword, category, ad type, and price range.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/subito-search

        Args:
            query: Search keywords (e.g. `iphone`, `fiat 500`, `vespa`, `appartamento`).
            category: Optional category (`cars`, `motorcycles`, `real_estate`, `phones`, `computers`,
                `electronics`, `furniture`, `bikes`, `jobs`) or numeric Subito category ID.
            ad_type: Listing type: `s` (for sale), `u` (for rent), `k` (wanted), `h` (rent wanted). (default
                's')
            min_price: Optional minimum price in EUR.
            max_price: Optional maximum price in EUR.
            offset: Zero-based pagination offset. (default 0, 0..20000)
            limit: Ads per page (1-35). (default 30, 1..35)
        """
        body = {
            "query": query,
            "category": category,
            "ad_type": ad_type,
            "min_price": min_price,
            "max_price": max_price,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/subito/search", json=_drop_none(body))


class AsyncTarget:
    """Target: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        zip_code: Optional[str] = None,
        store_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Target search: one page of products priced at a store.

        One page (up to 24) of Target products.

        Target prices by store, so every price is the one for `store_id` /
        `zip_code` (defaults: store 3991, ZIP 10001, New York), echoed in
        `search_parameters`. Each product carries the current and regular
        price, brand, rating, image and link. Stock status is not reported.

        Credits: 6 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/target-search

        Args:
            q: Search terms, as typed into target.com.
            zip_code: US ZIP code the price is quoted for (Target prices by store). Default 10001, New York.
                (default '10001')
            store_id: Target store id the price is quoted for; pair it with its ZIP (`store_id` and `zip_code`
                of a store from `POST /v1/retail/target/stores`). Default 3991, a New York store.
                (default '3991')
        """
        body = {
            "q": q,
            "zip_code": zip_code,
            "store_id": store_id,
        }
        return await self._client.request("POST", "/v1/retail/target/search", json=_drop_none(body))

    async def stores(
        self,
        *,
        zip_code: Optional[str] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
        within_miles: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Target stores near a ZIP: the store ids prices use.

        Target stores near a US ZIP (or a place such as `Chicago, IL`), nearest first, with the
        `store_id` and `zip_code` the Target search and product routes price at, the address,
        distance, phone, today's hours and whether the store is open now. No store in range is
        an empty list and is not charged; a place Target cannot find is a 422.

        Credits: 1 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/target-stores

        Args:
            zip_code: US ZIP code to search around.
            query: A place instead of a ZIP, e.g. `Chicago, IL`.
            limit: Most stores returned, nearest first. (default 10, 1..20)
            within_miles: Search radius in miles. (default 50, 1..500)
        """
        body = {
            "zip_code": zip_code,
            "query": query,
            "limit": limit,
            "within_miles": within_miles,
        }
        return await self._client.request("POST", "/v1/retail/target/stores", json=_drop_none(body))

    async def product(
        self,
        *,
        tcin: str,
        zip_code: Optional[str] = None,
        store_id: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Target product by TCIN, priced at a store.

        One Target product by TCIN: title, brand, current and regular price at `store_id` /
        `zip_code`, UPC, rating, image and link.

        An unknown TCIN is a 404 and is not billed.

        Credits: 3 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/target-product

        Args:
            tcin: Target's numeric item id (TCIN): `tcin` of a result from `POST
                /v1/retail/target/search`, or the number after `A-` in a target.com link.
            zip_code: US ZIP code the price is quoted for (Target prices by store). Default 10001, New York.
                (default '10001')
            store_id: Target store id the price is quoted for; pair it with its ZIP (`store_id` and `zip_code`
                of a store from `POST /v1/retail/target/stores`). Default 3991, a New York store.
                (default '3991')
        """
        body = {
            "tcin": tcin,
            "zip_code": zip_code,
            "store_id": store_id,
        }
        return await self._client.request("POST", "/v1/retail/target/product", json=_drop_none(body))


class AsyncTcgplayer:
    """TCGplayer: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """TCGplayer marketplace search: market price and supply.

        One page (up to 24) of TCGplayer products.

        Each product carries TCGplayer's market price, the lowest live listing (with and without
        shipping), the number of live listings, and the cheapest listing's quantity and seller.
        That is marketplace supply, not one store's stock. A query with no match is an empty
        list and is not billed.

        Credits: 13 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tcgplayer-search

        Args:
            q: Product name to search for (cards, sealed boxes, packs), across every game TCGplayer
                lists.
            size: Results on the page, 1-24. (default 24, 1..24)
        """
        body = {
            "q": q,
            "size": size,
        }
        return await self._client.request("POST", "/v1/retail/tcgplayer/search", json=_drop_none(body))

    async def product(
        self,
        *,
        product_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TCGplayer product's market price per printing.

        One TCGplayer product: name, set, product line and the market and listed-median price
        for each printing (Normal, Foil, ...).

        `market_price` is the Normal printing's, or the first printing that has
        one. An unknown `product_id` is a 404 and is not billed.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tcgplayer-product

        Args:
            product_id: TCGplayer's numeric product id: `product_id` of a result from `POST
                /v1/retail/tcgplayer/search`, or the number in a tcgplayer.com product link.
        """
        body = {
            "product_id": product_id,
        }
        return await self._client.request("POST", "/v1/retail/tcgplayer/product", json=_drop_none(body))


class AsyncUbereats:
    """Ubereats: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        city_slug: str,
        category: Optional[str] = None,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Uber Eats store listings by city and optional category.

        Fetch Uber Eats restaurant and store listings for a city slug and optional category.

        Credits: 2 (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/ubereats-search

        Args:
            city_slug: Uber Eats city slug (e.g. 'chicago-il', 'toronto-on', 'london').
            category: Optional cuisine/category slug (e.g. 'pizza', 'sushi', 'burgers').
            country: Optional 2-letter country path prefix for non-US cities (e.g. 'ca', 'gb', 'au').
            limit: Maximum stores to return (1-100). (default 20, 1..100)
        """
        body = {
            "city_slug": city_slug,
            "category": category,
            "country": country,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/ubereats/search", json=_drop_none(body))


class AsyncVinted:
    """Vinted: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        country: Optional[Union[Literal["us", "uk", "fr", "de", "es", "it", "nl", "pl"], str]] = None,
        price_from: Optional[float] = None,
        price_to: Optional[float] = None,
        order: Optional[Union[Literal["relevance", "newest_first", "price_low_to_high", "price_high_to_low"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search secondhand fashion listings on Vinted across US and Europe.

        Search Vinted listings by keyword, country storefront, price range and sort order.

        Credits: 2 per page of up to 96 listings (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vinted-search

        Args:
            query: Fashion keyword or brand (e.g. 'nike', 'patagonia fleece', 'carhartt jacket').
            country: Vinted storefront country code. (default 'us')
            price_from: Optional minimum listing price.
            price_to: Optional maximum listing price.
            order: Optional sort order.
            page: 1-based results page (1-50). (default 1, 1..50)
            limit: Listings per page (1-60). (default 25, 1..60)
        """
        body = {
            "query": query,
            "country": country,
            "price_from": price_from,
            "price_to": price_to,
            "order": order,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/vinted/search", json=_drop_none(body))

    async def item(
        self,
        *,
        url_or_id: str,
        country: Optional[Union[Literal["us", "uk", "fr", "de", "es", "it", "nl", "pl"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full details for a Vinted fashion item by URL or ID.

        Fetch complete price, brand, condition, description and photo for a Vinted item.

        Credits: 2 (an unknown listing and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/vinted-item

        Args:
            url_or_id: Full Vinted item URL (https://www.vinted.com/items/...) or numeric item ID.
            country: Storefront country code when passing a bare numeric ID. (default 'us')
        """
        body = {
            "url_or_id": url_or_id,
            "country": country,
        }
        return await self._client.request("POST", "/v1/vinted/item", json=_drop_none(body))


class AsyncZalando:
    """Zalando: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        market: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Zalando search: one page of products.

        One page (24) of Zalando products on the market's Zalando site.

        Each product carries the price shown, the regular price and the amount off, the
        currency, brand, category, image and link; `total_results` is the search's result count.

        Credits: 5 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/zalando-search

        Args:
            q: Search terms, as typed into Zalando.
            market: Which Zalando site: GB (zalando.co.uk), DE, FR, IT, NL, ES, PL or SE. Prices are in that
                site's currency. (default 'GB')
            page: Result page. (default 1, 1..50)
        """
        body = {
            "q": q,
            "market": market,
            "page": page,
        }
        return await self._client.request("POST", "/v1/retail/zalando/search", json=_drop_none(body))
