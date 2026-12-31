"""Finance, crypto, banking and compliance resource classes.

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


class Banking:
    """Banking: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def swift(
        self,
        *,
        bic: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Validate and look up a SWIFT / BIC bank code.

        Validate an 8- or 11-character SWIFT / BIC code and return bank name, address, city,
        country, and branch codes.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-swift

        Args:
            bic: 8- or 11-character SWIFT / BIC code (e.g. `CHASUS33`, `COBADEFFXXX`).
        """
        body = {
            "bic": bic,
        }
        return self._client.request("POST", "/v1/banking/swift", json=_drop_none(body))

    def iban(
        self,
        *,
        iban: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Validate an IBAN (ISO 13616) and look up issuing bank & BIC.

        Validate an IBAN with ISO 13616 mod-97 checksum and country rules, plus issuing bank
        name and BIC.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-iban

        Args:
            iban: International Bank Account Number (spaces/hyphens allowed).
        """
        body = {
            "iban": iban,
        }
        return self._client.request("POST", "/v1/banking/iban", json=_drop_none(body))

    def routing(
        self,
        *,
        routing_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Validate a US ABA routing number and look up bank & ACH/Wire details.

        Validate a 9-digit US ABA routing number and return bank name, brand, BIC8, ACH/Wire
        support, and branch addresses.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-routing

        Args:
            routing_number: 9-digit US ABA routing transit number (e.g. `021000021`).
        """
        body = {
            "routing_number": routing_number,
        }
        return self._client.request("POST", "/v1/banking/routing", json=_drop_none(body))

    def bin(
        self,
        *,
        bin: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up payment card BIN / IIN scheme, type, issuer, and country.

        Look up card scheme (Visa, Mastercard, Amex), type (debit/credit), tier, issuing bank,
        and country from a 6-8 digit BIN.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-bin

        Args:
            bin: First 6 to 8 digits of a payment card (BIN / IIN).
        """
        body = {
            "bin": bin,
        }
        return self._client.request("POST", "/v1/banking/bin", json=_drop_none(body))

    def holidays(
        self,
        *,
        country_code: str,
        year: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official public and bank holidays for 100+ countries.

        Fetch official public and bank holidays for any supported ISO country code and year.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-holidays

        Args:
            country_code: ISO 3166-1 alpha-2 country code (e.g. `US`, `GB`, `DE`, `FR`, `JP`).
            year: Calendar year (defaults to current UTC year).
        """
        body = {
            "country_code": country_code,
            "year": year,
        }
        return self._client.request("POST", "/v1/banking/holidays", json=_drop_none(body))


class Coingecko:
    """CoinGecko: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def markets(
        self,
        *,
        vs_currency: Optional[str] = None,
        category: Optional[str] = None,
        order: Optional[Union[Literal["market_cap_desc", "market_cap_asc", "volume_desc", "volume_asc", "id_asc", "id_desc"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top cryptocurrencies by market cap, volume, and 24h change.

        List live CoinGecko crypto markets with prices, market caps, 24h volume, ATH, and
        circulating supply.

        Credits: 2 per page of up to 100 coins (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coingecko-markets

        Args:
            vs_currency: Target fiat or crypto quote currency (e.g. 'usd', 'eur', 'btc'). (default 'usd')
            category: Optional CoinGecko category slug (e.g. 'decentralized-finance-defi', 'layer-1').
            order: Sort order. (default 'market_cap_desc')
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Coins per page (1-100). (default 25, 1..100)
        """
        body = {
            "vs_currency": vs_currency,
            "category": category,
            "order": order,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/coingecko/markets", json=_drop_none(body))

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search CoinGecko coins and exchanges by keyword or ticker.

        Search CoinGecko coins and exchanges by name or ticker symbol.

        Credits: 2 per call of up to 50 coins (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coingecko-search

        Args:
            query: Coin name or ticker symbol (e.g. 'solana', 'btc', 'chainlink').
            limit: Maximum coins to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/coingecko/search", json=_drop_none(body))

    def coin(
        self,
        *,
        coin_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full CoinGecko token fundamentals, links, and market metrics.

        Fetch full CoinGecko token profile: price, market cap, 24h/7d/30d changes, supply,
        categories, GitHub, and socials.

        Credits: 2 (an unknown coin and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coingecko-coin

        Args:
            coin_id: CoinGecko coin ID (e.g. 'bitcoin', 'ethereum', 'solana') or coingecko.com URL.
        """
        body = {
            "coin_id": coin_id,
        }
        return self._client.request("POST", "/v1/coingecko/coin", json=_drop_none(body))


class Coinpaprika:
    """CoinPaprika Crypto: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def tickers(
        self,
        *,
        quotes: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CoinPaprikaTickersResponse]":
        """Fetch top cryptocurrency tickers with market cap, 24h volume, beta and ATH stats.

        Fetch live CoinPaprika market tickers with supply, ATH drawdown, and multi-period
        percentage changes.

        Credits: 2 per tickers page (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coinpaprika-tickers

        Args:
            quotes: Quote currency code (e.g. 'USD', 'EUR', 'BTC'). (default 'USD')
            limit: Number of top-ranked tickers to return (1-250). (default 50, 1..250)
        """
        body = {
            "quotes": quotes,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/coinpaprika/tickers", json=_drop_none(body))

    def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CoinPaprikaSearchResponse]":
        """Search cryptocurrencies and exchanges on CoinPaprika.

        Search CoinPaprika coins and exchanges by keyword or ticker symbol.

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coinpaprika-search

        Args:
            query: Coin name, ticker symbol, or exchange name (e.g. 'bitcoin', 'sol', 'binance').
            limit: Maximum matches per entity type (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/coinpaprika/search", json=_drop_none(body))


class Compliance:
    """Compliance: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def sanctions(
        self,
        *,
        query: str,
        sources: Optional[Union[Literal["all", "ofac", "un"], str]] = None,
        entity_type: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screen entities against official US OFAC SDN & UN sanctions lists.

        Screen people, companies, vessels, and aliases against official US Treasury OFAC SDN and
        UN Security Council consolidated sanctions lists.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/compliance-sanctions

        Args:
            query: Person, company, vessel, or alias to screen.
            sources: Sanctions lists to screen: `all`, `ofac` (US Treasury SDN), or `un` (UN Security
                Council). (default 'all')
            entity_type: Optional entity type filter (e.g. `individual`, `entity`, `vessel`, `aircraft`).
            limit: Maximum matches to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "sources": sources,
            "entity_type": entity_type,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/compliance/sanctions", json=_drop_none(body))


class CryptoPerpetuals:
    """Crypto Perpetuals: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def crypto_perps_funding(
        self,
        *,
        symbol: str,
        exchanges: Optional[List[Union[Literal["binance", "bybit", "okx"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch cross-exchange perpetual funding rates and open interest.

        Compare live perpetual funding rates, annualized APR, mark/index prices, and open
        interest across Binance, Bybit, and OKX.

        Credits: 2 per symbol (a symbol no exchange lists and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crypto-perps-funding

        Args:
            symbol: Base crypto ticker or USDT pair (e.g. 'BTC', 'ETH', 'SOL', 'BTCUSDT').
            exchanges: Optional subset of exchanges to query (defaults to all three: binance, bybit, okx).
        """
        body = {
            "symbol": symbol,
            "exchanges": exchanges,
        }
        return self._client.request("POST", "/v1/crypto_perps/funding", json=_drop_none(body))

    def crypto_perps_markets(
        self,
        *,
        exchange: Optional[Union[Literal["bybit", "binance"], str]] = None,
        sort_by: Optional[Union[Literal["open_interest_usd", "funding_rate_desc", "funding_rate_asc", "volume_24h_usd"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screen top perpetual futures contracts by open interest or funding rate.

        Rank USDT perpetual futures contracts on Bybit or Binance by open interest, funding
        rate, or 24h volume.

        Credits: 2 per call of up to 100 contracts (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crypto-perps-markets

        Args:
            exchange: Derivatives exchange to screen. (default 'bybit')
            sort_by: Ranking metric. (default 'open_interest_usd')
            limit: Maximum contracts to return (1-100). (default 25, 1..100)
        """
        body = {
            "exchange": exchange,
            "sort_by": sort_by,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/crypto_perps/markets", json=_drop_none(body))


class Defillama:
    """DefiLlama: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def protocols(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        chain: Optional[str] = None,
        min_tvl: Optional[float] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List and filter DeFi protocols ranked by TVL.

        List DeFi protocols sorted by TVL with optional keyword, category, chain, and minimum
        TVL filters.

        Credits: 2 per call of up to 100 protocols (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/defillama-protocols

        Args:
            query: Optional protocol name, slug, or token symbol filter.
            category: Optional DeFi category (e.g. 'Lending', 'Dexes', 'Liquid Staking', 'Bridge').
            chain: Optional blockchain filter (e.g. 'Ethereum', 'Solana', 'Arbitrum', 'Base').
            min_tvl: Optional minimum TVL in USD.
            limit: Maximum protocols to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "chain": chain,
            "min_tvl": min_tvl,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/defillama/protocols", json=_drop_none(body))

    def protocol(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one DeFi protocol's chain TVL breakdown, audits, and raises.

        Fetch complete DefiLlama protocol record including per-chain TVL, audits, funding
        raises, and GitHub links.

        Credits: 2 (an unknown protocol and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/defillama-protocol

        Args:
            slug: DefiLlama protocol slug (e.g. 'aave', 'lido', 'uniswap') or defillama.com URL.
        """
        body = {
            "slug": slug,
        }
        return self._client.request("POST", "/v1/defillama/protocol", json=_drop_none(body))

    def chains(
        self,
        *,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List blockchains ranked by Total Value Locked (TVL).

        List public blockchains ranked descending by DefiLlama Total Value Locked (TVL).

        Credits: 2 per call of up to 100 chains (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/defillama-chains

        Args:
            limit: Maximum blockchains to return (1-100). (default 30, 1..100)
        """
        body = {
            "limit": limit,
        }
        return self._client.request("POST", "/v1/defillama/chains", json=_drop_none(body))


class Dexscreener:
    """DEXScreener: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        chain_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search DEX trading pairs across 80+ blockchains.

        Search real-time DEX pairs on DEXScreener by token symbol, name, pair, or contract
        address.

        Credits: 2 per call of up to 50 pairs (no pairs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dexscreener-search

        Args:
            query: Token symbol, name, pair (e.g. 'SOL/USDC'), or contract address.
            chain_id: Optional chain filter (e.g. 'solana', 'ethereum', 'base', 'arbitrum', 'bsc').
            limit: Maximum pairs to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "chain_id": chain_id,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/dexscreener/search", json=_drop_none(body))

    def token(
        self,
        *,
        token_address: str,
        chain_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List all active DEX pairs for a token contract address.

        Fetch active DEX pools, prices, liquidity, and 24h volume for a token contract address.

        Credits: 2 per call of up to 50 pairs (no pairs, an unknown token and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/dexscreener-token

        Args:
            token_address: Token mint or contract address.
            chain_id: Optional chain ID (e.g. 'solana', 'ethereum', 'base').
            limit: Maximum pairs to return (1-50). (default 30, 1..50)
        """
        body = {
            "token_address": token_address,
            "chain_id": chain_id,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/dexscreener/token", json=_drop_none(body))

    def pair(
        self,
        *,
        chain_id: Optional[str] = None,
        pair_address: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read real-time market data for a single DEX pair.

        Fetch real-time price, liquidity, volume, transaction counts, and FDV for one DEX pair.

        Credits: 2 (an unknown pair and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dexscreener-pair

        Args:
            chain_id: Chain ID (e.g. 'solana', 'ethereum', 'base'). Required unless url is provided.
            pair_address: DEX pair/pool address. Required unless url is provided.
            url: Full dexscreener.com pair URL instead of chain_id + pair_address.
        """
        body = {
            "chain_id": chain_id,
            "pair_address": pair_address,
            "url": url,
        }
        return self._client.request("POST", "/v1/dexscreener/pair", json=_drop_none(body))


class EarningsCalendar:
    """Earnings calendar: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def earnings_calendar(
        self,
        *,
        day: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Earnings calendar: every company reporting on a day.

        Every US-listed company due to report earnings on one day, largest market cap first:
        symbol, name, before the open or after the close, market cap, fiscal quarter, consensus
        EPS forecast and the number of estimates, and last year's report date and EPS. A day
        with no reports (weekends) is an empty list and is not charged.

        Credits: 2 per day (a day with no reports and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/earnings-calendar

        Args:
            day: The report day.
            limit: Most companies returned, largest market cap first. (default 500, 1..1000)
        """
        body = {
            "day": day,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/markets/earnings_calendar", json=_drop_none(body))


class Fdic:
    """FDIC US Banks: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def institutions(
        self,
        *,
        query: Optional[str] = None,
        state: Optional[str] = None,
        cert: Optional[int] = None,
        active_only: Optional[bool] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.FdicInstitutionsResponse]":
        """Search FDIC-insured US banks with assets, deposits, ROA/ROE, branches and CERT IDs.

        Search official FDIC BankFind US bank records sorted by total assets.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fdic-institutions

        Args:
            query: Bank name or keyword search (e.g. `JPMorgan`, `Community Bank`).
            state: 2-letter US state abbreviation (e.g. `NY`, `CA`, `TX`, `FL`).
            cert: Exact FDIC Certificate Number (e.g. `628` for JPMorgan Chase Bank).
            active_only: When true, return only currently active FDIC-insured banks. (default true)
            offset: Zero-based pagination offset. (default 0, 0..100000)
            limit: Banks per page (1-100), sorted by total assets descending. (default 25, 1..100)
        """
        body = {
            "query": query,
            "state": state,
            "cert": cert,
            "active_only": active_only,
            "offset": offset,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/fdic/institutions", json=_drop_none(body))


class Finance:
    """Finance: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def exchange_rates(
        self,
        *,
        base: Optional[str] = None,
        targets: Optional[List[str]] = None,
        amount: Optional[float] = None,
        date: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live daily FX exchange rates and currency conversion.

        Fetch live daily or historical FX exchange rates and convert amounts across 160+
        currencies.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finance-exchange-rates

        Args:
            base: 3-letter ISO base currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
            targets: Optional list of target 3-letter ISO currency codes. Omit for all available currencies.
            amount: Amount in `base` currency to convert. (default 1.0)
            date: Optional historical date (`YYYY-MM-DD`, ECB currencies only). Omit for latest rates.
        """
        body = {
            "base": base,
            "targets": targets,
            "amount": amount,
            "date": date,
        }
        return self._client.request("POST", "/v1/finance/exchange_rates", json=_drop_none(body))

    def treasury_yields(
        self,
        *,
        year: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official US Treasury daily par yield curve (1M-30Y).

        Fetch official US Treasury daily par yield curve rates across 1M to 30Y maturities.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finance-treasury-yields

        Args:
            year: Calendar year (defaults to current UTC year).
            limit: Maximum recent trading days to return (1-366). (default 30, 1..366)
        """
        body = {
            "year": year,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/finance/treasury_yields", json=_drop_none(body))

    def macro(
        self,
        *,
        country_code: str,
        indicator: Optional[Union[Literal["inflation", "gdp_growth", "gdp_usd", "unemployment", "population"], str]] = None,
        years: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official World Bank macro indicators (Inflation, GDP, Unemployment, Population).

        Fetch official World Bank macroeconomic indicator time series (CPI inflation, GDP
        growth, GDP USD, unemployment, population) by country.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finance-macro

        Args:
            country_code: ISO alpha-2 or alpha-3 country code (e.g. `US`, `GB`, `DE`, `JP`).
            indicator: Macroeconomic indicator: `inflation`, `gdp_growth`, `gdp_usd`, `unemployment`, or
                `population`. (default 'inflation')
            years: Number of most recent years to return (1-30). (default 5, 1..30)
        """
        body = {
            "country_code": country_code,
            "indicator": indicator,
            "years": years,
        }
        return self._client.request("POST", "/v1/finance/macro", json=_drop_none(body))


class Finviz:
    """Finviz: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def quote(
        self,
        *,
        ticker: str,
        news_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Finviz stock quote, 80+ fundamental metrics, and recent news.

        Fetch Finviz stock price, Market Cap, P/E, EPS, dividend, target price, RSI, 80+
        snapshot metrics, and recent news.

        Credits: 2 (an unknown ticker and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finviz-quote

        Args:
            ticker: US stock or ETF ticker (e.g. 'AAPL', 'MSFT', 'BRK-B') or full Finviz quote URL.
            news_limit: Maximum recent news headlines to return (0-100). (default 20, 0..100)
        """
        body = {
            "ticker": ticker,
            "news_limit": news_limit,
        }
        return self._client.request("POST", "/v1/finviz/quote", json=_drop_none(body))


class Geckoterminal:
    """GeckoTerminal DEX: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def trending(
        self,
        *,
        network: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.GeckoTerminalTrendingResponse]":
        """Fetch trending on-chain DEX pools across 200+ blockchains with liquidity, volume and price change.

        Fetch trending DEX pools globally or on a specific blockchain network (Solana, Ethereum,
        Base, Arbitrum).

        Credits: 2 per trending pools page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geckoterminal-trending

        Args:
            network: Optional GeckoTerminal chain slug (e.g. `solana`, `eth`, `base`, `arbitrum`, `bsc`).
                Omit for all chains.
            page: 1-based page number (1-10). (default 1, 1..10)
            limit: Pools per page (1-20). (default 20, 1..20)
        """
        body = {
            "network": network,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/geckoterminal/trending", json=_drop_none(body))

    def search(
        self,
        *,
        query: str,
        network: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.GeckoTerminalSearchResponse]":
        """Search on-chain DEX pools by token symbol, name or contract address.

        Search DEX liquidity pools on GeckoTerminal by token symbol, name, or address.

        Credits: 2 per pool search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geckoterminal-search

        Args:
            query: Token symbol, name, or contract/pool address (e.g. `BONK`, `PEPE`, `WETH`).
            network: Optional chain slug filter (e.g. `solana`, `eth`, `base`, `arbitrum`).
            page: 1-based page number (1-10). (default 1, 1..10)
            limit: Pools per page (1-20). (default 20, 1..20)
        """
        body = {
            "query": query,
            "network": network,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/geckoterminal/search", json=_drop_none(body))


class SecEdgar:
    """SEC EDGAR: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def companies(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: find a company's CIK by name or ticker.

        SEC filers for a ticker, CIK or name, best match first, with the
        `cik` every other `/v1/sec/*` route takes. Names cover every EDGAR
        filer: listed companies, funds and advisers, private issuers and the
        people who file insider reports. No match is an empty list and is not
        charged.

        Credits: 1 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-companies

        Args:
            query: Ticker, CIK or name as typed into EDGAR's company search: listed companies, funds,
                private issuers and people who file.
            limit: Most filers returned. (default 10, 1..25)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/sec/companies", json=_drop_none(body))

    def filings(
        self,
        *,
        company: str,
        forms: Optional[List[str]] = None,
        since: Optional[str] = None,
        until: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: a company's profile and recent filings.

        A filer's profile (name, tickers, exchanges, industry code, state of
        incorporation, fiscal year end, address) and its recent filings newest
        first: form, filing and report dates, accession number, 8-K items, and
        links to the main document and the filing index. Covers EDGAR's recent
        list (the last 1,000 filings or a year, whichever is more);
        `older_filings_not_listed` says whether there are older ones.

        Credits: 1 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-filings

        Args:
            company: Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without
                a ticker, a fund or a person by name with `POST /v1/sec/companies`.
            forms: Form types to keep (`10-K`, `10-Q`, `8-K`, `4`, `S-1`, `13F-HR`); each also keeps its
                amendments (`10-K/A`). Empty keeps every form.
            since: Earliest filing date.
            until: Latest filing date.
            limit: Most filings returned, newest first. (default 50, 1..200)
        """
        body = {
            "company": company,
            "forms": forms,
            "since": since,
            "until": until,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/sec/filings", json=_drop_none(body))

    def financials(
        self,
        *,
        company: str,
        period: Optional[Union[Literal["annual", "quarterly", "all"], str]] = None,
        limit: Optional[int] = None,
        concepts: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: revenue, profit, cash flow and balance sheet.

        Headline figures from the company's own XBRL filings, newest period first: revenue, cost
        of revenue, gross profit, R&D, operating income, net income, EPS, operating cash flow,
        capital expenditure, cash, total assets and liabilities, equity, long-term debt and
        shares outstanding.

        One row per period: the latest filed value (restatements win), with the fiscal year and
        period of the report that first gave it, the form, filing date and accession number. A
        quarter filed only inside year-to-date sums (cash flow, and every fourth quarter) is the
        difference of two sums and is marked `derived`. `concepts` adds any other XBRL concept
        as filed. Companies that file no XBRL are a 404.

        Credits: 2 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-financials

        Args:
            company: Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without
                a ticker, a fund or a person by name with `POST /v1/sec/companies`.
            period: `annual` (fiscal years), `quarterly` (three-month periods; balance-sheet values at every
                quarter end) or `all`. (default 'annual')
            limit: Most periods per metric, newest first. (default 8, 1..40)
            concepts: Extra XBRL concepts to return as filed, such as `AccountsPayableCurrent` or `us-
                gaap:InventoryNet` (us-gaap when no taxonomy is named).
        """
        body = {
            "company": company,
            "period": period,
            "limit": limit,
            "concepts": concepts,
        }
        return self._client.request("POST", "/v1/sec/financials", json=_drop_none(body))

    def insider_trades(
        self,
        *,
        company: str,
        limit: Optional[int] = None,
        since: Optional[str] = None,
        codes: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: insider buys and sales (Form 4).

        Every transaction in the company's most recent Form 4 filings: the
        insider and their role (director, officer and title, 10% owner), the
        security, date, transaction code and its meaning, shares, price and
        value, shares held afterwards, direct or indirect ownership, whether
        it was under a 10b5-1 plan, and option exercise details.
        `summary` totals open-market purchases (`P`) and sales (`S`), counting
        a trade filed twice (an amendment, joint filers) once. A long read stops
        before the time limit and says `truncated`.

        Credits: 4 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-insider-trades

        Args:
            company: Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without
                a ticker, a fund or a person by name with `POST /v1/sec/companies`. An insider's own CIK
                returns that person's trades in every company.
            limit: Form 4 filings read, newest first. (default 10, 1..40)
            since: Earliest filing date.
            codes: Transaction codes to keep: `P` open-market purchase, `S` sale, `A` grant, `M` option
                exercise, `F` shares withheld for tax, `G` gift. Empty keeps every code.
        """
        body = {
            "company": company,
            "limit": limit,
            "since": since,
            "codes": codes,
        }
        return self._client.request("POST", "/v1/sec/insider_trades", json=_drop_none(body))

    def holdings(
        self,
        *,
        company: str,
        period: Optional[str] = None,
        compare: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: an investment manager's 13F holdings.

        What an institutional manager held at a quarter end, from its
        13F-HR: each security (issuer, class, CUSIP, put or call) with its
        value in USD, shares and weight in the portfolio, largest first. Lines
        the manager filed per sub-manager are summed per security (`lines`).
        `compare` reads the previous quarter too and marks each holding new,
        increased, reduced or unchanged, and lists positions sold out.

        Credits: 4 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-holdings

        Args:
            company: The manager's ticker (`BRK-B`) or CIK (`1350694` is Bridgewater Associates). Find a
                fund's CIK by name with `POST /v1/sec/companies`.
            period: Quarter end to read (`2026-06-30`); the latest report when omitted.
            compare: Also read the previous quarter's report: each holding gets its share change, and
                positions sold out are listed. (default false)
            limit: Most holdings returned, largest value first. (default 100, 1..1000)
        """
        body = {
            "company": company,
            "period": period,
            "compare": compare,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/sec/holdings", json=_drop_none(body))

    def search(
        self,
        *,
        query: Optional[str] = None,
        forms: Optional[List[str]] = None,
        since: Optional[str] = None,
        until: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: full-text search of filings.

        Filings since 2001 whose text matches a query, 100 per page, newest relevance first:
        form, filing date, period, the companies and their CIKs, business locations, industry
        codes, 8-K items and a link to the matching document. Without a query, `forms` lists the
        newest filings of those forms.

        Credits: 2 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-search

        Args:
            query: Words or a "quoted phrase" as in EDGAR full-text search; `OR` and `-word` work.
            forms: Form types to search (`10-K`, `8-K`, `S-1`, `D`). Without a query, lists the newest
                filings of these forms.
            since: Earliest filing date.
            until: Latest filing date.
            page: Page of 100 hits. (default 1, 1..100)
        """
        body = {
            "query": query,
            "forms": forms,
            "since": since,
            "until": until,
            "page": page,
        }
        return self._client.request("POST", "/v1/sec/search", json=_drop_none(body))

    def private_placements(
        self,
        *,
        query: Optional[str] = None,
        industry: Optional[str] = None,
        since: Optional[str] = None,
        until: Optional[str] = None,
        include_amendments: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: private raises from Form D filings.

        Private companies and funds raising money, from their Form D notices, newest first: the
        issuer (name, CIK, city, state, phone, year of incorporation), industry group, revenue
        range, securities offered, amount offered, sold and remaining, minimum investment,
        number of investors, the date of first sale, and the executives, directors and promoters
        named in the filing. A long read stops before the time limit and says `truncated`.

        Credits: 4 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-private-placements

        Args:
            query: Words the filing must contain: a company, city or person.
            industry: Form D industry group, exactly as filed: `Other Technology`, `Computers`,
                `Telecommunications`, `Business Services`, `Biotechnology`, `Pooled Investment Fund`.
            since: Earliest filing date.
            until: Latest filing date.
            include_amendments: Also read Form D/A amendments. (default false)
            limit: Most filings read, newest first. (default 20, 1..50)
        """
        body = {
            "query": query,
            "industry": industry,
            "since": since,
            "until": until,
            "include_amendments": include_amendments,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/sec/private_placements", json=_drop_none(body))


class Tax:
    """Tax: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def vat_validate(
        self,
        *,
        vat_number: str,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live EU VAT number validation via official EU VIES API.

        Validate an EU VAT number live against the official European Commission VIES registry
        and return registered company name and address.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tax-vat-validate

        Args:
            vat_number: EU VAT number with or without the 2-letter country prefix (e.g. `IE6388047V` or
                `6388047V`).
            country_code: Optional 2-letter EU country code (e.g. `IE`, `DE`, `FR`, `EL`). Extracted automatically
                when prefixed on `vat_number`.
        """
        body = {
            "vat_number": vat_number,
            "country_code": country_code,
        }
        return self._client.request("POST", "/v1/tax/vat_validate", json=_drop_none(body))

    def vat_rates(
        self,
        *,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Standard and reduced VAT / GST tax rates for 53 economies.

        Return standard and reduced VAT / GST rates for a specific country or all 53 supported
        economies.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tax-vat-rates

        Args:
            country_code: ISO alpha-2 country code (e.g. `DE`, `GB`, `FR`, `JP`, `AU`). Omit to return all 53
                countries.
        """
        body = {
            "country_code": country_code,
        }
        return self._client.request("POST", "/v1/tax/vat_rates", json=_drop_none(body))


class UsTreasury:
    """US Treasury: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def debt(
        self,
        *,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch daily US National Debt to the Penny from the US Treasury.

        Fetch daily US public debt, intragovernmental holdings and total national debt with date
        filters.

        Credits: 2 per page of up to 100 days (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-treasury-debt

        Args:
            start_date: Optional start record_date (YYYY-MM-DD).
            end_date: Optional end record_date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Records per page (1-100). (default 30, 1..100)
        """
        body = {
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/us_treasury/debt", json=_drop_none(body))

    def auctions(
        self,
        *,
        security_type: Optional[Union[Literal["Bill", "Note", "Bond", "CMB", "FRN", "TIPS"], str]] = None,
        security_term: Optional[str] = None,
        cusip: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch US Treasury securities auction results (Bills, Notes, Bonds, TIPS).

        Fetch US Treasury auction CUSIPs, yields, bid-to-cover ratios, prices and bidder
        allocations.

        Credits: 2 per page of up to 100 auctions (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-treasury-auctions

        Args:
            security_type: Optional Treasury security type.
            security_term: Optional maturity term (e.g. '10-Year', '2-Year', '13-Week', '30-Year').
            cusip: Optional 9-character Treasury CUSIP (e.g. '91282CRQ6').
            start_date: Optional start issue_date (YYYY-MM-DD).
            end_date: Optional end issue_date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Auctions per page (1-100). (default 25, 1..100)
        """
        body = {
            "security_type": security_type,
            "security_term": security_term,
            "cusip": cusip,
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/us_treasury/auctions", json=_drop_none(body))

    def exchange_rates(
        self,
        *,
        country: Optional[str] = None,
        currency: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch US Treasury Reporting Rates of Exchange.

        Fetch US Treasury foreign currency exchange rates (units per 1 USD) across 170+
        countries.

        Credits: 2 per page of up to 100 rates (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-treasury-exchange-rates

        Args:
            country: Optional exact country name as listed by US Treasury (e.g. 'Canada', 'Japan', 'United
                Kingdom', 'Euro Zone').
            currency: Optional exact currency name (e.g. 'Dollar', 'Euro', 'Yen', 'Pound').
            start_date: Optional start record_date (YYYY-MM-DD).
            end_date: Optional end record_date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Rates per page (1-100). (default 50, 1..100)
        """
        body = {
            "country": country,
            "currency": currency,
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
            "limit": limit,
        }
        return self._client.request(
            "POST",
            "/v1/us_treasury/exchange_rates",
            json=_drop_none(body),
        )


class WorldBank:
    """World Bank: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def indicators(
        self,
        *,
        query: Optional[str] = None,
        topic_id: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List or search World Bank macroeconomic and ESG indicators.

        Browse or keyword-filter 29,000+ World Bank Open Data indicators optionally scoped to a
        topic ID.

        Credits: 2 per page of up to 200 indicators (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/world-bank-indicators

        Args:
            query: Optional keyword filter matching indicator ID, name, or source note.
            topic_id: Optional World Bank topic ID (e.g. 3 Economy & Growth, 8 Health, 19 Climate Change).
            page: 1-based page number (1-1000). (default 1, 1..1000)
            limit: Indicators per page (1-200). (default 50, 1..200)
        """
        body = {
            "query": query,
            "topic_id": topic_id,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/world_bank/indicators", json=_drop_none(body))

    def data(
        self,
        *,
        country: str,
        indicator: str,
        date_range: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch World Bank indicator time-series data for one or more countries.

        Fetch annual World Bank indicator values for a country ISO code, semicolon list (e.g.
        'US;GB;DE'), or 'all'.

        Credits: 2 per page of up to 500 observations (an empty page, an unknown indicator or
        country and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/world-bank-data

        Args:
            country: ISO2/ISO3 country code, semicolon list (e.g. 'US;GB;DE'), or 'all'.
            indicator: World Bank indicator code (e.g. 'NY.GDP.MKTP.CD' GDP, 'SP.POP.TOTL' population).
            date_range: Optional single year ('2024') or range ('2015:2025').
            page: 1-based page number (1-500). (default 1, 1..500)
            limit: Observations per page (1-500). (default 50, 1..500)
        """
        body = {
            "country": country,
            "indicator": indicator,
            "date_range": date_range,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/world_bank/data", json=_drop_none(body))

    def countries(
        self,
        *,
        region: Optional[str] = None,
        income_level: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List World Bank countries and regions with income classifications.

        List World Bank countries and regions with ISO codes, capitals, regions, income levels,
        and coordinates.

        Credits: 2 per page of up to 300 countries and regions (an empty page and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/world-bank-countries

        Args:
            region: Optional World Bank region code (e.g. 'ECS', 'NAC', 'EAS', 'LCN', 'SSF').
            income_level: Optional income group code ('HIC', 'UMC', 'LMC', 'LIC').
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Countries per page (1-300). (default 100, 1..300)
        """
        body = {
            "region": region,
            "income_level": income_level,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/world_bank/countries", json=_drop_none(body))


class YahooFinance:
    """Yahoo Finance: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def quote(
        self,
        *,
        symbol: str,
        interval: Optional[Union[Literal["1m", "5m", "15m", "1h", "1d", "1wk", "1mo"], str]] = None,
        range: Optional[Union[Literal["1d", "5d", "1mo", "3mo", "6mo", "1y", "5y", "max"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live stock quote and OHLCV chart history from Yahoo Finance.

        Fetch a live market quote and OHLCV price history for a stock, ETF, index, or crypto
        ticker from Yahoo Finance.

        Credits: 2 per symbol (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-finance-quote

        Args:
            symbol: Stock/ETF/index ticker symbol (e.g. `AAPL`, `^GSPC`).
            interval: Bar interval. (default '1d')
            range: Lookback range. (default '5d')
        """
        body = {
            "symbol": symbol,
            "interval": interval,
            "range": range,
        }
        return self._client.request("POST", "/v1/yahoo_finance/quote", json=_drop_none(body))


class AsyncBanking:
    """Banking: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def swift(
        self,
        *,
        bic: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Validate and look up a SWIFT / BIC bank code.

        Validate an 8- or 11-character SWIFT / BIC code and return bank name, address, city,
        country, and branch codes.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-swift

        Args:
            bic: 8- or 11-character SWIFT / BIC code (e.g. `CHASUS33`, `COBADEFFXXX`).
        """
        body = {
            "bic": bic,
        }
        return await self._client.request("POST", "/v1/banking/swift", json=_drop_none(body))

    async def iban(
        self,
        *,
        iban: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Validate an IBAN (ISO 13616) and look up issuing bank & BIC.

        Validate an IBAN with ISO 13616 mod-97 checksum and country rules, plus issuing bank
        name and BIC.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-iban

        Args:
            iban: International Bank Account Number (spaces/hyphens allowed).
        """
        body = {
            "iban": iban,
        }
        return await self._client.request("POST", "/v1/banking/iban", json=_drop_none(body))

    async def routing(
        self,
        *,
        routing_number: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Validate a US ABA routing number and look up bank & ACH/Wire details.

        Validate a 9-digit US ABA routing number and return bank name, brand, BIC8, ACH/Wire
        support, and branch addresses.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-routing

        Args:
            routing_number: 9-digit US ABA routing transit number (e.g. `021000021`).
        """
        body = {
            "routing_number": routing_number,
        }
        return await self._client.request("POST", "/v1/banking/routing", json=_drop_none(body))

    async def bin(
        self,
        *,
        bin: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up payment card BIN / IIN scheme, type, issuer, and country.

        Look up card scheme (Visa, Mastercard, Amex), type (debit/credit), tier, issuing bank,
        and country from a 6-8 digit BIN.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-bin

        Args:
            bin: First 6 to 8 digits of a payment card (BIN / IIN).
        """
        body = {
            "bin": bin,
        }
        return await self._client.request("POST", "/v1/banking/bin", json=_drop_none(body))

    async def holidays(
        self,
        *,
        country_code: str,
        year: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official public and bank holidays for 100+ countries.

        Fetch official public and bank holidays for any supported ISO country code and year.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/banking-holidays

        Args:
            country_code: ISO 3166-1 alpha-2 country code (e.g. `US`, `GB`, `DE`, `FR`, `JP`).
            year: Calendar year (defaults to current UTC year).
        """
        body = {
            "country_code": country_code,
            "year": year,
        }
        return await self._client.request("POST", "/v1/banking/holidays", json=_drop_none(body))


class AsyncCoingecko:
    """CoinGecko: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def markets(
        self,
        *,
        vs_currency: Optional[str] = None,
        category: Optional[str] = None,
        order: Optional[Union[Literal["market_cap_desc", "market_cap_asc", "volume_desc", "volume_asc", "id_asc", "id_desc"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top cryptocurrencies by market cap, volume, and 24h change.

        List live CoinGecko crypto markets with prices, market caps, 24h volume, ATH, and
        circulating supply.

        Credits: 2 per page of up to 100 coins (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coingecko-markets

        Args:
            vs_currency: Target fiat or crypto quote currency (e.g. 'usd', 'eur', 'btc'). (default 'usd')
            category: Optional CoinGecko category slug (e.g. 'decentralized-finance-defi', 'layer-1').
            order: Sort order. (default 'market_cap_desc')
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Coins per page (1-100). (default 25, 1..100)
        """
        body = {
            "vs_currency": vs_currency,
            "category": category,
            "order": order,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/coingecko/markets", json=_drop_none(body))

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search CoinGecko coins and exchanges by keyword or ticker.

        Search CoinGecko coins and exchanges by name or ticker symbol.

        Credits: 2 per call of up to 50 coins (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coingecko-search

        Args:
            query: Coin name or ticker symbol (e.g. 'solana', 'btc', 'chainlink').
            limit: Maximum coins to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/coingecko/search", json=_drop_none(body))

    async def coin(
        self,
        *,
        coin_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full CoinGecko token fundamentals, links, and market metrics.

        Fetch full CoinGecko token profile: price, market cap, 24h/7d/30d changes, supply,
        categories, GitHub, and socials.

        Credits: 2 (an unknown coin and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coingecko-coin

        Args:
            coin_id: CoinGecko coin ID (e.g. 'bitcoin', 'ethereum', 'solana') or coingecko.com URL.
        """
        body = {
            "coin_id": coin_id,
        }
        return await self._client.request("POST", "/v1/coingecko/coin", json=_drop_none(body))


class AsyncCoinpaprika:
    """CoinPaprika Crypto: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def tickers(
        self,
        *,
        quotes: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CoinPaprikaTickersResponse]":
        """Fetch top cryptocurrency tickers with market cap, 24h volume, beta and ATH stats.

        Fetch live CoinPaprika market tickers with supply, ATH drawdown, and multi-period
        percentage changes.

        Credits: 2 per tickers page (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coinpaprika-tickers

        Args:
            quotes: Quote currency code (e.g. 'USD', 'EUR', 'BTC'). (default 'USD')
            limit: Number of top-ranked tickers to return (1-250). (default 50, 1..250)
        """
        body = {
            "quotes": quotes,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/coinpaprika/tickers", json=_drop_none(body))

    async def search(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.CoinPaprikaSearchResponse]":
        """Search cryptocurrencies and exchanges on CoinPaprika.

        Search CoinPaprika coins and exchanges by keyword or ticker symbol.

        Credits: 2 per search (empty results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/coinpaprika-search

        Args:
            query: Coin name, ticker symbol, or exchange name (e.g. 'bitcoin', 'sol', 'binance').
            limit: Maximum matches per entity type (1-100). (default 20, 1..100)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/coinpaprika/search", json=_drop_none(body))


class AsyncCompliance:
    """Compliance: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def sanctions(
        self,
        *,
        query: str,
        sources: Optional[Union[Literal["all", "ofac", "un"], str]] = None,
        entity_type: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screen entities against official US OFAC SDN & UN sanctions lists.

        Screen people, companies, vessels, and aliases against official US Treasury OFAC SDN and
        UN Security Council consolidated sanctions lists.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/compliance-sanctions

        Args:
            query: Person, company, vessel, or alias to screen.
            sources: Sanctions lists to screen: `all`, `ofac` (US Treasury SDN), or `un` (UN Security
                Council). (default 'all')
            entity_type: Optional entity type filter (e.g. `individual`, `entity`, `vessel`, `aircraft`).
            limit: Maximum matches to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "sources": sources,
            "entity_type": entity_type,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/compliance/sanctions", json=_drop_none(body))


class AsyncCryptoPerpetuals:
    """Crypto Perpetuals: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def crypto_perps_funding(
        self,
        *,
        symbol: str,
        exchanges: Optional[List[Union[Literal["binance", "bybit", "okx"], str]]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch cross-exchange perpetual funding rates and open interest.

        Compare live perpetual funding rates, annualized APR, mark/index prices, and open
        interest across Binance, Bybit, and OKX.

        Credits: 2 per symbol (a symbol no exchange lists and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crypto-perps-funding

        Args:
            symbol: Base crypto ticker or USDT pair (e.g. 'BTC', 'ETH', 'SOL', 'BTCUSDT').
            exchanges: Optional subset of exchanges to query (defaults to all three: binance, bybit, okx).
        """
        body = {
            "symbol": symbol,
            "exchanges": exchanges,
        }
        return await self._client.request("POST", "/v1/crypto_perps/funding", json=_drop_none(body))

    async def crypto_perps_markets(
        self,
        *,
        exchange: Optional[Union[Literal["bybit", "binance"], str]] = None,
        sort_by: Optional[Union[Literal["open_interest_usd", "funding_rate_desc", "funding_rate_asc", "volume_24h_usd"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Screen top perpetual futures contracts by open interest or funding rate.

        Rank USDT perpetual futures contracts on Bybit or Binance by open interest, funding
        rate, or 24h volume.

        Credits: 2 per call of up to 100 contracts (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/crypto-perps-markets

        Args:
            exchange: Derivatives exchange to screen. (default 'bybit')
            sort_by: Ranking metric. (default 'open_interest_usd')
            limit: Maximum contracts to return (1-100). (default 25, 1..100)
        """
        body = {
            "exchange": exchange,
            "sort_by": sort_by,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/crypto_perps/markets", json=_drop_none(body))


class AsyncDefillama:
    """DefiLlama: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def protocols(
        self,
        *,
        query: Optional[str] = None,
        category: Optional[str] = None,
        chain: Optional[str] = None,
        min_tvl: Optional[float] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List and filter DeFi protocols ranked by TVL.

        List DeFi protocols sorted by TVL with optional keyword, category, chain, and minimum
        TVL filters.

        Credits: 2 per call of up to 100 protocols (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/defillama-protocols

        Args:
            query: Optional protocol name, slug, or token symbol filter.
            category: Optional DeFi category (e.g. 'Lending', 'Dexes', 'Liquid Staking', 'Bridge').
            chain: Optional blockchain filter (e.g. 'Ethereum', 'Solana', 'Arbitrum', 'Base').
            min_tvl: Optional minimum TVL in USD.
            limit: Maximum protocols to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "category": category,
            "chain": chain,
            "min_tvl": min_tvl,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/defillama/protocols", json=_drop_none(body))

    async def protocol(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one DeFi protocol's chain TVL breakdown, audits, and raises.

        Fetch complete DefiLlama protocol record including per-chain TVL, audits, funding
        raises, and GitHub links.

        Credits: 2 (an unknown protocol and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/defillama-protocol

        Args:
            slug: DefiLlama protocol slug (e.g. 'aave', 'lido', 'uniswap') or defillama.com URL.
        """
        body = {
            "slug": slug,
        }
        return await self._client.request("POST", "/v1/defillama/protocol", json=_drop_none(body))

    async def chains(
        self,
        *,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List blockchains ranked by Total Value Locked (TVL).

        List public blockchains ranked descending by DefiLlama Total Value Locked (TVL).

        Credits: 2 per call of up to 100 chains (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/defillama-chains

        Args:
            limit: Maximum blockchains to return (1-100). (default 30, 1..100)
        """
        body = {
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/defillama/chains", json=_drop_none(body))


class AsyncDexscreener:
    """DEXScreener: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        chain_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search DEX trading pairs across 80+ blockchains.

        Search real-time DEX pairs on DEXScreener by token symbol, name, pair, or contract
        address.

        Credits: 2 per call of up to 50 pairs (no pairs and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dexscreener-search

        Args:
            query: Token symbol, name, pair (e.g. 'SOL/USDC'), or contract address.
            chain_id: Optional chain filter (e.g. 'solana', 'ethereum', 'base', 'arbitrum', 'bsc').
            limit: Maximum pairs to return (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "chain_id": chain_id,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/dexscreener/search", json=_drop_none(body))

    async def token(
        self,
        *,
        token_address: str,
        chain_id: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List all active DEX pairs for a token contract address.

        Fetch active DEX pools, prices, liquidity, and 24h volume for a token contract address.

        Credits: 2 per call of up to 50 pairs (no pairs, an unknown token and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/dexscreener-token

        Args:
            token_address: Token mint or contract address.
            chain_id: Optional chain ID (e.g. 'solana', 'ethereum', 'base').
            limit: Maximum pairs to return (1-50). (default 30, 1..50)
        """
        body = {
            "token_address": token_address,
            "chain_id": chain_id,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/dexscreener/token", json=_drop_none(body))

    async def pair(
        self,
        *,
        chain_id: Optional[str] = None,
        pair_address: Optional[str] = None,
        url: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read real-time market data for a single DEX pair.

        Fetch real-time price, liquidity, volume, transaction counts, and FDV for one DEX pair.

        Credits: 2 (an unknown pair and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dexscreener-pair

        Args:
            chain_id: Chain ID (e.g. 'solana', 'ethereum', 'base'). Required unless url is provided.
            pair_address: DEX pair/pool address. Required unless url is provided.
            url: Full dexscreener.com pair URL instead of chain_id + pair_address.
        """
        body = {
            "chain_id": chain_id,
            "pair_address": pair_address,
            "url": url,
        }
        return await self._client.request("POST", "/v1/dexscreener/pair", json=_drop_none(body))


class AsyncEarningsCalendar:
    """Earnings calendar: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def earnings_calendar(
        self,
        *,
        day: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Earnings calendar: every company reporting on a day.

        Every US-listed company due to report earnings on one day, largest market cap first:
        symbol, name, before the open or after the close, market cap, fiscal quarter, consensus
        EPS forecast and the number of estimates, and last year's report date and EPS. A day
        with no reports (weekends) is an empty list and is not charged.

        Credits: 2 per day (a day with no reports and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/earnings-calendar

        Args:
            day: The report day.
            limit: Most companies returned, largest market cap first. (default 500, 1..1000)
        """
        body = {
            "day": day,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/markets/earnings_calendar", json=_drop_none(body))


class AsyncFdic:
    """FDIC US Banks: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def institutions(
        self,
        *,
        query: Optional[str] = None,
        state: Optional[str] = None,
        cert: Optional[int] = None,
        active_only: Optional[bool] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.FdicInstitutionsResponse]":
        """Search FDIC-insured US banks with assets, deposits, ROA/ROE, branches and CERT IDs.

        Search official FDIC BankFind US bank records sorted by total assets.

        Credits: 2 per search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/fdic-institutions

        Args:
            query: Bank name or keyword search (e.g. `JPMorgan`, `Community Bank`).
            state: 2-letter US state abbreviation (e.g. `NY`, `CA`, `TX`, `FL`).
            cert: Exact FDIC Certificate Number (e.g. `628` for JPMorgan Chase Bank).
            active_only: When true, return only currently active FDIC-insured banks. (default true)
            offset: Zero-based pagination offset. (default 0, 0..100000)
            limit: Banks per page (1-100), sorted by total assets descending. (default 25, 1..100)
        """
        body = {
            "query": query,
            "state": state,
            "cert": cert,
            "active_only": active_only,
            "offset": offset,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/fdic/institutions", json=_drop_none(body))


class AsyncFinance:
    """Finance: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def exchange_rates(
        self,
        *,
        base: Optional[str] = None,
        targets: Optional[List[str]] = None,
        amount: Optional[float] = None,
        date: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live daily FX exchange rates and currency conversion.

        Fetch live daily or historical FX exchange rates and convert amounts across 160+
        currencies.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finance-exchange-rates

        Args:
            base: 3-letter ISO base currency code (e.g. `USD`, `EUR`, `GBP`). (default 'USD')
            targets: Optional list of target 3-letter ISO currency codes. Omit for all available currencies.
            amount: Amount in `base` currency to convert. (default 1.0)
            date: Optional historical date (`YYYY-MM-DD`, ECB currencies only). Omit for latest rates.
        """
        body = {
            "base": base,
            "targets": targets,
            "amount": amount,
            "date": date,
        }
        return await self._client.request("POST", "/v1/finance/exchange_rates", json=_drop_none(body))

    async def treasury_yields(
        self,
        *,
        year: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official US Treasury daily par yield curve (1M-30Y).

        Fetch official US Treasury daily par yield curve rates across 1M to 30Y maturities.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finance-treasury-yields

        Args:
            year: Calendar year (defaults to current UTC year).
            limit: Maximum recent trading days to return (1-366). (default 30, 1..366)
        """
        body = {
            "year": year,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/finance/treasury_yields", json=_drop_none(body))

    async def macro(
        self,
        *,
        country_code: str,
        indicator: Optional[Union[Literal["inflation", "gdp_growth", "gdp_usd", "unemployment", "population"], str]] = None,
        years: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Official World Bank macro indicators (Inflation, GDP, Unemployment, Population).

        Fetch official World Bank macroeconomic indicator time series (CPI inflation, GDP
        growth, GDP USD, unemployment, population) by country.

        Credits: 2 per lookup (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finance-macro

        Args:
            country_code: ISO alpha-2 or alpha-3 country code (e.g. `US`, `GB`, `DE`, `JP`).
            indicator: Macroeconomic indicator: `inflation`, `gdp_growth`, `gdp_usd`, `unemployment`, or
                `population`. (default 'inflation')
            years: Number of most recent years to return (1-30). (default 5, 1..30)
        """
        body = {
            "country_code": country_code,
            "indicator": indicator,
            "years": years,
        }
        return await self._client.request("POST", "/v1/finance/macro", json=_drop_none(body))


class AsyncFinviz:
    """Finviz: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def quote(
        self,
        *,
        ticker: str,
        news_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Finviz stock quote, 80+ fundamental metrics, and recent news.

        Fetch Finviz stock price, Market Cap, P/E, EPS, dividend, target price, RSI, 80+
        snapshot metrics, and recent news.

        Credits: 2 (an unknown ticker and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/finviz-quote

        Args:
            ticker: US stock or ETF ticker (e.g. 'AAPL', 'MSFT', 'BRK-B') or full Finviz quote URL.
            news_limit: Maximum recent news headlines to return (0-100). (default 20, 0..100)
        """
        body = {
            "ticker": ticker,
            "news_limit": news_limit,
        }
        return await self._client.request("POST", "/v1/finviz/quote", json=_drop_none(body))


class AsyncGeckoterminal:
    """GeckoTerminal DEX: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def trending(
        self,
        *,
        network: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.GeckoTerminalTrendingResponse]":
        """Fetch trending on-chain DEX pools across 200+ blockchains with liquidity, volume and price change.

        Fetch trending DEX pools globally or on a specific blockchain network (Solana, Ethereum,
        Base, Arbitrum).

        Credits: 2 per trending pools page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geckoterminal-trending

        Args:
            network: Optional GeckoTerminal chain slug (e.g. `solana`, `eth`, `base`, `arbitrum`, `bsc`).
                Omit for all chains.
            page: 1-based page number (1-10). (default 1, 1..10)
            limit: Pools per page (1-20). (default 20, 1..20)
        """
        body = {
            "network": network,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/geckoterminal/trending", json=_drop_none(body))

    async def search(
        self,
        *,
        query: str,
        network: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.GeckoTerminalSearchResponse]":
        """Search on-chain DEX pools by token symbol, name or contract address.

        Search DEX liquidity pools on GeckoTerminal by token symbol, name, or address.

        Credits: 2 per pool search page (empty pages and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/geckoterminal-search

        Args:
            query: Token symbol, name, or contract/pool address (e.g. `BONK`, `PEPE`, `WETH`).
            network: Optional chain slug filter (e.g. `solana`, `eth`, `base`, `arbitrum`).
            page: 1-based page number (1-10). (default 1, 1..10)
            limit: Pools per page (1-20). (default 20, 1..20)
        """
        body = {
            "query": query,
            "network": network,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/geckoterminal/search", json=_drop_none(body))


class AsyncSecEdgar:
    """SEC EDGAR: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def companies(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: find a company's CIK by name or ticker.

        SEC filers for a ticker, CIK or name, best match first, with the
        `cik` every other `/v1/sec/*` route takes. Names cover every EDGAR
        filer: listed companies, funds and advisers, private issuers and the
        people who file insider reports. No match is an empty list and is not
        charged.

        Credits: 1 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-companies

        Args:
            query: Ticker, CIK or name as typed into EDGAR's company search: listed companies, funds,
                private issuers and people who file.
            limit: Most filers returned. (default 10, 1..25)
        """
        body = {
            "query": query,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/sec/companies", json=_drop_none(body))

    async def filings(
        self,
        *,
        company: str,
        forms: Optional[List[str]] = None,
        since: Optional[str] = None,
        until: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: a company's profile and recent filings.

        A filer's profile (name, tickers, exchanges, industry code, state of
        incorporation, fiscal year end, address) and its recent filings newest
        first: form, filing and report dates, accession number, 8-K items, and
        links to the main document and the filing index. Covers EDGAR's recent
        list (the last 1,000 filings or a year, whichever is more);
        `older_filings_not_listed` says whether there are older ones.

        Credits: 1 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-filings

        Args:
            company: Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without
                a ticker, a fund or a person by name with `POST /v1/sec/companies`.
            forms: Form types to keep (`10-K`, `10-Q`, `8-K`, `4`, `S-1`, `13F-HR`); each also keeps its
                amendments (`10-K/A`). Empty keeps every form.
            since: Earliest filing date.
            until: Latest filing date.
            limit: Most filings returned, newest first. (default 50, 1..200)
        """
        body = {
            "company": company,
            "forms": forms,
            "since": since,
            "until": until,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/sec/filings", json=_drop_none(body))

    async def financials(
        self,
        *,
        company: str,
        period: Optional[Union[Literal["annual", "quarterly", "all"], str]] = None,
        limit: Optional[int] = None,
        concepts: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: revenue, profit, cash flow and balance sheet.

        Headline figures from the company's own XBRL filings, newest period first: revenue, cost
        of revenue, gross profit, R&D, operating income, net income, EPS, operating cash flow,
        capital expenditure, cash, total assets and liabilities, equity, long-term debt and
        shares outstanding.

        One row per period: the latest filed value (restatements win), with the fiscal year and
        period of the report that first gave it, the form, filing date and accession number. A
        quarter filed only inside year-to-date sums (cash flow, and every fourth quarter) is the
        difference of two sums and is marked `derived`. `concepts` adds any other XBRL concept
        as filed. Companies that file no XBRL are a 404.

        Credits: 2 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-financials

        Args:
            company: Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without
                a ticker, a fund or a person by name with `POST /v1/sec/companies`.
            period: `annual` (fiscal years), `quarterly` (three-month periods; balance-sheet values at every
                quarter end) or `all`. (default 'annual')
            limit: Most periods per metric, newest first. (default 8, 1..40)
            concepts: Extra XBRL concepts to return as filed, such as `AccountsPayableCurrent` or `us-
                gaap:InventoryNet` (us-gaap when no taxonomy is named).
        """
        body = {
            "company": company,
            "period": period,
            "limit": limit,
            "concepts": concepts,
        }
        return await self._client.request("POST", "/v1/sec/financials", json=_drop_none(body))

    async def insider_trades(
        self,
        *,
        company: str,
        limit: Optional[int] = None,
        since: Optional[str] = None,
        codes: Optional[List[str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: insider buys and sales (Form 4).

        Every transaction in the company's most recent Form 4 filings: the
        insider and their role (director, officer and title, 10% owner), the
        security, date, transaction code and its meaning, shares, price and
        value, shares held afterwards, direct or indirect ownership, whether
        it was under a 10b5-1 plan, and option exercise details.
        `summary` totals open-market purchases (`P`) and sales (`S`), counting
        a trade filed twice (an amendment, joint filers) once. A long read stops
        before the time limit and says `truncated`.

        Credits: 4 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-insider-trades

        Args:
            company: Ticker (`AAPL`, `BRK.B`) or SEC CIK number (`320193`). Find the CIK of a company without
                a ticker, a fund or a person by name with `POST /v1/sec/companies`. An insider's own CIK
                returns that person's trades in every company.
            limit: Form 4 filings read, newest first. (default 10, 1..40)
            since: Earliest filing date.
            codes: Transaction codes to keep: `P` open-market purchase, `S` sale, `A` grant, `M` option
                exercise, `F` shares withheld for tax, `G` gift. Empty keeps every code.
        """
        body = {
            "company": company,
            "limit": limit,
            "since": since,
            "codes": codes,
        }
        return await self._client.request("POST", "/v1/sec/insider_trades", json=_drop_none(body))

    async def holdings(
        self,
        *,
        company: str,
        period: Optional[str] = None,
        compare: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: an investment manager's 13F holdings.

        What an institutional manager held at a quarter end, from its
        13F-HR: each security (issuer, class, CUSIP, put or call) with its
        value in USD, shares and weight in the portfolio, largest first. Lines
        the manager filed per sub-manager are summed per security (`lines`).
        `compare` reads the previous quarter too and marks each holding new,
        increased, reduced or unchanged, and lists positions sold out.

        Credits: 4 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-holdings

        Args:
            company: The manager's ticker (`BRK-B`) or CIK (`1350694` is Bridgewater Associates). Find a
                fund's CIK by name with `POST /v1/sec/companies`.
            period: Quarter end to read (`2026-06-30`); the latest report when omitted.
            compare: Also read the previous quarter's report: each holding gets its share change, and
                positions sold out are listed. (default false)
            limit: Most holdings returned, largest value first. (default 100, 1..1000)
        """
        body = {
            "company": company,
            "period": period,
            "compare": compare,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/sec/holdings", json=_drop_none(body))

    async def search(
        self,
        *,
        query: Optional[str] = None,
        forms: Optional[List[str]] = None,
        since: Optional[str] = None,
        until: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: full-text search of filings.

        Filings since 2001 whose text matches a query, 100 per page, newest relevance first:
        form, filing date, period, the companies and their CIKs, business locations, industry
        codes, 8-K items and a link to the matching document. Without a query, `forms` lists the
        newest filings of those forms.

        Credits: 2 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-search

        Args:
            query: Words or a "quoted phrase" as in EDGAR full-text search; `OR` and `-word` work.
            forms: Form types to search (`10-K`, `8-K`, `S-1`, `D`). Without a query, lists the newest
                filings of these forms.
            since: Earliest filing date.
            until: Latest filing date.
            page: Page of 100 hits. (default 1, 1..100)
        """
        body = {
            "query": query,
            "forms": forms,
            "since": since,
            "until": until,
            "page": page,
        }
        return await self._client.request("POST", "/v1/sec/search", json=_drop_none(body))

    async def private_placements(
        self,
        *,
        query: Optional[str] = None,
        industry: Optional[str] = None,
        since: Optional[str] = None,
        until: Optional[str] = None,
        include_amendments: Optional[bool] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """SEC: private raises from Form D filings.

        Private companies and funds raising money, from their Form D notices, newest first: the
        issuer (name, CIK, city, state, phone, year of incorporation), industry group, revenue
        range, securities offered, amount offered, sold and remaining, minimum investment,
        number of investors, the date of first sale, and the executives, directors and promoters
        named in the filing. A long read stops before the time limit and says `truncated`.

        Credits: 4 (an empty answer, an unknown company and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/sec-private-placements

        Args:
            query: Words the filing must contain: a company, city or person.
            industry: Form D industry group, exactly as filed: `Other Technology`, `Computers`,
                `Telecommunications`, `Business Services`, `Biotechnology`, `Pooled Investment Fund`.
            since: Earliest filing date.
            until: Latest filing date.
            include_amendments: Also read Form D/A amendments. (default false)
            limit: Most filings read, newest first. (default 20, 1..50)
        """
        body = {
            "query": query,
            "industry": industry,
            "since": since,
            "until": until,
            "include_amendments": include_amendments,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/sec/private_placements", json=_drop_none(body))


class AsyncTax:
    """Tax: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def vat_validate(
        self,
        *,
        vat_number: str,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live EU VAT number validation via official EU VIES API.

        Validate an EU VAT number live against the official European Commission VIES registry
        and return registered company name and address.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tax-vat-validate

        Args:
            vat_number: EU VAT number with or without the 2-letter country prefix (e.g. `IE6388047V` or
                `6388047V`).
            country_code: Optional 2-letter EU country code (e.g. `IE`, `DE`, `FR`, `EL`). Extracted automatically
                when prefixed on `vat_number`.
        """
        body = {
            "vat_number": vat_number,
            "country_code": country_code,
        }
        return await self._client.request("POST", "/v1/tax/vat_validate", json=_drop_none(body))

    async def vat_rates(
        self,
        *,
        country_code: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Standard and reduced VAT / GST tax rates for 53 economies.

        Return standard and reduced VAT / GST rates for a specific country or all 53 supported
        economies.

        Credits: 2 per lookup (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tax-vat-rates

        Args:
            country_code: ISO alpha-2 country code (e.g. `DE`, `GB`, `FR`, `JP`, `AU`). Omit to return all 53
                countries.
        """
        body = {
            "country_code": country_code,
        }
        return await self._client.request("POST", "/v1/tax/vat_rates", json=_drop_none(body))


class AsyncUsTreasury:
    """US Treasury: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def debt(
        self,
        *,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch daily US National Debt to the Penny from the US Treasury.

        Fetch daily US public debt, intragovernmental holdings and total national debt with date
        filters.

        Credits: 2 per page of up to 100 days (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-treasury-debt

        Args:
            start_date: Optional start record_date (YYYY-MM-DD).
            end_date: Optional end record_date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Records per page (1-100). (default 30, 1..100)
        """
        body = {
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/us_treasury/debt", json=_drop_none(body))

    async def auctions(
        self,
        *,
        security_type: Optional[Union[Literal["Bill", "Note", "Bond", "CMB", "FRN", "TIPS"], str]] = None,
        security_term: Optional[str] = None,
        cusip: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch US Treasury securities auction results (Bills, Notes, Bonds, TIPS).

        Fetch US Treasury auction CUSIPs, yields, bid-to-cover ratios, prices and bidder
        allocations.

        Credits: 2 per page of up to 100 auctions (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-treasury-auctions

        Args:
            security_type: Optional Treasury security type.
            security_term: Optional maturity term (e.g. '10-Year', '2-Year', '13-Week', '30-Year').
            cusip: Optional 9-character Treasury CUSIP (e.g. '91282CRQ6').
            start_date: Optional start issue_date (YYYY-MM-DD).
            end_date: Optional end issue_date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Auctions per page (1-100). (default 25, 1..100)
        """
        body = {
            "security_type": security_type,
            "security_term": security_term,
            "cusip": cusip,
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/us_treasury/auctions", json=_drop_none(body))

    async def exchange_rates(
        self,
        *,
        country: Optional[str] = None,
        currency: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch US Treasury Reporting Rates of Exchange.

        Fetch US Treasury foreign currency exchange rates (units per 1 USD) across 170+
        countries.

        Credits: 2 per page of up to 100 rates (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/us-treasury-exchange-rates

        Args:
            country: Optional exact country name as listed by US Treasury (e.g. 'Canada', 'Japan', 'United
                Kingdom', 'Euro Zone').
            currency: Optional exact currency name (e.g. 'Dollar', 'Euro', 'Yen', 'Pound').
            start_date: Optional start record_date (YYYY-MM-DD).
            end_date: Optional end record_date (YYYY-MM-DD).
            page: 1-based page number (1-100). (default 1, 1..100)
            limit: Rates per page (1-100). (default 50, 1..100)
        """
        body = {
            "country": country,
            "currency": currency,
            "start_date": start_date,
            "end_date": end_date,
            "page": page,
            "limit": limit,
        }
        return await self._client.request(
            "POST",
            "/v1/us_treasury/exchange_rates",
            json=_drop_none(body),
        )


class AsyncWorldBank:
    """World Bank: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def indicators(
        self,
        *,
        query: Optional[str] = None,
        topic_id: Optional[int] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List or search World Bank macroeconomic and ESG indicators.

        Browse or keyword-filter 29,000+ World Bank Open Data indicators optionally scoped to a
        topic ID.

        Credits: 2 per page of up to 200 indicators (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/world-bank-indicators

        Args:
            query: Optional keyword filter matching indicator ID, name, or source note.
            topic_id: Optional World Bank topic ID (e.g. 3 Economy & Growth, 8 Health, 19 Climate Change).
            page: 1-based page number (1-1000). (default 1, 1..1000)
            limit: Indicators per page (1-200). (default 50, 1..200)
        """
        body = {
            "query": query,
            "topic_id": topic_id,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/world_bank/indicators", json=_drop_none(body))

    async def data(
        self,
        *,
        country: str,
        indicator: str,
        date_range: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch World Bank indicator time-series data for one or more countries.

        Fetch annual World Bank indicator values for a country ISO code, semicolon list (e.g.
        'US;GB;DE'), or 'all'.

        Credits: 2 per page of up to 500 observations (an empty page, an unknown indicator or
        country and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/world-bank-data

        Args:
            country: ISO2/ISO3 country code, semicolon list (e.g. 'US;GB;DE'), or 'all'.
            indicator: World Bank indicator code (e.g. 'NY.GDP.MKTP.CD' GDP, 'SP.POP.TOTL' population).
            date_range: Optional single year ('2024') or range ('2015:2025').
            page: 1-based page number (1-500). (default 1, 1..500)
            limit: Observations per page (1-500). (default 50, 1..500)
        """
        body = {
            "country": country,
            "indicator": indicator,
            "date_range": date_range,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/world_bank/data", json=_drop_none(body))

    async def countries(
        self,
        *,
        region: Optional[str] = None,
        income_level: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List World Bank countries and regions with income classifications.

        List World Bank countries and regions with ISO codes, capitals, regions, income levels,
        and coordinates.

        Credits: 2 per page of up to 300 countries and regions (an empty page and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/world-bank-countries

        Args:
            region: Optional World Bank region code (e.g. 'ECS', 'NAC', 'EAS', 'LCN', 'SSF').
            income_level: Optional income group code ('HIC', 'UMC', 'LMC', 'LIC').
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Countries per page (1-300). (default 100, 1..300)
        """
        body = {
            "region": region,
            "income_level": income_level,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/world_bank/countries", json=_drop_none(body))


class AsyncYahooFinance:
    """Yahoo Finance: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def quote(
        self,
        *,
        symbol: str,
        interval: Optional[Union[Literal["1m", "5m", "15m", "1h", "1d", "1wk", "1mo"], str]] = None,
        range: Optional[Union[Literal["1d", "5d", "1mo", "3mo", "6mo", "1y", "5y", "max"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Live stock quote and OHLCV chart history from Yahoo Finance.

        Fetch a live market quote and OHLCV price history for a stock, ETF, index, or crypto
        ticker from Yahoo Finance.

        Credits: 2 per symbol (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/yahoo-finance-quote

        Args:
            symbol: Stock/ETF/index ticker symbol (e.g. `AAPL`, `^GSPC`).
            interval: Bar interval. (default '1d')
            range: Lookback range. (default '5d')
        """
        body = {
            "symbol": symbol,
            "interval": interval,
            "range": range,
        }
        return await self._client.request("POST", "/v1/yahoo_finance/quote", json=_drop_none(body))
