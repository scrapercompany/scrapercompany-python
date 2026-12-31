"""Namespaced resource mixins attached to Sync/Async ScraperCompany clients.

AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand.
"""



# ruff: noqa
# fmt: off



from __future__ import annotations



from functools import cached_property
from typing import TYPE_CHECKING



from .._transport import AsyncTransport, SyncTransport



if TYPE_CHECKING:
    from .travel import GoogleHotels, AsyncGoogleHotels, GoogleFlights, AsyncGoogleFlights, Booking, AsyncBooking, Expedia, AsyncExpedia, HotelsCom, AsyncHotelsCom, Agoda, AsyncAgoda, Tripadvisor, AsyncTripadvisor, Hostelworld, AsyncHostelworld, Airbnb, AsyncAirbnb, Vrbo, AsyncVrbo, Official, AsyncOfficial, Ota, AsyncOta, CalendarJobs, AsyncCalendarJobs, Amadeus, AsyncAmadeus, Attractions, AsyncAttractions, Aviation, AsyncAviation, CarRental, AsyncCarRental, Cruisemapper, AsyncCruisemapper, Flightstats, AsyncFlightstats, Flixbus, AsyncFlixbus, Getyourguide, AsyncGetyourguide, Ikyu, AsyncIkyu, Jalan, AsyncJalan, Klook, AsyncKlook, Lastminute, AsyncLastminute, Maritime, AsyncMaritime, Opentable, AsyncOpentable, Rakuten, AsyncRakuten, Ryanair, AsyncRyanair, Skyscanner, AsyncSkyscanner, Tiqets, AsyncTiqets, Tripcom, AsyncTripcom, Trivago, AsyncTrivago, Viator, AsyncViator, YahooTravel, AsyncYahooTravel, Yanolja, AsyncYanolja, Zenhotels, AsyncZenhotels
    from .web import WebScraping, AsyncWebScraping, Screenshots, AsyncScreenshots
    from .search import GoogleSearch, AsyncGoogleSearch, Bing, AsyncBing, GoogleMaps, AsyncGoogleMaps, GoogleTrends, AsyncGoogleTrends, GoogleShopping, AsyncGoogleShopping, Duckduckgo, AsyncDuckduckgo, GoogleAds, AsyncGoogleAds, Keywords, AsyncKeywords, LinkedinAds, AsyncLinkedinAds, MetaAds, AsyncMetaAds, Naver, AsyncNaver, Similarweb, AsyncSimilarweb, Yahoo, AsyncYahoo
    from .ecommerce import Amazon, AsyncAmazon, Walmart, AsyncWalmart, Shopify, AsyncShopify, GooglePlay, AsyncGooglePlay, AppStore, AsyncAppStore, Alibaba1688, AsyncAlibaba1688, Autoscout24, AsyncAutoscout24, Autotrader, AsyncAutotrader, Cargurus, AsyncCargurus, Craigslist, AsyncCraigslist, Ebay, AsyncEbay, Etsy, AsyncEtsy, Homedepot, AsyncHomedepot, Idealo, AsyncIdealo, Karrot, AsyncKarrot, Kickstarter, AsyncKickstarter, Kijiji, AsyncKijiji, Kleinanzeigen, AsyncKleinanzeigen, OpenFoodFacts, AsyncOpenFoodFacts, Pricecharting, AsyncPricecharting, Recalls, AsyncRecalls, Resy, AsyncResy, Reverb, AsyncReverb, Subito, AsyncSubito, Target, AsyncTarget, Tcgplayer, AsyncTcgplayer, Ubereats, AsyncUbereats, Vinted, AsyncVinted, Zalando, AsyncZalando
    from .social import Youtube, AsyncYoutube, Anilist, AsyncAnilist, Bilibili, AsyncBilibili, Bluesky, AsyncBluesky, Dribbble, AsyncDribbble, FacebookPages, AsyncFacebookPages, GeniusMusic, AsyncGeniusMusic, Goodreads, AsyncGoodreads, Instagram, AsyncInstagram, Kick, AsyncKick, Letterboxd, AsyncLetterboxd, Linktree, AsyncLinktree, Pexels, AsyncPexels, Pinterest, AsyncPinterest, Podcasts, AsyncPodcasts, Snapchat, AsyncSnapchat, Soundcloud, AsyncSoundcloud, Spotify, AsyncSpotify, Steam, AsyncSteam, Substack, AsyncSubstack, Telegram, AsyncTelegram, Threads, AsyncThreads, Tiktok, AsyncTiktok, TruthSocial, AsyncTruthSocial, Twitch, AsyncTwitch, X, AsyncX, Zalo, AsyncZalo
    from .jobs import GoogleJobs, AsyncGoogleJobs, Linkedin, AsyncLinkedin, Indeed, AsyncIndeed, Careers, AsyncCareers, Arbeitnow, AsyncArbeitnow, Bayt, AsyncBayt, Dice, AsyncDice, Himalayas, AsyncHimalayas, HiringCafe, AsyncHiringCafe, Jobicy, AsyncJobicy, Naukri, AsyncNaukri, Naukrigulf, AsyncNaukrigulf, Reed, AsyncReed, Remoteok, AsyncRemoteok, Remotive, AsyncRemotive, Seek, AsyncSeek, Stepstone, AsyncStepstone, Upwork, AsyncUpwork, WelcomeToTheJungle, AsyncWelcomeToTheJungle, Wellfound, AsyncWellfound, Xing, AsyncXing
    from .real_estate import Zillow, AsyncZillow, Redfin, AsyncRedfin, Realtor, AsyncRealtor, Crexi, AsyncCrexi, Streeteasy, AsyncStreeteasy, Apartments, AsyncApartments, Domain, AsyncDomain, Fotocasa, AsyncFotocasa, Onthemarket, AsyncOnthemarket, Otodom, AsyncOtodom, Properati, AsyncProperati, Rightmove, AsyncRightmove, UsRealEstateAgents, AsyncUsRealEstateAgents, Zoopla, AsyncZoopla
    from .events import Draftkings, AsyncDraftkings, Espn, AsyncEspn, Events, AsyncEvents, FacebookEvents, AsyncFacebookEvents, Meetup, AsyncMeetup, Odds, AsyncOdds, Transfermarkt, AsyncTransfermarkt
    from .finance import Banking, AsyncBanking, Coingecko, AsyncCoingecko, Coinpaprika, AsyncCoinpaprika, Compliance, AsyncCompliance, CryptoPerpetuals, AsyncCryptoPerpetuals, Defillama, AsyncDefillama, Dexscreener, AsyncDexscreener, EarningsCalendar, AsyncEarningsCalendar, Fdic, AsyncFdic, Finance, AsyncFinance, Finviz, AsyncFinviz, Geckoterminal, AsyncGeckoterminal, SecEdgar, AsyncSecEdgar, Tax, AsyncTax, UsTreasury, AsyncUsTreasury, WorldBank, AsyncWorldBank, YahooFinance, AsyncYahooFinance
    from .business import Bbb, AsyncBbb, BrazilCnpj, AsyncBrazilCnpj, BusinessesForSale, AsyncBusinessesForSale, CaliforniaBar, AsyncCaliforniaBar, Capterra, AsyncCapterra, Cfpb, AsyncCfpb, Clutch, AsyncClutch, CmsHospitals, AsyncCmsHospitals, CodeViolations, AsyncCodeViolations, Comexstat, AsyncComexstat, CompaniesHouse, AsyncCompaniesHouse, CompanyEnrichment, AsyncCompanyEnrichment, Corporate, AsyncCorporate, Domains, AsyncDomains, EmailVerifier, AsyncEmailVerifier, EpaEcho, AsyncEpaEcho, EstoniaCompanies, AsyncEstoniaCompanies, EuTed, AsyncEuTed, FacebookMarketplace, AsyncFacebookMarketplace, FederalRegister, AsyncFederalRegister, FloridaBar, AsyncFloridaBar, FloridaSunbiz, AsyncFloridaSunbiz, FloridaUcc, AsyncFloridaUcc, FmcsaCarriers, AsyncFmcsaCarriers, FranceCompanies, AsyncFranceCompanies, FranceRge, AsyncFranceRge, G2, AsyncG2, GleifLei, AsyncGleifLei, GrantsGov, AsyncGrantsGov, GreeceGemi, AsyncGreeceGemi, Importyeti, AsyncImportyeti, Nhtsa, AsyncNhtsa, Northdata, AsyncNorthdata, NorwayBrreg, AsyncNorwayBrreg, Npi, AsyncNpi, Openvc, AsyncOpenvc, People, AsyncPeople, PortugalCompanies, AsyncPortugalCompanies, SingaporeAcra, AsyncSingaporeAcra, SwitzerlandZefix, AsyncSwitzerlandZefix, Thomasnet, AsyncThomasnet, Trustpilot, AsyncTrustpilot, UkCharities, AsyncUkCharities, UkContracts, AsyncUkContracts, UsAttorneys, AsyncUsAttorneys, UsCongress, AsyncUsCongress, UsEntities, AsyncUsEntities, UsLicenses, AsyncUsLicenses, UsNonprofits, AsyncUsNonprofits, UsPermits, AsyncUsPermits, Usaspending, AsyncUsaspending, WebsiteContacts, AsyncWebsiteContacts, Ycombinator, AsyncYcombinator
    from .developer import Archive, AsyncArchive, Arxiv, AsyncArxiv, Clinicaltrials, AsyncClinicaltrials, Crossref, AsyncCrossref, DockerHub, AsyncDockerHub, Email, AsyncEmail, FirefoxAddons, AsyncFirefoxAddons, Geo, AsyncGeo, Github, AsyncGithub, HackerNews, AsyncHackerNews, Huggingface, AsyncHuggingface, Nominatim, AsyncNominatim, Npm, AsyncNpm, Nuget, AsyncNuget, Nvd, AsyncNvd, Nws, AsyncNws, Openalex, AsyncOpenalex, Orcid, AsyncOrcid, Packagist, AsyncPackagist, Pubmed, AsyncPubmed, Reference, AsyncReference, StackExchange, AsyncStackExchange, TechStack, AsyncTechStack, Telecom, AsyncTelecom, VscodeMarketplace, AsyncVscodeMarketplace, Weather, AsyncWeather, Wikipedia, AsyncWikipedia, Wordpress, AsyncWordpress
    from .data import Datasets, AsyncDatasets, AsyncJobs, AsyncAsyncJobs, Markets, AsyncMarkets, Account, AsyncAccount, StoredRates, AsyncStoredRates


