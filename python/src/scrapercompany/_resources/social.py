"""Social media, video, music and creators resource classes.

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


class Youtube:
    """YouTube: https://scrapercompany.com/youtube-api"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        type: Optional[Union[Literal["channel", "movie", "playlist", "shorts", "video"], str]] = None,
        upload_date: Optional[Union[Literal["hour", "month", "today", "week", "year"], str]] = None,
        duration: Optional[Union[Literal["long", "medium", "short"], str]] = None,
        features: Optional[List[Union[Literal["hd", "subtitles", "creative_commons", "3d", "live", "purchased", "4k", "360", "location", "hdr", "vr180"], str]]] = None,
        sort: Optional[Union[Literal["popularity", "relevance"], str]] = None,
        sp: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube search: videos, Shorts, channels, playlists.

        One page (~20 rows) of YouTube search results, split by kind.

        `videos` carry the id, title, channel (id, handle, verified badge),
        exact `views` when YouTube prints them exactly (`views_text` always,
        verbatim), the relative `published_time` verbatim, `length` and
        `length_seconds`, the description snippet and YouTube's badges ("4K",
        "CC", "LIVE", "New") verbatim; live rows carry `watching`. `shorts`,
        `channels` and `playlists` (incl. courses) come in their own arrays.
        Anything else on the page — ads, shelves, promos — is counted in
        `skipped_items` by kind, never mixed in. Filters are encoded
        as YouTube's own `sp`; `next_page_token` pages on (send it with `q`
        only). An empty page is not charged.

        Credits: 2 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-search

        Args:
            q: Search query, as typed in YouTube's box.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            type: Result type filter (YouTube's Type menu). Omit for the mixed page.
            upload_date: Upload date filter. `today`/`week`/`month`/`year` are YouTube's menu values; `hour` is
                no longer in the menu but was verified to filter.
            duration: Length filter, YouTube's buckets: `short` under 3 minutes, `medium` 3-20 minutes, `long`
                over 20 minutes.
            features: Feature filters (YouTube's Features menu), combined with AND. `subtitles` keeps videos
                with creator captions.
            sort: YouTube's Prioritize menu: `relevance` (the default) or `popularity` (most viewed
                first). Upload-date and rating sorts are no longer honoured by YouTube and are refused.
            sp: Raw `sp=` value copied from a YouTube search URL, instead of
                `type`/`upload_date`/`duration`/`features`/`sort`.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "type": type,
            "upload_date": upload_date,
            "duration": duration,
            "features": features,
            "sort": sort,
            "sp": sp,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/search", json=_drop_none(body))

    def video(
        self,
        *,
        video_id: str,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One YouTube video's metadata, counts and chapters.

        One video's metadata, counts and chapters.

        Exact `views`, `length_seconds` and `likes` (falling back to the like
        button's own text when YouTube hides the exact count);
        `published_date`/`upload_date`
        are YouTube's ISO timestamps; `date_text` and `relative_date_text` the
        watch page's own wording. The full description, keywords, category,
        hashtags, live flags (`is_live`, `live_broadcast`), `is_family_safe`,
        thumbnails and chapters (`source` says whether the creator or YouTube
        made them) complete it. Accepts an id or any video URL. A removed,
        private or never-existing video is a 404; an age-gated video answers
        its metadata with `age_restricted: true`.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-video

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/video", json=_drop_none(body))

    def transcript(
        self,
        *,
        video_id: str,
        lang: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube video's transcript as timed segments.

        One caption track as `segments` (`start_s`, `duration_s`, `text`)
        plus the joined `text`, and `available_languages` (code, name, `kind`
        `manual` or `asr` for auto-generated, `translatable`).

        `lang` picks the
        track (creator captions over auto-generated; omit for English, else
        YouTube's default). Entities are decoded, line breaks become spaces,
        empty cues are dropped. A video without captions, or without a track in
        `lang`, is a 404 (not charged); an age-gated video is a 404 that says
        so. Machine translation (`tlang`) is not offered: YouTube answered it
        with HTTP 429 on every measured attempt.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-transcript

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            lang: Caption language code (`en`, `pt-BR`). Creator captions win over auto-generated ones;
                `en` also matches `en-GB`. Omit for English when the video has it, else YouTube's
                default track. A language the video has no track in is a 404 that lists the ones it has.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "lang": lang,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/transcript", json=_drop_none(body))

    def comments(
        self,
        *,
        video_id: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "top"], str]] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a YouTube video's comments or replies.

        One page (~20 threads) of a video's comments.

        Each comment carries its id, text, the relative `published_time`
        verbatim (with "(edited)"), the author (name, channel id, handle,
        avatar, verified), `likes` and `reply_count` as exact integers when
        YouTube prints them exactly ("14K" stays in `likes_text` only),
        `is_pinned` with YouTube's `pinned_text`, `is_hearted` (creator heart)
        and `author_is_creator`. `replies_page_token` reads a thread's replies
        through this same route. `total_comments_text` is the header's count.
        Comments turned off answer `comments_disabled: true` with YouTube's
        message and no comments (not charged). A live stream has live chat
        instead of comments and answers the same way, with a message saying
        so (not charged).

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-comments

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`). Required unless `page_token` is given.
            sort: YouTube's Sort-by menu: `top` (YouTube's featured order) or `newest` (one extra upstream
                call on the first page). A `page_token` keeps the sort it was issued with. (default
                'top')
            page_token: `next_page_token` from a previous answer, or a comment's `replies_page_token` to read
                its replies. It carries the video and the sort.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "sort": sort,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/comments", json=_drop_none(body))

    def playlist(
        self,
        *,
        playlist: Optional[str] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube playlist's header and videos.

        One playlist's header plus its videos, one page per call.

        Pass a playlist id or URL, or `page_token` for the next page (then
        `playlist` is null in the answer). Order is the playlist's own order.
        A private or deleted playlist is a 404. An empty page is not charged.

        Credits: 2 per page (an empty page, a private or deleted playlist and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-playlist

        Args:
            playlist: A playlist id or any playlist URL (`playlist?list=…`). Required unless `page_token` is
                given.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "playlist": playlist,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/playlist", json=_drop_none(body))

    def trending(
        self,
        *,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        page_token: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube trending videos for one country.

        YouTube Charts trending music videos for `gl`, in chart order.

        YouTube retired the general Trending feed; Charts is its replacement and the answer
        names it in `chart`. Position is the chart rank. An empty page is not charged.

        Credits: 2 per chart page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-trending

        Args:
            gl: Content country (`gl`), two letters. (default 'US')
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
        """
        body = {
            "gl": gl,
            "hl": hl,
            "page_token": page_token,
        }
        return self._client.request("POST", "/v1/youtube/trending", json=_drop_none(body))

    def channels(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube channels matching a keyword.

        Channels matching `q` (YouTube search with the channel type).

        Returns the search shape with `channels` filled. An empty page is not charged. Use `POST
        /v1/youtube/channel` for one channel's videos. A `page_token` already carries the
        channel filter, so later pages send it alone (YouTube refuses filters next to a
        continuation).

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-channels

        Args:
            q: Search query, as typed in YouTube's box.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/channels", json=_drop_none(body))

    def channel(
        self,
        *,
        channel: Optional[str] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube channel's metadata and latest videos.

        A channel's header and metadata plus its Videos tab, newest first, one ~30-video page
        per call.

        Pass an `@handle`, a channel URL or a `UC…` id. `channel` carries the
        title, handle, `subscribers_text` and
        `video_count_text` verbatim ("27.9M subscribers", "5.8K videos"), the
        full description, keywords, RSS URL, avatar, banner and the header's
        first link (`more_links_text` says how many more YouTube folds away).
        `videos` rows carry views and the relative age verbatim as YouTube
        prints them on the grid ("47K views", "16 hours ago"); a channel with
        no Videos tab answers its metadata with no videos. With `page_token`
        the answer is the next page of `videos` only (an empty page is not
        charged). An unknown handle or id is a 404.

        Credits: 2 (an empty answer, an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-channel

        Args:
            channel: `@handle`, a `UC…` channel id (`channels[].channel_id` or `video.channel.id` from the
                other YouTube routes) or a channel URL (`/@name`, `/channel/UC…`, `/c/…`, `/user/…`).
                Required unless `page_token` is given.
            page_token: `next_page_token` from a previous answer: the next page of videos only (`channel` is
                then null).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "channel": channel,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return self._client.request("POST", "/v1/youtube/channel", json=_drop_none(body))


class Anilist:
    """AniList: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: Optional[str] = None,
        media_type: Optional[Union[Literal["ANIME", "MANGA"], str]] = None,
        genre: Optional[str] = None,
        year: Optional[int] = None,
        sort: Optional[Union[Literal["POPULARITY_DESC", "SCORE_DESC", "TRENDING_DESC", "START_DATE_DESC", "FAVOURITES_DESC"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search AniList anime and manga by keyword, genre, year, and sort.

        Search AniList anime and manga titles with scores, popularity, episodes/chapters,
        genres, and cover art.

        Credits: 2 per page of up to 50 titles (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/anilist-search

        Args:
            query: Optional anime or manga title keyword (e.g. 'Attack on Titan').
            media_type: Media type: ANIME or MANGA. (default 'ANIME')
            genre: Optional genre filter (e.g. 'Action', 'Sci-Fi', 'Fantasy').
            year: Optional release season year.
            sort: Sort order. (default 'POPULARITY_DESC')
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Items per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "media_type": media_type,
            "genre": genre,
            "year": year,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/anilist/search", json=_drop_none(body))

    def media(
        self,
        *,
        media_id: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read complete AniList anime or manga details by numeric ID.

        Fetch full AniList title metadata including studios, MAL ID, trailer, banner, genres,
        and synopsis.

        Credits: 2 (an unknown title and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/anilist-media

        Args:
            media_id: Numeric AniList media ID (e.g. 16498). (1..)
        """
        body = {
            "media_id": media_id,
        }
        return self._client.request("POST", "/v1/anilist/media", json=_drop_none(body))


class Bilibili:
    """Bilibili: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        order: Optional[Union[Literal["totalrank", "click", "pubdate", "dm", "stow"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Bilibili videos by keyword.

        Search Bilibili videos with sort options (totalrank, click, pubdate, dm, stow).

        Credits: 2 per page of 20 videos (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-search

        Args:
            query: Search keyword.
            order: Sort order: relevance, views (click), newest (pubdate), danmaku (dm), or favorites
                (stow). (default 'totalrank')
            page: Result page (1-based, 20 videos per page). (default 1, 1..50)
        """
        body = {
            "query": query,
            "order": order,
            "page": page,
        }
        return self._client.request("POST", "/v1/bilibili/search", json=_drop_none(body))

    def popular(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List trending and popular Bilibili videos.

        Fetch paginated trending/popular Bilibili videos with views, danmaku, likes, coins, and
        creator info.

        Credits: 2 per page of up to 50 videos (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-popular

        Args:
            page: Result page (1-based). (default 1, 1..50)
            page_size: Videos per page (1-50). (default 20, 1..50)
        """
        body = {
            "page": page,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/bilibili/popular", json=_drop_none(body))

    def video(
        self,
        *,
        video: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full metadata and stats for one Bilibili video.

        Fetch full Bilibili video metadata by BV ID, av ID, or video URL.

        Credits: 2 (an unknown video and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-video

        Args:
            video: Bilibili BV ID (e.g. 'BV1BR1uzxE2C'), av ID, or video URL.
        """
        body = {
            "video": video,
        }
        return self._client.request("POST", "/v1/bilibili/video", json=_drop_none(body))

    def comments(
        self,
        *,
        video: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal[0, 1, 2], int]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read paginated comments on a Bilibili video.

        Fetch paginated comments on a Bilibili video by BV ID, aid, or video URL.

        Credits: 2 per page of up to 40 comments (an empty page, an unknown video and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-comments

        Args:
            video: Bilibili BV ID, aid, or video URL.
            page: Comment page (1-based). (default 1, 1..100)
            page_size: Comments per page (1-40). (default 20, 1..40)
            sort: Comment sort: 2 (hot/top), 1 (likes), 0 (newest). (default 2)
        """
        body = {
            "video": video,
            "page": page,
            "page_size": page_size,
            "sort": sort,
        }
        return self._client.request("POST", "/v1/bilibili/comments", json=_drop_none(body))

    def user(
        self,
        *,
        user: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Bilibili creator profile card.

        Fetch a Bilibili creator profile card by numeric mid or space.bilibili.com URL.

        Credits: 2 (an unknown creator and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-user

        Args:
            user: Numeric Bilibili mid or space.bilibili.com URL.
        """
        body = {
            "user": user,
        }
        return self._client.request("POST", "/v1/bilibili/user", json=_drop_none(body))


class Bluesky:
    """Bluesky: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def users(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Bluesky accounts and creators by keyword.

        Search Bluesky handles, display names, and bios with cursor pagination.

        Credits: 2 per page of up to 100 accounts (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-users

        Args:
            query: Search term for Bluesky handles, display names, or bios.
            limit: Accounts per page (1-100). (default 25, 1..100)
            cursor: Pagination cursor from the previous response.
        """
        body = {
            "query": query,
            "limit": limit,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/bluesky/users", json=_drop_none(body))

    def profile(
        self,
        *,
        actor: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Bluesky user profile by handle, DID, or URL.

        Fetch a Bluesky profile: DID, handle, display name, bio, follower/following/post counts,
        and media.

        Credits: 2 (an unknown account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-profile

        Args:
            actor: Bluesky handle (e.g. 'bsky.app'), DID, or bsky.app profile URL.
        """
        body = {
            "actor": actor,
        }
        return self._client.request("POST", "/v1/bluesky/profile", json=_drop_none(body))

    def posts(
        self,
        *,
        actor: str,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        feed_filter: Optional[Union[Literal["posts_with_replies", "posts_no_replies", "posts_with_media", "posts_and_author_threads"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read posts from a Bluesky account feed.

        Fetch cursor-paginated posts from a Bluesky account with likes, reposts, replies,
        quotes, and embeds.

        Credits: 2 per page of up to 100 posts (an empty page, an unknown account and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-posts

        Args:
            actor: Bluesky handle, DID, or bsky.app profile URL.
            limit: Posts per page (1-100). (default 25, 1..100)
            cursor: Pagination cursor from the previous response.
            feed_filter: Feed filter mode. (default 'posts_with_replies')
        """
        body = {
            "actor": actor,
            "limit": limit,
            "cursor": cursor,
            "feed_filter": feed_filter,
        }
        return self._client.request("POST", "/v1/bluesky/posts", json=_drop_none(body))

    def thread(
        self,
        *,
        post: str,
        depth: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Bluesky post and its nested replies.

        Fetch a Bluesky post and flattened reply tree from a bsky.app post URL or at:// URI.

        Credits: 2 per thread (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-thread

        Args:
            post: Bluesky post URL (bsky.app/profile/<handle>/post/<id>) or at:// URI.
            depth: Maximum reply tree depth to fetch (0-20). (default 6, 0..20)
        """
        body = {
            "post": post,
            "depth": depth,
        }
        return self._client.request("POST", "/v1/bluesky/thread", json=_drop_none(body))


class Dribbble:
    """Dribbble: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def designers(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Dribbble designers and agencies.

        Search Dribbble's public designer and agency directory with rates, skills, ratings, and
        portfolio links.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dribbble-designers

        Args:
            query: Skill, keyword, or specialty (e.g. 'saas', 'branding', 'webflow').
            location: Optional city or country filter.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
        }
        return self._client.request("POST", "/v1/dribbble/designers", json=_drop_none(body))

    def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Dribbble designer profile and shots.

        Fetch a Dribbble designer or studio profile and their published portfolio shots.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dribbble-profile

        Args:
            username: Dribbble username (e.g. 'ramotion') or profile URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/dribbble/profile", json=_drop_none(body))


class FacebookPages:
    """Facebook Pages: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def page(
        self,
        *,
        page: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch public Facebook Page profile, followers and category.

        Fetch public Facebook Page profile metadata (followers, talking about, category, bio,
        avatar).

        Credits: 2 per page (an unknown or unavailable page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-page

        Args:
            page: Facebook Page handle (e.g. 'openai', 'nasa') or full https://www.facebook.com/... URL.
        """
        body = {
            "page": page,
        }
        return self._client.request("POST", "/v1/facebook/page", json=_drop_none(body))

    def posts(
        self,
        *,
        page: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch recent public posts from a Facebook Page.

        Fetch recent public posts (text, timestamp, reactions, permalink) and metadata from a
        Facebook Page.

        Credits: 2 per call. Facebook shows visitors who are not logged in only the page's
        latest post, so this usually returns one post (free when neither the page nor a post is
        found, and when the request fails)

        Reference: https://scrapercompany.com/docs/reference/facebook-page-posts

        Args:
            page: Facebook Page handle (e.g. 'openai') or full https://www.facebook.com/... URL.
            limit: Maximum recent public posts to return (1-50). Facebook shows visitors who are not logged
                in only the latest post, so this usually returns one. (default 20, 1..50)
        """
        body = {
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/facebook/page_posts", json=_drop_none(body))


class GeniusMusic:
    """Genius Music: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        section: Optional[Union[Literal["song", "artist", "album", "lyric", "all"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Genius songs, artists and albums, or songs by a lyric phrase.

        Search the Genius catalog by keyword for songs, artists or albums, or for songs whose
        lyrics match a phrase. Lyrics are not returned.

        Credits: 2 per call of up to 30 results (no results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/genius-search

        Args:
            query: Song title, artist name, or lyric phrase.
            section: Result section filter. (default 'song')
            limit: Maximum hits to return (1-30). (default 10, 1..30)
        """
        body = {
            "query": query,
            "section": section,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/genius/search", json=_drop_none(body))

    def song(
        self,
        *,
        song_id: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Genius song metadata, producers, writers, and media links.

        Fetch Genius song details: album, producers, writers, featured artists, pageviews, and
        streaming links.

        Credits: 2 (an unknown song and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/genius-song

        Args:
            song_id: Numeric Genius song ID (e.g. 10359264). (1..)
        """
        body = {
            "song_id": song_id,
        }
        return self._client.request("POST", "/v1/genius/song", json=_drop_none(body))

    def artist(
        self,
        *,
        artist_id: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Genius artist profile, socials, verification, and bio.

        Fetch Genius artist metadata, alternate names, followers, social handles, and bio by
        artist ID.

        Credits: 2 (an unknown artist and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/genius-artist

        Args:
            artist_id: Numeric Genius artist ID (e.g. 1421). (1..)
        """
        body = {
            "artist_id": artist_id,
        }
        return self._client.request("POST", "/v1/genius/artist", json=_drop_none(body))


class Goodreads:
    """Goodreads: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Goodreads books by title, author or ISBN.

        Search Goodreads books returning book IDs, authors, average ratings, rating counts and
        covers.

        Credits: 2 per page of up to 20 books (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/goodreads-search

        Args:
            query: Book title, author name or ISBN (e.g. 'dune', 'Frank Herbert', '9780593099322').
            page: 1-based search page (1-20). (default 1, 1..20)
            limit: Books per page (1-40). (default 20, 1..40)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/goodreads/search", json=_drop_none(body))

    def book(
        self,
        *,
        book_id_or_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full Goodreads book details, ISBN, genres and ratings.

        Fetch full Goodreads book metadata: ISBN, page count, format, language, genres, awards
        and description.

        Credits: 2 (an unknown book and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/goodreads-book

        Args:
            book_id_or_url: Numeric Goodreads book ID (e.g. '44767458') or full
                https://www.goodreads.com/book/show/... URL.
        """
        body = {
            "book_id_or_url": book_id_or_url,
        }
        return self._client.request("POST", "/v1/goodreads/book", json=_drop_none(body))


class Instagram:
    """Instagram: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public Instagram profile.

        One public Instagram profile: full name, biography, exact follower/following counts,
        post count, verification, avatar.

        A private account that exists answers with `private: true`. A missing account is a 404.
        Can take several seconds.

        Credits: 3 (an unknown account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-profile

        Args:
            username: An Instagram username (`@nasa`), username or profile URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/instagram/profile", json=_drop_none(body))

    def posts(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One grid page of an Instagram profile's posts.

        The profile's post grid (~12 posts): code, caption, image, media type and post link. An
        empty grid is not charged.

        Credits: 3 per page (a private or empty profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-posts

        Args:
            username: An Instagram username or profile URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/instagram/posts", json=_drop_none(body))

    def hashtag(
        self,
        *,
        tag: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Popular Instagram media for one hashtag.

        Popular media for one hashtag. An empty page is not charged.

        Credits: 3 per page (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-hashtag

        Args:
            tag: A hashtag (`space` or `#space`) or tag URL.
            limit: Optional cap on posts returned from this page (1-50).
        """
        body = {
            "tag": tag,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/instagram/hashtag", json=_drop_none(body))

    def location(
        self,
        *,
        location: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Instagram media filed under one location.

        Media filed under one location id. No coordinates are returned. An empty page is not
        charged.

        Credits: 3 per page (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-location

        Args:
            location: A numeric location id or location URL.
        """
        body = {
            "location": location,
        }
        return self._client.request("POST", "/v1/instagram/location", json=_drop_none(body))

    def comments(
        self,
        *,
        post: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Comments on one Instagram post.

        One page of comments on a public post: text, author, likes and reply counts. An empty
        page is not charged.

        Credits: 3 per page (a post without comments and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-comments

        Args:
            post: A post shortcode or post URL.
        """
        body = {
            "post": post,
        }
        return self._client.request("POST", "/v1/instagram/comments", json=_drop_none(body))

    def post(
        self,
        *,
        post: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Instagram post or reel.

        One public post or reel by shortcode or link: caption, type (photo, carousel, video,
        reel), posting time, like and comment counts, video views and duration, every image or
        video in a carousel, the owner (username, verified, followers), the tagged location and
        a reel's music. A missing or private post is a 404 and is not charged.

        Credits: 2 (a missing or private post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-post

        Args:
            post: A post or reel shortcode, or its link (instagram.com/p/<code>/, /reel/<code>/).
        """
        body = {
            "post": post,
        }
        return self._client.request("POST", "/v1/instagram/post", json=_drop_none(body))


class Kick:
    """Kick.com: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def channel(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Kick.com creator channel profile and live status.

        Fetch Kick.com channel followers, verification, bio, social handles, and current
        livestream status.

        Credits: 2 (an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kick-channel

        Args:
            slug: Kick.com channel slug (e.g. 'xqc') or full kick.com URL.
        """
        body = {
            "slug": slug,
        }
        return self._client.request("POST", "/v1/kick/channel", json=_drop_none(body))

    def clips(
        self,
        *,
        slug: str,
        sort: Optional[Union[Literal["view", "date"], str]] = None,
        time_range: Optional[Union[Literal["day", "week", "month", "all"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read top or recent clips for a Kick.com channel.

        Fetch top or recent clips for a Kick.com channel sorted by views or date.

        Credits: 2 per call of up to 50 clips (no clips, an unknown channel and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/kick-clips

        Args:
            slug: Kick.com channel slug (e.g. 'xqc') or full kick.com URL.
            sort: Sort clips by views or date. (default 'view')
            time_range: Time window for top clips. (default 'all')
            limit: Maximum clips to return (1-50). (default 20, 1..50)
        """
        body = {
            "slug": slug,
            "sort": sort,
            "time_range": time_range,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/kick/clips", json=_drop_none(body))

    def livestreams(
        self,
        *,
        language: Optional[str] = None,
        category: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top live Kick.com streams sorted by live viewer count.

        Browse active Kick.com livestreams by language and optional category sorted by live
        viewer count.

        Credits: 2 per page of up to 50 livestreams (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kick-livestreams

        Args:
            language: 2-letter ISO language code (e.g. 'en', 'es', 'fr'). (default 'en')
            category: Optional Kick category slug filter (e.g. 'just-chatting').
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Livestreams per page (1-50). (default 20, 1..50)
        """
        body = {
            "language": language,
            "category": category,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/kick/livestreams", json=_drop_none(body))


class Letterboxd:
    """Letterboxd: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Letterboxd films by title keyword.

        Search Letterboxd movies by title keyword with release years, directors, slugs, and
        URLs.

        Credits: 2 per page of up to 50 films (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/letterboxd-search

        Args:
            query: Movie title keyword to search.
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Films per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/letterboxd/search", json=_drop_none(body))

    def film(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Letterboxd film metadata, ratings, cast, and IMDb/TMDB links.

        Fetch complete Letterboxd movie profile: rating, rating/review counts, runtime, genres,
        directors, cast, studios, and synopsis.

        Credits: 2 (an unknown film and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/letterboxd-film

        Args:
            slug: Letterboxd film slug (e.g. 'dune-part-two') or full letterboxd.com/film/... URL.
        """
        body = {
            "slug": slug,
        }
        return self._client.request("POST", "/v1/letterboxd/film", json=_drop_none(body))


class Linktree:
    """Linktree: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Linktree creator profile, links, socials, and emails.

        Extract all published links, social accounts, bio, verification badge, and emails from a
        public linktr.ee profile.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linktree-profile

        Args:
            username: Linktree handle (e.g. 'mrbeast', '@mrbeast') or full https://linktr.ee/<handle> URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/linktree/profile", json=_drop_none(body))


class Pexels:
    """Pexels: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def photos(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        orientation: Optional[Union[Literal["landscape", "portrait", "square"], str]] = None,
        size: Optional[Union[Literal["large", "medium", "small"], str]] = None,
        color: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Pexels free stock photos.

        Search Pexels stock photos with orientation, size, and hex color filters.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pexels-photos

        Args:
            query: Photo search query.
            page: Result page (1-based). (default 1, 1..100)
            orientation: Optional photo orientation.
            size: Optional minimum resolution tier.
            color: Optional color name or hex code (e.g. 'blue' or '0044ff').
        """
        body = {
            "query": query,
            "page": page,
            "orientation": orientation,
            "size": size,
            "color": color,
        }
        return self._client.request("POST", "/v1/pexels/photos", json=_drop_none(body))

    def videos(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        orientation: Optional[Union[Literal["landscape", "portrait", "square"], str]] = None,
        size: Optional[Union[Literal["large", "medium", "small"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Pexels free stock videos.

        Search Pexels stock videos with MP4 stream URLs, thumbnails, duration, FPS, and
        photographer metadata.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pexels-videos

        Args:
            query: Video search query.
            page: Result page (1-based). (default 1, 1..100)
            orientation: Optional video orientation.
            size: Optional resolution tier.
        """
        body = {
            "query": query,
            "page": page,
            "orientation": orientation,
            "size": size,
        }
        return self._client.request("POST", "/v1/pexels/videos", json=_drop_none(body))


class Pinterest:
    """Pinterest: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        bookmark: Optional[str] = None,
        page_size: Optional[int] = None,
        include_promoted: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Pinterest pins by keyword with cursor pagination.

        Search Pinterest pins by keyword, returning images, domains, outbound links, pinner,
        board, and next bookmark.

        Credits: 2 per page of up to 50 pins (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-search

        Args:
            query: Search keyword or phrase.
            bookmark: Cursor bookmark from the previous page.
            page_size: Pins per page (1-50). (default 25, 1..50)
            include_promoted: Include promoted/sponsored pins when true. (default false)
        """
        body = {
            "query": query,
            "bookmark": bookmark,
            "page_size": page_size,
            "include_promoted": include_promoted,
        }
        return self._client.request("POST", "/v1/pinterest/search", json=_drop_none(body))

    def pin(
        self,
        *,
        pin: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Pinterest pin in full by ID or URL.

        Fetch full details for one Pinterest pin from its numeric ID or URL.

        Credits: 2 (an unknown pin and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-pin

        Args:
            pin: Numeric Pinterest pin ID or full pin URL.
        """
        body = {
            "pin": pin,
        }
        return self._client.request("POST", "/v1/pinterest/pin", json=_drop_none(body))

    def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Pinterest user profile.

        Fetch a public Pinterest user profile: full name, bio, website, follower/pin/board
        counts, and monthly views.

        Credits: 2 (an unknown user and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-profile

        Args:
            username: Pinterest username or profile URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/pinterest/profile", json=_drop_none(body))

    def user_pins(
        self,
        *,
        username: str,
        bookmark: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List pins published by a Pinterest user.

        Fetch cursor-paginated pins published by a Pinterest username or profile URL.

        Credits: 2 per page of up to 50 pins (an empty page, an unknown user and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-user-pins

        Args:
            username: Pinterest username or profile URL.
            bookmark: Cursor bookmark from the previous page.
            page_size: Pins per page (1-50). (default 25, 1..50)
        """
        body = {
            "username": username,
            "bookmark": bookmark,
            "page_size": page_size,
        }
        return self._client.request("POST", "/v1/pinterest/user-pins", json=_drop_none(body))


class Podcasts:
    """Apple Podcasts: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Apple Podcasts shows and retrieve RSS feed URLs.

        Search Apple Podcasts shows by keyword and country with publisher name, RSS feed URL,
        genres, and episode counts.

        Credits: 2 per call of up to 100 podcasts (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/podcasts-search

        Args:
            query: Podcast title, topic, or host keyword (e.g. 'startup', 'ai', 'finance').
            country: 2-letter ISO storefront country code (e.g. 'US', 'GB', 'CA'). (default 'US')
            limit: Maximum podcasts to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "country": country,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/podcasts/search", json=_drop_none(body))

    def lookup(
        self,
        *,
        podcast_id: int,
        country: Optional[str] = None,
        episodes_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up an Apple Podcasts show and its recent episodes by podcast ID.

        Fetch an Apple Podcasts show profile, RSS feed URL, and recent episodes with audio links
        by podcast ID.

        Credits: 2 (an unknown podcast and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/podcasts-lookup

        Args:
            podcast_id: Numeric Apple Podcasts show ID (e.g. 1236907421). (1..)
            country: 2-letter ISO storefront country code. (default 'US')
            episodes_limit: Maximum recent episodes to include (0-50). (default 10, 0..50)
        """
        body = {
            "podcast_id": podcast_id,
            "country": country,
            "episodes_limit": episodes_limit,
        }
        return self._client.request("POST", "/v1/podcasts/lookup", json=_drop_none(body))


class Snapchat:
    """Snapchat: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Snapchat creator or brand profile.

        Fetch public Snapchat profile metadata (followers, bio, category, location, website,
        verified).

        Credits: 2 (an unknown or private profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/snapchat-profile

        Args:
            username: Snapchat public username (e.g. 'mrbeast') or https://www.snapchat.com/add/... URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/snapchat/profile", json=_drop_none(body))

    def spotlight(
        self,
        *,
        username: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch public Snapchat Spotlight highlights for a creator.

        Fetch public Snapchat Spotlight highlights (thumbnails, media URLs, snap counts) and
        profile metadata.

        Credits: 2 per creator (free when neither the profile nor a highlight is found, and when
        the request fails)

        Reference: https://scrapercompany.com/docs/reference/snapchat-spotlight

        Args:
            username: Snapchat public username or profile URL.
            limit: Maximum Spotlight highlights to return (1-50). (default 20, 1..50)
        """
        body = {
            "username": username,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/snapchat/spotlight", json=_drop_none(body))


class Soundcloud:
    """SoundCloud: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def user(
        self,
        *,
        username_or_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a SoundCloud artist or creator profile.

        Fetch SoundCloud creator profile (followers, track count, likes, city, verified,
        avatar).

        Credits: 2 (an unknown creator and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/soundcloud-user

        Args:
            username_or_url: SoundCloud username (e.g. 'billieeilish') or https://soundcloud.com/... URL.
        """
        body = {
            "username_or_url": username_or_url,
        }
        return self._client.request("POST", "/v1/soundcloud/user", json=_drop_none(body))

    def track(
        self,
        *,
        track_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch SoundCloud track metadata and play/like/repost stats.

        Fetch SoundCloud track playback count, likes, reposts, comments, genre, duration and
        artwork.

        Credits: 2 (an unknown track and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/soundcloud-track

        Args:
            track_url: Full https://soundcloud.com/<artist>/<track> URL or '<artist>/<track>' path.
        """
        body = {
            "track_url": track_url,
        }
        return self._client.request("POST", "/v1/soundcloud/track", json=_drop_none(body))


class Spotify:
    """Spotify: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def artist(
        self,
        *,
        artist: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify artist metadata and top tracks.

        Fetch Spotify artist profile and top 10 tracks by artist ID, URI or URL.

        Credits: 2 (an unknown artist and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-artist

        Args:
            artist: Spotify 22-char artist ID (e.g. '06HL4z0CvFAxyc27GXpf02'), spotify:artist:... URI or
                open.spotify.com/artist/... URL.
        """
        body = {
            "artist": artist,
        }
        return self._client.request("POST", "/v1/spotify/artist", json=_drop_none(body))

    def track(
        self,
        *,
        track: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify track metadata, artists, release date and preview URL.

        Fetch Spotify track metadata by track ID, URI or URL.

        Credits: 2 (an unknown track and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-track

        Args:
            track: Spotify 22-char track ID, spotify:track:... URI or open.spotify.com/track/... URL.
        """
        body = {
            "track": track,
        }
        return self._client.request("POST", "/v1/spotify/track", json=_drop_none(body))

    def album(
        self,
        *,
        album: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify album metadata and full tracklist.

        Fetch Spotify album metadata, release date and complete tracklist by album ID, URI or
        URL.

        Credits: 2 (an unknown album and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-album

        Args:
            album: Spotify 22-char album ID, spotify:album:... URI or open.spotify.com/album/... URL.
        """
        body = {
            "album": album,
        }
        return self._client.request("POST", "/v1/spotify/album", json=_drop_none(body))

    def playlist(
        self,
        *,
        playlist: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify playlist metadata and tracklist.

        Fetch Spotify playlist curator, cover art and tracks by playlist ID, URI or URL.

        Credits: 2 (an unknown playlist and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-playlist

        Args:
            playlist: Spotify 22-char playlist ID, spotify:playlist:... URI or open.spotify.com/playlist/...
                URL.
            limit: Maximum tracks to return (1-100). (default 100, 1..100)
        """
        body = {
            "playlist": playlist,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/spotify/playlist", json=_drop_none(body))


class Steam:
    """Steam: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["relevance", "reviews", "released", "price_asc", "price_desc", "name"], str]] = None,
        country: Optional[str] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Steam games and software with prices, discounts, and review scores.

        Search the Steam Store catalog with sorting, country pricing, discounts, platforms, and
        review summaries.

        Credits: 2 per page of up to 50 apps (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/steam-search

        Args:
            query: Game title, publisher, or keyword.
            sort: Sort order. (default 'relevance')
            country: 2-letter ISO store country code for regional pricing (e.g. 'US', 'GB', 'DE'). (default
                'US')
            language: Steam store language (e.g. 'english', 'french', 'german'). (default 'english')
            page: 1-based page number (1-200). (default 1, 1..200)
            per_page: Results per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "sort": sort,
            "country": country,
            "language": language,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/steam/search", json=_drop_none(body))

    def app(
        self,
        *,
        app_id: str,
        country: Optional[str] = None,
        language: Optional[str] = None,
        include_players: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Steam game details, pricing, Metacritic, and live player count.

        Fetch full Steam app metadata: developers, publishers, price/discount, genres,
        Metacritic, DLC count, and live concurrent players.

        Credits: 2 (an unknown app and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/steam-app

        Args:
            app_id: Numeric Steam App ID (e.g. '1145360') or store.steampowered.com/app URL.
            country: 2-letter ISO store country code for regional pricing. (default 'US')
            language: Steam store language. (default 'english')
            include_players: Include live concurrent Steam player count when true. (default true)
        """
        body = {
            "app_id": app_id,
            "country": country,
            "language": language,
            "include_players": include_players,
        }
        return self._client.request("POST", "/v1/steam/app", json=_drop_none(body))

    def reviews(
        self,
        *,
        app_id: str,
        sort: Optional[Union[Literal["helpful", "recent", "funny"], str]] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Steam Community player reviews for a game.

        Fetch paginated Steam user reviews with recommendation verdict, hours played,
        helpful/funny votes, and text.

        Credits: 2 per page of up to 20 reviews (an empty page, an unknown app and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/steam-reviews

        Args:
            app_id: Numeric Steam App ID (e.g. '1145360') or store.steampowered.com/app URL.
            sort: Review sort order ('helpful', 'recent', or 'funny'). (default 'helpful')
            language: Review language (e.g. 'english', 'all'). (default 'english')
            page: 1-based page number (1-100). (default 1, 1..100)
            per_page: Reviews per page (1-20). (default 10, 1..20)
        """
        body = {
            "app_id": app_id,
            "sort": sort,
            "language": language,
            "page": page,
            "per_page": per_page,
        }
        return self._client.request("POST", "/v1/steam/reviews", json=_drop_none(body))


class Substack:
    """Substack: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Substack publications by keyword.

        Search Substack publications by keyword with author, custom domain, and ranking info.

        Credits: 2 per page (no matches and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-search

        Args:
            query: Keyword or topic to search Substack publications.
            page: Zero-based page index. (default 0, 0..50)
        """
        body = {
            "query": query,
            "page": page,
        }
        return self._client.request("POST", "/v1/substack/search", json=_drop_none(body))

    def posts(
        self,
        *,
        publication: str,
        sort: Optional[Union[Literal["new", "top"], str]] = None,
        search: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List posts from a Substack publication or custom domain.

        List archive posts for a Substack handle (``lenny``) or custom domain
        (``lennysnewsletter.com``).

        Credits: 2 per page of up to 50 posts (an empty page, an unknown publication and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-posts

        Args:
            publication: Substack handle (e.g. 'lenny'), subdomain, or custom domain (e.g.
                'lennysnewsletter.com').
            sort: Archive order: 'new' (newest first) or 'top' (most popular). (default 'new')
            search: Optional keyword filter within this publication's archive.
            cursor: Pagination cursor returned as next_cursor from the previous page.
            limit: Posts per page (1-50). (default 12, 1..50)
        """
        body = {
            "publication": publication,
            "sort": sort,
            "search": search,
            "cursor": cursor,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/substack/posts", json=_drop_none(body))

    def post(
        self,
        *,
        url: Optional[str] = None,
        publication: Optional[str] = None,
        slug: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Substack article in full (HTML and plain text).

        Fetch a single Substack article by full URL or ``(publication, slug)``.

        Credits: 2 (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-post

        Args:
            url: Full Substack post URL (works on *.substack.com and custom domains).
            publication: Publication handle or custom domain when passing a bare slug.
            slug: Post slug (the segment after /p/) when url is omitted.
        """
        body = {
            "url": url,
            "publication": publication,
            "slug": slug,
        }
        return self._client.request("POST", "/v1/substack/post", json=_drop_none(body))

    def comments(
        self,
        *,
        publication: str,
        post_id: int,
        sort: Optional[Union[Literal["best_first", "newest_first"], str]] = None,
        all_comments: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read discussion comments on a Substack post.

        Fetch public discussion comments on a Substack post.

        Credits: 2 per post (a post with no comments and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-comments

        Args:
            publication: Publication handle or custom domain.
            post_id: Numeric Substack post ID (returned by /v1/substack/posts or /v1/substack/post). (1..)
            sort: Comment sort order. (default 'best_first')
            all_comments: Include nested reply threads when true. (default false)
        """
        body = {
            "publication": publication,
            "post_id": post_id,
            "sort": sort,
            "all_comments": all_comments,
        }
        return self._client.request("POST", "/v1/substack/comments", json=_drop_none(body))


class Telegram:
    """Telegram: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def channel(
        self,
        *,
        channel: str,
        before: Optional[int] = None,
        after: Optional[int] = None,
        query: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Telegram channel's info and paginated messages.

        Fetch public channel metadata and one page of up to 20 posts from ``t.me/s/<channel>``.

        Pass a channel handle (``durov`` or ``@durov``) or URL
        (``https://t.me/durov``). Paginate older posts with ``before`` using the
        ``next_before`` ID from the previous response, or filter messages inside
        the channel with ``query``. Empty pages are not billed.

        Credits: 2 per page of up to 20 posts (an empty page, an unknown channel and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/telegram-channel

        Args:
            channel: Telegram channel handle (e.g. 'durov' or '@durov') or public URL (e.g.
                'https://t.me/durov').
            before: Return posts older than this message ID (pass next_before from the previous page).
            after: Return posts newer than this message ID.
            query: Optional keyword to filter messages inside this channel.
        """
        body = {
            "channel": channel,
            "before": before,
            "after": after,
            "query": query,
        }
        return self._client.request("POST", "/v1/telegram/channel", json=_drop_none(body))

    def post(
        self,
        *,
        url: Optional[str] = None,
        channel: Optional[str] = None,
        post_id: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one public Telegram channel post by URL or channel + ID.

        Fetch one public Telegram post with text, HTML, views, media URLs, links, and reply
        info.

        Credits: 2 (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/telegram-post

        Args:
            url: Public Telegram post URL (e.g. 'https://t.me/durov/575') or '<channel>/<id>' reference.
            channel: Telegram channel handle when url is omitted.
            post_id: Numeric message ID when url is omitted.
        """
        body = {
            "url": url,
            "channel": channel,
            "post_id": post_id,
        }
        return self._client.request("POST", "/v1/telegram/post", json=_drop_none(body))


class Threads:
    """Meta Threads: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def profile(
        self,
        *,
        username: str,
        posts_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Meta Threads profile and recent posts.

        Fetch public Meta Threads profile metadata (followers, bio, verified, links) and recent
        thread posts.

        Credits: 2 per profile (an unknown or private profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/threads-profile

        Args:
            username: Meta Threads username (e.g. 'zuck', '@openai') or full https://www.threads.com/@... URL.
            posts_limit: Maximum recent posts to include (1-50). (default 20, 1..50)
        """
        body = {
            "username": username,
            "posts_limit": posts_limit,
        }
        return self._client.request("POST", "/v1/threads/profile", json=_drop_none(body))

    def post(
        self,
        *,
        post_url: str,
        replies_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Meta Threads post and its visible replies.

        Fetch a public Meta Threads post (text, likes, replies, reposts) and visible public
        replies by URL.

        Credits: 2 per post with its visible direct replies (a missing post returns `post: null`
        and is free, as are failed requests)

        Reference: https://scrapercompany.com/docs/reference/threads-post

        Args:
            post_url: Full Meta Threads post URL (https://www.threads.com/@user/post/<code>).
            replies_limit: Maximum visible replies to return (1-50). (default 25, 1..50)
        """
        body = {
            "post_url": post_url,
            "replies_limit": replies_limit,
        }
        return self._client.request("POST", "/v1/threads/post", json=_drop_none(body))


class Tiktok:
    """TikTok: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def video(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TikTok video's metadata, counts and media.

        One public TikTok video.

        Returns the description, create time, media URLs with width, height and duration,
        covers, play, like, comment and share counts, hashtags, and the author and music. A
        missing video is a 404. A temporary failure is a 503 with Retry-After.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-video

        Args:
            url: A TikTok video URL or its numeric id.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/tiktok/video", json=_drop_none(body))

    def profile(
        self,
        *,
        handle: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TikTok profile and its recent videos.

        A profile's public fields and recent videos.

        Returns the unique id, nickname, signature, verification, avatar and
        follower, following, heart and video counts. A missing profile is a
        404. A temporary failure is a 503 with Retry-After.

        Credits: 3 held, usually 2 charged; a missing account and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/tiktok-profile

        Args:
            handle: A TikTok handle, with or without `@`.
        """
        body = {
            "handle": handle,
        }
        return self._client.request("POST", "/v1/tiktok/profile", json=_drop_none(body))

    def search(
        self,
        *,
        q: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """TikTok search results for a query.

        Videos for a TikTok search, and users when TikTok returns any.

        Slower than the video and profile routes. An empty result is returned and not billed. A
        temporary failure is a 503 with Retry-After. A bad query is a 422.

        Credits: 3 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-search

        Args:
            q: Search query, as typed in TikTok's box.
        """
        body = {
            "q": q,
        }
        return self._client.request("POST", "/v1/tiktok/search", json=_drop_none(body))

    def hashtag(
        self,
        *,
        name: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One hashtag's header and recent videos.

        A hashtag's header (title, description, video and view counts) and its recent videos. An
        answer with no videos is not billed. A temporary failure is a 503 with Retry-After.

        Credits: 3 (a hashtag with no videos, a missing one and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-hashtag

        Args:
            name: Hashtag name, with or without `#`.
            limit: Optional cap on videos returned from this page (1-50).
        """
        body = {
            "name": name,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/tiktok/hashtag", json=_drop_none(body))

    def comments(
        self,
        *,
        url: str,
        cursor: Optional[int] = None,
        count: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TikTok video's comments.

        A video's top-level comments (text, author, likes, replies, pinned and creator flags).
        Pass `cursor` from a previous answer to paginate. An empty list is returned and not
        billed. A missing video is a 404. A temporary failure is a 503 with Retry-After.

        Credits: 3 (no comments, a missing video and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-comments

        Args:
            url: A TikTok video URL or its numeric id.
            cursor: Pagination offset from a previous response's `cursor`. (default 0, 0..)
            count: Comments per page (1-50, default 20). (default 20, 1..50)
        """
        body = {
            "url": url,
            "cursor": cursor,
            "count": count,
        }
        return self._client.request("POST", "/v1/tiktok/comments", json=_drop_none(body))

    def music(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Posts using one TikTok sound.

        Posts using one sound, with the sound's own metadata.

        An empty list is returned and not billed. A missing sound is a 404. A temporary failure
        is a 503 with Retry-After.

        Credits: 3 per page (an empty list, an unknown sound and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-music

        Args:
            url: A TikTok music/sound URL or its numeric id.
        """
        body = {
            "url": url,
        }
        return self._client.request("POST", "/v1/tiktok/music", json=_drop_none(body))

    def location(
        self,
        *,
        place: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Posts filed under one TikTok place.

        Posts filed under one place tag. The answer carries no coordinates: the place is the
        input, echoed in `location.place`.

        An empty list is returned and not billed.

        Credits: 3 per page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-location

        Args:
            place: A place tag (`newyork`) or a TikTok tag URL with `?location=true`.
        """
        body = {
            "place": place,
        }
        return self._client.request("POST", "/v1/tiktok/location", json=_drop_none(body))

    def users(
        self,
        *,
        handle: str,
        kind: Optional[Union[Literal["followers", "following"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a TikTok profile's followers or following.

        One page of a public account's `followers` or `following` list.

        Each user carries reach counts. A private or missing profile is a 404/422 as the profile
        route maps it. An empty list is not billed.

        Credits: 3 per page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-users

        Args:
            handle: A TikTok handle, with or without `@`.
            kind: Which list to read. (default 'followers')
        """
        body = {
            "handle": handle,
            "kind": kind,
        }
        return self._client.request("POST", "/v1/tiktok/users", json=_drop_none(body))


class TruthSocial:
    """Truth Social: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Truth Social user profile.

        Fetch public Truth Social profile metadata (followers, following, statuses, verified,
        bio).

        Credits: 2 (an unknown account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/truthsocial-profile

        Args:
            username: Truth Social username (e.g. 'realDonaldTrump') or profile URL.
        """
        body = {
            "username": username,
        }
        return self._client.request("POST", "/v1/truthsocial/profile", json=_drop_none(body))

    def posts(
        self,
        *,
        username: str,
        limit: Optional[int] = None,
        max_id: Optional[str] = None,
        exclude_replies: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch public posts (Truths) from a Truth Social user timeline.

        Fetch Truth Social user posts with likes, retruths, replies, media and cursor
        pagination.

        Credits: 2 per page of up to 40 posts (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/truthsocial-posts

        Args:
            username: Truth Social username or profile URL.
            limit: Posts per page (1-40). (default 20, 1..40)
            max_id: Optional pagination cursor (next_max_id from previous page).
            exclude_replies: When true, omit reply posts. (default false)
        """
        body = {
            "username": username,
            "limit": limit,
            "max_id": max_id,
            "exclude_replies": exclude_replies,
        }
        return self._client.request("POST", "/v1/truthsocial/posts", json=_drop_none(body))

    def post(
        self,
        *,
        post_id_or_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a single Truth Social post by ID or URL.

        Fetch text, likes, retruths, replies and media attachments for a Truth Social post.

        Credits: 2 (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/truthsocial-post

        Args:
            post_id_or_url: Numeric Truth Social post ID or https://truthsocial.com/@user/posts/<id> URL.
        """
        body = {
            "post_id_or_url": post_id_or_url,
        }
        return self._client.request("POST", "/v1/truthsocial/post", json=_drop_none(body))


class Twitch:
    """Twitch: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def games(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top live Twitch games and categories.

        Fetch cursor-paginated top live games and categories on Twitch with viewer and
        broadcaster counts.

        Credits: 2 per page of up to 100 games (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-games

        Args:
            limit: Games per page (1-100). (default 20, 1..100)
            cursor: Pagination cursor from the previous page.
        """
        body = {
            "limit": limit,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/twitch/games", json=_drop_none(body))

    def streams(
        self,
        *,
        game: Optional[str] = None,
        language: Optional[str] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List live Twitch streams globally or by game.

        Fetch cursor-paginated live Twitch streams globally or filtered by game name and
        language.

        Credits: 2 per page of up to 100 streams (an empty page, an unknown game and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-streams

        Args:
            game: Optional exact Twitch game or category name (e.g. 'Just Chatting').
            language: Optional ISO language code (e.g. 'EN', 'ES', 'JP').
            limit: Streams per page (1-100). (default 20, 1..100)
            cursor: Pagination cursor from the previous page.
        """
        body = {
            "game": game,
            "language": language,
            "limit": limit,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/twitch/streams", json=_drop_none(body))

    def channel(
        self,
        *,
        channel: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Twitch channel profile and live status.

        Fetch a Twitch channel's followers, bio, partner/affiliate status, live stream info, and
        last broadcast.

        Credits: 2 (an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-channel

        Args:
            channel: Twitch channel login (e.g. 'shroud') or twitch.tv URL.
        """
        body = {
            "channel": channel,
        }
        return self._client.request("POST", "/v1/twitch/channel", json=_drop_none(body))

    def clips(
        self,
        *,
        channel: str,
        period: Optional[Union[Literal["LAST_DAY", "LAST_WEEK", "LAST_MONTH", "ALL_TIME"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top clips for a Twitch channel.

        Fetch top clips for a Twitch channel filtered by period (LAST_DAY, LAST_WEEK,
        LAST_MONTH, ALL_TIME).

        Credits: 2 per call of up to 100 clips (no clips, an unknown channel and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-clips

        Args:
            channel: Twitch channel login or URL.
            period: Clip time range. (default 'LAST_WEEK')
            limit: Clips to return (1-100). (default 20, 1..100)
        """
        body = {
            "channel": channel,
            "period": period,
            "limit": limit,
        }
        return self._client.request("POST", "/v1/twitch/clips", json=_drop_none(body))


class X:
    """X: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def user(
        self,
        *,
        handle: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public X profile.

        One public X profile: name, bio, exact follower/following/tweet counts, verification,
        avatar and banner. A missing or suspended account is a 404.

        Credits: 2 per profile (an unknown or suspended account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/x-user

        Args:
            handle: An X handle (`@NASA`), handle or profile URL.
        """
        body = {
            "handle": handle,
        }
        return self._client.request("POST", "/v1/x/user", json=_drop_none(body))

    def tweets(
        self,
        *,
        handle: str,
        count: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a public X account's tweets.

        One page of an account's tweets, newest first, each with its
        author and exact like/retweet/reply/view counts. Page with
        `next_cursor`. An empty page is not charged.

        Credits: 2 to 15 per page of tweets, depending on how the page was answered;
        `x-credits-charged` shows what a call cost (an empty page, an unknown account and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/x-tweets

        Args:
            handle: An X handle (`@NASA`), handle or profile URL.
            count: Tweets per page (1-100). (default 20, 1..100)
            cursor: `next_cursor` from a previous answer of this route.
        """
        body = {
            "handle": handle,
            "count": count,
            "cursor": cursor,
        }
        return self._client.request("POST", "/v1/x/tweets", json=_drop_none(body))


class Zalo:
    """Zalo: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def oa(
        self,
        *,
        target: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public Zalo Official Account by URL, OA id or slug.

        One public Zalo Official Account (OA), read logged out.

        Give a zalo.me OA URL, a numeric OA id or an OA slug. A public OA answers status
        "public" with its OA id, name, verified flag, category, description, avatar, QR image,
        and the address and working hours it publishes. Personal profiles, group invites and
        unknown targets redirect Zalo to its login wall and answer status "login_required" with
        no profile fields: private conversations, contacts and group rosters need a logged-in
        account and are never scraped. Only a public record is charged.

        Credits: 2 for a public account (a login-walled or unknown target and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/zalo-oa

        Args:
            target: A zalo.me OA URL (https://zalo.me/<slug-or-id>), a numeric Official Account id (10-24
                digits) or an OA slug. Personal numbers and group invite links are not public and answer
                login_required.
        """
        body = {
            "target": target,
        }
        return self._client.request("POST", "/v1/zalo/oa", json=_drop_none(body))


class AsyncYoutube:
    """YouTube: https://scrapercompany.com/youtube-api"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        type: Optional[Union[Literal["channel", "movie", "playlist", "shorts", "video"], str]] = None,
        upload_date: Optional[Union[Literal["hour", "month", "today", "week", "year"], str]] = None,
        duration: Optional[Union[Literal["long", "medium", "short"], str]] = None,
        features: Optional[List[Union[Literal["hd", "subtitles", "creative_commons", "3d", "live", "purchased", "4k", "360", "location", "hdr", "vr180"], str]]] = None,
        sort: Optional[Union[Literal["popularity", "relevance"], str]] = None,
        sp: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube search: videos, Shorts, channels, playlists.

        One page (~20 rows) of YouTube search results, split by kind.

        `videos` carry the id, title, channel (id, handle, verified badge),
        exact `views` when YouTube prints them exactly (`views_text` always,
        verbatim), the relative `published_time` verbatim, `length` and
        `length_seconds`, the description snippet and YouTube's badges ("4K",
        "CC", "LIVE", "New") verbatim; live rows carry `watching`. `shorts`,
        `channels` and `playlists` (incl. courses) come in their own arrays.
        Anything else on the page — ads, shelves, promos — is counted in
        `skipped_items` by kind, never mixed in. Filters are encoded
        as YouTube's own `sp`; `next_page_token` pages on (send it with `q`
        only). An empty page is not charged.

        Credits: 2 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-search

        Args:
            q: Search query, as typed in YouTube's box.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            type: Result type filter (YouTube's Type menu). Omit for the mixed page.
            upload_date: Upload date filter. `today`/`week`/`month`/`year` are YouTube's menu values; `hour` is
                no longer in the menu but was verified to filter.
            duration: Length filter, YouTube's buckets: `short` under 3 minutes, `medium` 3-20 minutes, `long`
                over 20 minutes.
            features: Feature filters (YouTube's Features menu), combined with AND. `subtitles` keeps videos
                with creator captions.
            sort: YouTube's Prioritize menu: `relevance` (the default) or `popularity` (most viewed
                first). Upload-date and rating sorts are no longer honoured by YouTube and are refused.
            sp: Raw `sp=` value copied from a YouTube search URL, instead of
                `type`/`upload_date`/`duration`/`features`/`sort`.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "type": type,
            "upload_date": upload_date,
            "duration": duration,
            "features": features,
            "sort": sort,
            "sp": sp,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/search", json=_drop_none(body))

    async def video(
        self,
        *,
        video_id: str,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One YouTube video's metadata, counts and chapters.

        One video's metadata, counts and chapters.

        Exact `views`, `length_seconds` and `likes` (falling back to the like
        button's own text when YouTube hides the exact count);
        `published_date`/`upload_date`
        are YouTube's ISO timestamps; `date_text` and `relative_date_text` the
        watch page's own wording. The full description, keywords, category,
        hashtags, live flags (`is_live`, `live_broadcast`), `is_family_safe`,
        thumbnails and chapters (`source` says whether the creator or YouTube
        made them) complete it. Accepts an id or any video URL. A removed,
        private or never-existing video is a 404; an age-gated video answers
        its metadata with `age_restricted: true`.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-video

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/video", json=_drop_none(body))

    async def transcript(
        self,
        *,
        video_id: str,
        lang: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube video's transcript as timed segments.

        One caption track as `segments` (`start_s`, `duration_s`, `text`)
        plus the joined `text`, and `available_languages` (code, name, `kind`
        `manual` or `asr` for auto-generated, `translatable`).

        `lang` picks the
        track (creator captions over auto-generated; omit for English, else
        YouTube's default). Entities are decoded, line breaks become spaces,
        empty cues are dropped. A video without captions, or without a track in
        `lang`, is a 404 (not charged); an age-gated video is a 404 that says
        so. Machine translation (`tlang`) is not offered: YouTube answered it
        with HTTP 429 on every measured attempt.

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-transcript

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`).
            lang: Caption language code (`en`, `pt-BR`). Creator captions win over auto-generated ones;
                `en` also matches `en-GB`. Omit for English when the video has it, else YouTube's
                default track. A language the video has no track in is a 404 that lists the ones it has.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "lang": lang,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/transcript", json=_drop_none(body))

    async def comments(
        self,
        *,
        video_id: Optional[str] = None,
        sort: Optional[Union[Literal["newest", "top"], str]] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a YouTube video's comments or replies.

        One page (~20 threads) of a video's comments.

        Each comment carries its id, text, the relative `published_time`
        verbatim (with "(edited)"), the author (name, channel id, handle,
        avatar, verified), `likes` and `reply_count` as exact integers when
        YouTube prints them exactly ("14K" stays in `likes_text` only),
        `is_pinned` with YouTube's `pinned_text`, `is_hearted` (creator heart)
        and `author_is_creator`. `replies_page_token` reads a thread's replies
        through this same route. `total_comments_text` is the header's count.
        Comments turned off answer `comments_disabled: true` with YouTube's
        message and no comments (not charged). A live stream has live chat
        instead of comments and answers the same way, with a message saying
        so (not charged).

        Credits: 2 (an empty answer, an unknown or private video, and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-comments

        Args:
            video_id: The 11-character video id (`8jPQjjsBbIc`) or any YouTube video URL: `watch?v=`,
                `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Ids come from `POST /v1/youtube/search`
                (`videos[].video_id`). Required unless `page_token` is given.
            sort: YouTube's Sort-by menu: `top` (YouTube's featured order) or `newest` (one extra upstream
                call on the first page). A `page_token` keeps the sort it was issued with. (default
                'top')
            page_token: `next_page_token` from a previous answer, or a comment's `replies_page_token` to read
                its replies. It carries the video and the sort.
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "video_id": video_id,
            "sort": sort,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/comments", json=_drop_none(body))

    async def playlist(
        self,
        *,
        playlist: Optional[str] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube playlist's header and videos.

        One playlist's header plus its videos, one page per call.

        Pass a playlist id or URL, or `page_token` for the next page (then
        `playlist` is null in the answer). Order is the playlist's own order.
        A private or deleted playlist is a 404. An empty page is not charged.

        Credits: 2 per page (an empty page, a private or deleted playlist and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-playlist

        Args:
            playlist: A playlist id or any playlist URL (`playlist?list=…`). Required unless `page_token` is
                given.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "playlist": playlist,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/playlist", json=_drop_none(body))

    async def trending(
        self,
        *,
        gl: Optional[str] = None,
        hl: Optional[str] = None,
        page_token: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube trending videos for one country.

        YouTube Charts trending music videos for `gl`, in chart order.

        YouTube retired the general Trending feed; Charts is its replacement and the answer
        names it in `chart`. Position is the chart rank. An empty page is not charged.

        Credits: 2 per chart page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-trending

        Args:
            gl: Content country (`gl`), two letters. (default 'US')
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
        """
        body = {
            "gl": gl,
            "hl": hl,
            "page_token": page_token,
        }
        return await self._client.request("POST", "/v1/youtube/trending", json=_drop_none(body))

    async def channels(
        self,
        *,
        q: str,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """YouTube channels matching a keyword.

        Channels matching `q` (YouTube search with the channel type).

        Returns the search shape with `channels` filled. An empty page is not charged. Use `POST
        /v1/youtube/channel` for one channel's videos. A `page_token` already carries the
        channel filter, so later pages send it alone (YouTube refuses filters next to a
        continuation).

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-channels

        Args:
            q: Search query, as typed in YouTube's box.
            page_token: `next_page_token` from the previous answer of this route. It carries the query and the
                filters/sort, so send it alone (with `q` for search).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "q": q,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/channels", json=_drop_none(body))

    async def channel(
        self,
        *,
        channel: Optional[str] = None,
        page_token: Optional[str] = None,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """A YouTube channel's metadata and latest videos.

        A channel's header and metadata plus its Videos tab, newest first, one ~30-video page
        per call.

        Pass an `@handle`, a channel URL or a `UC…` id. `channel` carries the
        title, handle, `subscribers_text` and
        `video_count_text` verbatim ("27.9M subscribers", "5.8K videos"), the
        full description, keywords, RSS URL, avatar, banner and the header's
        first link (`more_links_text` says how many more YouTube folds away).
        `videos` rows carry views and the relative age verbatim as YouTube
        prints them on the grid ("47K views", "16 hours ago"); a channel with
        no Videos tab answers its metadata with no videos. With `page_token`
        the answer is the next page of `videos` only (an empty page is not
        charged). An unknown handle or id is a 404.

        Credits: 2 (an empty answer, an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/youtube-channel

        Args:
            channel: `@handle`, a `UC…` channel id (`channels[].channel_id` or `video.channel.id` from the
                other YouTube routes) or a channel URL (`/@name`, `/channel/UC…`, `/c/…`, `/user/…`).
                Required unless `page_token` is given.
            page_token: `next_page_token` from a previous answer: the next page of videos only (`channel` is
                then null).
            hl: Interface language YouTube localizes texts in (`hl`): relative dates, view-count
                wording, caption track names. Counts parse to integers only for English-style numbers.
                (default 'en')
            gl: Content country (`gl`), two letters. (default 'US')
        """
        body = {
            "channel": channel,
            "page_token": page_token,
            "hl": hl,
            "gl": gl,
        }
        return await self._client.request("POST", "/v1/youtube/channel", json=_drop_none(body))


class AsyncAnilist:
    """AniList: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: Optional[str] = None,
        media_type: Optional[Union[Literal["ANIME", "MANGA"], str]] = None,
        genre: Optional[str] = None,
        year: Optional[int] = None,
        sort: Optional[Union[Literal["POPULARITY_DESC", "SCORE_DESC", "TRENDING_DESC", "START_DATE_DESC", "FAVOURITES_DESC"], str]] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search AniList anime and manga by keyword, genre, year, and sort.

        Search AniList anime and manga titles with scores, popularity, episodes/chapters,
        genres, and cover art.

        Credits: 2 per page of up to 50 titles (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/anilist-search

        Args:
            query: Optional anime or manga title keyword (e.g. 'Attack on Titan').
            media_type: Media type: ANIME or MANGA. (default 'ANIME')
            genre: Optional genre filter (e.g. 'Action', 'Sci-Fi', 'Fantasy').
            year: Optional release season year.
            sort: Sort order. (default 'POPULARITY_DESC')
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Items per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "media_type": media_type,
            "genre": genre,
            "year": year,
            "sort": sort,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/anilist/search", json=_drop_none(body))

    async def media(
        self,
        *,
        media_id: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read complete AniList anime or manga details by numeric ID.

        Fetch full AniList title metadata including studios, MAL ID, trailer, banner, genres,
        and synopsis.

        Credits: 2 (an unknown title and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/anilist-media

        Args:
            media_id: Numeric AniList media ID (e.g. 16498). (1..)
        """
        body = {
            "media_id": media_id,
        }
        return await self._client.request("POST", "/v1/anilist/media", json=_drop_none(body))


class AsyncBilibili:
    """Bilibili: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        order: Optional[Union[Literal["totalrank", "click", "pubdate", "dm", "stow"], str]] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Bilibili videos by keyword.

        Search Bilibili videos with sort options (totalrank, click, pubdate, dm, stow).

        Credits: 2 per page of 20 videos (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-search

        Args:
            query: Search keyword.
            order: Sort order: relevance, views (click), newest (pubdate), danmaku (dm), or favorites
                (stow). (default 'totalrank')
            page: Result page (1-based, 20 videos per page). (default 1, 1..50)
        """
        body = {
            "query": query,
            "order": order,
            "page": page,
        }
        return await self._client.request("POST", "/v1/bilibili/search", json=_drop_none(body))

    async def popular(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List trending and popular Bilibili videos.

        Fetch paginated trending/popular Bilibili videos with views, danmaku, likes, coins, and
        creator info.

        Credits: 2 per page of up to 50 videos (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-popular

        Args:
            page: Result page (1-based). (default 1, 1..50)
            page_size: Videos per page (1-50). (default 20, 1..50)
        """
        body = {
            "page": page,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/bilibili/popular", json=_drop_none(body))

    async def video(
        self,
        *,
        video: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full metadata and stats for one Bilibili video.

        Fetch full Bilibili video metadata by BV ID, av ID, or video URL.

        Credits: 2 (an unknown video and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-video

        Args:
            video: Bilibili BV ID (e.g. 'BV1BR1uzxE2C'), av ID, or video URL.
        """
        body = {
            "video": video,
        }
        return await self._client.request("POST", "/v1/bilibili/video", json=_drop_none(body))

    async def comments(
        self,
        *,
        video: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        sort: Optional[Union[Literal[0, 1, 2], int]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read paginated comments on a Bilibili video.

        Fetch paginated comments on a Bilibili video by BV ID, aid, or video URL.

        Credits: 2 per page of up to 40 comments (an empty page, an unknown video and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-comments

        Args:
            video: Bilibili BV ID, aid, or video URL.
            page: Comment page (1-based). (default 1, 1..100)
            page_size: Comments per page (1-40). (default 20, 1..40)
            sort: Comment sort: 2 (hot/top), 1 (likes), 0 (newest). (default 2)
        """
        body = {
            "video": video,
            "page": page,
            "page_size": page_size,
            "sort": sort,
        }
        return await self._client.request("POST", "/v1/bilibili/comments", json=_drop_none(body))

    async def user(
        self,
        *,
        user: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Bilibili creator profile card.

        Fetch a Bilibili creator profile card by numeric mid or space.bilibili.com URL.

        Credits: 2 (an unknown creator and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bilibili-user

        Args:
            user: Numeric Bilibili mid or space.bilibili.com URL.
        """
        body = {
            "user": user,
        }
        return await self._client.request("POST", "/v1/bilibili/user", json=_drop_none(body))


class AsyncBluesky:
    """Bluesky: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def users(
        self,
        *,
        query: str,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Bluesky accounts and creators by keyword.

        Search Bluesky handles, display names, and bios with cursor pagination.

        Credits: 2 per page of up to 100 accounts (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-users

        Args:
            query: Search term for Bluesky handles, display names, or bios.
            limit: Accounts per page (1-100). (default 25, 1..100)
            cursor: Pagination cursor from the previous response.
        """
        body = {
            "query": query,
            "limit": limit,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/bluesky/users", json=_drop_none(body))

    async def profile(
        self,
        *,
        actor: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Bluesky user profile by handle, DID, or URL.

        Fetch a Bluesky profile: DID, handle, display name, bio, follower/following/post counts,
        and media.

        Credits: 2 (an unknown account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-profile

        Args:
            actor: Bluesky handle (e.g. 'bsky.app'), DID, or bsky.app profile URL.
        """
        body = {
            "actor": actor,
        }
        return await self._client.request("POST", "/v1/bluesky/profile", json=_drop_none(body))

    async def posts(
        self,
        *,
        actor: str,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        feed_filter: Optional[Union[Literal["posts_with_replies", "posts_no_replies", "posts_with_media", "posts_and_author_threads"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read posts from a Bluesky account feed.

        Fetch cursor-paginated posts from a Bluesky account with likes, reposts, replies,
        quotes, and embeds.

        Credits: 2 per page of up to 100 posts (an empty page, an unknown account and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-posts

        Args:
            actor: Bluesky handle, DID, or bsky.app profile URL.
            limit: Posts per page (1-100). (default 25, 1..100)
            cursor: Pagination cursor from the previous response.
            feed_filter: Feed filter mode. (default 'posts_with_replies')
        """
        body = {
            "actor": actor,
            "limit": limit,
            "cursor": cursor,
            "feed_filter": feed_filter,
        }
        return await self._client.request("POST", "/v1/bluesky/posts", json=_drop_none(body))

    async def thread(
        self,
        *,
        post: str,
        depth: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Bluesky post and its nested replies.

        Fetch a Bluesky post and flattened reply tree from a bsky.app post URL or at:// URI.

        Credits: 2 per thread (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/bluesky-thread

        Args:
            post: Bluesky post URL (bsky.app/profile/<handle>/post/<id>) or at:// URI.
            depth: Maximum reply tree depth to fetch (0-20). (default 6, 0..20)
        """
        body = {
            "post": post,
            "depth": depth,
        }
        return await self._client.request("POST", "/v1/bluesky/thread", json=_drop_none(body))


class AsyncDribbble:
    """Dribbble: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def designers(
        self,
        *,
        query: Optional[str] = None,
        location: Optional[str] = None,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Dribbble designers and agencies.

        Search Dribbble's public designer and agency directory with rates, skills, ratings, and
        portfolio links.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dribbble-designers

        Args:
            query: Skill, keyword, or specialty (e.g. 'saas', 'branding', 'webflow').
            location: Optional city or country filter.
            page: Result page (1-based). (default 1, 1..50)
        """
        body = {
            "query": query,
            "location": location,
            "page": page,
        }
        return await self._client.request("POST", "/v1/dribbble/designers", json=_drop_none(body))

    async def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Dribbble designer profile and shots.

        Fetch a Dribbble designer or studio profile and their published portfolio shots.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/dribbble-profile

        Args:
            username: Dribbble username (e.g. 'ramotion') or profile URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/dribbble/profile", json=_drop_none(body))


class AsyncFacebookPages:
    """Facebook Pages: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def page(
        self,
        *,
        page: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch public Facebook Page profile, followers and category.

        Fetch public Facebook Page profile metadata (followers, talking about, category, bio,
        avatar).

        Credits: 2 per page (an unknown or unavailable page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/facebook-page

        Args:
            page: Facebook Page handle (e.g. 'openai', 'nasa') or full https://www.facebook.com/... URL.
        """
        body = {
            "page": page,
        }
        return await self._client.request("POST", "/v1/facebook/page", json=_drop_none(body))

    async def posts(
        self,
        *,
        page: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch recent public posts from a Facebook Page.

        Fetch recent public posts (text, timestamp, reactions, permalink) and metadata from a
        Facebook Page.

        Credits: 2 per call. Facebook shows visitors who are not logged in only the page's
        latest post, so this usually returns one post (free when neither the page nor a post is
        found, and when the request fails)

        Reference: https://scrapercompany.com/docs/reference/facebook-page-posts

        Args:
            page: Facebook Page handle (e.g. 'openai') or full https://www.facebook.com/... URL.
            limit: Maximum recent public posts to return (1-50). Facebook shows visitors who are not logged
                in only the latest post, so this usually returns one. (default 20, 1..50)
        """
        body = {
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/facebook/page_posts", json=_drop_none(body))


class AsyncGeniusMusic:
    """Genius Music: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        section: Optional[Union[Literal["song", "artist", "album", "lyric", "all"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Genius songs, artists and albums, or songs by a lyric phrase.

        Search the Genius catalog by keyword for songs, artists or albums, or for songs whose
        lyrics match a phrase. Lyrics are not returned.

        Credits: 2 per call of up to 30 results (no results and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/genius-search

        Args:
            query: Song title, artist name, or lyric phrase.
            section: Result section filter. (default 'song')
            limit: Maximum hits to return (1-30). (default 10, 1..30)
        """
        body = {
            "query": query,
            "section": section,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/genius/search", json=_drop_none(body))

    async def song(
        self,
        *,
        song_id: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Genius song metadata, producers, writers, and media links.

        Fetch Genius song details: album, producers, writers, featured artists, pageviews, and
        streaming links.

        Credits: 2 (an unknown song and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/genius-song

        Args:
            song_id: Numeric Genius song ID (e.g. 10359264). (1..)
        """
        body = {
            "song_id": song_id,
        }
        return await self._client.request("POST", "/v1/genius/song", json=_drop_none(body))

    async def artist(
        self,
        *,
        artist_id: int,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Genius artist profile, socials, verification, and bio.

        Fetch Genius artist metadata, alternate names, followers, social handles, and bio by
        artist ID.

        Credits: 2 (an unknown artist and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/genius-artist

        Args:
            artist_id: Numeric Genius artist ID (e.g. 1421). (1..)
        """
        body = {
            "artist_id": artist_id,
        }
        return await self._client.request("POST", "/v1/genius/artist", json=_drop_none(body))


class AsyncGoodreads:
    """Goodreads: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Goodreads books by title, author or ISBN.

        Search Goodreads books returning book IDs, authors, average ratings, rating counts and
        covers.

        Credits: 2 per page of up to 20 books (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/goodreads-search

        Args:
            query: Book title, author name or ISBN (e.g. 'dune', 'Frank Herbert', '9780593099322').
            page: 1-based search page (1-20). (default 1, 1..20)
            limit: Books per page (1-40). (default 20, 1..40)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/goodreads/search", json=_drop_none(body))

    async def book(
        self,
        *,
        book_id_or_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch full Goodreads book details, ISBN, genres and ratings.

        Fetch full Goodreads book metadata: ISBN, page count, format, language, genres, awards
        and description.

        Credits: 2 (an unknown book and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/goodreads-book

        Args:
            book_id_or_url: Numeric Goodreads book ID (e.g. '44767458') or full
                https://www.goodreads.com/book/show/... URL.
        """
        body = {
            "book_id_or_url": book_id_or_url,
        }
        return await self._client.request("POST", "/v1/goodreads/book", json=_drop_none(body))


class AsyncInstagram:
    """Instagram: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public Instagram profile.

        One public Instagram profile: full name, biography, exact follower/following counts,
        post count, verification, avatar.

        A private account that exists answers with `private: true`. A missing account is a 404.
        Can take several seconds.

        Credits: 3 (an unknown account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-profile

        Args:
            username: An Instagram username (`@nasa`), username or profile URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/instagram/profile", json=_drop_none(body))

    async def posts(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One grid page of an Instagram profile's posts.

        The profile's post grid (~12 posts): code, caption, image, media type and post link. An
        empty grid is not charged.

        Credits: 3 per page (a private or empty profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-posts

        Args:
            username: An Instagram username or profile URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/instagram/posts", json=_drop_none(body))

    async def hashtag(
        self,
        *,
        tag: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Popular Instagram media for one hashtag.

        Popular media for one hashtag. An empty page is not charged.

        Credits: 3 per page (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-hashtag

        Args:
            tag: A hashtag (`space` or `#space`) or tag URL.
            limit: Optional cap on posts returned from this page (1-50).
        """
        body = {
            "tag": tag,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/instagram/hashtag", json=_drop_none(body))

    async def location(
        self,
        *,
        location: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Instagram media filed under one location.

        Media filed under one location id. No coordinates are returned. An empty page is not
        charged.

        Credits: 3 per page (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-location

        Args:
            location: A numeric location id or location URL.
        """
        body = {
            "location": location,
        }
        return await self._client.request("POST", "/v1/instagram/location", json=_drop_none(body))

    async def comments(
        self,
        *,
        post: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Comments on one Instagram post.

        One page of comments on a public post: text, author, likes and reply counts. An empty
        page is not charged.

        Credits: 3 per page (a post without comments and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-comments

        Args:
            post: A post shortcode or post URL.
        """
        body = {
            "post": post,
        }
        return await self._client.request("POST", "/v1/instagram/comments", json=_drop_none(body))

    async def post(
        self,
        *,
        post: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One Instagram post or reel.

        One public post or reel by shortcode or link: caption, type (photo, carousel, video,
        reel), posting time, like and comment counts, video views and duration, every image or
        video in a carousel, the owner (username, verified, followers), the tagged location and
        a reel's music. A missing or private post is a 404 and is not charged.

        Credits: 2 (a missing or private post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/instagram-post

        Args:
            post: A post or reel shortcode, or its link (instagram.com/p/<code>/, /reel/<code>/).
        """
        body = {
            "post": post,
        }
        return await self._client.request("POST", "/v1/instagram/post", json=_drop_none(body))


class AsyncKick:
    """Kick.com: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def channel(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Kick.com creator channel profile and live status.

        Fetch Kick.com channel followers, verification, bio, social handles, and current
        livestream status.

        Credits: 2 (an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kick-channel

        Args:
            slug: Kick.com channel slug (e.g. 'xqc') or full kick.com URL.
        """
        body = {
            "slug": slug,
        }
        return await self._client.request("POST", "/v1/kick/channel", json=_drop_none(body))

    async def clips(
        self,
        *,
        slug: str,
        sort: Optional[Union[Literal["view", "date"], str]] = None,
        time_range: Optional[Union[Literal["day", "week", "month", "all"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read top or recent clips for a Kick.com channel.

        Fetch top or recent clips for a Kick.com channel sorted by views or date.

        Credits: 2 per call of up to 50 clips (no clips, an unknown channel and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/kick-clips

        Args:
            slug: Kick.com channel slug (e.g. 'xqc') or full kick.com URL.
            sort: Sort clips by views or date. (default 'view')
            time_range: Time window for top clips. (default 'all')
            limit: Maximum clips to return (1-50). (default 20, 1..50)
        """
        body = {
            "slug": slug,
            "sort": sort,
            "time_range": time_range,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/kick/clips", json=_drop_none(body))

    async def livestreams(
        self,
        *,
        language: Optional[str] = None,
        category: Optional[str] = None,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top live Kick.com streams sorted by live viewer count.

        Browse active Kick.com livestreams by language and optional category sorted by live
        viewer count.

        Credits: 2 per page of up to 50 livestreams (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/kick-livestreams

        Args:
            language: 2-letter ISO language code (e.g. 'en', 'es', 'fr'). (default 'en')
            category: Optional Kick category slug filter (e.g. 'just-chatting').
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Livestreams per page (1-50). (default 20, 1..50)
        """
        body = {
            "language": language,
            "category": category,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/kick/livestreams", json=_drop_none(body))


class AsyncLetterboxd:
    """Letterboxd: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Letterboxd films by title keyword.

        Search Letterboxd movies by title keyword with release years, directors, slugs, and
        URLs.

        Credits: 2 per page of up to 50 films (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/letterboxd-search

        Args:
            query: Movie title keyword to search.
            page: 1-based page number (1-50). (default 1, 1..50)
            limit: Films per page (1-50). (default 20, 1..50)
        """
        body = {
            "query": query,
            "page": page,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/letterboxd/search", json=_drop_none(body))

    async def film(
        self,
        *,
        slug: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Letterboxd film metadata, ratings, cast, and IMDb/TMDB links.

        Fetch complete Letterboxd movie profile: rating, rating/review counts, runtime, genres,
        directors, cast, studios, and synopsis.

        Credits: 2 (an unknown film and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/letterboxd-film

        Args:
            slug: Letterboxd film slug (e.g. 'dune-part-two') or full letterboxd.com/film/... URL.
        """
        body = {
            "slug": slug,
        }
        return await self._client.request("POST", "/v1/letterboxd/film", json=_drop_none(body))


class AsyncLinktree:
    """Linktree: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Linktree creator profile, links, socials, and emails.

        Extract all published links, social accounts, bio, verification badge, and emails from a
        public linktr.ee profile.

        Credits: 2 (an unknown profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/linktree-profile

        Args:
            username: Linktree handle (e.g. 'mrbeast', '@mrbeast') or full https://linktr.ee/<handle> URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/linktree/profile", json=_drop_none(body))


class AsyncPexels:
    """Pexels: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def photos(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        orientation: Optional[Union[Literal["landscape", "portrait", "square"], str]] = None,
        size: Optional[Union[Literal["large", "medium", "small"], str]] = None,
        color: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Pexels free stock photos.

        Search Pexels stock photos with orientation, size, and hex color filters.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pexels-photos

        Args:
            query: Photo search query.
            page: Result page (1-based). (default 1, 1..100)
            orientation: Optional photo orientation.
            size: Optional minimum resolution tier.
            color: Optional color name or hex code (e.g. 'blue' or '0044ff').
        """
        body = {
            "query": query,
            "page": page,
            "orientation": orientation,
            "size": size,
            "color": color,
        }
        return await self._client.request("POST", "/v1/pexels/photos", json=_drop_none(body))

    async def videos(
        self,
        *,
        query: str,
        page: Optional[int] = None,
        orientation: Optional[Union[Literal["landscape", "portrait", "square"], str]] = None,
        size: Optional[Union[Literal["large", "medium", "small"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Pexels free stock videos.

        Search Pexels stock videos with MP4 stream URLs, thumbnails, duration, FPS, and
        photographer metadata.

        Credits: 2 per page (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pexels-videos

        Args:
            query: Video search query.
            page: Result page (1-based). (default 1, 1..100)
            orientation: Optional video orientation.
            size: Optional resolution tier.
        """
        body = {
            "query": query,
            "page": page,
            "orientation": orientation,
            "size": size,
        }
        return await self._client.request("POST", "/v1/pexels/videos", json=_drop_none(body))


class AsyncPinterest:
    """Pinterest: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        bookmark: Optional[str] = None,
        page_size: Optional[int] = None,
        include_promoted: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Pinterest pins by keyword with cursor pagination.

        Search Pinterest pins by keyword, returning images, domains, outbound links, pinner,
        board, and next bookmark.

        Credits: 2 per page of up to 50 pins (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-search

        Args:
            query: Search keyword or phrase.
            bookmark: Cursor bookmark from the previous page.
            page_size: Pins per page (1-50). (default 25, 1..50)
            include_promoted: Include promoted/sponsored pins when true. (default false)
        """
        body = {
            "query": query,
            "bookmark": bookmark,
            "page_size": page_size,
            "include_promoted": include_promoted,
        }
        return await self._client.request("POST", "/v1/pinterest/search", json=_drop_none(body))

    async def pin(
        self,
        *,
        pin: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Pinterest pin in full by ID or URL.

        Fetch full details for one Pinterest pin from its numeric ID or URL.

        Credits: 2 (an unknown pin and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-pin

        Args:
            pin: Numeric Pinterest pin ID or full pin URL.
        """
        body = {
            "pin": pin,
        }
        return await self._client.request("POST", "/v1/pinterest/pin", json=_drop_none(body))

    async def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Pinterest user profile.

        Fetch a public Pinterest user profile: full name, bio, website, follower/pin/board
        counts, and monthly views.

        Credits: 2 (an unknown user and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-profile

        Args:
            username: Pinterest username or profile URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/pinterest/profile", json=_drop_none(body))

    async def user_pins(
        self,
        *,
        username: str,
        bookmark: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List pins published by a Pinterest user.

        Fetch cursor-paginated pins published by a Pinterest username or profile URL.

        Credits: 2 per page of up to 50 pins (an empty page, an unknown user and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/pinterest-user-pins

        Args:
            username: Pinterest username or profile URL.
            bookmark: Cursor bookmark from the previous page.
            page_size: Pins per page (1-50). (default 25, 1..50)
        """
        body = {
            "username": username,
            "bookmark": bookmark,
            "page_size": page_size,
        }
        return await self._client.request("POST", "/v1/pinterest/user-pins", json=_drop_none(body))


class AsyncPodcasts:
    """Apple Podcasts: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        country: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Apple Podcasts shows and retrieve RSS feed URLs.

        Search Apple Podcasts shows by keyword and country with publisher name, RSS feed URL,
        genres, and episode counts.

        Credits: 2 per call of up to 100 podcasts (no match and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/podcasts-search

        Args:
            query: Podcast title, topic, or host keyword (e.g. 'startup', 'ai', 'finance').
            country: 2-letter ISO storefront country code (e.g. 'US', 'GB', 'CA'). (default 'US')
            limit: Maximum podcasts to return (1-100). (default 25, 1..100)
        """
        body = {
            "query": query,
            "country": country,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/podcasts/search", json=_drop_none(body))

    async def lookup(
        self,
        *,
        podcast_id: int,
        country: Optional[str] = None,
        episodes_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Look up an Apple Podcasts show and its recent episodes by podcast ID.

        Fetch an Apple Podcasts show profile, RSS feed URL, and recent episodes with audio links
        by podcast ID.

        Credits: 2 (an unknown podcast and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/podcasts-lookup

        Args:
            podcast_id: Numeric Apple Podcasts show ID (e.g. 1236907421). (1..)
            country: 2-letter ISO storefront country code. (default 'US')
            episodes_limit: Maximum recent episodes to include (0-50). (default 10, 0..50)
        """
        body = {
            "podcast_id": podcast_id,
            "country": country,
            "episodes_limit": episodes_limit,
        }
        return await self._client.request("POST", "/v1/podcasts/lookup", json=_drop_none(body))


class AsyncSnapchat:
    """Snapchat: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Snapchat creator or brand profile.

        Fetch public Snapchat profile metadata (followers, bio, category, location, website,
        verified).

        Credits: 2 (an unknown or private profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/snapchat-profile

        Args:
            username: Snapchat public username (e.g. 'mrbeast') or https://www.snapchat.com/add/... URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/snapchat/profile", json=_drop_none(body))

    async def spotlight(
        self,
        *,
        username: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch public Snapchat Spotlight highlights for a creator.

        Fetch public Snapchat Spotlight highlights (thumbnails, media URLs, snap counts) and
        profile metadata.

        Credits: 2 per creator (free when neither the profile nor a highlight is found, and when
        the request fails)

        Reference: https://scrapercompany.com/docs/reference/snapchat-spotlight

        Args:
            username: Snapchat public username or profile URL.
            limit: Maximum Spotlight highlights to return (1-50). (default 20, 1..50)
        """
        body = {
            "username": username,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/snapchat/spotlight", json=_drop_none(body))


class AsyncSoundcloud:
    """SoundCloud: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def user(
        self,
        *,
        username_or_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a SoundCloud artist or creator profile.

        Fetch SoundCloud creator profile (followers, track count, likes, city, verified,
        avatar).

        Credits: 2 (an unknown creator and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/soundcloud-user

        Args:
            username_or_url: SoundCloud username (e.g. 'billieeilish') or https://soundcloud.com/... URL.
        """
        body = {
            "username_or_url": username_or_url,
        }
        return await self._client.request("POST", "/v1/soundcloud/user", json=_drop_none(body))

    async def track(
        self,
        *,
        track_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch SoundCloud track metadata and play/like/repost stats.

        Fetch SoundCloud track playback count, likes, reposts, comments, genre, duration and
        artwork.

        Credits: 2 (an unknown track and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/soundcloud-track

        Args:
            track_url: Full https://soundcloud.com/<artist>/<track> URL or '<artist>/<track>' path.
        """
        body = {
            "track_url": track_url,
        }
        return await self._client.request("POST", "/v1/soundcloud/track", json=_drop_none(body))


class AsyncSpotify:
    """Spotify: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def artist(
        self,
        *,
        artist: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify artist metadata and top tracks.

        Fetch Spotify artist profile and top 10 tracks by artist ID, URI or URL.

        Credits: 2 (an unknown artist and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-artist

        Args:
            artist: Spotify 22-char artist ID (e.g. '06HL4z0CvFAxyc27GXpf02'), spotify:artist:... URI or
                open.spotify.com/artist/... URL.
        """
        body = {
            "artist": artist,
        }
        return await self._client.request("POST", "/v1/spotify/artist", json=_drop_none(body))

    async def track(
        self,
        *,
        track: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify track metadata, artists, release date and preview URL.

        Fetch Spotify track metadata by track ID, URI or URL.

        Credits: 2 (an unknown track and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-track

        Args:
            track: Spotify 22-char track ID, spotify:track:... URI or open.spotify.com/track/... URL.
        """
        body = {
            "track": track,
        }
        return await self._client.request("POST", "/v1/spotify/track", json=_drop_none(body))

    async def album(
        self,
        *,
        album: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify album metadata and full tracklist.

        Fetch Spotify album metadata, release date and complete tracklist by album ID, URI or
        URL.

        Credits: 2 (an unknown album and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-album

        Args:
            album: Spotify 22-char album ID, spotify:album:... URI or open.spotify.com/album/... URL.
        """
        body = {
            "album": album,
        }
        return await self._client.request("POST", "/v1/spotify/album", json=_drop_none(body))

    async def playlist(
        self,
        *,
        playlist: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch Spotify playlist metadata and tracklist.

        Fetch Spotify playlist curator, cover art and tracks by playlist ID, URI or URL.

        Credits: 2 (an unknown playlist and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/spotify-playlist

        Args:
            playlist: Spotify 22-char playlist ID, spotify:playlist:... URI or open.spotify.com/playlist/...
                URL.
            limit: Maximum tracks to return (1-100). (default 100, 1..100)
        """
        body = {
            "playlist": playlist,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/spotify/playlist", json=_drop_none(body))


class AsyncSteam:
    """Steam: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        sort: Optional[Union[Literal["relevance", "reviews", "released", "price_asc", "price_desc", "name"], str]] = None,
        country: Optional[str] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Steam games and software with prices, discounts, and review scores.

        Search the Steam Store catalog with sorting, country pricing, discounts, platforms, and
        review summaries.

        Credits: 2 per page of up to 50 apps (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/steam-search

        Args:
            query: Game title, publisher, or keyword.
            sort: Sort order. (default 'relevance')
            country: 2-letter ISO store country code for regional pricing (e.g. 'US', 'GB', 'DE'). (default
                'US')
            language: Steam store language (e.g. 'english', 'french', 'german'). (default 'english')
            page: 1-based page number (1-200). (default 1, 1..200)
            per_page: Results per page (1-50). (default 25, 1..50)
        """
        body = {
            "query": query,
            "sort": sort,
            "country": country,
            "language": language,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/steam/search", json=_drop_none(body))

    async def app(
        self,
        *,
        app_id: str,
        country: Optional[str] = None,
        language: Optional[str] = None,
        include_players: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read full Steam game details, pricing, Metacritic, and live player count.

        Fetch full Steam app metadata: developers, publishers, price/discount, genres,
        Metacritic, DLC count, and live concurrent players.

        Credits: 2 (an unknown app and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/steam-app

        Args:
            app_id: Numeric Steam App ID (e.g. '1145360') or store.steampowered.com/app URL.
            country: 2-letter ISO store country code for regional pricing. (default 'US')
            language: Steam store language. (default 'english')
            include_players: Include live concurrent Steam player count when true. (default true)
        """
        body = {
            "app_id": app_id,
            "country": country,
            "language": language,
            "include_players": include_players,
        }
        return await self._client.request("POST", "/v1/steam/app", json=_drop_none(body))

    async def reviews(
        self,
        *,
        app_id: str,
        sort: Optional[Union[Literal["helpful", "recent", "funny"], str]] = None,
        language: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read Steam Community player reviews for a game.

        Fetch paginated Steam user reviews with recommendation verdict, hours played,
        helpful/funny votes, and text.

        Credits: 2 per page of up to 20 reviews (an empty page, an unknown app and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/steam-reviews

        Args:
            app_id: Numeric Steam App ID (e.g. '1145360') or store.steampowered.com/app URL.
            sort: Review sort order ('helpful', 'recent', or 'funny'). (default 'helpful')
            language: Review language (e.g. 'english', 'all'). (default 'english')
            page: 1-based page number (1-100). (default 1, 1..100)
            per_page: Reviews per page (1-20). (default 10, 1..20)
        """
        body = {
            "app_id": app_id,
            "sort": sort,
            "language": language,
            "page": page,
            "per_page": per_page,
        }
        return await self._client.request("POST", "/v1/steam/reviews", json=_drop_none(body))


class AsyncSubstack:
    """Substack: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def search(
        self,
        *,
        query: str,
        page: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Search Substack publications by keyword.

        Search Substack publications by keyword with author, custom domain, and ranking info.

        Credits: 2 per page (no matches and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-search

        Args:
            query: Keyword or topic to search Substack publications.
            page: Zero-based page index. (default 0, 0..50)
        """
        body = {
            "query": query,
            "page": page,
        }
        return await self._client.request("POST", "/v1/substack/search", json=_drop_none(body))

    async def posts(
        self,
        *,
        publication: str,
        sort: Optional[Union[Literal["new", "top"], str]] = None,
        search: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List posts from a Substack publication or custom domain.

        List archive posts for a Substack handle (``lenny``) or custom domain
        (``lennysnewsletter.com``).

        Credits: 2 per page of up to 50 posts (an empty page, an unknown publication and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-posts

        Args:
            publication: Substack handle (e.g. 'lenny'), subdomain, or custom domain (e.g.
                'lennysnewsletter.com').
            sort: Archive order: 'new' (newest first) or 'top' (most popular). (default 'new')
            search: Optional keyword filter within this publication's archive.
            cursor: Pagination cursor returned as next_cursor from the previous page.
            limit: Posts per page (1-50). (default 12, 1..50)
        """
        body = {
            "publication": publication,
            "sort": sort,
            "search": search,
            "cursor": cursor,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/substack/posts", json=_drop_none(body))

    async def post(
        self,
        *,
        url: Optional[str] = None,
        publication: Optional[str] = None,
        slug: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one Substack article in full (HTML and plain text).

        Fetch a single Substack article by full URL or ``(publication, slug)``.

        Credits: 2 (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-post

        Args:
            url: Full Substack post URL (works on *.substack.com and custom domains).
            publication: Publication handle or custom domain when passing a bare slug.
            slug: Post slug (the segment after /p/) when url is omitted.
        """
        body = {
            "url": url,
            "publication": publication,
            "slug": slug,
        }
        return await self._client.request("POST", "/v1/substack/post", json=_drop_none(body))

    async def comments(
        self,
        *,
        publication: str,
        post_id: int,
        sort: Optional[Union[Literal["best_first", "newest_first"], str]] = None,
        all_comments: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read discussion comments on a Substack post.

        Fetch public discussion comments on a Substack post.

        Credits: 2 per post (a post with no comments and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/substack-comments

        Args:
            publication: Publication handle or custom domain.
            post_id: Numeric Substack post ID (returned by /v1/substack/posts or /v1/substack/post). (1..)
            sort: Comment sort order. (default 'best_first')
            all_comments: Include nested reply threads when true. (default false)
        """
        body = {
            "publication": publication,
            "post_id": post_id,
            "sort": sort,
            "all_comments": all_comments,
        }
        return await self._client.request("POST", "/v1/substack/comments", json=_drop_none(body))


class AsyncTelegram:
    """Telegram: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def channel(
        self,
        *,
        channel: str,
        before: Optional[int] = None,
        after: Optional[int] = None,
        query: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a public Telegram channel's info and paginated messages.

        Fetch public channel metadata and one page of up to 20 posts from ``t.me/s/<channel>``.

        Pass a channel handle (``durov`` or ``@durov``) or URL
        (``https://t.me/durov``). Paginate older posts with ``before`` using the
        ``next_before`` ID from the previous response, or filter messages inside
        the channel with ``query``. Empty pages are not billed.

        Credits: 2 per page of up to 20 posts (an empty page, an unknown channel and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/telegram-channel

        Args:
            channel: Telegram channel handle (e.g. 'durov' or '@durov') or public URL (e.g.
                'https://t.me/durov').
            before: Return posts older than this message ID (pass next_before from the previous page).
            after: Return posts newer than this message ID.
            query: Optional keyword to filter messages inside this channel.
        """
        body = {
            "channel": channel,
            "before": before,
            "after": after,
            "query": query,
        }
        return await self._client.request("POST", "/v1/telegram/channel", json=_drop_none(body))

    async def post(
        self,
        *,
        url: Optional[str] = None,
        channel: Optional[str] = None,
        post_id: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read one public Telegram channel post by URL or channel + ID.

        Fetch one public Telegram post with text, HTML, views, media URLs, links, and reply
        info.

        Credits: 2 (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/telegram-post

        Args:
            url: Public Telegram post URL (e.g. 'https://t.me/durov/575') or '<channel>/<id>' reference.
            channel: Telegram channel handle when url is omitted.
            post_id: Numeric message ID when url is omitted.
        """
        body = {
            "url": url,
            "channel": channel,
            "post_id": post_id,
        }
        return await self._client.request("POST", "/v1/telegram/post", json=_drop_none(body))


class AsyncThreads:
    """Meta Threads: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def profile(
        self,
        *,
        username: str,
        posts_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Meta Threads profile and recent posts.

        Fetch public Meta Threads profile metadata (followers, bio, verified, links) and recent
        thread posts.

        Credits: 2 per profile (an unknown or private profile and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/threads-profile

        Args:
            username: Meta Threads username (e.g. 'zuck', '@openai') or full https://www.threads.com/@... URL.
            posts_limit: Maximum recent posts to include (1-50). (default 20, 1..50)
        """
        body = {
            "username": username,
            "posts_limit": posts_limit,
        }
        return await self._client.request("POST", "/v1/threads/profile", json=_drop_none(body))

    async def post(
        self,
        *,
        post_url: str,
        replies_limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Meta Threads post and its visible replies.

        Fetch a public Meta Threads post (text, likes, replies, reposts) and visible public
        replies by URL.

        Credits: 2 per post with its visible direct replies (a missing post returns `post: null`
        and is free, as are failed requests)

        Reference: https://scrapercompany.com/docs/reference/threads-post

        Args:
            post_url: Full Meta Threads post URL (https://www.threads.com/@user/post/<code>).
            replies_limit: Maximum visible replies to return (1-50). (default 25, 1..50)
        """
        body = {
            "post_url": post_url,
            "replies_limit": replies_limit,
        }
        return await self._client.request("POST", "/v1/threads/post", json=_drop_none(body))


class AsyncTiktok:
    """TikTok: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def video(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TikTok video's metadata, counts and media.

        One public TikTok video.

        Returns the description, create time, media URLs with width, height and duration,
        covers, play, like, comment and share counts, hashtags, and the author and music. A
        missing video is a 404. A temporary failure is a 503 with Retry-After.

        Credits: 2 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-video

        Args:
            url: A TikTok video URL or its numeric id.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/tiktok/video", json=_drop_none(body))

    async def profile(
        self,
        *,
        handle: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TikTok profile and its recent videos.

        A profile's public fields and recent videos.

        Returns the unique id, nickname, signature, verification, avatar and
        follower, following, heart and video counts. A missing profile is a
        404. A temporary failure is a 503 with Retry-After.

        Credits: 3 held, usually 2 charged; a missing account and failed requests are free

        Reference: https://scrapercompany.com/docs/reference/tiktok-profile

        Args:
            handle: A TikTok handle, with or without `@`.
        """
        body = {
            "handle": handle,
        }
        return await self._client.request("POST", "/v1/tiktok/profile", json=_drop_none(body))

    async def search(
        self,
        *,
        q: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """TikTok search results for a query.

        Videos for a TikTok search, and users when TikTok returns any.

        Slower than the video and profile routes. An empty result is returned and not billed. A
        temporary failure is a 503 with Retry-After. A bad query is a 422.

        Credits: 3 (an empty answer and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-search

        Args:
            q: Search query, as typed in TikTok's box.
        """
        body = {
            "q": q,
        }
        return await self._client.request("POST", "/v1/tiktok/search", json=_drop_none(body))

    async def hashtag(
        self,
        *,
        name: str,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One hashtag's header and recent videos.

        A hashtag's header (title, description, video and view counts) and its recent videos. An
        answer with no videos is not billed. A temporary failure is a 503 with Retry-After.

        Credits: 3 (a hashtag with no videos, a missing one and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-hashtag

        Args:
            name: Hashtag name, with or without `#`.
            limit: Optional cap on videos returned from this page (1-50).
        """
        body = {
            "name": name,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/tiktok/hashtag", json=_drop_none(body))

    async def comments(
        self,
        *,
        url: str,
        cursor: Optional[int] = None,
        count: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One TikTok video's comments.

        A video's top-level comments (text, author, likes, replies, pinned and creator flags).
        Pass `cursor` from a previous answer to paginate. An empty list is returned and not
        billed. A missing video is a 404. A temporary failure is a 503 with Retry-After.

        Credits: 3 (no comments, a missing video and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-comments

        Args:
            url: A TikTok video URL or its numeric id.
            cursor: Pagination offset from a previous response's `cursor`. (default 0, 0..)
            count: Comments per page (1-50, default 20). (default 20, 1..50)
        """
        body = {
            "url": url,
            "cursor": cursor,
            "count": count,
        }
        return await self._client.request("POST", "/v1/tiktok/comments", json=_drop_none(body))

    async def music(
        self,
        *,
        url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Posts using one TikTok sound.

        Posts using one sound, with the sound's own metadata.

        An empty list is returned and not billed. A missing sound is a 404. A temporary failure
        is a 503 with Retry-After.

        Credits: 3 per page (an empty list, an unknown sound and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-music

        Args:
            url: A TikTok music/sound URL or its numeric id.
        """
        body = {
            "url": url,
        }
        return await self._client.request("POST", "/v1/tiktok/music", json=_drop_none(body))

    async def location(
        self,
        *,
        place: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Posts filed under one TikTok place.

        Posts filed under one place tag. The answer carries no coordinates: the place is the
        input, echoed in `location.place`.

        An empty list is returned and not billed.

        Credits: 3 per page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-location

        Args:
            place: A place tag (`newyork`) or a TikTok tag URL with `?location=true`.
        """
        body = {
            "place": place,
        }
        return await self._client.request("POST", "/v1/tiktok/location", json=_drop_none(body))

    async def users(
        self,
        *,
        handle: str,
        kind: Optional[Union[Literal["followers", "following"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a TikTok profile's followers or following.

        One page of a public account's `followers` or `following` list.

        Each user carries reach counts. A private or missing profile is a 404/422 as the profile
        route maps it. An empty list is not billed.

        Credits: 3 per page (an empty list and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/tiktok-users

        Args:
            handle: A TikTok handle, with or without `@`.
            kind: Which list to read. (default 'followers')
        """
        body = {
            "handle": handle,
            "kind": kind,
        }
        return await self._client.request("POST", "/v1/tiktok/users", json=_drop_none(body))


class AsyncTruthSocial:
    """Truth Social: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def profile(
        self,
        *,
        username: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a public Truth Social user profile.

        Fetch public Truth Social profile metadata (followers, following, statuses, verified,
        bio).

        Credits: 2 (an unknown account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/truthsocial-profile

        Args:
            username: Truth Social username (e.g. 'realDonaldTrump') or profile URL.
        """
        body = {
            "username": username,
        }
        return await self._client.request("POST", "/v1/truthsocial/profile", json=_drop_none(body))

    async def posts(
        self,
        *,
        username: str,
        limit: Optional[int] = None,
        max_id: Optional[str] = None,
        exclude_replies: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch public posts (Truths) from a Truth Social user timeline.

        Fetch Truth Social user posts with likes, retruths, replies, media and cursor
        pagination.

        Credits: 2 per page of up to 40 posts (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/truthsocial-posts

        Args:
            username: Truth Social username or profile URL.
            limit: Posts per page (1-40). (default 20, 1..40)
            max_id: Optional pagination cursor (next_max_id from previous page).
            exclude_replies: When true, omit reply posts. (default false)
        """
        body = {
            "username": username,
            "limit": limit,
            "max_id": max_id,
            "exclude_replies": exclude_replies,
        }
        return await self._client.request("POST", "/v1/truthsocial/posts", json=_drop_none(body))

    async def post(
        self,
        *,
        post_id_or_url: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Fetch a single Truth Social post by ID or URL.

        Fetch text, likes, retruths, replies and media attachments for a Truth Social post.

        Credits: 2 (an unknown post and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/truthsocial-post

        Args:
            post_id_or_url: Numeric Truth Social post ID or https://truthsocial.com/@user/posts/<id> URL.
        """
        body = {
            "post_id_or_url": post_id_or_url,
        }
        return await self._client.request("POST", "/v1/truthsocial/post", json=_drop_none(body))


class AsyncTwitch:
    """Twitch: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def games(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top live Twitch games and categories.

        Fetch cursor-paginated top live games and categories on Twitch with viewer and
        broadcaster counts.

        Credits: 2 per page of up to 100 games (an empty page and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-games

        Args:
            limit: Games per page (1-100). (default 20, 1..100)
            cursor: Pagination cursor from the previous page.
        """
        body = {
            "limit": limit,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/twitch/games", json=_drop_none(body))

    async def streams(
        self,
        *,
        game: Optional[str] = None,
        language: Optional[str] = None,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List live Twitch streams globally or by game.

        Fetch cursor-paginated live Twitch streams globally or filtered by game name and
        language.

        Credits: 2 per page of up to 100 streams (an empty page, an unknown game and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-streams

        Args:
            game: Optional exact Twitch game or category name (e.g. 'Just Chatting').
            language: Optional ISO language code (e.g. 'EN', 'ES', 'JP').
            limit: Streams per page (1-100). (default 20, 1..100)
            cursor: Pagination cursor from the previous page.
        """
        body = {
            "game": game,
            "language": language,
            "limit": limit,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/twitch/streams", json=_drop_none(body))

    async def channel(
        self,
        *,
        channel: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read a Twitch channel profile and live status.

        Fetch a Twitch channel's followers, bio, partner/affiliate status, live stream info, and
        last broadcast.

        Credits: 2 (an unknown channel and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-channel

        Args:
            channel: Twitch channel login (e.g. 'shroud') or twitch.tv URL.
        """
        body = {
            "channel": channel,
        }
        return await self._client.request("POST", "/v1/twitch/channel", json=_drop_none(body))

    async def clips(
        self,
        *,
        channel: str,
        period: Optional[Union[Literal["LAST_DAY", "LAST_WEEK", "LAST_MONTH", "ALL_TIME"], str]] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List top clips for a Twitch channel.

        Fetch top clips for a Twitch channel filtered by period (LAST_DAY, LAST_WEEK,
        LAST_MONTH, ALL_TIME).

        Credits: 2 per call of up to 100 clips (no clips, an unknown channel and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/twitch-clips

        Args:
            channel: Twitch channel login or URL.
            period: Clip time range. (default 'LAST_WEEK')
            limit: Clips to return (1-100). (default 20, 1..100)
        """
        body = {
            "channel": channel,
            "period": period,
            "limit": limit,
        }
        return await self._client.request("POST", "/v1/twitch/clips", json=_drop_none(body))


class AsyncX:
    """X: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def user(
        self,
        *,
        handle: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public X profile.

        One public X profile: name, bio, exact follower/following/tweet counts, verification,
        avatar and banner. A missing or suspended account is a 404.

        Credits: 2 per profile (an unknown or suspended account and failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/x-user

        Args:
            handle: An X handle (`@NASA`), handle or profile URL.
        """
        body = {
            "handle": handle,
        }
        return await self._client.request("POST", "/v1/x/user", json=_drop_none(body))

    async def tweets(
        self,
        *,
        handle: str,
        count: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One page of a public X account's tweets.

        One page of an account's tweets, newest first, each with its
        author and exact like/retweet/reply/view counts. Page with
        `next_cursor`. An empty page is not charged.

        Credits: 2 to 15 per page of tweets, depending on how the page was answered;
        `x-credits-charged` shows what a call cost (an empty page, an unknown account and failed
        requests are free)

        Reference: https://scrapercompany.com/docs/reference/x-tweets

        Args:
            handle: An X handle (`@NASA`), handle or profile URL.
            count: Tweets per page (1-100). (default 20, 1..100)
            cursor: `next_cursor` from a previous answer of this route.
        """
        body = {
            "handle": handle,
            "count": count,
            "cursor": cursor,
        }
        return await self._client.request("POST", "/v1/x/tweets", json=_drop_none(body))


class AsyncZalo:
    """Zalo: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def oa(
        self,
        *,
        target: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """One public Zalo Official Account by URL, OA id or slug.

        One public Zalo Official Account (OA), read logged out.

        Give a zalo.me OA URL, a numeric OA id or an OA slug. A public OA answers status
        "public" with its OA id, name, verified flag, category, description, avatar, QR image,
        and the address and working hours it publishes. Personal profiles, group invites and
        unknown targets redirect Zalo to its login wall and answer status "login_required" with
        no profile fields: private conversations, contacts and group rosters need a logged-in
        account and are never scraped. Only a public record is charged.

        Credits: 2 for a public account (a login-walled or unknown target and failed requests
        are free)

        Reference: https://scrapercompany.com/docs/reference/zalo-oa

        Args:
            target: A zalo.me OA URL (https://zalo.me/<slug-or-id>), a numeric Official Account id (10-24
                digits) or an OA slug. Personal numbers and group invite links are not public and answer
                login_required.
        """
        body = {
            "target": target,
        }
        return await self._client.request("POST", "/v1/zalo/oa", json=_drop_none(body))
