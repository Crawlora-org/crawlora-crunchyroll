from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCrunchyrollUpNextResponseDoc = TypedDict('ModelCrunchyrollUpNextResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollUpNextResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollUpNextResponse = TypedDict('ModelCrunchyrollUpNextResponse', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'up_next': NotRequired[ModelCrunchyrollUpNext],
}, total=False)

ModelCrunchyrollUpNext = TypedDict('ModelCrunchyrollUpNext', {
    'fully_watched': NotRequired[bool],
    'never_watched': NotRequired[bool],
    'panel': NotRequired[ModelCrunchyrollPanel],
    'playhead': NotRequired[int],
    'shortcut': NotRequired[bool],
}, total=False)

ModelCrunchyrollPanel = TypedDict('ModelCrunchyrollPanel', {
    'channel_id': NotRequired[str],
    'description': NotRequired[str],
    'episode_metadata': NotRequired[ModelCrunchyrollEpisodeFields],
    'external_id': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, list[list[ModelCrunchyrollImage]]]],
    'images_localized': NotRequired[dict[str, ModelCrunchyrollLocalizedImage]],
    'language_presentation': NotRequired[ModelCrunchyrollLanguagePresentation],
    'last_public': NotRequired[str],
    'linked_resource_key': NotRequired[str],
    'new': NotRequired[bool],
    'promo_description': NotRequired[str],
    'promo_title': NotRequired[str],
    'rating': NotRequired[ModelCrunchyrollStarRating],
    'search_metadata': NotRequired[ModelCrunchyrollSearchMetadata],
    'series_metadata': NotRequired[ModelCrunchyrollSeriesMetadata],
    'slug': NotRequired[str],
    'slug_title': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelCrunchyrollSeriesMetadata = TypedDict('ModelCrunchyrollSeriesMetadata', {
    'audio_locales': NotRequired[list[str]],
    'availability_notes': NotRequired[str],
    'availability_status': NotRequired[str],
    'awards': NotRequired[list[ModelCrunchyrollAward]],
    'content_descriptors': NotRequired[list[str]],
    'content_descriptors_with_symbol': NotRequired[list[ModelCrunchyrollContentDescriptor]],
    'episode_count': NotRequired[int],
    'extended_description': NotRequired[str],
    'extended_maturity_rating': NotRequired[ModelCrunchyrollMaturityRating],
    'is_dubbed': NotRequired[bool],
    'is_mature': NotRequired[bool],
    'is_simulcast': NotRequired[bool],
    'is_subbed': NotRequired[bool],
    'language_presentation': NotRequired[ModelCrunchyrollLanguagePresentation],
    'linked_guid': NotRequired[str],
    'mature_blocked': NotRequired[bool],
    'maturity_ratings': NotRequired[list[str]],
    'season_count': NotRequired[int],
    'series_launch_year': NotRequired[int],
    'subtitle_locales': NotRequired[list[str]],
    'tenant_categories': NotRequired[list[str]],
}, total=False)

ModelCrunchyrollLanguagePresentation = TypedDict('ModelCrunchyrollLanguagePresentation', {
    'audio_locale': NotRequired[str],
    'audio_notation': NotRequired[str],
    'audio_notation_reason': NotRequired[str],
    'is_original_audio': NotRequired[bool],
    'text_locale': NotRequired[str],
    'text_notation': NotRequired[str],
    'text_notation_reason': NotRequired[str],
}, total=False)

ModelCrunchyrollMaturityRating = TypedDict('ModelCrunchyrollMaturityRating', {
    'level': NotRequired[str],
    'rating': NotRequired[str],
    'system': NotRequired[str],
}, total=False)

ModelCrunchyrollContentDescriptor = TypedDict('ModelCrunchyrollContentDescriptor', {
    'label': NotRequired[str],
}, total=False)

ModelCrunchyrollAward = TypedDict('ModelCrunchyrollAward', {
    'icon_url': NotRequired[str],
    'is_current_award': NotRequired[bool],
    'is_winner': NotRequired[bool],
    'text': NotRequired[str],
}, total=False)

ModelCrunchyrollSearchMetadata = TypedDict('ModelCrunchyrollSearchMetadata', {
    'popularity_score': NotRequired[float],
    'rank': NotRequired[int],
    'score': NotRequired[float],
}, total=False)