class SyncResources:
    """Namespaced resources, lazily instantiated on first access."""

    _resource_client: SyncTransport

    def _init_resources(self, client: SyncTransport) -> None:
        self._resource_client = client

    @cached_property
    def google_hotels(self) -> GoogleHotels:
        from .travel import GoogleHotels
        return GoogleHotels(self._resource_client)

    @cached_property
    def google_flights(self) -> GoogleFlights:
        from .travel import GoogleFlights
        return GoogleFlights(self._resource_client)

    @cached_property
    def booking(self) -> Booking:
        from .travel import Booking
        return Booking(self._resource_client)

    @cached_property
    def expedia(self) -> Expedia:
        from .travel import Expedia
        return Expedia(self._resource_client)

    @cached_property
    def hotels_com(self) -> HotelsCom:
        from .travel import HotelsCom
        return HotelsCom(self._resource_client)

    @cached_property
    def agoda(self) -> Agoda:
        from .travel import Agoda
        return Agoda(self._resource_client)

    @cached_property
    def tripadvisor(self) -> Tripadvisor:
        from .travel import Tripadvisor
        return Tripadvisor(self._resource_client)

    @cached_property
    def hostelworld(self) -> Hostelworld:
        from .travel import Hostelworld
        return Hostelworld(self._resource_client)

    @cached_property
    def airbnb(self) -> Airbnb:
        from .travel import Airbnb
        return Airbnb(self._resource_client)

    @cached_property
    def vrbo(self) -> Vrbo:
        from .travel import Vrbo
        return Vrbo(self._resource_client)

    @cached_property
    def official(self) -> Official:
        from .travel import Official
        return Official(self._resource_client)

    @cached_property
    def ota(self) -> Ota:
        from .travel import Ota
        return Ota(self._resource_client)

    @cached_property
    def calendar_jobs(self) -> CalendarJobs:
        from .travel import CalendarJobs
        return CalendarJobs(self._resource_client)

    @cached_property
    def amadeus(self) -> Amadeus:
        from .travel import Amadeus
        return Amadeus(self._resource_client)

    @cached_property
    def attractions(self) -> Attractions:
        from .travel import Attractions
        return Attractions(self._resource_client)

    @cached_property
    def aviation(self) -> Aviation:
        from .travel import Aviation
        return Aviation(self._resource_client)

    @cached_property
    def car_rental(self) -> CarRental:
        from .travel import CarRental
        return CarRental(self._resource_client)

    @cached_property
    def cruisemapper(self) -> Cruisemapper:
        from .travel import Cruisemapper
        return Cruisemapper(self._resource_client)

    @cached_property
    def flightstats(self) -> Flightstats:
        from .travel import Flightstats
        return Flightstats(self._resource_client)

    @cached_property
    def flixbus(self) -> Flixbus:
        from .travel import Flixbus
        return Flixbus(self._resource_client)

    @cached_property
    def getyourguide(self) -> Getyourguide:
        from .travel import Getyourguide
        return Getyourguide(self._resource_client)

    @cached_property
    def ikyu(self) -> Ikyu:
        from .travel import Ikyu
        return Ikyu(self._resource_client)

    @cached_property
    def jalan(self) -> Jalan:
        from .travel import Jalan
        return Jalan(self._resource_client)

    @cached_property
    def klook(self) -> Klook:
        from .travel import Klook
        return Klook(self._resource_client)

    @cached_property
    def lastminute(self) -> Lastminute:
        from .travel import Lastminute
        return Lastminute(self._resource_client)

    @cached_property
    def maritime(self) -> Maritime:
        from .travel import Maritime
        return Maritime(self._resource_client)

    @cached_property
    def opentable(self) -> Opentable:
        from .travel import Opentable
        return Opentable(self._resource_client)

    @cached_property
    def rakuten(self) -> Rakuten:
        from .travel import Rakuten
        return Rakuten(self._resource_client)

    @cached_property
    def ryanair(self) -> Ryanair:
        from .travel import Ryanair
        return Ryanair(self._resource_client)

    @cached_property
    def skyscanner(self) -> Skyscanner:
        from .travel import Skyscanner
        return Skyscanner(self._resource_client)

    @cached_property
    def tiqets(self) -> Tiqets:
        from .travel import Tiqets
        return Tiqets(self._resource_client)

    @cached_property
    def tripcom(self) -> Tripcom:
        from .travel import Tripcom
        return Tripcom(self._resource_client)

    @cached_property
    def trivago(self) -> Trivago:
        from .travel import Trivago
        return Trivago(self._resource_client)

    @cached_property
    def viator(self) -> Viator:
        from .travel import Viator
        return Viator(self._resource_client)

    @cached_property
    def yahoo_travel(self) -> YahooTravel:
        from .travel import YahooTravel
        return YahooTravel(self._resource_client)

    @cached_property
    def yanolja(self) -> Yanolja:
        from .travel import Yanolja
        return Yanolja(self._resource_client)

    @cached_property
    def zenhotels(self) -> Zenhotels:
        from .travel import Zenhotels
        return Zenhotels(self._resource_client)

    @cached_property
    def web_scraping(self) -> WebScraping:
        from .web import WebScraping
        return WebScraping(self._resource_client)

    @cached_property
    def screenshots(self) -> Screenshots:
        from .web import Screenshots
        return Screenshots(self._resource_client)

    @cached_property
    def google_search(self) -> GoogleSearch:
        from .search import GoogleSearch
        return GoogleSearch(self._resource_client)

    @cached_property
    def bing(self) -> Bing:
        from .search import Bing
        return Bing(self._resource_client)

    @cached_property
    def google_maps(self) -> GoogleMaps:
        from .search import GoogleMaps
        return GoogleMaps(self._resource_client)

    @cached_property
    def google_trends(self) -> GoogleTrends:
        from .search import GoogleTrends
        return GoogleTrends(self._resource_client)

    @cached_property
    def google_shopping(self) -> GoogleShopping:
        from .search import GoogleShopping
        return GoogleShopping(self._resource_client)

    @cached_property
    def duckduckgo(self) -> Duckduckgo:
        from .search import Duckduckgo
        return Duckduckgo(self._resource_client)

    @cached_property
    def google_ads(self) -> GoogleAds:
        from .search import GoogleAds
        return GoogleAds(self._resource_client)

    @cached_property
    def keywords(self) -> Keywords:
        from .search import Keywords
        return Keywords(self._resource_client)

    @cached_property
    def linkedin_ads(self) -> LinkedinAds:
        from .search import LinkedinAds
        return LinkedinAds(self._resource_client)

    @cached_property
    def meta_ads(self) -> MetaAds:
        from .search import MetaAds
        return MetaAds(self._resource_client)

    @cached_property
    def naver(self) -> Naver:
        from .search import Naver
        return Naver(self._resource_client)

    @cached_property
    def similarweb(self) -> Similarweb:
        from .search import Similarweb
        return Similarweb(self._resource_client)

    @cached_property
    def yahoo(self) -> Yahoo:
        from .search import Yahoo
        return Yahoo(self._resource_client)

    @cached_property
    def amazon(self) -> Amazon:
        from .ecommerce import Amazon
        return Amazon(self._resource_client)

    @cached_property
    def walmart(self) -> Walmart:
        from .ecommerce import Walmart
        return Walmart(self._resource_client)

    @cached_property
    def shopify(self) -> Shopify:
        from .ecommerce import Shopify
        return Shopify(self._resource_client)

    @cached_property
    def google_play(self) -> GooglePlay:
        from .ecommerce import GooglePlay
        return GooglePlay(self._resource_client)

    @cached_property
    def app_store(self) -> AppStore:
        from .ecommerce import AppStore
        return AppStore(self._resource_client)

    @cached_property
    def alibaba1688(self) -> Alibaba1688:
        from .ecommerce import Alibaba1688
        return Alibaba1688(self._resource_client)

    @cached_property
    def autoscout24(self) -> Autoscout24:
        from .ecommerce import Autoscout24
        return Autoscout24(self._resource_client)

    @cached_property
    def autotrader(self) -> Autotrader:
        from .ecommerce import Autotrader
        return Autotrader(self._resource_client)

    @cached_property
    def cargurus(self) -> Cargurus:
        from .ecommerce import Cargurus
        return Cargurus(self._resource_client)

    @cached_property
    def craigslist(self) -> Craigslist:
        from .ecommerce import Craigslist
        return Craigslist(self._resource_client)

    @cached_property
    def ebay(self) -> Ebay:
        from .ecommerce import Ebay
        return Ebay(self._resource_client)

    @cached_property
    def etsy(self) -> Etsy:
        from .ecommerce import Etsy
        return Etsy(self._resource_client)

    @cached_property
    def homedepot(self) -> Homedepot:
        from .ecommerce import Homedepot
        return Homedepot(self._resource_client)

    @cached_property
    def idealo(self) -> Idealo:
        from .ecommerce import Idealo
        return Idealo(self._resource_client)

    @cached_property
    def karrot(self) -> Karrot:
        from .ecommerce import Karrot
        return Karrot(self._resource_client)

    @cached_property
    def kickstarter(self) -> Kickstarter:
        from .ecommerce import Kickstarter
        return Kickstarter(self._resource_client)

    @cached_property
    def kijiji(self) -> Kijiji:
        from .ecommerce import Kijiji
        return Kijiji(self._resource_client)

    @cached_property
    def kleinanzeigen(self) -> Kleinanzeigen:
        from .ecommerce import Kleinanzeigen
        return Kleinanzeigen(self._resource_client)

    @cached_property
    def open_food_facts(self) -> OpenFoodFacts:
        from .ecommerce import OpenFoodFacts
        return OpenFoodFacts(self._resource_client)

    @cached_property
    def pricecharting(self) -> Pricecharting:
        from .ecommerce import Pricecharting
        return Pricecharting(self._resource_client)

    @cached_property
    def recalls(self) -> Recalls:
        from .ecommerce import Recalls
        return Recalls(self._resource_client)

    @cached_property
    def resy(self) -> Resy:
        from .ecommerce import Resy
        return Resy(self._resource_client)

    @cached_property
    def reverb(self) -> Reverb:
        from .ecommerce import Reverb
        return Reverb(self._resource_client)

    @cached_property
    def subito(self) -> Subito:
        from .ecommerce import Subito
        return Subito(self._resource_client)

    @cached_property
    def target(self) -> Target:
        from .ecommerce import Target
        return Target(self._resource_client)

    @cached_property
    def tcgplayer(self) -> Tcgplayer:
        from .ecommerce import Tcgplayer
        return Tcgplayer(self._resource_client)

    @cached_property
    def ubereats(self) -> Ubereats:
        from .ecommerce import Ubereats
        return Ubereats(self._resource_client)

    @cached_property
    def vinted(self) -> Vinted:
        from .ecommerce import Vinted
        return Vinted(self._resource_client)

    @cached_property
    def zalando(self) -> Zalando:
        from .ecommerce import Zalando
        return Zalando(self._resource_client)

    @cached_property
    def youtube(self) -> Youtube:
        from .social import Youtube
        return Youtube(self._resource_client)

    @cached_property
    def anilist(self) -> Anilist:
        from .social import Anilist
        return Anilist(self._resource_client)

    @cached_property
    def bilibili(self) -> Bilibili:
        from .social import Bilibili
        return Bilibili(self._resource_client)

    @cached_property
    def bluesky(self) -> Bluesky:
        from .social import Bluesky
        return Bluesky(self._resource_client)

    @cached_property
    def dribbble(self) -> Dribbble:
        from .social import Dribbble
        return Dribbble(self._resource_client)

    @cached_property
    def facebook_pages(self) -> FacebookPages:
        from .social import FacebookPages
        return FacebookPages(self._resource_client)

    @cached_property
    def genius_music(self) -> GeniusMusic:
        from .social import GeniusMusic
        return GeniusMusic(self._resource_client)

    @cached_property
    def goodreads(self) -> Goodreads:
        from .social import Goodreads
        return Goodreads(self._resource_client)

    @cached_property
    def instagram(self) -> Instagram:
        from .social import Instagram
        return Instagram(self._resource_client)

    @cached_property
    def kick(self) -> Kick:
        from .social import Kick
        return Kick(self._resource_client)

    @cached_property
    def letterboxd(self) -> Letterboxd:
        from .social import Letterboxd
        return Letterboxd(self._resource_client)

    @cached_property
    def linktree(self) -> Linktree:
        from .social import Linktree
        return Linktree(self._resource_client)

    @cached_property
    def pexels(self) -> Pexels:
        from .social import Pexels
        return Pexels(self._resource_client)

    @cached_property
    def pinterest(self) -> Pinterest:
        from .social import Pinterest
        return Pinterest(self._resource_client)

    @cached_property
    def podcasts(self) -> Podcasts:
        from .social import Podcasts
        return Podcasts(self._resource_client)

    @cached_property
    def snapchat(self) -> Snapchat:
        from .social import Snapchat
        return Snapchat(self._resource_client)

    @cached_property
    def soundcloud(self) -> Soundcloud:
        from .social import Soundcloud
        return Soundcloud(self._resource_client)

    @cached_property
    def spotify(self) -> Spotify:
        from .social import Spotify
        return Spotify(self._resource_client)

    @cached_property
    def steam(self) -> Steam:
        from .social import Steam
        return Steam(self._resource_client)

    @cached_property
    def substack(self) -> Substack:
        from .social import Substack
        return Substack(self._resource_client)

    @cached_property
    def telegram(self) -> Telegram:
        from .social import Telegram
        return Telegram(self._resource_client)

    @cached_property
    def threads(self) -> Threads:
        from .social import Threads
        return Threads(self._resource_client)

    @cached_property
    def tiktok(self) -> Tiktok:
        from .social import Tiktok
        return Tiktok(self._resource_client)

    @cached_property
    def truth_social(self) -> TruthSocial:
        from .social import TruthSocial
        return TruthSocial(self._resource_client)

    @cached_property
    def twitch(self) -> Twitch:
        from .social import Twitch
        return Twitch(self._resource_client)

    @cached_property
    def x(self) -> X:
        from .social import X
        return X(self._resource_client)

    @cached_property
    def zalo(self) -> Zalo:
        from .social import Zalo
        return Zalo(self._resource_client)

    @cached_property
    def google_jobs(self) -> GoogleJobs:
        from .jobs import GoogleJobs
        return GoogleJobs(self._resource_client)

    @cached_property
    def linkedin(self) -> Linkedin:
        from .jobs import Linkedin
        return Linkedin(self._resource_client)

    @cached_property
    def indeed(self) -> Indeed:
        from .jobs import Indeed
        return Indeed(self._resource_client)

    @cached_property
    def careers(self) -> Careers:
        from .jobs import Careers
        return Careers(self._resource_client)

    @cached_property
    def arbeitnow(self) -> Arbeitnow:
        from .jobs import Arbeitnow
        return Arbeitnow(self._resource_client)

    @cached_property
    def bayt(self) -> Bayt:
        from .jobs import Bayt
        return Bayt(self._resource_client)

    @cached_property
    def dice(self) -> Dice:
        from .jobs import Dice
        return Dice(self._resource_client)

    @cached_property
    def himalayas(self) -> Himalayas:
        from .jobs import Himalayas
        return Himalayas(self._resource_client)

    @cached_property
    def hiring_cafe(self) -> HiringCafe:
        from .jobs import HiringCafe
        return HiringCafe(self._resource_client)

    @cached_property
    def jobicy(self) -> Jobicy:
        from .jobs import Jobicy
        return Jobicy(self._resource_client)

    @cached_property
    def naukri(self) -> Naukri:
        from .jobs import Naukri
        return Naukri(self._resource_client)

    @cached_property
    def naukrigulf(self) -> Naukrigulf:
        from .jobs import Naukrigulf
        return Naukrigulf(self._resource_client)

    @cached_property
    def reed(self) -> Reed:
        from .jobs import Reed
        return Reed(self._resource_client)

    @cached_property
    def remoteok(self) -> Remoteok:
        from .jobs import Remoteok
        return Remoteok(self._resource_client)

    @cached_property
    def remotive(self) -> Remotive:
        from .jobs import Remotive
        return Remotive(self._resource_client)

    @cached_property
    def seek(self) -> Seek:
        from .jobs import Seek
        return Seek(self._resource_client)

    @cached_property
    def stepstone(self) -> Stepstone:
        from .jobs import Stepstone
        return Stepstone(self._resource_client)

    @cached_property
    def upwork(self) -> Upwork:
        from .jobs import Upwork
        return Upwork(self._resource_client)

    @cached_property
    def welcome_to_the_jungle(self) -> WelcomeToTheJungle:
        from .jobs import WelcomeToTheJungle
        return WelcomeToTheJungle(self._resource_client)

    @cached_property
    def wellfound(self) -> Wellfound:
        from .jobs import Wellfound
        return Wellfound(self._resource_client)

    @cached_property
    def xing(self) -> Xing:
        from .jobs import Xing
        return Xing(self._resource_client)

    @cached_property
    def zillow(self) -> Zillow:
        from .real_estate import Zillow
        return Zillow(self._resource_client)

    @cached_property
    def redfin(self) -> Redfin:
        from .real_estate import Redfin
        return Redfin(self._resource_client)

    @cached_property
    def realtor(self) -> Realtor:
        from .real_estate import Realtor
        return Realtor(self._resource_client)

    @cached_property
    def crexi(self) -> Crexi:
        from .real_estate import Crexi
        return Crexi(self._resource_client)

    @cached_property
    def streeteasy(self) -> Streeteasy:
        from .real_estate import Streeteasy
        return Streeteasy(self._resource_client)

    @cached_property
    def apartments(self) -> Apartments:
        from .real_estate import Apartments
        return Apartments(self._resource_client)

    @cached_property
    def domain(self) -> Domain:
        from .real_estate import Domain
        return Domain(self._resource_client)

    @cached_property
    def fotocasa(self) -> Fotocasa:
        from .real_estate import Fotocasa
        return Fotocasa(self._resource_client)

    @cached_property
    def onthemarket(self) -> Onthemarket:
        from .real_estate import Onthemarket
        return Onthemarket(self._resource_client)

    @cached_property
    def otodom(self) -> Otodom:
        from .real_estate import Otodom
        return Otodom(self._resource_client)

    @cached_property
    def properati(self) -> Properati:
        from .real_estate import Properati
        return Properati(self._resource_client)

    @cached_property
    def rightmove(self) -> Rightmove:
        from .real_estate import Rightmove
        return Rightmove(self._resource_client)

    @cached_property
    def us_real_estate_agents(self) -> UsRealEstateAgents:
        from .real_estate import UsRealEstateAgents
        return UsRealEstateAgents(self._resource_client)

    @cached_property
    def zoopla(self) -> Zoopla:
        from .real_estate import Zoopla
        return Zoopla(self._resource_client)

    @cached_property
    def draftkings(self) -> Draftkings:
        from .events import Draftkings
        return Draftkings(self._resource_client)

    @cached_property
    def espn(self) -> Espn:
        from .events import Espn
        return Espn(self._resource_client)

    @cached_property
    def events(self) -> Events:
        from .events import Events
        return Events(self._resource_client)

    @cached_property
    def facebook_events(self) -> FacebookEvents:
        from .events import FacebookEvents
        return FacebookEvents(self._resource_client)

    @cached_property
    def meetup(self) -> Meetup:
        from .events import Meetup
        return Meetup(self._resource_client)

    @cached_property
    def odds(self) -> Odds:
        from .events import Odds
        return Odds(self._resource_client)

    @cached_property
    def transfermarkt(self) -> Transfermarkt:
        from .events import Transfermarkt
        return Transfermarkt(self._resource_client)

    @cached_property
    def banking(self) -> Banking:
        from .finance import Banking
        return Banking(self._resource_client)

    @cached_property
    def coingecko(self) -> Coingecko:
        from .finance import Coingecko
        return Coingecko(self._resource_client)

    @cached_property
    def coinpaprika(self) -> Coinpaprika:
        from .finance import Coinpaprika
        return Coinpaprika(self._resource_client)

    @cached_property
    def compliance(self) -> Compliance:
        from .finance import Compliance
        return Compliance(self._resource_client)

    @cached_property
    def crypto_perpetuals(self) -> CryptoPerpetuals:
        from .finance import CryptoPerpetuals
        return CryptoPerpetuals(self._resource_client)

    @cached_property
    def defillama(self) -> Defillama:
        from .finance import Defillama
        return Defillama(self._resource_client)

    @cached_property
    def dexscreener(self) -> Dexscreener:
        from .finance import Dexscreener
        return Dexscreener(self._resource_client)

    @cached_property
    def earnings_calendar(self) -> EarningsCalendar:
        from .finance import EarningsCalendar
        return EarningsCalendar(self._resource_client)

    @cached_property
    def fdic(self) -> Fdic:
        from .finance import Fdic
        return Fdic(self._resource_client)

    @cached_property
    def finance(self) -> Finance:
        from .finance import Finance
        return Finance(self._resource_client)

    @cached_property
    def finviz(self) -> Finviz:
        from .finance import Finviz
        return Finviz(self._resource_client)

    @cached_property
    def geckoterminal(self) -> Geckoterminal:
        from .finance import Geckoterminal
        return Geckoterminal(self._resource_client)

    @cached_property
    def sec_edgar(self) -> SecEdgar:
        from .finance import SecEdgar
        return SecEdgar(self._resource_client)

    @cached_property
    def tax(self) -> Tax:
        from .finance import Tax
        return Tax(self._resource_client)

    @cached_property
    def us_treasury(self) -> UsTreasury:
        from .finance import UsTreasury
        return UsTreasury(self._resource_client)

    @cached_property
    def world_bank(self) -> WorldBank:
        from .finance import WorldBank
        return WorldBank(self._resource_client)

    @cached_property
    def yahoo_finance(self) -> YahooFinance:
        from .finance import YahooFinance
        return YahooFinance(self._resource_client)

    @cached_property
    def bbb(self) -> Bbb:
        from .business import Bbb
        return Bbb(self._resource_client)

    @cached_property
    def brazil_cnpj(self) -> BrazilCnpj:
        from .business import BrazilCnpj
        return BrazilCnpj(self._resource_client)

    @cached_property
    def businesses_for_sale(self) -> BusinessesForSale:
        from .business import BusinessesForSale
        return BusinessesForSale(self._resource_client)

    @cached_property
    def california_bar(self) -> CaliforniaBar:
        from .business import CaliforniaBar
        return CaliforniaBar(self._resource_client)

    @cached_property
    def capterra(self) -> Capterra:
        from .business import Capterra
        return Capterra(self._resource_client)

    @cached_property
    def cfpb(self) -> Cfpb:
        from .business import Cfpb
        return Cfpb(self._resource_client)

    @cached_property
    def clutch(self) -> Clutch:
        from .business import Clutch
        return Clutch(self._resource_client)

    @cached_property
    def cms_hospitals(self) -> CmsHospitals:
        from .business import CmsHospitals
        return CmsHospitals(self._resource_client)

    @cached_property
    def code_violations(self) -> CodeViolations:
        from .business import CodeViolations
        return CodeViolations(self._resource_client)

    @cached_property
    def comexstat(self) -> Comexstat:
        from .business import Comexstat
        return Comexstat(self._resource_client)

    @cached_property
    def companies_house(self) -> CompaniesHouse:
        from .business import CompaniesHouse
        return CompaniesHouse(self._resource_client)

    @cached_property
    def company_enrichment(self) -> CompanyEnrichment:
        from .business import CompanyEnrichment
        return CompanyEnrichment(self._resource_client)

    @cached_property
    def corporate(self) -> Corporate:
        from .business import Corporate
        return Corporate(self._resource_client)

    @cached_property
    def domains(self) -> Domains:
        from .business import Domains
        return Domains(self._resource_client)

    @cached_property
    def email_verifier(self) -> EmailVerifier:
        from .business import EmailVerifier
        return EmailVerifier(self._resource_client)

    @cached_property
    def epa_echo(self) -> EpaEcho:
        from .business import EpaEcho
        return EpaEcho(self._resource_client)

    @cached_property
    def estonia_companies(self) -> EstoniaCompanies:
        from .business import EstoniaCompanies
        return EstoniaCompanies(self._resource_client)

    @cached_property
    def eu_ted(self) -> EuTed:
        from .business import EuTed
        return EuTed(self._resource_client)

    @cached_property
    def facebook_marketplace(self) -> FacebookMarketplace:
        from .business import FacebookMarketplace
        return FacebookMarketplace(self._resource_client)

    @cached_property
    def federal_register(self) -> FederalRegister:
        from .business import FederalRegister
        return FederalRegister(self._resource_client)

    @cached_property
    def florida_bar(self) -> FloridaBar:
        from .business import FloridaBar
        return FloridaBar(self._resource_client)

    @cached_property
    def florida_sunbiz(self) -> FloridaSunbiz:
        from .business import FloridaSunbiz
        return FloridaSunbiz(self._resource_client)

    @cached_property
    def florida_ucc(self) -> FloridaUcc:
        from .business import FloridaUcc
        return FloridaUcc(self._resource_client)

    @cached_property
    def fmcsa_carriers(self) -> FmcsaCarriers:
        from .business import FmcsaCarriers
        return FmcsaCarriers(self._resource_client)

    @cached_property
    def france_companies(self) -> FranceCompanies:
        from .business import FranceCompanies
        return FranceCompanies(self._resource_client)

    @cached_property
    def france_rge(self) -> FranceRge:
        from .business import FranceRge
        return FranceRge(self._resource_client)

    @cached_property
    def g2(self) -> G2:
        from .business import G2
        return G2(self._resource_client)

    @cached_property
    def gleif_lei(self) -> GleifLei:
        from .business import GleifLei
        return GleifLei(self._resource_client)

    @cached_property
    def grants_gov(self) -> GrantsGov:
        from .business import GrantsGov
        return GrantsGov(self._resource_client)

    @cached_property
    def greece_gemi(self) -> GreeceGemi:
        from .business import GreeceGemi
        return GreeceGemi(self._resource_client)

    @cached_property
    def importyeti(self) -> Importyeti:
        from .business import Importyeti
        return Importyeti(self._resource_client)

    @cached_property
    def nhtsa(self) -> Nhtsa:
        from .business import Nhtsa
        return Nhtsa(self._resource_client)

    @cached_property
    def northdata(self) -> Northdata:
        from .business import Northdata
        return Northdata(self._resource_client)

    @cached_property
    def norway_brreg(self) -> NorwayBrreg:
        from .business import NorwayBrreg
        return NorwayBrreg(self._resource_client)

    @cached_property
    def npi(self) -> Npi:
        from .business import Npi
        return Npi(self._resource_client)

    @cached_property
    def openvc(self) -> Openvc:
        from .business import Openvc
        return Openvc(self._resource_client)

    @cached_property
    def people(self) -> People:
        from .business import People
        return People(self._resource_client)

    @cached_property
    def portugal_companies(self) -> PortugalCompanies:
        from .business import PortugalCompanies
        return PortugalCompanies(self._resource_client)

    @cached_property
    def singapore_acra(self) -> SingaporeAcra:
        from .business import SingaporeAcra
        return SingaporeAcra(self._resource_client)

    @cached_property
    def switzerland_zefix(self) -> SwitzerlandZefix:
        from .business import SwitzerlandZefix
        return SwitzerlandZefix(self._resource_client)

    @cached_property
    def thomasnet(self) -> Thomasnet:
        from .business import Thomasnet
        return Thomasnet(self._resource_client)

    @cached_property
    def trustpilot(self) -> Trustpilot:
        from .business import Trustpilot
        return Trustpilot(self._resource_client)

    @cached_property
    def uk_charities(self) -> UkCharities:
        from .business import UkCharities
        return UkCharities(self._resource_client)

    @cached_property
    def uk_contracts(self) -> UkContracts:
        from .business import UkContracts
        return UkContracts(self._resource_client)

    @cached_property
    def us_attorneys(self) -> UsAttorneys:
        from .business import UsAttorneys
        return UsAttorneys(self._resource_client)

    @cached_property
    def us_congress(self) -> UsCongress:
        from .business import UsCongress
        return UsCongress(self._resource_client)

    @cached_property
    def us_entities(self) -> UsEntities:
        from .business import UsEntities
        return UsEntities(self._resource_client)

    @cached_property
    def us_licenses(self) -> UsLicenses:
        from .business import UsLicenses
        return UsLicenses(self._resource_client)

    @cached_property
    def us_nonprofits(self) -> UsNonprofits:
        from .business import UsNonprofits
        return UsNonprofits(self._resource_client)

    @cached_property
    def us_permits(self) -> UsPermits:
        from .business import UsPermits
        return UsPermits(self._resource_client)

    @cached_property
    def usaspending(self) -> Usaspending:
        from .business import Usaspending
        return Usaspending(self._resource_client)

    @cached_property
    def website_contacts(self) -> WebsiteContacts:
        from .business import WebsiteContacts
        return WebsiteContacts(self._resource_client)

    @cached_property
    def ycombinator(self) -> Ycombinator:
        from .business import Ycombinator
        return Ycombinator(self._resource_client)

    @cached_property
    def archive(self) -> Archive:
        from .developer import Archive
        return Archive(self._resource_client)

    @cached_property
    def arxiv(self) -> Arxiv:
        from .developer import Arxiv
        return Arxiv(self._resource_client)

    @cached_property
    def clinicaltrials(self) -> Clinicaltrials:
        from .developer import Clinicaltrials
        return Clinicaltrials(self._resource_client)

    @cached_property
    def crossref(self) -> Crossref:
        from .developer import Crossref
        return Crossref(self._resource_client)

    @cached_property
    def docker_hub(self) -> DockerHub:
        from .developer import DockerHub
        return DockerHub(self._resource_client)

    @cached_property
    def email(self) -> Email:
        from .developer import Email
        return Email(self._resource_client)

    @cached_property
    def firefox_addons(self) -> FirefoxAddons:
        from .developer import FirefoxAddons
        return FirefoxAddons(self._resource_client)

    @cached_property
    def geo(self) -> Geo:
        from .developer import Geo
        return Geo(self._resource_client)

    @cached_property
    def github(self) -> Github:
        from .developer import Github
        return Github(self._resource_client)

    @cached_property
    def hacker_news(self) -> HackerNews:
        from .developer import HackerNews
        return HackerNews(self._resource_client)

    @cached_property
    def huggingface(self) -> Huggingface:
        from .developer import Huggingface
        return Huggingface(self._resource_client)

    @cached_property
    def nominatim(self) -> Nominatim:
        from .developer import Nominatim
        return Nominatim(self._resource_client)

    @cached_property
    def npm(self) -> Npm:
        from .developer import Npm
        return Npm(self._resource_client)

    @cached_property
    def nuget(self) -> Nuget:
        from .developer import Nuget
        return Nuget(self._resource_client)

    @cached_property
    def nvd(self) -> Nvd:
        from .developer import Nvd
        return Nvd(self._resource_client)

    @cached_property
    def nws(self) -> Nws:
        from .developer import Nws
        return Nws(self._resource_client)

    @cached_property
    def openalex(self) -> Openalex:
        from .developer import Openalex
        return Openalex(self._resource_client)

    @cached_property
    def orcid(self) -> Orcid:
        from .developer import Orcid
        return Orcid(self._resource_client)

    @cached_property
    def packagist(self) -> Packagist:
        from .developer import Packagist
        return Packagist(self._resource_client)

    @cached_property
    def pubmed(self) -> Pubmed:
        from .developer import Pubmed
        return Pubmed(self._resource_client)

    @cached_property
    def reference(self) -> Reference:
        from .developer import Reference
        return Reference(self._resource_client)

    @cached_property
    def stack_exchange(self) -> StackExchange:
        from .developer import StackExchange
        return StackExchange(self._resource_client)

    @cached_property
    def tech_stack(self) -> TechStack:
        from .developer import TechStack
        return TechStack(self._resource_client)

    @cached_property
    def telecom(self) -> Telecom:
        from .developer import Telecom
        return Telecom(self._resource_client)

    @cached_property
    def vscode_marketplace(self) -> VscodeMarketplace:
        from .developer import VscodeMarketplace
        return VscodeMarketplace(self._resource_client)

    @cached_property
    def weather(self) -> Weather:
        from .developer import Weather
        return Weather(self._resource_client)

    @cached_property
    def wikipedia(self) -> Wikipedia:
        from .developer import Wikipedia
        return Wikipedia(self._resource_client)

    @cached_property
    def wordpress(self) -> Wordpress:
        from .developer import Wordpress
        return Wordpress(self._resource_client)

    @cached_property
    def datasets(self) -> Datasets:
        from .data import Datasets
        return Datasets(self._resource_client)

    @cached_property
    def async_jobs(self) -> AsyncJobs:
        from .data import AsyncJobs
        return AsyncJobs(self._resource_client)

    @cached_property
    def markets(self) -> Markets:
        from .data import Markets
        return Markets(self._resource_client)

    @cached_property
    def account(self) -> Account:
        from .data import Account
        return Account(self._resource_client)

    @cached_property
    def stored_rates(self) -> StoredRates:
        from .data import StoredRates
        return StoredRates(self._resource_client)


