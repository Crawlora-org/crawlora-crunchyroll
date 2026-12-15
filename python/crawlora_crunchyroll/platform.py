"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class CrunchyrollClient(CrawloraClient):
    """Synchronous Crunchyroll API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-crunchyroll-python/0.1.0')
        super().__init__(*args, **kwargs)

    def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def browse_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-browse-index', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    def episode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-episode', params, response_type=response_type, timeout=timeout, headers=headers)

    def episodes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-episodes', params, response_type=response_type, timeout=timeout, headers=headers)

    def home_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-home-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_artist_concerts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-artist-concerts', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_artist_videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-artist-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_artists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-artists', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_concerts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-concerts', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_featured(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-featured', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-music-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def objects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-objects', params, response_type=response_type, timeout=timeout, headers=headers)

    def previous_episode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-previous-episode', params, response_type=response_type, timeout=timeout, headers=headers)

    def rating(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-rating', params, response_type=response_type, timeout=timeout, headers=headers)

    def release_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-release-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def seasonal_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-seasonal-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    def seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-series', params, response_type=response_type, timeout=timeout, headers=headers)

    def series_mapping(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-series-mapping', params, response_type=response_type, timeout=timeout, headers=headers)

    def similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-similar', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap_urls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-sitemap-urls', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

    def sub_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-sub-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def up_next(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('crunchyroll-up-next', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncCrunchyrollClient(AsyncCrawloraClient):
    """Asynchronous Crunchyroll API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-crunchyroll-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def browse_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-browse-index', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    async def episode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-episode', params, response_type=response_type, timeout=timeout, headers=headers)

    async def episodes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-episodes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def home_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-home-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_artist_concerts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-artist-concerts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_artist_videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-artist-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_artists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-artists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_concerts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-concerts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_featured(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-featured', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-music-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def objects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-objects', params, response_type=response_type, timeout=timeout, headers=headers)

    async def previous_episode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-previous-episode', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rating(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-rating', params, response_type=response_type, timeout=timeout, headers=headers)

    async def release_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-release-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def seasonal_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-seasonal-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    async def seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-series', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series_mapping(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-series-mapping', params, response_type=response_type, timeout=timeout, headers=headers)

    async def similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-similar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap_urls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-sitemap-urls', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sub_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-sub-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def up_next(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('crunchyroll-up-next', params, response_type=response_type, timeout=timeout, headers=headers)
