# Crawlora Crunchyroll API client for Ruby (`crawlora-crunchyroll`)

This Ruby gem calls Crawlora's hosted Crunchyroll API at `https://api.crawlora.net/api/v1`. It exposes 30 endpoints covering anime discovery, series, seasons and episodes, release schedules, and music videos; it does not call or scrape Crunchyroll directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-pricing)

## Install

```ruby
gem "crawlora-crunchyroll"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/crunchyroll"

client = Crawlora::Crunchyroll::Client.new
result = client.request("crunchyroll-search", JSON.parse("{\"q\": \"One Piece\", \"n\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 30 API operations.

```ruby
client = Crawlora::Crunchyroll::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Crunchyroll API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-crunchyroll) for account setup, the API operation reference, and release history.