class AsyncResources:
    """Namespaced resources, lazily instantiated on first access."""

    _resource_client: AsyncTransport

    def _init_resources(self, client: AsyncTransport) -> None:
        self._resource_client = client

    @cached_property
    def google_hotels(self) -> AsyncGoogleHotels:
        from .travel import AsyncGoogleHotels
        return AsyncGoogleHotels(self._resource_client)

    @cached_property
    def google_flights(self) -> AsyncGoogleFlights:
        from .travel import AsyncGoogleFlights
        return AsyncGoogleFlights(self._resource_client)

    @cached_property
    def booking(self) -> AsyncBooking:
        from .travel import AsyncBooking
        return AsyncBooking(self._resource_client)

    @cached_property
    def expedia(self) -> AsyncExpedia:
        from .travel import AsyncExpedia
        return AsyncExpedia(self._resource_client)

    @cached_property
    def hotels_com(self) -> AsyncHotelsCom:
        from .travel import AsyncHotelsCom
        return AsyncHotelsCom(self._resource_client)

    @cached_property
    def agoda(self) -> AsyncAgoda:
        from .travel import AsyncAgoda
        return AsyncAgoda(self._resource_client)

    @cached_property
    def tripadvisor(self) -> AsyncTripadvisor:
        from .travel import AsyncTripadvisor
        return AsyncTripadvisor(self._resource_client)

    @cached_property
    def hostelworld(self) -> AsyncHostelworld:
        from .travel import AsyncHostelworld
        return AsyncHostelworld(self._resource_client)

    @cached_property
    def airbnb(self) -> AsyncAirbnb:
        from .travel import AsyncAirbnb
        return AsyncAirbnb(self._resource_client)

    @cached_property
    def vrbo(self) -> AsyncVrbo:
        from .travel import AsyncVrbo
        return AsyncVrbo(self._resource_client)

    @cached_property
    def official(self) -> AsyncOfficial:
        from .travel import AsyncOfficial
        return AsyncOfficial(self._resource_client)

    @cached_property
    def ota(self) -> AsyncOta:
        from .travel import AsyncOta
        return AsyncOta(self._resource_client)

    @cached_property
    def calendar_jobs(self) -> AsyncCalendarJobs:
        from .travel import AsyncCalendarJobs
        return AsyncCalendarJobs(self._resource_client)

    @cached_property
    def amadeus(self) -> AsyncAmadeus:
        from .travel import AsyncAmadeus
        return AsyncAmadeus(self._resource_client)

    @cached_property
    def attractions(self) -> AsyncAttractions:
        from .travel import AsyncAttractions
        return AsyncAttractions(self._resource_client)

    @cached_property
    def aviation(self) -> AsyncAviation:
        from .travel import AsyncAviation
        return AsyncAviation(self._resource_client)

    @cached_property
    def car_rental(self) -> AsyncCarRental:
        from .travel import AsyncCarRental
        return AsyncCarRental(self._resource_client)

    @cached_property
    def cruisemapper(self) -> AsyncCruisemapper:
        from .travel import AsyncCruisemapper
        return AsyncCruisemapper(self._resource_client)

    @cached_property
    def flightstats(self) -> AsyncFlightstats:
        from .travel import AsyncFlightstats
        return AsyncFlightstats(self._resource_client)

    @cached_property
    def flixbus(self) -> AsyncFlixbus:
        from .travel import AsyncFlixbus
        return AsyncFlixbus(self._resource_client)

    @cached_property
    def getyourguide(self) -> AsyncGetyourguide:
        from .travel import AsyncGetyourguide
        return AsyncGetyourguide(self._resource_client)

    @cached_property
    def ikyu(self) -> AsyncIkyu:
        from .travel import AsyncIkyu
        return AsyncIkyu(self._resource_client)

    @cached_property
    def jalan(self) -> AsyncJalan:
        from .travel import AsyncJalan
        return AsyncJalan(self._resource_client)

    @cached_property
    def klook(self) -> AsyncKlook:
        from .travel import AsyncKlook
        return AsyncKlook(self._resource_client)

    @cached_property
    def lastminute(self) -> AsyncLastminute:
        from .travel import AsyncLastminute
        return AsyncLastminute(self._resource_client)

    @cached_property
    def maritime(self) -> AsyncMaritime:
        from .travel import AsyncMaritime
        return AsyncMaritime(self._resource_client)

    @cached_property
    def opentable(self) -> AsyncOpentable:
        from .travel import AsyncOpentable
        return AsyncOpentable(self._resource_client)

    @cached_property
    def rakuten(self) -> AsyncRakuten:
        from .travel import AsyncRakuten
        return AsyncRakuten(self._resource_client)

    @cached_property
    def ryanair(self) -> AsyncRyanair:
        from .travel import AsyncRyanair
        return AsyncRyanair(self._resource_client)

    @cached_property
    def skyscanner(self) -> AsyncSkyscanner:
        from .travel import AsyncSkyscanner
        return AsyncSkyscanner(self._resource_client)

    @cached_property
    def tiqets(self) -> AsyncTiqets:
        from .travel import AsyncTiqets
        return AsyncTiqets(self._resource_client)

    @cached_property
    def tripcom(self) -> AsyncTripcom:
        from .travel import AsyncTripcom
        return AsyncTripcom(self._resource_client)

    @cached_property
    def trivago(self) -> AsyncTrivago:
        from .travel import AsyncTrivago
        return AsyncTrivago(self._resource_client)

    @cached_property
    def viator(self) -> AsyncViator:
        from .travel import AsyncViator
        return AsyncViator(self._resource_client)

    @cached_property
    def yahoo_travel(self) -> AsyncYahooTravel:
        from .travel import AsyncYahooTravel
        return AsyncYahooTravel(self._resource_client)

    @cached_property
    def yanolja(self) -> AsyncYanolja:
        from .travel import AsyncYanolja
        return AsyncYanolja(self._resource_client)

    @cached_property
    def zenhotels(self) -> AsyncZenhotels:
        from .travel import AsyncZenhotels
        return AsyncZenhotels(self._resource_client)

    @cached_property
    def web_scraping(self) -> AsyncWebScraping:
        from .web import AsyncWebScraping
        return AsyncWebScraping(self._resource_client)

    @cached_property
    def screenshots(self) -> AsyncScreenshots:
        from .web import AsyncScreenshots
        return AsyncScreenshots(self._resource_client)

    @cached_property
    def google_search(self) -> AsyncGoogleSearch:
        from .search import AsyncGoogleSearch
        return AsyncGoogleSearch(self._resource_client)

    @cached_property
    def bing(self) -> AsyncBing:
        from .search import AsyncBing
        return AsyncBing(self._resource_client)

    @cached_property
    def google_maps(self) -> AsyncGoogleMaps:
        from .search import AsyncGoogleMaps
        return AsyncGoogleMaps(self._resource_client)

    @cached_property
    def google_trends(self) -> AsyncGoogleTrends:
        from .search import AsyncGoogleTrends
        return AsyncGoogleTrends(self._resource_client)

    @cached_property
    def google_shopping(self) -> AsyncGoogleShopping:
        from .search import AsyncGoogleShopping
        return AsyncGoogleShopping(self._resource_client)

    @cached_property
    def duckduckgo(self) -> AsyncDuckduckgo:
        from .search import AsyncDuckduckgo
        return AsyncDuckduckgo(self._resource_client)

    @cached_property
    def google_ads(self) -> AsyncGoogleAds:
        from .search import AsyncGoogleAds
        return AsyncGoogleAds(self._resource_client)

    @cached_property
    def keywords(self) -> AsyncKeywords:
        from .search import AsyncKeywords
        return AsyncKeywords(self._resource_client)

    @cached_property
    def linkedin_ads(self) -> AsyncLinkedinAds:
        from .search import AsyncLinkedinAds
        return AsyncLinkedinAds(self._resource_client)

    @cached_property
    def meta_ads(self) -> AsyncMetaAds:
        from .search import AsyncMetaAds
        return AsyncMetaAds(self._resource_client)

    @cached_property
    def naver(self) -> AsyncNaver:
        from .search import AsyncNaver
        return AsyncNaver(self._resource_client)

    @cached_property
    def similarweb(self) -> AsyncSimilarweb:
        from .search import AsyncSimilarweb
        return AsyncSimilarweb(self._resource_client)

    @cached_property
    def yahoo(self) -> AsyncYahoo:
        from .search import AsyncYahoo
        return AsyncYahoo(self._resource_client)

    @cached_property
    def amazon(self) -> AsyncAmazon:
        from .ecommerce import AsyncAmazon
        return AsyncAmazon(self._resource_client)

    @cached_property
    def walmart(self) -> AsyncWalmart:
        from .ecommerce import AsyncWalmart
        return AsyncWalmart(self._resource_client)

    @cached_property
    def shopify(self) -> AsyncShopify:
        from .ecommerce import AsyncShopify
        return AsyncShopify(self._resource_client)

    @cached_property
    def google_play(self) -> AsyncGooglePlay:
        from .ecommerce import AsyncGooglePlay
        return AsyncGooglePlay(self._resource_client)

    @cached_property
    def app_store(self) -> AsyncAppStore:
        from .ecommerce import AsyncAppStore
        return AsyncAppStore(self._resource_client)

    @cached_property
    def alibaba1688(self) -> AsyncAlibaba1688:
        from .ecommerce import AsyncAlibaba1688
        return AsyncAlibaba1688(self._resource_client)

    @cached_property
    def autoscout24(self) -> AsyncAutoscout24:
        from .ecommerce import AsyncAutoscout24
        return AsyncAutoscout24(self._resource_client)

    @cached_property
    def autotrader(self) -> AsyncAutotrader:
        from .ecommerce import AsyncAutotrader
        return AsyncAutotrader(self._resource_client)

    @cached_property
    def cargurus(self) -> AsyncCargurus:
        from .ecommerce import AsyncCargurus
        return AsyncCargurus(self._resource_client)

    @cached_property
    def craigslist(self) -> AsyncCraigslist:
        from .ecommerce import AsyncCraigslist
        return AsyncCraigslist(self._resource_client)

    @cached_property
    def ebay(self) -> AsyncEbay:
        from .ecommerce import AsyncEbay
        return AsyncEbay(self._resource_client)

    @cached_property
    def etsy(self) -> AsyncEtsy:
        from .ecommerce import AsyncEtsy
        return AsyncEtsy(self._resource_client)

    @cached_property
    def homedepot(self) -> AsyncHomedepot:
        from .ecommerce import AsyncHomedepot
        return AsyncHomedepot(self._resource_client)

    @cached_property
    def idealo(self) -> AsyncIdealo:
        from .ecommerce import AsyncIdealo
        return AsyncIdealo(self._resource_client)

    @cached_property
    def karrot(self) -> AsyncKarrot:
        from .ecommerce import AsyncKarrot
        return AsyncKarrot(self._resource_client)

    @cached_property
    def kickstarter(self) -> AsyncKickstarter:
        from .ecommerce import AsyncKickstarter
        return AsyncKickstarter(self._resource_client)

    @cached_property
    def kijiji(self) -> AsyncKijiji:
        from .ecommerce import AsyncKijiji
        return AsyncKijiji(self._resource_client)

    @cached_property
    def kleinanzeigen(self) -> AsyncKleinanzeigen:
        from .ecommerce import AsyncKleinanzeigen
        return AsyncKleinanzeigen(self._resource_client)

    @cached_property
    def open_food_facts(self) -> AsyncOpenFoodFacts:
        from .ecommerce import AsyncOpenFoodFacts
        return AsyncOpenFoodFacts(self._resource_client)

    @cached_property
    def pricecharting(self) -> AsyncPricecharting:
        from .ecommerce import AsyncPricecharting
        return AsyncPricecharting(self._resource_client)

    @cached_property
    def recalls(self) -> AsyncRecalls:
        from .ecommerce import AsyncRecalls
        return AsyncRecalls(self._resource_client)

    @cached_property
    def resy(self) -> AsyncResy:
        from .ecommerce import AsyncResy
        return AsyncResy(self._resource_client)

    @cached_property
    def reverb(self) -> AsyncReverb:
        from .ecommerce import AsyncReverb
        return AsyncReverb(self._resource_client)

    @cached_property
    def subito(self) -> AsyncSubito:
        from .ecommerce import AsyncSubito
        return AsyncSubito(self._resource_client)

    @cached_property
    def target(self) -> AsyncTarget:
        from .ecommerce import AsyncTarget
        return AsyncTarget(self._resource_client)

    @cached_property
    def tcgplayer(self) -> AsyncTcgplayer:
        from .ecommerce import AsyncTcgplayer
        return AsyncTcgplayer(self._resource_client)

    @cached_property
    def ubereats(self) -> AsyncUbereats:
        from .ecommerce import AsyncUbereats
        return AsyncUbereats(self._resource_client)

    @cached_property
    def vinted(self) -> AsyncVinted:
        from .ecommerce import AsyncVinted
        return AsyncVinted(self._resource_client)

    @cached_property
    def zalando(self) -> AsyncZalando:
        from .ecommerce import AsyncZalando
        return AsyncZalando(self._resource_client)

    @cached_property
    def youtube(self) -> AsyncYoutube:
        from .social import AsyncYoutube
        return AsyncYoutube(self._resource_client)

    @cached_property
    def anilist(self) -> AsyncAnilist:
        from .social import AsyncAnilist
        return AsyncAnilist(self._resource_client)

    @cached_property
    def bilibili(self) -> AsyncBilibili:
        from .social import AsyncBilibili
        return AsyncBilibili(self._resource_client)

    @cached_property
    def bluesky(self) -> AsyncBluesky:
        from .social import AsyncBluesky
        return AsyncBluesky(self._resource_client)

    @cached_property
    def dribbble(self) -> AsyncDribbble:
        from .social import AsyncDribbble
        return AsyncDribbble(self._resource_client)

    @cached_property
    def facebook_pages(self) -> AsyncFacebookPages:
        from .social import AsyncFacebookPages
        return AsyncFacebookPages(self._resource_client)

    @cached_property
    def genius_music(self) -> AsyncGeniusMusic:
        from .social import AsyncGeniusMusic
        return AsyncGeniusMusic(self._resource_client)

    @cached_property
    def goodreads(self) -> AsyncGoodreads:
        from .social import AsyncGoodreads
        return AsyncGoodreads(self._resource_client)

    @cached_property
    def instagram(self) -> AsyncInstagram:
        from .social import AsyncInstagram
        return AsyncInstagram(self._resource_client)

    @cached_property
    def kick(self) -> AsyncKick:
        from .social import AsyncKick
        return AsyncKick(self._resource_client)

    @cached_property
    def letterboxd(self) -> AsyncLetterboxd:
        from .social import AsyncLetterboxd
        return AsyncLetterboxd(self._resource_client)

    @cached_property
    def linktree(self) -> AsyncLinktree:
        from .social import AsyncLinktree
        return AsyncLinktree(self._resource_client)

    @cached_property
    def pexels(self) -> AsyncPexels:
        from .social import AsyncPexels
        return AsyncPexels(self._resource_client)

    @cached_property
    def pinterest(self) -> AsyncPinterest:
        from .social import AsyncPinterest
        return AsyncPinterest(self._resource_client)

    @cached_property
    def podcasts(self) -> AsyncPodcasts:
        from .social import AsyncPodcasts
        return AsyncPodcasts(self._resource_client)

    @cached_property
    def snapchat(self) -> AsyncSnapchat:
        from .social import AsyncSnapchat
        return AsyncSnapchat(self._resource_client)

    @cached_property
    def soundcloud(self) -> AsyncSoundcloud:
        from .social import AsyncSoundcloud
        return AsyncSoundcloud(self._resource_client)

    @cached_property
    def spotify(self) -> AsyncSpotify:
        from .social import AsyncSpotify
        return AsyncSpotify(self._resource_client)

    @cached_property
    def steam(self) -> AsyncSteam:
        from .social import AsyncSteam
        return AsyncSteam(self._resource_client)

    @cached_property
    def substack(self) -> AsyncSubstack:
        from .social import AsyncSubstack
        return AsyncSubstack(self._resource_client)

    @cached_property
    def telegram(self) -> AsyncTelegram:
        from .social import AsyncTelegram
        return AsyncTelegram(self._resource_client)

    @cached_property
    def threads(self) -> AsyncThreads:
        from .social import AsyncThreads
        return AsyncThreads(self._resource_client)

    @cached_property
    def tiktok(self) -> AsyncTiktok:
        from .social import AsyncTiktok
        return AsyncTiktok(self._resource_client)

    @cached_property
    def truth_social(self) -> AsyncTruthSocial:
        from .social import AsyncTruthSocial
        return AsyncTruthSocial(self._resource_client)

    @cached_property
    def twitch(self) -> AsyncTwitch:
        from .social import AsyncTwitch
        return AsyncTwitch(self._resource_client)

    @cached_property
    def x(self) -> AsyncX:
        from .social import AsyncX
        return AsyncX(self._resource_client)

    @cached_property
    def zalo(self) -> AsyncZalo:
        from .social import AsyncZalo
        return AsyncZalo(self._resource_client)

    @cached_property
    def google_jobs(self) -> AsyncGoogleJobs:
        from .jobs import AsyncGoogleJobs
        return AsyncGoogleJobs(self._resource_client)

    @cached_property
    def linkedin(self) -> AsyncLinkedin:
        from .jobs import AsyncLinkedin
        return AsyncLinkedin(self._resource_client)

    @cached_property
    def indeed(self) -> AsyncIndeed:
        from .jobs import AsyncIndeed
        return AsyncIndeed(self._resource_client)

    @cached_property
    def careers(self) -> AsyncCareers:
        from .jobs import AsyncCareers
        return AsyncCareers(self._resource_client)

    @cached_property
    def arbeitnow(self) -> AsyncArbeitnow:
        from .jobs import AsyncArbeitnow
        return AsyncArbeitnow(self._resource_client)

    @cached_property
    def bayt(self) -> AsyncBayt:
        from .jobs import AsyncBayt
        return AsyncBayt(self._resource_client)

    @cached_property
    def dice(self) -> AsyncDice:
        from .jobs import AsyncDice
        return AsyncDice(self._resource_client)

    @cached_property
    def himalayas(self) -> AsyncHimalayas:
        from .jobs import AsyncHimalayas
        return AsyncHimalayas(self._resource_client)

    @cached_property
    def hiring_cafe(self) -> AsyncHiringCafe:
        from .jobs import AsyncHiringCafe
        return AsyncHiringCafe(self._resource_client)

    @cached_property
    def jobicy(self) -> AsyncJobicy:
        from .jobs import AsyncJobicy
        return AsyncJobicy(self._resource_client)

    @cached_property
    def naukri(self) -> AsyncNaukri:
        from .jobs import AsyncNaukri
        return AsyncNaukri(self._resource_client)

    @cached_property
    def naukrigulf(self) -> AsyncNaukrigulf:
        from .jobs import AsyncNaukrigulf
        return AsyncNaukrigulf(self._resource_client)

    @cached_property
    def reed(self) -> AsyncReed:
        from .jobs import AsyncReed
        return AsyncReed(self._resource_client)

    @cached_property
    def remoteok(self) -> AsyncRemoteok:
        from .jobs import AsyncRemoteok
        return AsyncRemoteok(self._resource_client)

    @cached_property
    def remotive(self) -> AsyncRemotive:
        from .jobs import AsyncRemotive
        return AsyncRemotive(self._resource_client)

    @cached_property
    def seek(self) -> AsyncSeek:
        from .jobs import AsyncSeek
        return AsyncSeek(self._resource_client)

    @cached_property
    def stepstone(self) -> AsyncStepstone:
        from .jobs import AsyncStepstone
        return AsyncStepstone(self._resource_client)

    @cached_property
    def upwork(self) -> AsyncUpwork:
        from .jobs import AsyncUpwork
        return AsyncUpwork(self._resource_client)

    @cached_property
    def welcome_to_the_jungle(self) -> AsyncWelcomeToTheJungle:
        from .jobs import AsyncWelcomeToTheJungle
        return AsyncWelcomeToTheJungle(self._resource_client)

    @cached_property
    def wellfound(self) -> AsyncWellfound:
        from .jobs import AsyncWellfound
        return AsyncWellfound(self._resource_client)

    @cached_property
    def xing(self) -> AsyncXing:
        from .jobs import AsyncXing
        return AsyncXing(self._resource_client)

    @cached_property
    def zillow(self) -> AsyncZillow:
        from .real_estate import AsyncZillow
        return AsyncZillow(self._resource_client)

    @cached_property
    def redfin(self) -> AsyncRedfin:
        from .real_estate import AsyncRedfin
        return AsyncRedfin(self._resource_client)

    @cached_property
    def realtor(self) -> AsyncRealtor:
        from .real_estate import AsyncRealtor
        return AsyncRealtor(self._resource_client)

    @cached_property
    def crexi(self) -> AsyncCrexi:
        from .real_estate import AsyncCrexi
        return AsyncCrexi(self._resource_client)

    @cached_property
    def streeteasy(self) -> AsyncStreeteasy:
        from .real_estate import AsyncStreeteasy
        return AsyncStreeteasy(self._resource_client)

    @cached_property
    def apartments(self) -> AsyncApartments:
        from .real_estate import AsyncApartments
        return AsyncApartments(self._resource_client)

    @cached_property
    def domain(self) -> AsyncDomain:
        from .real_estate import AsyncDomain
        return AsyncDomain(self._resource_client)

    @cached_property
    def fotocasa(self) -> AsyncFotocasa:
        from .real_estate import AsyncFotocasa
        return AsyncFotocasa(self._resource_client)

    @cached_property
    def onthemarket(self) -> AsyncOnthemarket:
        from .real_estate import AsyncOnthemarket
        return AsyncOnthemarket(self._resource_client)

    @cached_property
    def otodom(self) -> AsyncOtodom:
        from .real_estate import AsyncOtodom
        return AsyncOtodom(self._resource_client)

    @cached_property
    def properati(self) -> AsyncProperati:
        from .real_estate import AsyncProperati
        return AsyncProperati(self._resource_client)

    @cached_property
    def rightmove(self) -> AsyncRightmove:
        from .real_estate import AsyncRightmove
        return AsyncRightmove(self._resource_client)

    @cached_property
    def us_real_estate_agents(self) -> AsyncUsRealEstateAgents:
        from .real_estate import AsyncUsRealEstateAgents
        return AsyncUsRealEstateAgents(self._resource_client)

    @cached_property
    def zoopla(self) -> AsyncZoopla:
        from .real_estate import AsyncZoopla
        return AsyncZoopla(self._resource_client)

    @cached_property
    def draftkings(self) -> AsyncDraftkings:
        from .events import AsyncDraftkings
        return AsyncDraftkings(self._resource_client)

    @cached_property
    def espn(self) -> AsyncEspn:
        from .events import AsyncEspn
        return AsyncEspn(self._resource_client)

    @cached_property
    def events(self) -> AsyncEvents:
        from .events import AsyncEvents
        return AsyncEvents(self._resource_client)

    @cached_property
    def facebook_events(self) -> AsyncFacebookEvents:
        from .events import AsyncFacebookEvents
        return AsyncFacebookEvents(self._resource_client)

    @cached_property
    def meetup(self) -> AsyncMeetup:
        from .events import AsyncMeetup
        return AsyncMeetup(self._resource_client)

    @cached_property
    def odds(self) -> AsyncOdds:
        from .events import AsyncOdds
        return AsyncOdds(self._resource_client)

    @cached_property
    def transfermarkt(self) -> AsyncTransfermarkt:
        from .events import AsyncTransfermarkt
        return AsyncTransfermarkt(self._resource_client)

    @cached_property
    def banking(self) -> AsyncBanking:
        from .finance import AsyncBanking
        return AsyncBanking(self._resource_client)

    @cached_property
    def coingecko(self) -> AsyncCoingecko:
        from .finance import AsyncCoingecko
        return AsyncCoingecko(self._resource_client)

    @cached_property
    def coinpaprika(self) -> AsyncCoinpaprika:
        from .finance import AsyncCoinpaprika
        return AsyncCoinpaprika(self._resource_client)

    @cached_property
    def compliance(self) -> AsyncCompliance:
        from .finance import AsyncCompliance
        return AsyncCompliance(self._resource_client)

    @cached_property
    def crypto_perpetuals(self) -> AsyncCryptoPerpetuals:
        from .finance import AsyncCryptoPerpetuals
        return AsyncCryptoPerpetuals(self._resource_client)

    @cached_property
    def defillama(self) -> AsyncDefillama:
        from .finance import AsyncDefillama
        return AsyncDefillama(self._resource_client)

    @cached_property
    def dexscreener(self) -> AsyncDexscreener:
        from .finance import AsyncDexscreener
        return AsyncDexscreener(self._resource_client)

    @cached_property
    def earnings_calendar(self) -> AsyncEarningsCalendar:
        from .finance import AsyncEarningsCalendar
        return AsyncEarningsCalendar(self._resource_client)

    @cached_property
    def fdic(self) -> AsyncFdic:
        from .finance import AsyncFdic
        return AsyncFdic(self._resource_client)

    @cached_property
    def finance(self) -> AsyncFinance:
        from .finance import AsyncFinance
        return AsyncFinance(self._resource_client)

    @cached_property
    def finviz(self) -> AsyncFinviz:
        from .finance import AsyncFinviz
        return AsyncFinviz(self._resource_client)

    @cached_property
    def geckoterminal(self) -> AsyncGeckoterminal:
        from .finance import AsyncGeckoterminal
        return AsyncGeckoterminal(self._resource_client)

    @cached_property
    def sec_edgar(self) -> AsyncSecEdgar:
        from .finance import AsyncSecEdgar
        return AsyncSecEdgar(self._resource_client)

    @cached_property
    def tax(self) -> AsyncTax:
        from .finance import AsyncTax
        return AsyncTax(self._resource_client)

    @cached_property
    def us_treasury(self) -> AsyncUsTreasury:
        from .finance import AsyncUsTreasury
        return AsyncUsTreasury(self._resource_client)

    @cached_property
    def world_bank(self) -> AsyncWorldBank:
        from .finance import AsyncWorldBank
        return AsyncWorldBank(self._resource_client)

    @cached_property
    def yahoo_finance(self) -> AsyncYahooFinance:
        from .finance import AsyncYahooFinance
        return AsyncYahooFinance(self._resource_client)

    @cached_property
    def bbb(self) -> AsyncBbb:
        from .business import AsyncBbb
        return AsyncBbb(self._resource_client)

    @cached_property
    def brazil_cnpj(self) -> AsyncBrazilCnpj:
        from .business import AsyncBrazilCnpj
        return AsyncBrazilCnpj(self._resource_client)

    @cached_property
    def businesses_for_sale(self) -> AsyncBusinessesForSale:
        from .business import AsyncBusinessesForSale
        return AsyncBusinessesForSale(self._resource_client)

    @cached_property
    def california_bar(self) -> AsyncCaliforniaBar:
        from .business import AsyncCaliforniaBar
        return AsyncCaliforniaBar(self._resource_client)

    @cached_property
    def capterra(self) -> AsyncCapterra:
        from .business import AsyncCapterra
        return AsyncCapterra(self._resource_client)

    @cached_property
    def cfpb(self) -> AsyncCfpb:
        from .business import AsyncCfpb
        return AsyncCfpb(self._resource_client)

    @cached_property
    def clutch(self) -> AsyncClutch:
        from .business import AsyncClutch
        return AsyncClutch(self._resource_client)

    @cached_property
    def cms_hospitals(self) -> AsyncCmsHospitals:
        from .business import AsyncCmsHospitals
        return AsyncCmsHospitals(self._resource_client)

    @cached_property
    def code_violations(self) -> AsyncCodeViolations:
        from .business import AsyncCodeViolations
        return AsyncCodeViolations(self._resource_client)

    @cached_property
    def comexstat(self) -> AsyncComexstat:
        from .business import AsyncComexstat
        return AsyncComexstat(self._resource_client)

    @cached_property
    def companies_house(self) -> AsyncCompaniesHouse:
        from .business import AsyncCompaniesHouse
        return AsyncCompaniesHouse(self._resource_client)

    @cached_property
    def company_enrichment(self) -> AsyncCompanyEnrichment:
        from .business import AsyncCompanyEnrichment
        return AsyncCompanyEnrichment(self._resource_client)

    @cached_property
    def corporate(self) -> AsyncCorporate:
        from .business import AsyncCorporate
        return AsyncCorporate(self._resource_client)

    @cached_property
    def domains(self) -> AsyncDomains:
        from .business import AsyncDomains
        return AsyncDomains(self._resource_client)

    @cached_property
    def email_verifier(self) -> AsyncEmailVerifier:
        from .business import AsyncEmailVerifier
        return AsyncEmailVerifier(self._resource_client)

    @cached_property
    def epa_echo(self) -> AsyncEpaEcho:
        from .business import AsyncEpaEcho
        return AsyncEpaEcho(self._resource_client)

    @cached_property
    def estonia_companies(self) -> AsyncEstoniaCompanies:
        from .business import AsyncEstoniaCompanies
        return AsyncEstoniaCompanies(self._resource_client)

    @cached_property
    def eu_ted(self) -> AsyncEuTed:
        from .business import AsyncEuTed
        return AsyncEuTed(self._resource_client)

    @cached_property
    def facebook_marketplace(self) -> AsyncFacebookMarketplace:
        from .business import AsyncFacebookMarketplace
        return AsyncFacebookMarketplace(self._resource_client)

    @cached_property
    def federal_register(self) -> AsyncFederalRegister:
        from .business import AsyncFederalRegister
        return AsyncFederalRegister(self._resource_client)

    @cached_property
    def florida_bar(self) -> AsyncFloridaBar:
        from .business import AsyncFloridaBar
        return AsyncFloridaBar(self._resource_client)

    @cached_property
    def florida_sunbiz(self) -> AsyncFloridaSunbiz:
        from .business import AsyncFloridaSunbiz
        return AsyncFloridaSunbiz(self._resource_client)

    @cached_property
    def florida_ucc(self) -> AsyncFloridaUcc:
        from .business import AsyncFloridaUcc
        return AsyncFloridaUcc(self._resource_client)

    @cached_property
    def fmcsa_carriers(self) -> AsyncFmcsaCarriers:
        from .business import AsyncFmcsaCarriers
        return AsyncFmcsaCarriers(self._resource_client)

    @cached_property
    def france_companies(self) -> AsyncFranceCompanies:
        from .business import AsyncFranceCompanies
        return AsyncFranceCompanies(self._resource_client)

    @cached_property
    def france_rge(self) -> AsyncFranceRge:
        from .business import AsyncFranceRge
        return AsyncFranceRge(self._resource_client)

    @cached_property
    def g2(self) -> AsyncG2:
        from .business import AsyncG2
        return AsyncG2(self._resource_client)

    @cached_property
    def gleif_lei(self) -> AsyncGleifLei:
        from .business import AsyncGleifLei
        return AsyncGleifLei(self._resource_client)

    @cached_property
    def grants_gov(self) -> AsyncGrantsGov:
        from .business import AsyncGrantsGov
        return AsyncGrantsGov(self._resource_client)

    @cached_property
    def greece_gemi(self) -> AsyncGreeceGemi:
        from .business import AsyncGreeceGemi
        return AsyncGreeceGemi(self._resource_client)

    @cached_property
    def importyeti(self) -> AsyncImportyeti:
        from .business import AsyncImportyeti
        return AsyncImportyeti(self._resource_client)

    @cached_property
    def nhtsa(self) -> AsyncNhtsa:
        from .business import AsyncNhtsa
        return AsyncNhtsa(self._resource_client)

    @cached_property
    def northdata(self) -> AsyncNorthdata:
        from .business import AsyncNorthdata
        return AsyncNorthdata(self._resource_client)

    @cached_property
    def norway_brreg(self) -> AsyncNorwayBrreg:
        from .business import AsyncNorwayBrreg
        return AsyncNorwayBrreg(self._resource_client)

    @cached_property
    def npi(self) -> AsyncNpi:
        from .business import AsyncNpi
        return AsyncNpi(self._resource_client)

    @cached_property
    def openvc(self) -> AsyncOpenvc:
        from .business import AsyncOpenvc
        return AsyncOpenvc(self._resource_client)

    @cached_property
    def people(self) -> AsyncPeople:
        from .business import AsyncPeople
        return AsyncPeople(self._resource_client)

    @cached_property
    def portugal_companies(self) -> AsyncPortugalCompanies:
        from .business import AsyncPortugalCompanies
        return AsyncPortugalCompanies(self._resource_client)

    @cached_property
    def singapore_acra(self) -> AsyncSingaporeAcra:
        from .business import AsyncSingaporeAcra
        return AsyncSingaporeAcra(self._resource_client)

    @cached_property
    def switzerland_zefix(self) -> AsyncSwitzerlandZefix:
        from .business import AsyncSwitzerlandZefix
        return AsyncSwitzerlandZefix(self._resource_client)

    @cached_property
    def thomasnet(self) -> AsyncThomasnet:
        from .business import AsyncThomasnet
        return AsyncThomasnet(self._resource_client)

    @cached_property
    def trustpilot(self) -> AsyncTrustpilot:
        from .business import AsyncTrustpilot
        return AsyncTrustpilot(self._resource_client)

    @cached_property
    def uk_charities(self) -> AsyncUkCharities:
        from .business import AsyncUkCharities
        return AsyncUkCharities(self._resource_client)

    @cached_property
    def uk_contracts(self) -> AsyncUkContracts:
        from .business import AsyncUkContracts
        return AsyncUkContracts(self._resource_client)

    @cached_property
    def us_attorneys(self) -> AsyncUsAttorneys:
        from .business import AsyncUsAttorneys
        return AsyncUsAttorneys(self._resource_client)

    @cached_property
    def us_congress(self) -> AsyncUsCongress:
        from .business import AsyncUsCongress
        return AsyncUsCongress(self._resource_client)

    @cached_property
    def us_entities(self) -> AsyncUsEntities:
        from .business import AsyncUsEntities
        return AsyncUsEntities(self._resource_client)

    @cached_property
    def us_licenses(self) -> AsyncUsLicenses:
        from .business import AsyncUsLicenses
        return AsyncUsLicenses(self._resource_client)

    @cached_property
    def us_nonprofits(self) -> AsyncUsNonprofits:
        from .business import AsyncUsNonprofits
        return AsyncUsNonprofits(self._resource_client)

    @cached_property
    def us_permits(self) -> AsyncUsPermits:
        from .business import AsyncUsPermits
        return AsyncUsPermits(self._resource_client)

    @cached_property
    def usaspending(self) -> AsyncUsaspending:
        from .business import AsyncUsaspending
        return AsyncUsaspending(self._resource_client)

    @cached_property
    def website_contacts(self) -> AsyncWebsiteContacts:
        from .business import AsyncWebsiteContacts
        return AsyncWebsiteContacts(self._resource_client)

    @cached_property
    def ycombinator(self) -> AsyncYcombinator:
        from .business import AsyncYcombinator
        return AsyncYcombinator(self._resource_client)

    @cached_property
    def archive(self) -> AsyncArchive:
        from .developer import AsyncArchive
        return AsyncArchive(self._resource_client)

    @cached_property
    def arxiv(self) -> AsyncArxiv:
        from .developer import AsyncArxiv
        return AsyncArxiv(self._resource_client)

    @cached_property
    def clinicaltrials(self) -> AsyncClinicaltrials:
        from .developer import AsyncClinicaltrials
        return AsyncClinicaltrials(self._resource_client)

    @cached_property
    def crossref(self) -> AsyncCrossref:
        from .developer import AsyncCrossref
        return AsyncCrossref(self._resource_client)

    @cached_property
    def docker_hub(self) -> AsyncDockerHub:
        from .developer import AsyncDockerHub
        return AsyncDockerHub(self._resource_client)

    @cached_property
    def email(self) -> AsyncEmail:
        from .developer import AsyncEmail
        return AsyncEmail(self._resource_client)

    @cached_property
    def firefox_addons(self) -> AsyncFirefoxAddons:
        from .developer import AsyncFirefoxAddons
        return AsyncFirefoxAddons(self._resource_client)

    @cached_property
    def geo(self) -> AsyncGeo:
        from .developer import AsyncGeo
        return AsyncGeo(self._resource_client)

    @cached_property
    def github(self) -> AsyncGithub:
        from .developer import AsyncGithub
        return AsyncGithub(self._resource_client)

    @cached_property
    def hacker_news(self) -> AsyncHackerNews:
        from .developer import AsyncHackerNews
        return AsyncHackerNews(self._resource_client)

    @cached_property
    def huggingface(self) -> AsyncHuggingface:
        from .developer import AsyncHuggingface
        return AsyncHuggingface(self._resource_client)

    @cached_property
    def nominatim(self) -> AsyncNominatim:
        from .developer import AsyncNominatim
        return AsyncNominatim(self._resource_client)

    @cached_property
    def npm(self) -> AsyncNpm:
        from .developer import AsyncNpm
        return AsyncNpm(self._resource_client)

    @cached_property
    def nuget(self) -> AsyncNuget:
        from .developer import AsyncNuget
        return AsyncNuget(self._resource_client)

    @cached_property
    def nvd(self) -> AsyncNvd:
        from .developer import AsyncNvd
        return AsyncNvd(self._resource_client)

    @cached_property
    def nws(self) -> AsyncNws:
        from .developer import AsyncNws
        return AsyncNws(self._resource_client)

    @cached_property
    def openalex(self) -> AsyncOpenalex:
        from .developer import AsyncOpenalex
        return AsyncOpenalex(self._resource_client)

    @cached_property
    def orcid(self) -> AsyncOrcid:
        from .developer import AsyncOrcid
        return AsyncOrcid(self._resource_client)

    @cached_property
    def packagist(self) -> AsyncPackagist:
        from .developer import AsyncPackagist
        return AsyncPackagist(self._resource_client)

    @cached_property
    def pubmed(self) -> AsyncPubmed:
        from .developer import AsyncPubmed
        return AsyncPubmed(self._resource_client)

    @cached_property
    def reference(self) -> AsyncReference:
        from .developer import AsyncReference
        return AsyncReference(self._resource_client)

    @cached_property
    def stack_exchange(self) -> AsyncStackExchange:
        from .developer import AsyncStackExchange
        return AsyncStackExchange(self._resource_client)

    @cached_property
    def tech_stack(self) -> AsyncTechStack:
        from .developer import AsyncTechStack
        return AsyncTechStack(self._resource_client)

    @cached_property
    def telecom(self) -> AsyncTelecom:
        from .developer import AsyncTelecom
        return AsyncTelecom(self._resource_client)

    @cached_property
    def vscode_marketplace(self) -> AsyncVscodeMarketplace:
        from .developer import AsyncVscodeMarketplace
        return AsyncVscodeMarketplace(self._resource_client)

    @cached_property
    def weather(self) -> AsyncWeather:
        from .developer import AsyncWeather
        return AsyncWeather(self._resource_client)

    @cached_property
    def wikipedia(self) -> AsyncWikipedia:
        from .developer import AsyncWikipedia
        return AsyncWikipedia(self._resource_client)

    @cached_property
    def wordpress(self) -> AsyncWordpress:
        from .developer import AsyncWordpress
        return AsyncWordpress(self._resource_client)

    @cached_property
    def datasets(self) -> AsyncDatasets:
        from .data import AsyncDatasets
        return AsyncDatasets(self._resource_client)

    @cached_property
    def async_jobs(self) -> AsyncAsyncJobs:
        from .data import AsyncAsyncJobs
        return AsyncAsyncJobs(self._resource_client)

    @cached_property
    def markets(self) -> AsyncMarkets:
        from .data import AsyncMarkets
        return AsyncMarkets(self._resource_client)

    @cached_property
    def account(self) -> AsyncAccount:
        from .data import AsyncAccount
        return AsyncAccount(self._resource_client)

    @cached_property
    def stored_rates(self) -> AsyncStoredRates:
        from .data import AsyncStoredRates
        return AsyncStoredRates(self._resource_client)