ModelCrunchyrollStarRating = TypedDict('ModelCrunchyrollStarRating', {
    '1s': NotRequired[ModelCrunchyrollRatingBucket],
    '2s': NotRequired[ModelCrunchyrollRatingBucket],
    '3s': NotRequired[ModelCrunchyrollRatingBucket],
    '4s': NotRequired[ModelCrunchyrollRatingBucket],
    '5s': NotRequired[ModelCrunchyrollRatingBucket],
    'average': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollRatingBucket = TypedDict('ModelCrunchyrollRatingBucket', {
    'displayed': NotRequired[str],
    'percentage': NotRequired[int],
    'unit': NotRequired[str],
}, total=False)

ModelCrunchyrollLocalizedImage = TypedDict('ModelCrunchyrollLocalizedImage', {
    'behavior': NotRequired[str],
    'locale': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCrunchyrollImage = TypedDict('ModelCrunchyrollImage', {
    'height': NotRequired[int],
    'source': NotRequired[str],
    'type': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelCrunchyrollEpisodeFields = TypedDict('ModelCrunchyrollEpisodeFields', {
    'ad_breaks': NotRequired[list[ModelCrunchyrollAdBreak]],
    'audio_locale': NotRequired[str],
    'availability_ends': NotRequired[str],
    'availability_notes': NotRequired[str],
    'availability_starts': NotRequired[str],
    'availability_status': NotRequired[str],
    'available_date': NotRequired[str],
    'available_offline': NotRequired[bool],
    'closed_captions_available': NotRequired[bool],
    'content_descriptors': NotRequired[list[str]],
    'content_descriptors_with_symbol': NotRequired[list[ModelCrunchyrollContentDescriptor]],
    'duration_ms': NotRequired[int],
    'eligible_region': NotRequired[str],
    'episode': NotRequired[str],
    'episode_air_date': NotRequired[str],
    'episode_number': NotRequired[int],
    'extended_maturity_rating': NotRequired[ModelCrunchyrollMaturityRating],
    'free_available_date': NotRequired[str],
    'hd_flag': NotRequired[bool],
    'identifier': NotRequired[str],
    'is_clip': NotRequired[bool],
    'is_dubbed': NotRequired[bool],
    'is_mature': NotRequired[bool],
    'is_premium_only': NotRequired[bool],
    'is_subbed': NotRequired[bool],
    'language_presentation': NotRequired[ModelCrunchyrollLanguagePresentation],
    'linked_guid': NotRequired[str],
    'listing_id': NotRequired[str],
    'mature_blocked': NotRequired[bool],
    'maturity_ratings': NotRequired[list[str]],
    'media_type': NotRequired[str],
    'next_episode_id': NotRequired[str],
    'next_episode_title': NotRequired[str],
    'premium_available_date': NotRequired[str],
    'premium_date': NotRequired[str],
    'production_episode_id': NotRequired[str],
    'recent_audio_locale': NotRequired[str],
    'recent_variant': NotRequired[str],
    'roles': NotRequired[list[str]],
    'season_display_number': NotRequired[str],
    'season_id': NotRequired[str],
    'season_number': NotRequired[int],
    'season_sequence_number': NotRequired[int],
    'season_slug_title': NotRequired[str],
    'season_tags': NotRequired[list[str]],
    'season_title': NotRequired[str],
    'sequence_number': NotRequired[float],
    'series_id': NotRequired[str],
    'series_slug_title': NotRequired[str],
    'series_title': NotRequired[str],
    'subtitle_locales': NotRequired[list[str]],
    'tenant_categories': NotRequired[list[str]],
    'upload_date': NotRequired[str],
    'versions': NotRequired[list[ModelCrunchyrollVersion]],
}, total=False)

ModelCrunchyrollVersion = TypedDict('ModelCrunchyrollVersion', {
    'audio_locale': NotRequired[str],
    'guid': NotRequired[str],
    'is_premium_only': NotRequired[bool],
    'media_guid': NotRequired[str],
    'original': NotRequired[bool],
    'roles': NotRequired[list[str]],
    'season_guid': NotRequired[str],
    'variant': NotRequired[str],
}, total=False)

ModelCrunchyrollAdBreak = TypedDict('ModelCrunchyrollAdBreak', {
    'offset_ms': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelCrunchyrollSubCategoriesResponseDoc = TypedDict('ModelCrunchyrollSubCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSubCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSubCategoriesResponse = TypedDict('ModelCrunchyrollSubCategoriesResponse', {
    'category': NotRequired[str],
    'country': NotRequired[str],
    'sub_categories': NotRequired[list[ModelCrunchyrollSubCategory]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollSubCategory = TypedDict('ModelCrunchyrollSubCategory', {
    'id': NotRequired[str],
    'localization': NotRequired[ModelCrunchyrollLocalization],
    'parent_category_id': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCrunchyrollLocalization = TypedDict('ModelCrunchyrollLocalization', {
    'description': NotRequired[str],
    'locale': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCrunchyrollSitemapsResponseDoc = TypedDict('ModelCrunchyrollSitemapsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSitemapsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSitemapsResponse = TypedDict('ModelCrunchyrollSitemapsResponse', {
    'sections': NotRequired[dict[str, int]],
    'sitemaps': NotRequired[list[ModelCrunchyrollSitemapRef]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollSitemapRef = TypedDict('ModelCrunchyrollSitemapRef', {
    'letter': NotRequired[str],
    'page': NotRequired[int],
    'section': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCrunchyrollSitemapUrlsResponseDoc = TypedDict('ModelCrunchyrollSitemapUrlsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSitemapUrlsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSitemapUrlsResponse = TypedDict('ModelCrunchyrollSitemapUrlsResponse', {
    'sitemap': NotRequired[str],
    'total': NotRequired[int],
    'urls': NotRequired[list[ModelCrunchyrollSitemapUrl]],
}, total=False)

ModelCrunchyrollSitemapUrl = TypedDict('ModelCrunchyrollSitemapUrl', {
    'alternates': NotRequired[list[ModelCrunchyrollSitemapAlternate]],
    'changefreq': NotRequired[str],
    'content_id': NotRequired[str],
    'lastmod': NotRequired[str],
    'loc': NotRequired[str],
    'priority': NotRequired[str],
}, total=False)

ModelCrunchyrollSitemapAlternate = TypedDict('ModelCrunchyrollSitemapAlternate', {
    'href': NotRequired[str],
    'hreflang': NotRequired[str],
}, total=False)

ModelCrunchyrollSimilarResponseDoc = TypedDict('ModelCrunchyrollSimilarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSimilarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSimilarResponse = TypedDict('ModelCrunchyrollSimilarResponse', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelCrunchyrollPanel]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollSeriesMappingResponseDoc = TypedDict('ModelCrunchyrollSeriesMappingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSeriesMappingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSeriesMappingResponse = TypedDict('ModelCrunchyrollSeriesMappingResponse', {
    'anime': NotRequired[dict[str, Any]],
    'manga': NotRequired[dict[str, Any]],
    'series_id': NotRequired[str],
    'shop': NotRequired[dict[str, Any]],
    'updated': NotRequired[Any],
}, total=False)

ModelCrunchyrollSeriesResponseDoc = TypedDict('ModelCrunchyrollSeriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSeriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSeriesResponse = TypedDict('ModelCrunchyrollSeriesResponse', {
    'country': NotRequired[str],
    'series': NotRequired[ModelCrunchyrollSeries],
}, total=False)

ModelCrunchyrollSeries = TypedDict('ModelCrunchyrollSeries', {
    'audio_locales': NotRequired[list[str]],
    'availability_notes': NotRequired[str],
    'availability_status': NotRequired[str],
    'awards': NotRequired[list[ModelCrunchyrollAward]],
    'channel_id': NotRequired[str],
    'content_descriptors': NotRequired[list[str]],
    'content_descriptors_with_symbol': NotRequired[list[ModelCrunchyrollContentDescriptor]],
    'content_provider': NotRequired[str],
    'description': NotRequired[str],
    'episode_count': NotRequired[int],
    'extended_description': NotRequired[str],
    'extended_maturity_rating': NotRequired[ModelCrunchyrollMaturityRating],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, list[list[ModelCrunchyrollImage]]]],
    'images_localized': NotRequired[dict[str, ModelCrunchyrollLocalizedImage]],
    'is_dubbed': NotRequired[bool],
    'is_mature': NotRequired[bool],
    'is_simulcast': NotRequired[bool],
    'is_subbed': NotRequired[bool],
    'keywords': NotRequired[list[str]],
    'language_presentation': NotRequired[ModelCrunchyrollLanguagePresentation],
    'mature_blocked': NotRequired[bool],
    'maturity_ratings': NotRequired[list[str]],
    'media_count': NotRequired[int],
    'season_count': NotRequired[int],
    'season_tags': NotRequired[list[str]],
    'seo_description': NotRequired[str],
    'seo_title': NotRequired[str],
    'series_launch_year': NotRequired[int],
    'slug': NotRequired[str],
    'slug_title': NotRequired[str],
    'subtitle_locales': NotRequired[list[str]],
    'title': NotRequired[str],
}, total=False)

ModelCrunchyrollSeasonsResponseDoc = TypedDict('ModelCrunchyrollSeasonsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSeasonsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSeasonsResponse = TypedDict('ModelCrunchyrollSeasonsResponse', {
    'country': NotRequired[str],
    'seasons': NotRequired[list[ModelCrunchyrollSeason]],
    'series_id': NotRequired[str],
    'total': NotRequired[int],
    'versions_considered': NotRequired[bool],
}, total=False)

ModelCrunchyrollSeason = TypedDict('ModelCrunchyrollSeason', {
    'audio_locale': NotRequired[str],
    'audio_locales': NotRequired[list[str]],
    'availability_notes': NotRequired[str],
    'channel_id': NotRequired[str],
    'content_descriptors': NotRequired[list[str]],
    'content_descriptors_with_symbol': NotRequired[list[ModelCrunchyrollContentDescriptor]],
    'description': NotRequired[str],
    'extended_maturity_rating': NotRequired[ModelCrunchyrollMaturityRating],
    'id': NotRequired[str],
    'identifier': NotRequired[str],
    'images': NotRequired[dict[str, list[list[ModelCrunchyrollImage]]]],
    'images_localized': NotRequired[dict[str, ModelCrunchyrollLocalizedImage]],
    'is_complete': NotRequired[bool],
    'is_dubbed': NotRequired[bool],
    'is_mature': NotRequired[bool],
    'is_simulcast': NotRequired[bool],
    'is_subbed': NotRequired[bool],
    'keywords': NotRequired[list[str]],
    'mature_blocked': NotRequired[bool],
    'maturity_ratings': NotRequired[list[str]],
    'number_of_episodes': NotRequired[int],
    'season_display_number': NotRequired[str],
    'season_number': NotRequired[int],
    'season_sequence_number': NotRequired[int],
    'season_tags': NotRequired[list[str]],
    'seo_description': NotRequired[str],
    'seo_title': NotRequired[str],
    'series_id': NotRequired[str],
    'slug_title': NotRequired[str],
    'subtitle_locales': NotRequired[list[str]],
    'title': NotRequired[str],
    'versions': NotRequired[list[ModelCrunchyrollVersion]],
}, total=False)

ModelCrunchyrollSeasonalTagsResponseDoc = TypedDict('ModelCrunchyrollSeasonalTagsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSeasonalTagsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSeasonalTagsResponse = TypedDict('ModelCrunchyrollSeasonalTagsResponse', {
    'country': NotRequired[str],
    'tags': NotRequired[list[ModelCrunchyrollSeasonalTag]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollSeasonalTag = TypedDict('ModelCrunchyrollSeasonalTag', {
    'id': NotRequired[str],
    'localization': NotRequired[ModelCrunchyrollLocalization],
}, total=False)

ModelCrunchyrollSearchResponseDoc = TypedDict('ModelCrunchyrollSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollSearchResponse = TypedDict('ModelCrunchyrollSearchResponse', {
    'country': NotRequired[str],
    'groups': NotRequired[list[ModelCrunchyrollSearchGroup]],
    'n': NotRequired[int],
    'query': NotRequired[str],
    'start': NotRequired[int],
}, total=False)

ModelCrunchyrollSearchGroup = TypedDict('ModelCrunchyrollSearchGroup', {
    'count': NotRequired[int],
    'items': NotRequired[list[ModelCrunchyrollPanel]],
    'music_items': NotRequired[list[ModelCrunchyrollMusicMedia]],
    'type': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicMedia = TypedDict('ModelCrunchyrollMusicMedia', {
    'animeIds': NotRequired[list[str]],
    'artist': NotRequired[ModelCrunchyrollMusicArtistRef],
    'artists': NotRequired[dict[str, list[ModelCrunchyrollMusicArtistCredit]]],
    'availability': NotRequired[ModelCrunchyrollMusicAvailability],
    'copyright': NotRequired[str],
    'createdAt': NotRequired[str],
    'description': NotRequired[str],
    'displayArtistName': NotRequired[str],
    'displayArtistNameRequired': NotRequired[bool],
    'durationMs': NotRequired[int],
    'genres': NotRequired[list[ModelCrunchyrollMusicGenre]],
    'hash': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, list[ModelCrunchyrollImage]]],
    'isMature': NotRequired[bool],
    'isPremiumOnly': NotRequired[bool],
    'isPublic': NotRequired[bool],
    'licensor': NotRequired[str],
    'matureBlocked': NotRequired[bool],
    'maturityRatings': NotRequired[dict[str, Any]],
    'new': NotRequired[bool],
    'originalRelease': NotRequired[str],
    'publishDate': NotRequired[str],
    'readyToPublish': NotRequired[bool],
    'search_metadata': NotRequired[ModelCrunchyrollSearchMetadata],
    'sequenceNumber': NotRequired[float],
    'slug': NotRequired[str],
    'streams_link': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'updatedAt': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicGenre = TypedDict('ModelCrunchyrollMusicGenre', {
    'displayValue': NotRequired[str],
    'id': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicAvailability = TypedDict('ModelCrunchyrollMusicAvailability', {
    'endDate': NotRequired[str],
    'startDate': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicArtistCredit = TypedDict('ModelCrunchyrollMusicArtistCredit', {
    'connector': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'roles': NotRequired[list[str]],
    'sequenceNumber': NotRequired[int],
    'slug': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicArtistRef = TypedDict('ModelCrunchyrollMusicArtistRef', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCrunchyrollReleaseCalendarResponseDoc = TypedDict('ModelCrunchyrollReleaseCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollReleaseCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollReleaseCalendarResponse = TypedDict('ModelCrunchyrollReleaseCalendarResponse', {
    'country': NotRequired[str],
    'episodes': NotRequired[list[ModelCrunchyrollPanel]],
    'from_date': NotRequired[str],
    'next_start': NotRequired[int],
    'start': NotRequired[int],
    'to_date': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollRatingResponseDoc = TypedDict('ModelCrunchyrollRatingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollRatingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollRatingResponse = TypedDict('ModelCrunchyrollRatingResponse', {
    'id': NotRequired[str],
    'stars': NotRequired[ModelCrunchyrollStarRating],
    'type': NotRequired[str],
    'votes': NotRequired[ModelCrunchyrollVoteRating],
}, total=False)

ModelCrunchyrollVoteRating = TypedDict('ModelCrunchyrollVoteRating', {
    'down': NotRequired[ModelCrunchyrollVoteCount],
    'total': NotRequired[int],
    'up': NotRequired[ModelCrunchyrollVoteCount],
}, total=False)

ModelCrunchyrollVoteCount = TypedDict('ModelCrunchyrollVoteCount', {
    'displayed': NotRequired[str],
    'unit': NotRequired[str],
}, total=False)

ModelCrunchyrollObjectsResponseDoc = TypedDict('ModelCrunchyrollObjectsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollObjectsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollObjectsResponse = TypedDict('ModelCrunchyrollObjectsResponse', {
    'country': NotRequired[str],
    'items': NotRequired[list[ModelCrunchyrollPanel]],
    'missing': NotRequired[list[str]],
    'requested': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollNewsResponseDoc = TypedDict('ModelCrunchyrollNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollNewsResponse = TypedDict('ModelCrunchyrollNewsResponse', {
    'latest_news': NotRequired[list[ModelCrunchyrollNewsItem]],
    'top_news': NotRequired[list[ModelCrunchyrollNewsItem]],
}, total=False)

ModelCrunchyrollNewsItem = TypedDict('ModelCrunchyrollNewsItem', {
    'creator': NotRequired[str],
    'description': NotRequired[str],
    'image': NotRequired[str],
    'link': NotRequired[str],
    'publish_date': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicListResponseDoc = TypedDict('ModelCrunchyrollMusicListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollMusicListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicListResponse = TypedDict('ModelCrunchyrollMusicListResponse', {
    'country': NotRequired[str],
    'items': NotRequired[list[ModelCrunchyrollMusicMedia]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollMusicFeedResponseDoc = TypedDict('ModelCrunchyrollMusicFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollMusicFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicFeedResponse = TypedDict('ModelCrunchyrollMusicFeedResponse', {
    'country': NotRequired[str],
    'rows': NotRequired[list[ModelCrunchyrollMusicFeedRow]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollMusicFeedRow = TypedDict('ModelCrunchyrollMusicFeedRow', {
    'collection_items': NotRequired[list[ModelCrunchyrollMusicFeedItem]],
    'description': NotRequired[str],
    'display_type': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, str]],
    'items': NotRequired[list[ModelCrunchyrollMusicFeedItem]],
    'link': NotRequired[str],
    'new_window': NotRequired[bool],
    'object': NotRequired[ModelCrunchyrollMusicArtist],
    'resource_type': NotRequired[str],
    'response_type': NotRequired[str],
    'source_media_id': NotRequired[str],
    'source_media_title': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicArtist = TypedDict('ModelCrunchyrollMusicArtist', {
    'concerts': NotRequired[list[str]],
    'createdAt': NotRequired[str],
    'description': NotRequired[str],
    'genres': NotRequired[list[ModelCrunchyrollMusicGenre]],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, list[ModelCrunchyrollImage]]],
    'isPublic': NotRequired[bool],
    'name': NotRequired[str],
    'publishDate': NotRequired[str],
    'readyToPublish': NotRequired[bool],
    'slug': NotRequired[str],
    'totalConcertDurationMs': NotRequired[int],
    'totalVideoDurationMs': NotRequired[int],
    'type': NotRequired[str],
    'updatedAt': NotRequired[str],
    'videos': NotRequired[list[str]],
}, total=False)

ModelCrunchyrollMusicFeedItem = TypedDict('ModelCrunchyrollMusicFeedItem', {
    'button_text': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[Any],
    'images': NotRequired[dict[str, str]],
    'link': NotRequired[str],
    'slug': NotRequired[str],
    'third_party_impression_tracker': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicArtistsResponseDoc = TypedDict('ModelCrunchyrollMusicArtistsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollMusicArtistsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollMusicArtistsResponse = TypedDict('ModelCrunchyrollMusicArtistsResponse', {
    'artists': NotRequired[list[ModelCrunchyrollMusicArtist]],
    'country': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollLanguagesResponseDoc = TypedDict('ModelCrunchyrollLanguagesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollLanguagesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollLanguagesResponse = TypedDict('ModelCrunchyrollLanguagesResponse', {
    'audio_languages': NotRequired[list[ModelCrunchyrollLanguage]],
    'source': NotRequired[str],
    'subtitle_languages': NotRequired[list[ModelCrunchyrollLanguage]],
    'ui_locales': NotRequired[list[str]],
}, total=False)

ModelCrunchyrollLanguage = TypedDict('ModelCrunchyrollLanguage', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCrunchyrollHomeFeedResponseDoc = TypedDict('ModelCrunchyrollHomeFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollHomeFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollHomeFeedResponse = TypedDict('ModelCrunchyrollHomeFeedResponse', {
    'collection_ids': NotRequired[list[str]],
    'country': NotRequired[str],
    'feed': NotRequired[ModelCrunchyrollFeedNode],
}, total=False)

ModelCrunchyrollFeedNode = TypedDict('ModelCrunchyrollFeedNode', {
    'children': NotRequired[list[ModelCrunchyrollFeedNode]],
    'collection_id': NotRequired[str],
    'id': NotRequired[str],
    'metadata': NotRequired[dict[str, Any]],
    'parentId': NotRequired[str],
    'props': NotRequired[dict[str, Any]],
    'type': NotRequired[str],
}, total=False)

ModelCrunchyrollEpisodesResponseDoc = TypedDict('ModelCrunchyrollEpisodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollEpisodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollEpisodesResponse = TypedDict('ModelCrunchyrollEpisodesResponse', {
    'country': NotRequired[str],
    'episodes': NotRequired[list[ModelCrunchyrollEpisode]],
    'season_id': NotRequired[str],
    'total': NotRequired[int],
    'versions_considered': NotRequired[bool],
}, total=False)

ModelCrunchyrollEpisode = TypedDict('ModelCrunchyrollEpisode', {
    'ad_breaks': NotRequired[list[ModelCrunchyrollAdBreak]],
    'audio_locale': NotRequired[str],
    'availability_ends': NotRequired[str],
    'availability_notes': NotRequired[str],
    'availability_starts': NotRequired[str],
    'availability_status': NotRequired[str],
    'available_date': NotRequired[str],
    'available_offline': NotRequired[bool],
    'channel_id': NotRequired[str],
    'closed_captions_available': NotRequired[bool],
    'content_descriptors': NotRequired[list[str]],
    'content_descriptors_with_symbol': NotRequired[list[ModelCrunchyrollContentDescriptor]],
    'description': NotRequired[str],
    'duration_ms': NotRequired[int],
    'eligible_region': NotRequired[str],
    'episode': NotRequired[str],
    'episode_air_date': NotRequired[str],
    'episode_number': NotRequired[int],
    'extended_maturity_rating': NotRequired[ModelCrunchyrollMaturityRating],
    'free_available_date': NotRequired[str],
    'hd_flag': NotRequired[bool],
    'id': NotRequired[str],
    'identifier': NotRequired[str],
    'images': NotRequired[dict[str, list[list[ModelCrunchyrollImage]]]],
    'is_clip': NotRequired[bool],
    'is_dubbed': NotRequired[bool],
    'is_mature': NotRequired[bool],
    'is_premium_only': NotRequired[bool],
    'is_subbed': NotRequired[bool],
    'language_presentation': NotRequired[ModelCrunchyrollLanguagePresentation],
    'linked_guid': NotRequired[str],
    'listing_id': NotRequired[str],
    'mature_blocked': NotRequired[bool],
    'maturity_ratings': NotRequired[list[str]],
    'media_type': NotRequired[str],
    'next_episode_id': NotRequired[str],
    'next_episode_title': NotRequired[str],
    'premium_available_date': NotRequired[str],
    'premium_date': NotRequired[str],
    'production_episode_id': NotRequired[str],
    'recent_audio_locale': NotRequired[str],
    'recent_variant': NotRequired[str],
    'roles': NotRequired[list[str]],
    'season_display_number': NotRequired[str],
    'season_id': NotRequired[str],
    'season_number': NotRequired[int],
    'season_sequence_number': NotRequired[int],
    'season_slug_title': NotRequired[str],
    'season_tags': NotRequired[list[str]],
    'season_title': NotRequired[str],
    'seo_description': NotRequired[str],
    'seo_title': NotRequired[str],
    'sequence_number': NotRequired[float],
    'series_id': NotRequired[str],
    'series_slug_title': NotRequired[str],
    'series_title': NotRequired[str],
    'slug': NotRequired[str],
    'slug_title': NotRequired[str],
    'subtitle_locales': NotRequired[list[str]],
    'tenant_categories': NotRequired[list[str]],
    'title': NotRequired[str],
    'upload_date': NotRequired[str],
    'versions': NotRequired[list[ModelCrunchyrollVersion]],
}, total=False)

ModelCrunchyrollEpisodeResponseDoc = TypedDict('ModelCrunchyrollEpisodeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollEpisodeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollEpisodeResponse = TypedDict('ModelCrunchyrollEpisodeResponse', {
    'country': NotRequired[str],
    'episode': NotRequired[ModelCrunchyrollEpisode],
}, total=False)

ModelCrunchyrollCollectionResponseDoc = TypedDict('ModelCrunchyrollCollectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollCollectionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollCollectionResponse = TypedDict('ModelCrunchyrollCollectionResponse', {
    'collection_id': NotRequired[str],
    'country': NotRequired[str],
    'items': NotRequired[list[ModelCrunchyrollPanel]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollCategoriesResponseDoc = TypedDict('ModelCrunchyrollCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollCategoriesResponse = TypedDict('ModelCrunchyrollCategoriesResponse', {
    'categories': NotRequired[list[ModelCrunchyrollCategory]],
    'country': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollCategory = TypedDict('ModelCrunchyrollCategory', {
    'id': NotRequired[str],
    'images': NotRequired[dict[str, list[ModelCrunchyrollImage]]],
    'localization': NotRequired[ModelCrunchyrollLocalization],
    'slug': NotRequired[str],
}, total=False)

ModelCrunchyrollBrowseIndexResponseDoc = TypedDict('ModelCrunchyrollBrowseIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollBrowseIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollBrowseIndexResponse = TypedDict('ModelCrunchyrollBrowseIndexResponse', {
    'country': NotRequired[str],
    'letters': NotRequired[list[ModelCrunchyrollBrowseIndexEntry]],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollBrowseIndexEntry = TypedDict('ModelCrunchyrollBrowseIndexEntry', {
    'offset': NotRequired[int],
    'prefix': NotRequired[str],
    'title': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCrunchyrollBrowseResponseDoc = TypedDict('ModelCrunchyrollBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrunchyrollBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCrunchyrollBrowseResponse = TypedDict('ModelCrunchyrollBrowseResponse', {
    'country': NotRequired[str],
    'items': NotRequired[list[ModelCrunchyrollPanel]],
    'n': NotRequired[int],
    'next_start': NotRequired[int],
    'start': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

CrunchyrollBrowseResponse = ModelCrunchyrollBrowseResponseDoc
CrunchyrollBrowseParams = TypedDict('CrunchyrollBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort_by': NotRequired[Literal['popularity', 'newly_added', 'alphabetical']],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'seasonal_tag': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'q': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollBrowseIndexResponse = ModelCrunchyrollBrowseIndexResponseDoc
CrunchyrollBrowseIndexParams = TypedDict('CrunchyrollBrowseIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCategoriesResponse = ModelCrunchyrollCategoriesResponseDoc
CrunchyrollCategoriesParams = TypedDict('CrunchyrollCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCollectionResponse = ModelCrunchyrollCollectionResponseDoc
CrunchyrollCollectionParams = TypedDict('CrunchyrollCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodeResponse = ModelCrunchyrollEpisodeResponseDoc
CrunchyrollEpisodeParams = TypedDict('CrunchyrollEpisodeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodesResponse = ModelCrunchyrollEpisodesResponseDoc
CrunchyrollEpisodesParams = TypedDict('CrunchyrollEpisodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_id': Required[str],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollHomeFeedResponse = ModelCrunchyrollHomeFeedResponseDoc
CrunchyrollHomeFeedParams = TypedDict('CrunchyrollHomeFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollLanguagesResponse = ModelCrunchyrollLanguagesResponseDoc
CrunchyrollLanguagesParams = TypedDict('CrunchyrollLanguagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CrunchyrollMusicArtistConcertsResponse = ModelCrunchyrollMusicListResponseDoc
CrunchyrollMusicArtistConcertsParams = TypedDict('CrunchyrollMusicArtistConcertsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistVideosResponse = ModelCrunchyrollMusicListResponseDoc
CrunchyrollMusicArtistVideosParams = TypedDict('CrunchyrollMusicArtistVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistsResponse = ModelCrunchyrollMusicArtistsResponseDoc
CrunchyrollMusicArtistsParams = TypedDict('CrunchyrollMusicArtistsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicConcertsResponse = ModelCrunchyrollMusicListResponseDoc
CrunchyrollMusicConcertsParams = TypedDict('CrunchyrollMusicConcertsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeaturedResponse = ModelCrunchyrollMusicListResponseDoc
CrunchyrollMusicFeaturedParams = TypedDict('CrunchyrollMusicFeaturedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeedResponse = ModelCrunchyrollMusicFeedResponseDoc
CrunchyrollMusicFeedParams = TypedDict('CrunchyrollMusicFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicVideosResponse = ModelCrunchyrollMusicListResponseDoc
CrunchyrollMusicVideosParams = TypedDict('CrunchyrollMusicVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollNewsResponse = ModelCrunchyrollNewsResponseDoc
CrunchyrollNewsParams = TypedDict('CrunchyrollNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'top_n': NotRequired[int],
    'latest_n': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
}, total=False)

CrunchyrollObjectsResponse = ModelCrunchyrollObjectsResponseDoc
CrunchyrollObjectsParams = TypedDict('CrunchyrollObjectsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollPreviousEpisodeResponse = ModelCrunchyrollUpNextResponseDoc
CrunchyrollPreviousEpisodeParams = TypedDict('CrunchyrollPreviousEpisodeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollRatingResponse = ModelCrunchyrollRatingResponseDoc
CrunchyrollRatingParams = TypedDict('CrunchyrollRatingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
}, total=False)

CrunchyrollReleaseCalendarResponse = ModelCrunchyrollReleaseCalendarResponseDoc
CrunchyrollReleaseCalendarParams = TypedDict('CrunchyrollReleaseCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'from_date': Required[str],
    'to_date': NotRequired[str],
    'sort_by': NotRequired[Literal['newly_added', 'popularity', 'alphabetical']],
    'filtered_audio_locale': NotRequired[str],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSearchResponse = ModelCrunchyrollSearchResponseDoc
CrunchyrollSearchParams = TypedDict('CrunchyrollSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'type': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonalTagsResponse = ModelCrunchyrollSeasonalTagsResponseDoc
CrunchyrollSeasonalTagsParams = TypedDict('CrunchyrollSeasonalTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonsResponse = ModelCrunchyrollSeasonsResponseDoc
CrunchyrollSeasonsParams = TypedDict('CrunchyrollSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series_id': Required[str],
    'force_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeriesResponse = ModelCrunchyrollSeriesResponseDoc
CrunchyrollSeriesParams = TypedDict('CrunchyrollSeriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeriesMappingResponse = ModelCrunchyrollSeriesMappingResponseDoc
CrunchyrollSeriesMappingParams = TypedDict('CrunchyrollSeriesMappingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series_id': Required[str],
}, total=False)

CrunchyrollSimilarResponse = ModelCrunchyrollSimilarResponseDoc
CrunchyrollSimilarParams = TypedDict('CrunchyrollSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSitemapUrlsResponse = ModelCrunchyrollSitemapUrlsResponseDoc
CrunchyrollSitemapUrlsParams = TypedDict('CrunchyrollSitemapUrlsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CrunchyrollSitemapsResponse = ModelCrunchyrollSitemapsResponseDoc
CrunchyrollSitemapsParams = TypedDict('CrunchyrollSitemapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CrunchyrollSubCategoriesResponse = ModelCrunchyrollSubCategoriesResponseDoc
CrunchyrollSubCategoriesParams = TypedDict('CrunchyrollSubCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollUpNextResponse = ModelCrunchyrollUpNextResponseDoc
CrunchyrollUpNextParams = TypedDict('CrunchyrollUpNextParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

class CrunchyrollGroup:
    @overload
    def browse(self, **params: Unpack[CrunchyrollBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[CrunchyrollBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[CrunchyrollBrowseDefaultParams]) -> CrunchyrollBrowseResponse: ...
    @overload
    def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexStreamParams]) -> BinaryIO: ...
    @overload
    def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexTextResponseParams]) -> str: ...
    @overload
    def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexDefaultParams]) -> CrunchyrollBrowseIndexResponse: ...
    @overload
    def categories(self, **params: Unpack[CrunchyrollCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CrunchyrollCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CrunchyrollCategoriesDefaultParams]) -> CrunchyrollCategoriesResponse: ...
    @overload
    def collection(self, **params: Unpack[CrunchyrollCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[CrunchyrollCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[CrunchyrollCollectionDefaultParams]) -> CrunchyrollCollectionResponse: ...
    @overload
    def episode(self, **params: Unpack[CrunchyrollEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    def episode(self, **params: Unpack[CrunchyrollEpisodeTextResponseParams]) -> str: ...
    @overload
    def episode(self, **params: Unpack[CrunchyrollEpisodeDefaultParams]) -> CrunchyrollEpisodeResponse: ...
    @overload
    def episodes(self, **params: Unpack[CrunchyrollEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    def episodes(self, **params: Unpack[CrunchyrollEpisodesTextResponseParams]) -> str: ...
    @overload
    def episodes(self, **params: Unpack[CrunchyrollEpisodesDefaultParams]) -> CrunchyrollEpisodesResponse: ...
    @overload
    def home_feed(self, **params: Unpack[CrunchyrollHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    def home_feed(self, **params: Unpack[CrunchyrollHomeFeedTextResponseParams]) -> str: ...
    @overload
    def home_feed(self, **params: Unpack[CrunchyrollHomeFeedDefaultParams]) -> CrunchyrollHomeFeedResponse: ...
    @overload
    def languages(self, **params: Unpack[CrunchyrollLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def languages(self, **params: Unpack[CrunchyrollLanguagesTextResponseParams]) -> str: ...
    @overload
    def languages(self, **params: Unpack[CrunchyrollLanguagesDefaultParams]) -> CrunchyrollLanguagesResponse: ...
    @overload
    def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsStreamParams]) -> BinaryIO: ...
    @overload
    def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsTextResponseParams]) -> str: ...
    @overload
    def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsDefaultParams]) -> CrunchyrollMusicArtistConcertsResponse: ...
    @overload
    def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosStreamParams]) -> BinaryIO: ...
    @overload
    def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosTextResponseParams]) -> str: ...
    @overload
    def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosDefaultParams]) -> CrunchyrollMusicArtistVideosResponse: ...
    @overload
    def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsStreamParams]) -> BinaryIO: ...
    @overload
    def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsTextResponseParams]) -> str: ...
    @overload
    def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsDefaultParams]) -> CrunchyrollMusicArtistsResponse: ...
    @overload
    def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsStreamParams]) -> BinaryIO: ...
    @overload
    def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsTextResponseParams]) -> str: ...
    @overload
    def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsDefaultParams]) -> CrunchyrollMusicConcertsResponse: ...
    @overload
    def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedTextResponseParams]) -> str: ...
    @overload
    def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedDefaultParams]) -> CrunchyrollMusicFeaturedResponse: ...
    @overload
    def music_feed(self, **params: Unpack[CrunchyrollMusicFeedStreamParams]) -> BinaryIO: ...
    @overload
    def music_feed(self, **params: Unpack[CrunchyrollMusicFeedTextResponseParams]) -> str: ...
    @overload
    def music_feed(self, **params: Unpack[CrunchyrollMusicFeedDefaultParams]) -> CrunchyrollMusicFeedResponse: ...
    @overload
    def music_videos(self, **params: Unpack[CrunchyrollMusicVideosStreamParams]) -> BinaryIO: ...
    @overload
    def music_videos(self, **params: Unpack[CrunchyrollMusicVideosTextResponseParams]) -> str: ...
    @overload
    def music_videos(self, **params: Unpack[CrunchyrollMusicVideosDefaultParams]) -> CrunchyrollMusicVideosResponse: ...
    @overload
    def news(self, **params: Unpack[CrunchyrollNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CrunchyrollNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CrunchyrollNewsDefaultParams]) -> CrunchyrollNewsResponse: ...
    @overload
    def objects(self, **params: Unpack[CrunchyrollObjectsStreamParams]) -> BinaryIO: ...
    @overload
    def objects(self, **params: Unpack[CrunchyrollObjectsTextResponseParams]) -> str: ...
    @overload
    def objects(self, **params: Unpack[CrunchyrollObjectsDefaultParams]) -> CrunchyrollObjectsResponse: ...
    @overload
    def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeTextResponseParams]) -> str: ...
    @overload
    def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeDefaultParams]) -> CrunchyrollPreviousEpisodeResponse: ...
    @overload
    def rating(self, **params: Unpack[CrunchyrollRatingStreamParams]) -> BinaryIO: ...
    @overload
    def rating(self, **params: Unpack[CrunchyrollRatingTextResponseParams]) -> str: ...
    @overload
    def rating(self, **params: Unpack[CrunchyrollRatingDefaultParams]) -> CrunchyrollRatingResponse: ...
    @overload
    def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarTextResponseParams]) -> str: ...
    @overload
    def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarDefaultParams]) -> CrunchyrollReleaseCalendarResponse: ...
    @overload
    def search(self, **params: Unpack[CrunchyrollSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CrunchyrollSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CrunchyrollSearchDefaultParams]) -> CrunchyrollSearchResponse: ...
    @overload
    def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsStreamParams]) -> BinaryIO: ...
    @overload
    def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsTextResponseParams]) -> str: ...
    @overload
    def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsDefaultParams]) -> CrunchyrollSeasonalTagsResponse: ...
    @overload
    def seasons(self, **params: Unpack[CrunchyrollSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[CrunchyrollSeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[CrunchyrollSeasonsDefaultParams]) -> CrunchyrollSeasonsResponse: ...
    @overload
    def series(self, **params: Unpack[CrunchyrollSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[CrunchyrollSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[CrunchyrollSeriesDefaultParams]) -> CrunchyrollSeriesResponse: ...
    @overload
    def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingStreamParams]) -> BinaryIO: ...
    @overload
    def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingTextResponseParams]) -> str: ...
    @overload
    def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingDefaultParams]) -> CrunchyrollSeriesMappingResponse: ...
    @overload
    def similar(self, **params: Unpack[CrunchyrollSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def similar(self, **params: Unpack[CrunchyrollSimilarTextResponseParams]) -> str: ...
    @overload
    def similar(self, **params: Unpack[CrunchyrollSimilarDefaultParams]) -> CrunchyrollSimilarResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsDefaultParams]) -> CrunchyrollSitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[CrunchyrollSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[CrunchyrollSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[CrunchyrollSitemapsDefaultParams]) -> CrunchyrollSitemapsResponse: ...
    @overload
    def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesTextResponseParams]) -> str: ...
    @overload
    def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesDefaultParams]) -> CrunchyrollSubCategoriesResponse: ...
    @overload
    def up_next(self, **params: Unpack[CrunchyrollUpNextStreamParams]) -> BinaryIO: ...
    @overload
    def up_next(self, **params: Unpack[CrunchyrollUpNextTextResponseParams]) -> str: ...
    @overload
    def up_next(self, **params: Unpack[CrunchyrollUpNextDefaultParams]) -> CrunchyrollUpNextResponse: ...

OperationId = Literal[
    'crunchyroll-browse',
    'crunchyroll-browse-index',
    'crunchyroll-categories',
    'crunchyroll-collection',
    'crunchyroll-episode',
    'crunchyroll-episodes',
    'crunchyroll-home-feed',
    'crunchyroll-languages',
    'crunchyroll-music-artist-concerts',
    'crunchyroll-music-artist-videos',
    'crunchyroll-music-artists',
    'crunchyroll-music-concerts',
    'crunchyroll-music-featured',
    'crunchyroll-music-feed',
    'crunchyroll-music-videos',
    'crunchyroll-news',
    'crunchyroll-objects',
    'crunchyroll-previous-episode',
    'crunchyroll-rating',
    'crunchyroll-release-calendar',
    'crunchyroll-search',
    'crunchyroll-seasonal-tags',
    'crunchyroll-seasons',
    'crunchyroll-series',
    'crunchyroll-series-mapping',
    'crunchyroll-similar',
    'crunchyroll-sitemap-urls',
    'crunchyroll-sitemaps',
    'crunchyroll-sub-categories',
    'crunchyroll-up-next',
]

class CrawloraClient:
    crunchyroll: CrunchyrollGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-browse'],
        params: CrunchyrollBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-browse-index'],
        params: CrunchyrollBrowseIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollBrowseIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-categories'],
        params: CrunchyrollCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-collection'],
        params: CrunchyrollCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-episode'],
        params: CrunchyrollEpisodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollEpisodeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-episodes'],
        params: CrunchyrollEpisodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollEpisodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-home-feed'],
        params: CrunchyrollHomeFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollHomeFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-languages'],
        params: CrunchyrollLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollLanguagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-artist-concerts'],
        params: CrunchyrollMusicArtistConcertsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicArtistConcertsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-artist-videos'],
        params: CrunchyrollMusicArtistVideosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicArtistVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-artists'],
        params: CrunchyrollMusicArtistsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicArtistsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-concerts'],
        params: CrunchyrollMusicConcertsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicConcertsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-featured'],
        params: CrunchyrollMusicFeaturedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicFeaturedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-feed'],
        params: CrunchyrollMusicFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-music-videos'],
        params: CrunchyrollMusicVideosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-news'],
        params: CrunchyrollNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-objects'],
        params: CrunchyrollObjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollObjectsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-previous-episode'],
        params: CrunchyrollPreviousEpisodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollPreviousEpisodeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-rating'],
        params: CrunchyrollRatingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollRatingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-release-calendar'],
        params: CrunchyrollReleaseCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollReleaseCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-search'],
        params: CrunchyrollSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-seasonal-tags'],
        params: CrunchyrollSeasonalTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeasonalTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-seasons'],
        params: CrunchyrollSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-series'],
        params: CrunchyrollSeriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-series-mapping'],
        params: CrunchyrollSeriesMappingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeriesMappingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-similar'],
        params: CrunchyrollSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-sitemap-urls'],
        params: CrunchyrollSitemapUrlsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSitemapUrlsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-sitemaps'],
        params: CrunchyrollSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSitemapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-sub-categories'],
        params: CrunchyrollSubCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSubCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['crunchyroll-up-next'],
        params: CrunchyrollUpNextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollUpNextResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-browse'],
        params: CrunchyrollBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-browse-index'],
        params: CrunchyrollBrowseIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollBrowseIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-categories'],
        params: CrunchyrollCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-collection'],
        params: CrunchyrollCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-episode'],
        params: CrunchyrollEpisodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollEpisodeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-episodes'],
        params: CrunchyrollEpisodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollEpisodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-home-feed'],
        params: CrunchyrollHomeFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollHomeFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-languages'],
        params: CrunchyrollLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollLanguagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-artist-concerts'],
        params: CrunchyrollMusicArtistConcertsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicArtistConcertsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-artist-videos'],
        params: CrunchyrollMusicArtistVideosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicArtistVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-artists'],
        params: CrunchyrollMusicArtistsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicArtistsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-concerts'],
        params: CrunchyrollMusicConcertsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicConcertsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-featured'],
        params: CrunchyrollMusicFeaturedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicFeaturedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-feed'],
        params: CrunchyrollMusicFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-music-videos'],
        params: CrunchyrollMusicVideosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollMusicVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-news'],
        params: CrunchyrollNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-objects'],
        params: CrunchyrollObjectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollObjectsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-previous-episode'],
        params: CrunchyrollPreviousEpisodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollPreviousEpisodeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-rating'],
        params: CrunchyrollRatingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollRatingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-release-calendar'],
        params: CrunchyrollReleaseCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollReleaseCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-search'],
        params: CrunchyrollSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-seasonal-tags'],
        params: CrunchyrollSeasonalTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeasonalTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-seasons'],
        params: CrunchyrollSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-series'],
        params: CrunchyrollSeriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-series-mapping'],
        params: CrunchyrollSeriesMappingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSeriesMappingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-similar'],
        params: CrunchyrollSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-sitemap-urls'],
        params: CrunchyrollSitemapUrlsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSitemapUrlsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-sitemaps'],
        params: CrunchyrollSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSitemapsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-sub-categories'],
        params: CrunchyrollSubCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollSubCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['crunchyroll-up-next'],
        params: CrunchyrollUpNextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CrunchyrollUpNextResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CrunchyrollClient(CrawloraClient):
    def __enter__(self) -> CrunchyrollClient: ...
    @overload
    def browse(self, **params: Unpack[CrunchyrollBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[CrunchyrollBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[CrunchyrollBrowseDefaultParams]) -> CrunchyrollBrowseResponse: ...
    @overload
    def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexStreamParams]) -> BinaryIO: ...
    @overload
    def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexTextResponseParams]) -> str: ...
    @overload
    def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexDefaultParams]) -> CrunchyrollBrowseIndexResponse: ...
    @overload
    def categories(self, **params: Unpack[CrunchyrollCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CrunchyrollCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CrunchyrollCategoriesDefaultParams]) -> CrunchyrollCategoriesResponse: ...
    @overload
    def collection(self, **params: Unpack[CrunchyrollCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[CrunchyrollCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[CrunchyrollCollectionDefaultParams]) -> CrunchyrollCollectionResponse: ...
    @overload
    def episode(self, **params: Unpack[CrunchyrollEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    def episode(self, **params: Unpack[CrunchyrollEpisodeTextResponseParams]) -> str: ...
    @overload
    def episode(self, **params: Unpack[CrunchyrollEpisodeDefaultParams]) -> CrunchyrollEpisodeResponse: ...
    @overload
    def episodes(self, **params: Unpack[CrunchyrollEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    def episodes(self, **params: Unpack[CrunchyrollEpisodesTextResponseParams]) -> str: ...
    @overload
    def episodes(self, **params: Unpack[CrunchyrollEpisodesDefaultParams]) -> CrunchyrollEpisodesResponse: ...
    @overload
    def home_feed(self, **params: Unpack[CrunchyrollHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    def home_feed(self, **params: Unpack[CrunchyrollHomeFeedTextResponseParams]) -> str: ...
    @overload
    def home_feed(self, **params: Unpack[CrunchyrollHomeFeedDefaultParams]) -> CrunchyrollHomeFeedResponse: ...
    @overload
    def languages(self, **params: Unpack[CrunchyrollLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def languages(self, **params: Unpack[CrunchyrollLanguagesTextResponseParams]) -> str: ...
    @overload
    def languages(self, **params: Unpack[CrunchyrollLanguagesDefaultParams]) -> CrunchyrollLanguagesResponse: ...
    @overload
    def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsStreamParams]) -> BinaryIO: ...
    @overload
    def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsTextResponseParams]) -> str: ...
    @overload
    def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsDefaultParams]) -> CrunchyrollMusicArtistConcertsResponse: ...
    @overload
    def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosStreamParams]) -> BinaryIO: ...
    @overload
    def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosTextResponseParams]) -> str: ...
    @overload
    def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosDefaultParams]) -> CrunchyrollMusicArtistVideosResponse: ...
    @overload
    def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsStreamParams]) -> BinaryIO: ...
    @overload
    def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsTextResponseParams]) -> str: ...
    @overload
    def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsDefaultParams]) -> CrunchyrollMusicArtistsResponse: ...
    @overload
    def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsStreamParams]) -> BinaryIO: ...
    @overload
    def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsTextResponseParams]) -> str: ...
    @overload
    def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsDefaultParams]) -> CrunchyrollMusicConcertsResponse: ...
    @overload
    def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedTextResponseParams]) -> str: ...
    @overload
    def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedDefaultParams]) -> CrunchyrollMusicFeaturedResponse: ...
    @overload
    def music_feed(self, **params: Unpack[CrunchyrollMusicFeedStreamParams]) -> BinaryIO: ...
    @overload
    def music_feed(self, **params: Unpack[CrunchyrollMusicFeedTextResponseParams]) -> str: ...
    @overload
    def music_feed(self, **params: Unpack[CrunchyrollMusicFeedDefaultParams]) -> CrunchyrollMusicFeedResponse: ...
    @overload
    def music_videos(self, **params: Unpack[CrunchyrollMusicVideosStreamParams]) -> BinaryIO: ...
    @overload
    def music_videos(self, **params: Unpack[CrunchyrollMusicVideosTextResponseParams]) -> str: ...
    @overload
    def music_videos(self, **params: Unpack[CrunchyrollMusicVideosDefaultParams]) -> CrunchyrollMusicVideosResponse: ...
    @overload
    def news(self, **params: Unpack[CrunchyrollNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CrunchyrollNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CrunchyrollNewsDefaultParams]) -> CrunchyrollNewsResponse: ...
    @overload
    def objects(self, **params: Unpack[CrunchyrollObjectsStreamParams]) -> BinaryIO: ...
    @overload
    def objects(self, **params: Unpack[CrunchyrollObjectsTextResponseParams]) -> str: ...
    @overload
    def objects(self, **params: Unpack[CrunchyrollObjectsDefaultParams]) -> CrunchyrollObjectsResponse: ...
    @overload
    def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeTextResponseParams]) -> str: ...
    @overload
    def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeDefaultParams]) -> CrunchyrollPreviousEpisodeResponse: ...
    @overload
    def rating(self, **params: Unpack[CrunchyrollRatingStreamParams]) -> BinaryIO: ...
    @overload
    def rating(self, **params: Unpack[CrunchyrollRatingTextResponseParams]) -> str: ...
    @overload
    def rating(self, **params: Unpack[CrunchyrollRatingDefaultParams]) -> CrunchyrollRatingResponse: ...
    @overload
    def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarTextResponseParams]) -> str: ...
    @overload
    def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarDefaultParams]) -> CrunchyrollReleaseCalendarResponse: ...
    @overload
    def search(self, **params: Unpack[CrunchyrollSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CrunchyrollSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CrunchyrollSearchDefaultParams]) -> CrunchyrollSearchResponse: ...
    @overload
    def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsStreamParams]) -> BinaryIO: ...
    @overload
    def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsTextResponseParams]) -> str: ...
    @overload
    def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsDefaultParams]) -> CrunchyrollSeasonalTagsResponse: ...
    @overload
    def seasons(self, **params: Unpack[CrunchyrollSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[CrunchyrollSeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[CrunchyrollSeasonsDefaultParams]) -> CrunchyrollSeasonsResponse: ...
    @overload
    def series(self, **params: Unpack[CrunchyrollSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[CrunchyrollSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[CrunchyrollSeriesDefaultParams]) -> CrunchyrollSeriesResponse: ...
    @overload
    def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingStreamParams]) -> BinaryIO: ...
    @overload
    def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingTextResponseParams]) -> str: ...
    @overload
    def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingDefaultParams]) -> CrunchyrollSeriesMappingResponse: ...
    @overload
    def similar(self, **params: Unpack[CrunchyrollSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def similar(self, **params: Unpack[CrunchyrollSimilarTextResponseParams]) -> str: ...
    @overload
    def similar(self, **params: Unpack[CrunchyrollSimilarDefaultParams]) -> CrunchyrollSimilarResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsDefaultParams]) -> CrunchyrollSitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[CrunchyrollSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[CrunchyrollSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[CrunchyrollSitemapsDefaultParams]) -> CrunchyrollSitemapsResponse: ...
    @overload
    def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesTextResponseParams]) -> str: ...
    @overload
    def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesDefaultParams]) -> CrunchyrollSubCategoriesResponse: ...
    @overload
    def up_next(self, **params: Unpack[CrunchyrollUpNextStreamParams]) -> BinaryIO: ...
    @overload
    def up_next(self, **params: Unpack[CrunchyrollUpNextTextResponseParams]) -> str: ...
    @overload
    def up_next(self, **params: Unpack[CrunchyrollUpNextDefaultParams]) -> CrunchyrollUpNextResponse: ...

class AsyncCrunchyrollClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCrunchyrollClient: ...
    crunchyroll: _AsyncCrunchyrollGroup
    @overload
    async def browse(self, **params: Unpack[CrunchyrollBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[CrunchyrollBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[CrunchyrollBrowseDefaultParams]) -> CrunchyrollBrowseResponse: ...
    @overload
    async def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexTextResponseParams]) -> str: ...
    @overload
    async def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexDefaultParams]) -> CrunchyrollBrowseIndexResponse: ...
    @overload
    async def categories(self, **params: Unpack[CrunchyrollCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CrunchyrollCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CrunchyrollCategoriesDefaultParams]) -> CrunchyrollCategoriesResponse: ...
    @overload
    async def collection(self, **params: Unpack[CrunchyrollCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[CrunchyrollCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[CrunchyrollCollectionDefaultParams]) -> CrunchyrollCollectionResponse: ...
    @overload
    async def episode(self, **params: Unpack[CrunchyrollEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    async def episode(self, **params: Unpack[CrunchyrollEpisodeTextResponseParams]) -> str: ...
    @overload
    async def episode(self, **params: Unpack[CrunchyrollEpisodeDefaultParams]) -> CrunchyrollEpisodeResponse: ...
    @overload
    async def episodes(self, **params: Unpack[CrunchyrollEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    async def episodes(self, **params: Unpack[CrunchyrollEpisodesTextResponseParams]) -> str: ...
    @overload
    async def episodes(self, **params: Unpack[CrunchyrollEpisodesDefaultParams]) -> CrunchyrollEpisodesResponse: ...
    @overload
    async def home_feed(self, **params: Unpack[CrunchyrollHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def home_feed(self, **params: Unpack[CrunchyrollHomeFeedTextResponseParams]) -> str: ...
    @overload
    async def home_feed(self, **params: Unpack[CrunchyrollHomeFeedDefaultParams]) -> CrunchyrollHomeFeedResponse: ...
    @overload
    async def languages(self, **params: Unpack[CrunchyrollLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def languages(self, **params: Unpack[CrunchyrollLanguagesTextResponseParams]) -> str: ...
    @overload
    async def languages(self, **params: Unpack[CrunchyrollLanguagesDefaultParams]) -> CrunchyrollLanguagesResponse: ...
    @overload
    async def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsTextResponseParams]) -> str: ...
    @overload
    async def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsDefaultParams]) -> CrunchyrollMusicArtistConcertsResponse: ...
    @overload
    async def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosTextResponseParams]) -> str: ...
    @overload
    async def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosDefaultParams]) -> CrunchyrollMusicArtistVideosResponse: ...
    @overload
    async def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsTextResponseParams]) -> str: ...
    @overload
    async def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsDefaultParams]) -> CrunchyrollMusicArtistsResponse: ...
    @overload
    async def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsStreamParams]) -> BinaryIO: ...
    @overload
    async def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsTextResponseParams]) -> str: ...
    @overload
    async def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsDefaultParams]) -> CrunchyrollMusicConcertsResponse: ...
    @overload
    async def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedTextResponseParams]) -> str: ...
    @overload
    async def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedDefaultParams]) -> CrunchyrollMusicFeaturedResponse: ...
    @overload
    async def music_feed(self, **params: Unpack[CrunchyrollMusicFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def music_feed(self, **params: Unpack[CrunchyrollMusicFeedTextResponseParams]) -> str: ...
    @overload
    async def music_feed(self, **params: Unpack[CrunchyrollMusicFeedDefaultParams]) -> CrunchyrollMusicFeedResponse: ...
    @overload
    async def music_videos(self, **params: Unpack[CrunchyrollMusicVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def music_videos(self, **params: Unpack[CrunchyrollMusicVideosTextResponseParams]) -> str: ...
    @overload
    async def music_videos(self, **params: Unpack[CrunchyrollMusicVideosDefaultParams]) -> CrunchyrollMusicVideosResponse: ...
    @overload
    async def news(self, **params: Unpack[CrunchyrollNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CrunchyrollNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CrunchyrollNewsDefaultParams]) -> CrunchyrollNewsResponse: ...
    @overload
    async def objects(self, **params: Unpack[CrunchyrollObjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def objects(self, **params: Unpack[CrunchyrollObjectsTextResponseParams]) -> str: ...
    @overload
    async def objects(self, **params: Unpack[CrunchyrollObjectsDefaultParams]) -> CrunchyrollObjectsResponse: ...
    @overload
    async def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    async def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeTextResponseParams]) -> str: ...
    @overload
    async def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeDefaultParams]) -> CrunchyrollPreviousEpisodeResponse: ...
    @overload
    async def rating(self, **params: Unpack[CrunchyrollRatingStreamParams]) -> BinaryIO: ...
    @overload
    async def rating(self, **params: Unpack[CrunchyrollRatingTextResponseParams]) -> str: ...
    @overload
    async def rating(self, **params: Unpack[CrunchyrollRatingDefaultParams]) -> CrunchyrollRatingResponse: ...
    @overload
    async def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarTextResponseParams]) -> str: ...
    @overload
    async def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarDefaultParams]) -> CrunchyrollReleaseCalendarResponse: ...
    @overload
    async def search(self, **params: Unpack[CrunchyrollSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CrunchyrollSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CrunchyrollSearchDefaultParams]) -> CrunchyrollSearchResponse: ...
    @overload
    async def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsTextResponseParams]) -> str: ...
    @overload
    async def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsDefaultParams]) -> CrunchyrollSeasonalTagsResponse: ...
    @overload
    async def seasons(self, **params: Unpack[CrunchyrollSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[CrunchyrollSeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[CrunchyrollSeasonsDefaultParams]) -> CrunchyrollSeasonsResponse: ...
    @overload
    async def series(self, **params: Unpack[CrunchyrollSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[CrunchyrollSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[CrunchyrollSeriesDefaultParams]) -> CrunchyrollSeriesResponse: ...
    @overload
    async def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingStreamParams]) -> BinaryIO: ...
    @overload
    async def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingTextResponseParams]) -> str: ...
    @overload
    async def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingDefaultParams]) -> CrunchyrollSeriesMappingResponse: ...
    @overload
    async def similar(self, **params: Unpack[CrunchyrollSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def similar(self, **params: Unpack[CrunchyrollSimilarTextResponseParams]) -> str: ...
    @overload
    async def similar(self, **params: Unpack[CrunchyrollSimilarDefaultParams]) -> CrunchyrollSimilarResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsDefaultParams]) -> CrunchyrollSitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[CrunchyrollSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[CrunchyrollSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[CrunchyrollSitemapsDefaultParams]) -> CrunchyrollSitemapsResponse: ...
    @overload
    async def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesTextResponseParams]) -> str: ...
    @overload
    async def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesDefaultParams]) -> CrunchyrollSubCategoriesResponse: ...
    @overload
    async def up_next(self, **params: Unpack[CrunchyrollUpNextStreamParams]) -> BinaryIO: ...
    @overload
    async def up_next(self, **params: Unpack[CrunchyrollUpNextTextResponseParams]) -> str: ...
    @overload
    async def up_next(self, **params: Unpack[CrunchyrollUpNextDefaultParams]) -> CrunchyrollUpNextResponse: ...

