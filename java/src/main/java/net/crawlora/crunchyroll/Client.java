package net.crawlora.crunchyroll;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Crunchyroll endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 30;
    public static final List<String> OPERATION_IDS = List.of(
            "crunchyroll-browse",
            "crunchyroll-browse-index",
            "crunchyroll-categories",
            "crunchyroll-collection",
            "crunchyroll-episode",
            "crunchyroll-episodes",
            "crunchyroll-home-feed",
            "crunchyroll-languages",
            "crunchyroll-music-artist-concerts",
            "crunchyroll-music-artist-videos",
            "crunchyroll-music-artists",
            "crunchyroll-music-concerts",
            "crunchyroll-music-featured",
            "crunchyroll-music-feed",
            "crunchyroll-music-videos",
            "crunchyroll-news",
            "crunchyroll-objects",
            "crunchyroll-previous-episode",
            "crunchyroll-rating",
            "crunchyroll-release-calendar",
            "crunchyroll-search",
            "crunchyroll-seasonal-tags",
            "crunchyroll-seasons",
            "crunchyroll-series",
            "crunchyroll-series-mapping",
            "crunchyroll-similar",
            "crunchyroll-sitemap-urls",
            "crunchyroll-sitemaps",
            "crunchyroll-sub-categories",
            "crunchyroll-up-next"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("crunchyroll-browse", new Operation("crunchyroll-browse", "GET", "/crunchyroll/browse", Map.ofEntries(Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("popularity", "newly_added", "alphabetical"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("series", "movie_listing", "episode"), "csv")), Map.entry("categories", new Param("categories", "query", false, "string", List.of(), "csv")), Map.entry("seasonal_tag", new Param("seasonal_tag", "query", false, "string", List.of(), "csv")), Map.entry("is_subbed", new Param("is_subbed", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("is_dubbed", new Param("is_dubbed", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("filtered_audio_locale", new Param("filtered_audio_locale", "query", false, "string", List.of(), "csv")), Map.entry("filtered_text_locale", new Param("filtered_text_locale", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("n", new Param("n", "query", false, "integer", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-browse-index", new Operation("crunchyroll-browse-index", "GET", "/crunchyroll/browse-index", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("series", "movie_listing", "episode"), "csv")), Map.entry("categories", new Param("categories", "query", false, "string", List.of(), "csv")), Map.entry("is_subbed", new Param("is_subbed", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("is_dubbed", new Param("is_dubbed", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-categories", new Operation("crunchyroll-categories", "GET", "/crunchyroll/categories", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-collection", new Operation("crunchyroll-collection", "GET", "/crunchyroll/collection", Map.ofEntries(Map.entry("collection_id", new Param("collection_id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-episode", new Operation("crunchyroll-episode", "GET", "/crunchyroll/episode", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-episodes", new Operation("crunchyroll-episodes", "GET", "/crunchyroll/episodes", Map.ofEntries(Map.entry("season_id", new Param("season_id", "query", true, "string", List.of(), "csv")), Map.entry("filtered_audio_locale", new Param("filtered_audio_locale", "query", false, "string", List.of(), "csv")), Map.entry("filtered_text_locale", new Param("filtered_text_locale", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-home-feed", new Operation("crunchyroll-home-feed", "GET", "/crunchyroll/home-feed", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-languages", new Operation("crunchyroll-languages", "GET", "/crunchyroll/languages", Map.of(), List.of("application/json")));
        operations.put("crunchyroll-music-artist-concerts", new Operation("crunchyroll-music-artist-concerts", "GET", "/crunchyroll/music/artist-concerts", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-music-artist-videos", new Operation("crunchyroll-music-artist-videos", "GET", "/crunchyroll/music/artist-videos", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-music-artists", new Operation("crunchyroll-music-artists", "GET", "/crunchyroll/music/artists", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-music-concerts", new Operation("crunchyroll-music-concerts", "GET", "/crunchyroll/music/concerts", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-music-featured", new Operation("crunchyroll-music-featured", "GET", "/crunchyroll/music/featured", Map.ofEntries(Map.entry("series_id", new Param("series_id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-music-feed", new Operation("crunchyroll-music-feed", "GET", "/crunchyroll/music/feed", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-music-videos", new Operation("crunchyroll-music-videos", "GET", "/crunchyroll/music/videos", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-news", new Operation("crunchyroll-news", "GET", "/crunchyroll/news", Map.ofEntries(Map.entry("top_n", new Param("top_n", "query", false, "integer", List.of(), "csv")), Map.entry("latest_n", new Param("latest_n", "query", false, "integer", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-objects", new Operation("crunchyroll-objects", "GET", "/crunchyroll/objects", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv")), Map.entry("preferred_audio_language", new Param("preferred_audio_language", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-previous-episode", new Operation("crunchyroll-previous-episode", "GET", "/crunchyroll/previous-episode", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("preferred_audio_language", new Param("preferred_audio_language", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-rating", new Operation("crunchyroll-rating", "GET", "/crunchyroll/rating", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("series", "movie_listing", "episode"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-release-calendar", new Operation("crunchyroll-release-calendar", "GET", "/crunchyroll/release-calendar", Map.ofEntries(Map.entry("from_date", new Param("from_date", "query", true, "string", List.of(), "csv")), Map.entry("to_date", new Param("to_date", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("newly_added", "popularity", "alphabetical"), "csv")), Map.entry("filtered_audio_locale", new Param("filtered_audio_locale", "query", false, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-search", new Operation("crunchyroll-search", "GET", "/crunchyroll/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of(), "csv")), Map.entry("n", new Param("n", "query", false, "integer", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("preferred_audio_language", new Param("preferred_audio_language", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-seasonal-tags", new Operation("crunchyroll-seasonal-tags", "GET", "/crunchyroll/seasonal-tags", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-seasons", new Operation("crunchyroll-seasons", "GET", "/crunchyroll/seasons", Map.ofEntries(Map.entry("series_id", new Param("series_id", "query", true, "string", List.of(), "csv")), Map.entry("force_locale", new Param("force_locale", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-series", new Operation("crunchyroll-series", "GET", "/crunchyroll/series", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-series-mapping", new Operation("crunchyroll-series-mapping", "GET", "/crunchyroll/series-mapping", Map.ofEntries(Map.entry("series_id", new Param("series_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-similar", new Operation("crunchyroll-similar", "GET", "/crunchyroll/similar", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("n", new Param("n", "query", false, "integer", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-sitemap-urls", new Operation("crunchyroll-sitemap-urls", "GET", "/crunchyroll/sitemap-urls", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-sitemaps", new Operation("crunchyroll-sitemaps", "GET", "/crunchyroll/sitemaps", Map.of(), List.of("application/json")));
        operations.put("crunchyroll-sub-categories", new Operation("crunchyroll-sub-categories", "GET", "/crunchyroll/sub-categories", Map.ofEntries(Map.entry("category", new Param("category", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        operations.put("crunchyroll-up-next", new Operation("crunchyroll-up-next", "GET", "/crunchyroll/up-next", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("preferred_audio_language", new Param("preferred_audio_language", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("US", "GB"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Crunchyroll operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object browse(Map<String, ?> params) { return request("crunchyroll-browse", params); }
    public Object browseIndex(Map<String, ?> params) { return request("crunchyroll-browse-index", params); }
    public Object categories(Map<String, ?> params) { return request("crunchyroll-categories", params); }
    public Object collection(Map<String, ?> params) { return request("crunchyroll-collection", params); }
    public Object episode(Map<String, ?> params) { return request("crunchyroll-episode", params); }
    public Object episodes(Map<String, ?> params) { return request("crunchyroll-episodes", params); }
    public Object homeFeed(Map<String, ?> params) { return request("crunchyroll-home-feed", params); }
    public Object languages(Map<String, ?> params) { return request("crunchyroll-languages", params); }
    public Object musicArtistConcerts(Map<String, ?> params) { return request("crunchyroll-music-artist-concerts", params); }
    public Object musicArtistVideos(Map<String, ?> params) { return request("crunchyroll-music-artist-videos", params); }
    public Object musicArtists(Map<String, ?> params) { return request("crunchyroll-music-artists", params); }
    public Object musicConcerts(Map<String, ?> params) { return request("crunchyroll-music-concerts", params); }
    public Object musicFeatured(Map<String, ?> params) { return request("crunchyroll-music-featured", params); }
    public Object musicFeed(Map<String, ?> params) { return request("crunchyroll-music-feed", params); }
    public Object musicVideos(Map<String, ?> params) { return request("crunchyroll-music-videos", params); }
    public Object news(Map<String, ?> params) { return request("crunchyroll-news", params); }
    public Object objects(Map<String, ?> params) { return request("crunchyroll-objects", params); }
    public Object previousEpisode(Map<String, ?> params) { return request("crunchyroll-previous-episode", params); }
    public Object rating(Map<String, ?> params) { return request("crunchyroll-rating", params); }
    public Object releaseCalendar(Map<String, ?> params) { return request("crunchyroll-release-calendar", params); }
    public Object search(Map<String, ?> params) { return request("crunchyroll-search", params); }
    public Object seasonalTags(Map<String, ?> params) { return request("crunchyroll-seasonal-tags", params); }
    public Object seasons(Map<String, ?> params) { return request("crunchyroll-seasons", params); }
    public Object series(Map<String, ?> params) { return request("crunchyroll-series", params); }
    public Object seriesMapping(Map<String, ?> params) { return request("crunchyroll-series-mapping", params); }
    public Object similar(Map<String, ?> params) { return request("crunchyroll-similar", params); }
    public Object sitemapUrls(Map<String, ?> params) { return request("crunchyroll-sitemap-urls", params); }
    public Object sitemaps(Map<String, ?> params) { return request("crunchyroll-sitemaps", params); }
    public Object subCategories(Map<String, ?> params) { return request("crunchyroll-sub-categories", params); }
    public Object upNext(Map<String, ?> params) { return request("crunchyroll-up-next", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
