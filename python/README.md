# crawlora-crunchyroll — Crunchyroll API client for Python

Python client for Crawlora's hosted Crunchyroll API. It exposes 30 API endpoints covering anime discovery, series, seasons and episodes, release schedules, and music videos. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-homepage); the package does not run a browser or scrape
Crunchyroll locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Crunchyroll or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-pricing)

## Install

```sh
python -m pip install crawlora-crunchyroll
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_crunchyroll import CrunchyrollClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CrunchyrollClient(api_key=api_key) as client:
    result_1 = client.search(q='One Piece', n=3)
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `CrunchyrollClient`. Operation
methods are available directly in snake_case and through the `crunchyroll`
group. The async package client is `AsyncCrunchyrollClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_crunchyroll import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='One Piece', n=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/examples/python.py) for a complete usage example.

## Supported Crunchyroll API endpoints

This package exposes every route below through direct snake_case methods and the `crunchyroll` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-crunchyroll/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
