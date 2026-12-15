require "json"
require "net/http"
require "uri"

module Crawlora
  module Crunchyroll
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"crunchyroll-browse": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-browse", "method": "GET", "params": [{"description": "Sort order; default is the source's own (alphabetical)", "enum": ["popularity", "newly_added", "alphabetical"], "in": "query", "name": "sort_by", "type": "string", "x-example": "popularity"}, {"description": "Content type; default series and movies together", "enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string", "x-example": "series"}, {"description": "Comma-separated category ids, all of which must match, e.g. action or action,isekai. Values from crunchyroll-categories and crunchyroll-sub-categories", "in": "query", "name": "categories", "type": "string", "x-example": "action"}, {"description": "Simulcast season from crunchyroll-seasonal-tags, e.g. fall-2026", "in": "query", "name": "seasonal_tag", "type": "string", "x-example": "fall-2026"}, {"description": "Only titles with (true) or without (false) subtitles", "enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string", "x-example": "true"}, {"description": "Only titles with (true) or without (false) a dub", "enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string", "x-example": "true"}, {"description": "Audio language the title must have, e.g. en-US. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "filtered_audio_locale", "type": "string", "x-example": "en-US"}, {"description": "Subtitle language the title must have, e.g. es-419. Values come from crunchyroll-languages (subtitle_languages)", "in": "query", "name": "filtered_text_locale", "type": "string", "x-example": "es-419"}, {"description": "Text the title must match", "in": "query", "name": "q", "type": "string", "x-example": "naruto"}, {"description": "Page size, 1-100; default 36 (the site's own)", "in": "query", "name": "n", "type": "integer", "x-example": 36}, {"description": "Zero-based offset; default 0", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["popularity", "newly_added", "alphabetical"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "categories", "type": "string"}, {"in": "query", "name": "seasonal_tag", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string"}, {"in": "query", "name": "filtered_audio_locale", "type": "string"}, {"in": "query", "name": "filtered_text_locale", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "n", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-browse-index": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-browse-index", "method": "GET", "params": [{"description": "Content type", "enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string", "x-example": "series"}, {"description": "Comma-separated category ids from crunchyroll-categories and crunchyroll-sub-categories", "in": "query", "name": "categories", "type": "string", "x-example": "action"}, {"description": "Only titles with (true) or without (false) subtitles", "enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string", "x-example": "true"}, {"description": "Only titles with (true) or without (false) a dub", "enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string", "x-example": "true"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/browse-index", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "categories", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_subbed", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "is_dubbed", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-categories": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-categories", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-collection": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-collection", "method": "GET", "params": [{"description": "Collection id from crunchyroll-home-feed, e.g. Curation_Collections/Dynamic/Top_10_US", "in": "query", "name": "collection_id", "required": true, "type": "string", "x-example": "Curation_Collections/Dynamic/Top_10_US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection_id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-episode": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-episode", "method": "GET", "params": [{"description": "Episode id, e.g. G8WUND3JW", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "G8WUND3JW"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/episode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-episodes": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-episodes", "method": "GET", "params": [{"description": "Season id from crunchyroll-seasons, e.g. G6Q9GGV46", "in": "query", "name": "season_id", "required": true, "type": "string", "x-example": "G6Q9GGV46"}, {"description": "Return each episode's version in this audio language, e.g. en-US. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "filtered_audio_locale", "type": "string", "x-example": "en-US"}, {"description": "Subtitle language filter, forwarded as the site sends it. Values come from crunchyroll-languages (subtitle_languages)", "in": "query", "name": "filtered_text_locale", "type": "string", "x-example": "de-DE"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/episodes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_id", "required": true, "type": "string"}, {"in": "query", "name": "filtered_audio_locale", "type": "string"}, {"in": "query", "name": "filtered_text_locale", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-home-feed": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-home-feed", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/home-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-languages": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-languages", "method": "GET", "params": [], "path": "/crunchyroll/languages", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "crunchyroll-music-artist-concerts": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-artist-concerts", "method": "GET", "params": [{"description": "Artist id (MA...)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "MA6480DAB5"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/artist-concerts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-artist-videos": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-artist-videos", "method": "GET", "params": [{"description": "Artist id (MA...)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "MA179CB50D"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/artist-videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-artists": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-artists", "method": "GET", "params": [{"description": "Comma-separated artist ids (MA...), at most 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "MA179CB50D"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/artists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-concerts": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-concerts", "method": "GET", "params": [{"description": "Comma-separated concert ids (MC...), at most 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "MC51D55EA6"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/concerts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-featured": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-featured", "method": "GET", "params": [{"description": "Series id, e.g. GRDV0019R", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-feed": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-feed", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-music-videos": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-music-videos", "method": "GET", "params": [{"description": "Comma-separated music video ids (MV...), at most 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "MV4627F40D"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/music/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-news": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-news", "method": "GET", "params": [{"description": "Number of top stories, 1-20; default 5", "in": "query", "name": "top_n", "type": "integer", "x-example": 5}, {"description": "Number of latest stories, 1-20; default 10", "in": "query", "name": "latest_n", "type": "integer", "x-example": 10}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}], "path": "/crunchyroll/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "top_n", "type": "integer"}, {"in": "query", "name": "latest_n", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-objects": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-objects", "method": "GET", "params": [{"description": "Comma-separated content ids, at most 100, e.g. GRDV0019R,G8WUND3JW", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "GRDV0019R,G8WUND3JW"}, {"description": "Audio language whose versions to prefer. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/objects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-previous-episode": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-previous-episode", "method": "GET", "params": [{"description": "Episode id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GWDU893ZZ"}, {"description": "Audio language whose episode version to return. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/previous-episode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-rating": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-rating", "method": "GET", "params": [{"description": "Content id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Content type; default series", "enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string", "x-example": "series"}], "path": "/crunchyroll/rating", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["series", "movie_listing", "episode"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-release-calendar": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-release-calendar", "method": "GET", "params": [{"description": "Window start: a date (read as 00:00 UTC) or an RFC 3339 time", "in": "query", "name": "from_date", "required": true, "type": "string", "x-example": "2026-11-17"}, {"description": "Window end: a date (read as the end of that UTC day) or an RFC 3339 time; default from_date plus 7 days; at most 30 days after from_date", "in": "query", "name": "to_date", "type": "string", "x-example": "2026-11-24"}, {"description": "Order; default newly_added", "enum": ["newly_added", "popularity", "alphabetical"], "in": "query", "name": "sort_by", "type": "string", "x-example": "newly_added"}, {"description": "Audio language, e.g. en-US for dub releases only. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "filtered_audio_locale", "type": "string", "x-example": "en-US"}, {"description": "Zero-based offset; the source returns at most 500 episodes per call", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/release-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "from_date", "required": true, "type": "string"}, {"in": "query", "name": "to_date", "type": "string"}, {"enum": ["newly_added", "popularity", "alphabetical"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "filtered_audio_locale", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-search": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-search", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "one piece"}, {"description": "Comma-separated result groups; any of top_results, series, movie_listing, episode, music. Default: top_results, series, movie_listing and episode", "in": "query", "name": "type", "type": "string", "x-example": "series,episode"}, {"description": "Results per group, 1-100; default 20", "in": "query", "name": "n", "type": "integer", "x-example": 20}, {"description": "Zero-based offset into each group; default 0", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Audio language whose versions to prefer. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "n", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-seasonal-tags": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-seasonal-tags", "method": "GET", "params": [{"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/seasonal-tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-seasons": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-seasons", "method": "GET", "params": [{"description": "Series id, e.g. GRDV0019R", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Audio language whose season versions to return, e.g. en-US or ja-JP. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "force_locale", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}, {"in": "query", "name": "force_locale", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-series": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-series", "method": "GET", "params": [{"description": "Series id, e.g. GRDV0019R", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-series-mapping": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-series-mapping", "method": "GET", "params": [{"description": "Anime series id, e.g. GRDV0019R", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "GRDV0019R"}], "path": "/crunchyroll/series-mapping", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-similar": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-similar", "method": "GET", "params": [{"description": "Series or movie id, e.g. GRDV0019R", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Results, 1-50; default 20", "in": "query", "name": "n", "type": "integer", "x-example": 20}, {"description": "Zero-based offset; default 0", "in": "query", "name": "start", "type": "integer", "x-example": 0}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "n", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-sitemap-urls", "method": "GET", "params": [{"description": "Child sitemap URL exactly as crunchyroll-sitemaps lists it", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.crunchyroll.com/sitemaps/series/A.xml?page=0"}], "path": "/crunchyroll/sitemap-urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-sitemaps", "method": "GET", "params": [], "path": "/crunchyroll/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "crunchyroll-sub-categories": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-sub-categories", "method": "GET", "params": [{"description": "Parent category id from crunchyroll-categories, e.g. action or slice of life", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "action"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/sub-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "crunchyroll-up-next": {"bodyParam": null, "bodyRequired": false, "id": "crunchyroll-up-next", "method": "GET", "params": [{"description": "Series id (the episode to start with) or episode id (the next episode)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "GRDV0019R"}, {"description": "Audio language whose episode version to return, e.g. en-US. Values come from crunchyroll-languages (audio_languages); unknown values are rejected because the source silently ignores them", "in": "query", "name": "preferred_audio_language", "type": "string", "x-example": "en-US"}, {"description": "Interface locale for titles and descriptions; default en-US", "enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Catalogue country: US (default) or GB. The catalogue, availability, panels and feeds differ by country.", "enum": ["US", "GB"], "in": "query", "name": "country", "type": "string", "x-example": "GB"}], "path": "/crunchyroll/up-next", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "preferred_audio_language", "type": "string"}, {"enum": ["en-US", "id-ID", "de-DE", "es-419", "es-ES", "fr-FR", "it-IT", "ko-KR", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "ar-SA", "hi-IN", "th-TH", "zh-TW"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["US", "GB"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["crunchyroll-browse", "crunchyroll-browse-index", "crunchyroll-categories", "crunchyroll-collection", "crunchyroll-episode", "crunchyroll-episodes", "crunchyroll-home-feed", "crunchyroll-languages", "crunchyroll-music-artist-concerts", "crunchyroll-music-artist-videos", "crunchyroll-music-artists", "crunchyroll-music-concerts", "crunchyroll-music-featured", "crunchyroll-music-feed", "crunchyroll-music-videos", "crunchyroll-news", "crunchyroll-objects", "crunchyroll-previous-episode", "crunchyroll-rating", "crunchyroll-release-calendar", "crunchyroll-search", "crunchyroll-seasonal-tags", "crunchyroll-seasons", "crunchyroll-series", "crunchyroll-series-mapping", "crunchyroll-similar", "crunchyroll-sitemap-urls", "crunchyroll-sitemaps", "crunchyroll-sub-categories", "crunchyroll-up-next"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-crunchyroll-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-browse', params, response_type: response_type)
      end
      define_method('browse_index') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-browse-index', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-categories', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-collection', params, response_type: response_type)
      end
      define_method('episode') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-episode', params, response_type: response_type)
      end
      define_method('episodes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-episodes', params, response_type: response_type)
      end
      define_method('home_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-home-feed', params, response_type: response_type)
      end
      define_method('languages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-languages', params, response_type: response_type)
      end
      define_method('music_artist_concerts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-artist-concerts', params, response_type: response_type)
      end
      define_method('music_artist_videos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-artist-videos', params, response_type: response_type)
      end
      define_method('music_artists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-artists', params, response_type: response_type)
      end
      define_method('music_concerts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-concerts', params, response_type: response_type)
      end
      define_method('music_featured') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-featured', params, response_type: response_type)
      end
      define_method('music_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-feed', params, response_type: response_type)
      end
      define_method('music_videos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-music-videos', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-news', params, response_type: response_type)
      end
      define_method('objects') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-objects', params, response_type: response_type)
      end
      define_method('previous_episode') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-previous-episode', params, response_type: response_type)
      end
      define_method('rating') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-rating', params, response_type: response_type)
      end
      define_method('release_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-release-calendar', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-search', params, response_type: response_type)
      end
      define_method('seasonal_tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-seasonal-tags', params, response_type: response_type)
      end
      define_method('seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-seasons', params, response_type: response_type)
      end
      define_method('series') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-series', params, response_type: response_type)
      end
      define_method('series_mapping') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-series-mapping', params, response_type: response_type)
      end
      define_method('similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-similar', params, response_type: response_type)
      end
      define_method('sitemap_urls') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-sitemap-urls', params, response_type: response_type)
      end
      define_method('sitemaps') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-sitemaps', params, response_type: response_type)
      end
      define_method('sub_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-sub-categories', params, response_type: response_type)
      end
      define_method('up_next') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('crunchyroll-up-next', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
