<?php

declare(strict_types=1);

namespace Crawlora\Crunchyroll;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'crunchyroll';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 30;
    public const OPERATION_IDS = ["crunchyroll-browse", "crunchyroll-browse-index", "crunchyroll-categories", "crunchyroll-collection", "crunchyroll-episode", "crunchyroll-episodes", "crunchyroll-home-feed", "crunchyroll-languages", "crunchyroll-music-artist-concerts", "crunchyroll-music-artist-videos", "crunchyroll-music-artists", "crunchyroll-music-concerts", "crunchyroll-music-featured", "crunchyroll-music-feed", "crunchyroll-music-videos", "crunchyroll-news", "crunchyroll-objects", "crunchyroll-previous-episode", "crunchyroll-rating", "crunchyroll-release-calendar", "crunchyroll-search", "crunchyroll-seasonal-tags", "crunchyroll-seasons", "crunchyroll-series", "crunchyroll-series-mapping", "crunchyroll-similar", "crunchyroll-sitemap-urls", "crunchyroll-sitemaps", "crunchyroll-sub-categories", "crunchyroll-up-next"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"crunchyroll-browse": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-browse", "method": "GET", "params": [{"description": "Sort order; default is the source's own (alphabetical)", "enum": ["popularity", "newly_added", "alphabetical"], "in": "query", "name": "sort_by", "type": "string", "x-example": "popularity"}, {"description": "Content type; default series and movies together", "enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string", "x-example": "series"}, {"description": "Comma-separated category ids, all of which must match, e.g. action or action,isekai. Values from crunchyroll-categories and crunchyroll-sub-categories", "in": "query", "name": "categories", "type": "string", "x-example": "action"}, {"description": "Simulcast season from crunchyroll-seasonal-tags, e.g. fall-2026", "in": "query", "name": "seasonal_tag", "type": "string", "x-example": "fall-2026"}, {"description": "Only titles with (true) or without (false) subtitles", "enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string", "x-example": "true"}, {"description": "Only titles with (true) or without (false) a dub", "enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string", "x-example": "true"}, {"description": "Audio language the title must have, e.g. en-US. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "filtered_audio_locale", "type": "string", "x-example": "en-US"}, {"description": "Subtitle language the title must have, e.g. es-419. Values come from crunchyroll-languages (subtitle_languages)", "in": "query", "name": "filtered_text_locale", "type": "string", "x-example": "es-419"}, {"description": "Text the title must match", "in": "query", "name": "q", "type": "string", "x-example": "naruto"}, {"description": "Page size, 1-100; default 36 (the site's own)", "in": "query", "name": "n", "type": "integer", "x-example": 36}, {"description": "Zero-based offset; default 0", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["popularity", "newly_added", "alphabetical"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "categories", "type": "string"}, {"in": "query", "name": "seasonal_tag", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string"}, {"in": "query", "name": "filtered_audio_locale", "type": "string"}, {"in": "query", "name": "filtered_text_locale", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "n", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-browse-index": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-browse-index", "method": "GET", "params": [{"description": "Content type", "enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string", "x-example": "series"}, {"description": "Comma-separated category ids from crunchyroll-categories and crunchyroll-sub-categories", "in": "query", "name": "categories", "type": "string", "x-example": "action"}, {"description": "Only titles with (true) or without (false) subtitles", "enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string", "x-example": "true"}, {"description": "Only titles with (true) or without (false) a dub", "enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string", "x-example": "true"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/browse-index", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "categories", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-categories": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-categories", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-collection": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-collection", "method": "GET", "params": [{"description": "Collection id from crunchyroll-home-feed, e.g. Curation_Collections/Dynamic/Top_10_US", "in": "query", "name": "collection_id", "required": true, "type": "string", "x-example": "Curation_Collections/Dynamic/Top_10_US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection_id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-episode": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-episode", "method": "GET", "params": [{"description": "Episode id, e.g. G8WUND3JW", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "G8WUND3JW"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/episode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-episodes": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-episodes", "method": "GET", "params": [{"description": "Season id from crunchyroll-seasons, e.g. G6Q9GGV46", "in": "query", "name": "season_id", "required": true, "type": "string", "x-example": "G6Q9GGV46"}, {"description": "Return each episode's version in this audio language, e.g. en-US. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "filtered_audio_locale", "type": "string", "x-example": "en-US"}, {"description": "Subtitle language filter, forwarded as the site sends it. Values come from crunchyroll-languages (subtitle_languages)", "in": "query", "name": "filtered_text_locale", "type": "string", "x-example": "de-DE"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/episodes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_id", "required": true, "type": "string"}, {"in": "query", "name": "filtered_audio_locale", "type": "string"}, {"in": "query", "name": "filtered_text_locale", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-home-feed": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-home-feed", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/home-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-languages": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-languages", "method": "GET", "params": [], "path": "/crunchyroll/languages", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "crunchyroll-music-artist-concerts": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-artist-concerts", "method": "GET", "params": [{"description": "Artist id (MA...)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "MA6480DAB5"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/artist-concerts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-artist-videos": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-artist-videos", "method": "GET", "params": [{"description": "Artist id (MA...)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "MA179CB50D"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/artist-videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-artists": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-artists", "method": "GET", "params": [{"description": "Comma-separated artist ids (MA...), at most 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "MA179CB50D"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/artists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-concerts": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-concerts", "method": "GET", "params": [{"description": "Comma-separated concert ids (MC...), at most 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "MC51D55EA6"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/concerts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-featured": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-featured", "method": "GET", "params": [{"description": "Series id, e.g. GRDV0019R", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-feed": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-feed", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-videos": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-videos", "method": "GET", "params": [{"description": "Comma-separated music video ids (MV...), at most 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "MV4627F40D"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-news": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-news", "method": "GET", "params": [{"description": "Number of top stories, 1-20; default 5", "in": "query", "name": "top_n", "type": "integer", "x-example": 5}, {"description": "Number of latest stories, 1-20; default 10", "in": "query", "name": "latest_n", "type": "integer", "x-example": 10}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}], "path": "/crunchyroll/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "top_n", "type": "integer"}, {"in": "query", "name": "latest_n", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-objects": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-objects", "method": "GET", "params": [{"description": "Comma-separated content ids, at most 100, e.g. GRDV0019R,G8WUND3JW", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "GRDV0019R,G8WUND3JW"}, {"description": "Audio language whose versions to prefer. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/objects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-previous-episode": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-previous-episode", "method": "GET", "params": [{"description": "Episode id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GWDU893ZZ"}, {"description": "Audio language whose episode version to return. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/previous-episode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-rating": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-rating", "method": "GET", "params": [{"description": "Content id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Content type; default series", "enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string", "x-example": "series"}], "path": "/crunchyroll/rating", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-release-calendar": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-release-calendar", "method": "GET", "params": [{"description": "Window start: a date (read as 00:00 UTC) or an RFC 3339 time", "in": "query", "name": "from_date", "required": true, "type": "string", "x-example": "2026-11-17"}, {"description": "Window end: a date (read as the end of that UTC day) or an RFC 3339 time; default from_date plus 7 days; at most 30 days after from_date", "in": "query", "name": "to_date", "type": "string", "x-example": "2026-11-24"}, {"description": "Order; default newly_added", "enum": ["newly_added", "popularity", "alphabetical"], "in": "query", "name": "sort_by", "type": "string", "x-example": "newly_added"}, {"description": "Audio language, e.g. en-US for dub releases only. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "filtered_audio_locale", "type": "string", "x-example": "en-US"}, {"description": "Zero-based offset; the source returns at most 500 episodes per call", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/release-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "from_date", "required": true, "type": "string"}, {"in": "query", "name": "to_date", "type": "string"}, {"enum": ["newly_added", "popularity", "alphabetical"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "filtered_audio_locale", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-search": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-search", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "one piece"}, {"description": "Comma-separated result groups; any of top_results, series, movie_listing, episode, music. Default: top_results, series, movie_listing and episode", "in": "query", "name": "type", "type": "string", "x-example": "series,episode"}, {"description": "Results per group, 1-100; default 20", "in": "query", "name": "n", "type": "integer", "x-example": 20}, {"description": "Zero-based offset into each group; default 0", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Audio language whose versions to prefer. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "n", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-seasonal-tags": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-seasonal-tags", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/seasonal-tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-seasons": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-seasons", "method": "GET", "params": [{"description": "Series id, e.g. GRDV0019R", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Audio language whose season versions to return, e.g. en-US or ja-JP. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "force_locale", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}, {"in": "query", "name": "force_locale", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-series": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-series", "method": "GET", "params": [{"description": "Series id, e.g. GRDV0019R", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-series-mapping": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-series-mapping", "method": "GET", "params": [{"description": "Anime series id, e.g. GRDV0019R", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "GRDV0019R"}], "path": "/crunchyroll/series-mapping", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-similar": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-similar", "method": "GET", "params": [{"description": "Series or movie id, e.g. GRDV0019R", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Results, 1-50; default 20", "in": "query", "name": "n", "type": "integer", "x-example": 20}, {"description": "Zero-based offset; default 0", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "n", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-sitemap-urls", "method": "GET", "params": [{"description": "Child sitemap URL exactly as crunchyroll-sitemaps lists it", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.crunchyroll.com/sitemaps/series/A.xml?page=0"}], "path": "/crunchyroll/sitemap-urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-sitemaps", "method": "GET", "params": [], "path": "/crunchyroll/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "crunchyroll-sub-categories": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-sub-categories", "method": "GET", "params": [{"description": "Parent category id from crunchyroll-categories, e.g. action or slice of life", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "action"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/sub-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-up-next": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-up-next", "method": "GET", "params": [{"description": "Series id (the episode to start with) or episode id (the next episode)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Audio language whose episode version to return, e.g. en-US. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/up-next", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-crunchyroll-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-browse", $params, $responseType);
    }
    public function browse_index(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-browse-index", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-categories", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-collection", $params, $responseType);
    }
    public function episode(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-episode", $params, $responseType);
    }
    public function episodes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-episodes", $params, $responseType);
    }
    public function home_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-home-feed", $params, $responseType);
    }
    public function languages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-languages", $params, $responseType);
    }
    public function music_artist_concerts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-artist-concerts", $params, $responseType);
    }
    public function music_artist_videos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-artist-videos", $params, $responseType);
    }
    public function music_artists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-artists", $params, $responseType);
    }
    public function music_concerts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-concerts", $params, $responseType);
    }
    public function music_featured(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-featured", $params, $responseType);
    }
    public function music_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-feed", $params, $responseType);
    }
    public function music_videos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-music-videos", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-news", $params, $responseType);
    }
    public function objects(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-objects", $params, $responseType);
    }
    public function previous_episode(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-previous-episode", $params, $responseType);
    }
    public function rating(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-rating", $params, $responseType);
    }
    public function release_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-release-calendar", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-search", $params, $responseType);
    }
    public function seasonal_tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-seasonal-tags", $params, $responseType);
    }
    public function seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-seasons", $params, $responseType);
    }
    public function series(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-series", $params, $responseType);
    }
    public function series_mapping(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-series-mapping", $params, $responseType);
    }
    public function similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-similar", $params, $responseType);
    }
    public function sitemap_urls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-sitemap-urls", $params, $responseType);
    }
    public function sitemaps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-sitemaps", $params, $responseType);
    }
    public function sub_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-sub-categories", $params, $responseType);
    }
    public function up_next(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("crunchyroll-up-next", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