class _AsyncCrunchyrollGroup:
    @overload
    async def browse(self, **params: Unpack[CrunchyrollBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[CrunchyrollBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[CrunchyrollBrowseDefaultParams]) -> CrunchyrollBrowseResponse: ...
    @overload
    async def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexTextResponseParams]) -> str: ...
    @overload
    async def browse_index(self, **params: Unpack[CrunchyrollBrowseIndexDefaultParams]) -> CrunchyrollBrowseIndexResponse: ...
    @overload
    async def categories(self, **params: Unpack[CrunchyrollCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CrunchyrollCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CrunchyrollCategoriesDefaultParams]) -> CrunchyrollCategoriesResponse: ...
    @overload
    async def collection(self, **params: Unpack[CrunchyrollCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[CrunchyrollCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[CrunchyrollCollectionDefaultParams]) -> CrunchyrollCollectionResponse: ...
    @overload
    async def episode(self, **params: Unpack[CrunchyrollEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    async def episode(self, **params: Unpack[CrunchyrollEpisodeTextResponseParams]) -> str: ...
    @overload
    async def episode(self, **params: Unpack[CrunchyrollEpisodeDefaultParams]) -> CrunchyrollEpisodeResponse: ...
    @overload
    async def episodes(self, **params: Unpack[CrunchyrollEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    async def episodes(self, **params: Unpack[CrunchyrollEpisodesTextResponseParams]) -> str: ...
    @overload
    async def episodes(self, **params: Unpack[CrunchyrollEpisodesDefaultParams]) -> CrunchyrollEpisodesResponse: ...
    @overload
    async def home_feed(self, **params: Unpack[CrunchyrollHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def home_feed(self, **params: Unpack[CrunchyrollHomeFeedTextResponseParams]) -> str: ...
    @overload
    async def home_feed(self, **params: Unpack[CrunchyrollHomeFeedDefaultParams]) -> CrunchyrollHomeFeedResponse: ...
    @overload
    async def languages(self, **params: Unpack[CrunchyrollLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def languages(self, **params: Unpack[CrunchyrollLanguagesTextResponseParams]) -> str: ...
    @overload
    async def languages(self, **params: Unpack[CrunchyrollLanguagesDefaultParams]) -> CrunchyrollLanguagesResponse: ...
    @overload
    async def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsTextResponseParams]) -> str: ...
    @overload
    async def music_artist_concerts(self, **params: Unpack[CrunchyrollMusicArtistConcertsDefaultParams]) -> CrunchyrollMusicArtistConcertsResponse: ...
    @overload
    async def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosTextResponseParams]) -> str: ...
    @overload
    async def music_artist_videos(self, **params: Unpack[CrunchyrollMusicArtistVideosDefaultParams]) -> CrunchyrollMusicArtistVideosResponse: ...
    @overload
    async def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsTextResponseParams]) -> str: ...
    @overload
    async def music_artists(self, **params: Unpack[CrunchyrollMusicArtistsDefaultParams]) -> CrunchyrollMusicArtistsResponse: ...
    @overload
    async def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsStreamParams]) -> BinaryIO: ...
    @overload
    async def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsTextResponseParams]) -> str: ...
    @overload
    async def music_concerts(self, **params: Unpack[CrunchyrollMusicConcertsDefaultParams]) -> CrunchyrollMusicConcertsResponse: ...
    @overload
    async def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedTextResponseParams]) -> str: ...
    @overload
    async def music_featured(self, **params: Unpack[CrunchyrollMusicFeaturedDefaultParams]) -> CrunchyrollMusicFeaturedResponse: ...
    @overload
    async def music_feed(self, **params: Unpack[CrunchyrollMusicFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def music_feed(self, **params: Unpack[CrunchyrollMusicFeedTextResponseParams]) -> str: ...
    @overload
    async def music_feed(self, **params: Unpack[CrunchyrollMusicFeedDefaultParams]) -> CrunchyrollMusicFeedResponse: ...
    @overload
    async def music_videos(self, **params: Unpack[CrunchyrollMusicVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def music_videos(self, **params: Unpack[CrunchyrollMusicVideosTextResponseParams]) -> str: ...
    @overload
    async def music_videos(self, **params: Unpack[CrunchyrollMusicVideosDefaultParams]) -> CrunchyrollMusicVideosResponse: ...
    @overload
    async def news(self, **params: Unpack[CrunchyrollNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CrunchyrollNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CrunchyrollNewsDefaultParams]) -> CrunchyrollNewsResponse: ...
    @overload
    async def objects(self, **params: Unpack[CrunchyrollObjectsStreamParams]) -> BinaryIO: ...
    @overload
    async def objects(self, **params: Unpack[CrunchyrollObjectsTextResponseParams]) -> str: ...
    @overload
    async def objects(self, **params: Unpack[CrunchyrollObjectsDefaultParams]) -> CrunchyrollObjectsResponse: ...
    @overload
    async def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    async def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeTextResponseParams]) -> str: ...
    @overload
    async def previous_episode(self, **params: Unpack[CrunchyrollPreviousEpisodeDefaultParams]) -> CrunchyrollPreviousEpisodeResponse: ...
    @overload
    async def rating(self, **params: Unpack[CrunchyrollRatingStreamParams]) -> BinaryIO: ...
    @overload
    async def rating(self, **params: Unpack[CrunchyrollRatingTextResponseParams]) -> str: ...
    @overload
    async def rating(self, **params: Unpack[CrunchyrollRatingDefaultParams]) -> CrunchyrollRatingResponse: ...
    @overload
    async def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarTextResponseParams]) -> str: ...
    @overload
    async def release_calendar(self, **params: Unpack[CrunchyrollReleaseCalendarDefaultParams]) -> CrunchyrollReleaseCalendarResponse: ...
    @overload
    async def search(self, **params: Unpack[CrunchyrollSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CrunchyrollSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CrunchyrollSearchDefaultParams]) -> CrunchyrollSearchResponse: ...
    @overload
    async def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsTextResponseParams]) -> str: ...
    @overload
    async def seasonal_tags(self, **params: Unpack[CrunchyrollSeasonalTagsDefaultParams]) -> CrunchyrollSeasonalTagsResponse: ...
    @overload
    async def seasons(self, **params: Unpack[CrunchyrollSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[CrunchyrollSeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[CrunchyrollSeasonsDefaultParams]) -> CrunchyrollSeasonsResponse: ...
    @overload
    async def series(self, **params: Unpack[CrunchyrollSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[CrunchyrollSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[CrunchyrollSeriesDefaultParams]) -> CrunchyrollSeriesResponse: ...
    @overload
    async def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingStreamParams]) -> BinaryIO: ...
    @overload
    async def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingTextResponseParams]) -> str: ...
    @overload
    async def series_mapping(self, **params: Unpack[CrunchyrollSeriesMappingDefaultParams]) -> CrunchyrollSeriesMappingResponse: ...
    @overload
    async def similar(self, **params: Unpack[CrunchyrollSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def similar(self, **params: Unpack[CrunchyrollSimilarTextResponseParams]) -> str: ...
    @overload
    async def similar(self, **params: Unpack[CrunchyrollSimilarDefaultParams]) -> CrunchyrollSimilarResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CrunchyrollSitemapUrlsDefaultParams]) -> CrunchyrollSitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[CrunchyrollSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[CrunchyrollSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[CrunchyrollSitemapsDefaultParams]) -> CrunchyrollSitemapsResponse: ...
    @overload
    async def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesTextResponseParams]) -> str: ...
    @overload
    async def sub_categories(self, **params: Unpack[CrunchyrollSubCategoriesDefaultParams]) -> CrunchyrollSubCategoriesResponse: ...
    @overload
    async def up_next(self, **params: Unpack[CrunchyrollUpNextStreamParams]) -> BinaryIO: ...
    @overload
    async def up_next(self, **params: Unpack[CrunchyrollUpNextTextResponseParams]) -> str: ...
    @overload
    async def up_next(self, **params: Unpack[CrunchyrollUpNextDefaultParams]) -> CrunchyrollUpNextResponse: ...

