# Crawlora Crunchyroll API client for Java

The official Java client for Crawlora's hosted Crunchyroll API. It exposes 30 endpoints covering anime discovery, series, seasons and episodes, release schedules, and music videos. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-crunchyroll</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-console) to get an API key.

```java
import net.crawlora.crunchyroll.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "One Piece"), Map.entry("n", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Crunchyroll API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/crunchyroll/browse` | `crunchyroll-browse` | Browse the Crunchyroll catalogue |
| `GET` | `/crunchyroll/browse-index` | `crunchyroll-browse-index` | Get the Crunchyroll A-Z index |
| `GET` | `/crunchyroll/categories` | `crunchyroll-categories` | List Crunchyroll categories |
| `GET` | `/crunchyroll/collection` | `crunchyroll-collection` | List the titles of a Crunchyroll home-feed collection |
| `GET` | `/crunchyroll/episode` | `crunchyroll-episode` | Get one Crunchyroll episode |
| `GET` | `/crunchyroll/episodes` | `crunchyroll-episodes` | List a Crunchyroll season's episodes |
| `GET` | `/crunchyroll/home-feed` | `crunchyroll-home-feed` | Get the Crunchyroll home feed |
| `GET` | `/crunchyroll/languages` | `crunchyroll-languages` | List Crunchyroll audio and subtitle languages |
| `GET` | `/crunchyroll/music/artist-concerts` | `crunchyroll-music-artist-concerts` | List a Crunchyroll Music artist's concerts |
| `GET` | `/crunchyroll/music/artist-videos` | `crunchyroll-music-artist-videos` | List a Crunchyroll Music artist's music videos |
| `GET` | `/crunchyroll/music/artists` | `crunchyroll-music-artists` | Get Crunchyroll Music artists |
| `GET` | `/crunchyroll/music/concerts` | `crunchyroll-music-concerts` | Look up Crunchyroll concerts |
| `GET` | `/crunchyroll/music/featured` | `crunchyroll-music-featured` | List a Crunchyroll series' music videos |
| `GET` | `/crunchyroll/music/feed` | `crunchyroll-music-feed` | Get the Crunchyroll Music landing feed |
| `GET` | `/crunchyroll/music/videos` | `crunchyroll-music-videos` | Look up Crunchyroll music videos |
| `GET` | `/crunchyroll/news` | `crunchyroll-news` | Get Crunchyroll News stories |
| `GET` | `/crunchyroll/objects` | `crunchyroll-objects` | Look up Crunchyroll titles and episodes by id |
| `GET` | `/crunchyroll/previous-episode` | `crunchyroll-previous-episode` | Get the Crunchyroll episode before an episode |
| `GET` | `/crunchyroll/rating` | `crunchyroll-rating` | Get a Crunchyroll content rating |
| `GET` | `/crunchyroll/release-calendar` | `crunchyroll-release-calendar` | List Crunchyroll episode releases in a date window |
| `GET` | `/crunchyroll/search` | `crunchyroll-search` | Search Crunchyroll |
| `GET` | `/crunchyroll/seasonal-tags` | `crunchyroll-seasonal-tags` | List Crunchyroll simulcast seasons |
| `GET` | `/crunchyroll/seasons` | `crunchyroll-seasons` | List a Crunchyroll series' seasons |
| `GET` | `/crunchyroll/series` | `crunchyroll-series` | Get one Crunchyroll series |
| `GET` | `/crunchyroll/series-mapping` | `crunchyroll-series-mapping` | Get a Crunchyroll series' manga and store links |
| `GET` | `/crunchyroll/similar` | `crunchyroll-similar` | List titles similar to a Crunchyroll series |
| `GET` | `/crunchyroll/sitemap-urls` | `crunchyroll-sitemap-urls` | List the URLs of one Crunchyroll sitemap |
| `GET` | `/crunchyroll/sitemaps` | `crunchyroll-sitemaps` | List Crunchyroll sitemaps |
| `GET` | `/crunchyroll/sub-categories` | `crunchyroll-sub-categories` | List one Crunchyroll category's sub-categories |
| `GET` | `/crunchyroll/up-next` | `crunchyroll-up-next` | Get the Crunchyroll episode to watch next |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-crunchyroll)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-java-api-docs)
