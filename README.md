# Crunchyroll clients for Crawlora

Official Crawlora client packages for the hosted Crunchyroll API. Access 30 API endpoints covering anime discovery, series, seasons and episodes, release schedules, and music videos from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Crunchyroll locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Crunchyroll or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/crunchyroll`](javascript/README.md)
- Python: [`crawlora-crunchyroll`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-crunchyroll`](go.mod)
- Ruby: [`crawlora-crunchyroll`](ruby/README.md)
- Java: [`net.crawlora:crawlora-crunchyroll:0.1.0`](java/README.md)
- PHP: [`crawlora/crunchyroll`](php/README.md)
- Rust: [`crawlora-crunchyroll`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 30 selected public Crunchyroll API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