CrunchyrollBrowseDefaultParams = TypedDict('CrunchyrollBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort_by': NotRequired[Literal['popularity', 'newly_added', 'alphabetical']],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'seasonal_tag': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'q': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollBrowseTextResponseParams = TypedDict('CrunchyrollBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort_by': NotRequired[Literal['popularity', 'newly_added', 'alphabetical']],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'seasonal_tag': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'q': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollBrowseStreamParams = TypedDict('CrunchyrollBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort_by': NotRequired[Literal['popularity', 'newly_added', 'alphabetical']],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'seasonal_tag': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'q': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollBrowseIndexDefaultParams = TypedDict('CrunchyrollBrowseIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollBrowseIndexTextResponseParams = TypedDict('CrunchyrollBrowseIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollBrowseIndexStreamParams = TypedDict('CrunchyrollBrowseIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
    'categories': NotRequired[str],
    'is_subbed': NotRequired[Literal['true', 'false']],
    'is_dubbed': NotRequired[Literal['true', 'false']],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCategoriesDefaultParams = TypedDict('CrunchyrollCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCategoriesTextResponseParams = TypedDict('CrunchyrollCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCategoriesStreamParams = TypedDict('CrunchyrollCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCollectionDefaultParams = TypedDict('CrunchyrollCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCollectionTextResponseParams = TypedDict('CrunchyrollCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollCollectionStreamParams = TypedDict('CrunchyrollCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodeDefaultParams = TypedDict('CrunchyrollEpisodeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodeTextResponseParams = TypedDict('CrunchyrollEpisodeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodeStreamParams = TypedDict('CrunchyrollEpisodeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodesDefaultParams = TypedDict('CrunchyrollEpisodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_id': Required[str],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodesTextResponseParams = TypedDict('CrunchyrollEpisodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_id': Required[str],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollEpisodesStreamParams = TypedDict('CrunchyrollEpisodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_id': Required[str],
    'filtered_audio_locale': NotRequired[str],
    'filtered_text_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollHomeFeedDefaultParams = TypedDict('CrunchyrollHomeFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollHomeFeedTextResponseParams = TypedDict('CrunchyrollHomeFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollHomeFeedStreamParams = TypedDict('CrunchyrollHomeFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollLanguagesDefaultParams = TypedDict('CrunchyrollLanguagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CrunchyrollLanguagesTextResponseParams = TypedDict('CrunchyrollLanguagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CrunchyrollLanguagesStreamParams = TypedDict('CrunchyrollLanguagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CrunchyrollMusicArtistConcertsDefaultParams = TypedDict('CrunchyrollMusicArtistConcertsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistConcertsTextResponseParams = TypedDict('CrunchyrollMusicArtistConcertsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistConcertsStreamParams = TypedDict('CrunchyrollMusicArtistConcertsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistVideosDefaultParams = TypedDict('CrunchyrollMusicArtistVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistVideosTextResponseParams = TypedDict('CrunchyrollMusicArtistVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistVideosStreamParams = TypedDict('CrunchyrollMusicArtistVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistsDefaultParams = TypedDict('CrunchyrollMusicArtistsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistsTextResponseParams = TypedDict('CrunchyrollMusicArtistsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicArtistsStreamParams = TypedDict('CrunchyrollMusicArtistsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicConcertsDefaultParams = TypedDict('CrunchyrollMusicConcertsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicConcertsTextResponseParams = TypedDict('CrunchyrollMusicConcertsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicConcertsStreamParams = TypedDict('CrunchyrollMusicConcertsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeaturedDefaultParams = TypedDict('CrunchyrollMusicFeaturedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeaturedTextResponseParams = TypedDict('CrunchyrollMusicFeaturedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeaturedStreamParams = TypedDict('CrunchyrollMusicFeaturedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series_id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeedDefaultParams = TypedDict('CrunchyrollMusicFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeedTextResponseParams = TypedDict('CrunchyrollMusicFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicFeedStreamParams = TypedDict('CrunchyrollMusicFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicVideosDefaultParams = TypedDict('CrunchyrollMusicVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicVideosTextResponseParams = TypedDict('CrunchyrollMusicVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollMusicVideosStreamParams = TypedDict('CrunchyrollMusicVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollNewsDefaultParams = TypedDict('CrunchyrollNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'top_n': NotRequired[int],
    'latest_n': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
}, total=False)

CrunchyrollNewsTextResponseParams = TypedDict('CrunchyrollNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'top_n': NotRequired[int],
    'latest_n': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
}, total=False)

CrunchyrollNewsStreamParams = TypedDict('CrunchyrollNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'top_n': NotRequired[int],
    'latest_n': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
}, total=False)

CrunchyrollObjectsDefaultParams = TypedDict('CrunchyrollObjectsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollObjectsTextResponseParams = TypedDict('CrunchyrollObjectsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollObjectsStreamParams = TypedDict('CrunchyrollObjectsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollPreviousEpisodeDefaultParams = TypedDict('CrunchyrollPreviousEpisodeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollPreviousEpisodeTextResponseParams = TypedDict('CrunchyrollPreviousEpisodeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollPreviousEpisodeStreamParams = TypedDict('CrunchyrollPreviousEpisodeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollRatingDefaultParams = TypedDict('CrunchyrollRatingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
}, total=False)

CrunchyrollRatingTextResponseParams = TypedDict('CrunchyrollRatingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
}, total=False)

CrunchyrollRatingStreamParams = TypedDict('CrunchyrollRatingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'type': NotRequired[Literal['series', 'movie_listing', 'episode']],
}, total=False)

CrunchyrollReleaseCalendarDefaultParams = TypedDict('CrunchyrollReleaseCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'from_date': Required[str],
    'to_date': NotRequired[str],
    'sort_by': NotRequired[Literal['newly_added', 'popularity', 'alphabetical']],
    'filtered_audio_locale': NotRequired[str],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollReleaseCalendarTextResponseParams = TypedDict('CrunchyrollReleaseCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'from_date': Required[str],
    'to_date': NotRequired[str],
    'sort_by': NotRequired[Literal['newly_added', 'popularity', 'alphabetical']],
    'filtered_audio_locale': NotRequired[str],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollReleaseCalendarStreamParams = TypedDict('CrunchyrollReleaseCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'from_date': Required[str],
    'to_date': NotRequired[str],
    'sort_by': NotRequired[Literal['newly_added', 'popularity', 'alphabetical']],
    'filtered_audio_locale': NotRequired[str],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSearchDefaultParams = TypedDict('CrunchyrollSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'type': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSearchTextResponseParams = TypedDict('CrunchyrollSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'type': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSearchStreamParams = TypedDict('CrunchyrollSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'type': NotRequired[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonalTagsDefaultParams = TypedDict('CrunchyrollSeasonalTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonalTagsTextResponseParams = TypedDict('CrunchyrollSeasonalTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonalTagsStreamParams = TypedDict('CrunchyrollSeasonalTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonsDefaultParams = TypedDict('CrunchyrollSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series_id': Required[str],
    'force_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonsTextResponseParams = TypedDict('CrunchyrollSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series_id': Required[str],
    'force_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeasonsStreamParams = TypedDict('CrunchyrollSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series_id': Required[str],
    'force_locale': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeriesDefaultParams = TypedDict('CrunchyrollSeriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeriesTextResponseParams = TypedDict('CrunchyrollSeriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeriesStreamParams = TypedDict('CrunchyrollSeriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSeriesMappingDefaultParams = TypedDict('CrunchyrollSeriesMappingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series_id': Required[str],
}, total=False)

CrunchyrollSeriesMappingTextResponseParams = TypedDict('CrunchyrollSeriesMappingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series_id': Required[str],
}, total=False)

CrunchyrollSeriesMappingStreamParams = TypedDict('CrunchyrollSeriesMappingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series_id': Required[str],
}, total=False)

CrunchyrollSimilarDefaultParams = TypedDict('CrunchyrollSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSimilarTextResponseParams = TypedDict('CrunchyrollSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSimilarStreamParams = TypedDict('CrunchyrollSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'n': NotRequired[int],
    'start': NotRequired[int],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSitemapUrlsDefaultParams = TypedDict('CrunchyrollSitemapUrlsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CrunchyrollSitemapUrlsTextResponseParams = TypedDict('CrunchyrollSitemapUrlsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CrunchyrollSitemapUrlsStreamParams = TypedDict('CrunchyrollSitemapUrlsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CrunchyrollSitemapsDefaultParams = TypedDict('CrunchyrollSitemapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CrunchyrollSitemapsTextResponseParams = TypedDict('CrunchyrollSitemapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CrunchyrollSitemapsStreamParams = TypedDict('CrunchyrollSitemapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CrunchyrollSubCategoriesDefaultParams = TypedDict('CrunchyrollSubCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSubCategoriesTextResponseParams = TypedDict('CrunchyrollSubCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollSubCategoriesStreamParams = TypedDict('CrunchyrollSubCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollUpNextDefaultParams = TypedDict('CrunchyrollUpNextDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollUpNextTextResponseParams = TypedDict('CrunchyrollUpNextTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)

CrunchyrollUpNextStreamParams = TypedDict('CrunchyrollUpNextStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'preferred_audio_language': NotRequired[str],
    'locale': NotRequired[Literal['en-US', 'id-ID', 'de-DE', 'es-419', 'es-ES', 'fr-FR', 'it-IT', 'ko-KR', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'ar-SA', 'hi-IN', 'th-TH', 'zh-TW']],
    'country': NotRequired[Literal['US', 'GB']],
}, total=False)
