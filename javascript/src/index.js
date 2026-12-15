import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CrunchyrollClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-crunchyroll-js/0.1.0" });
    this["browse"] = (...args) => this.request("crunchyroll-browse", ...args);
    this["browseIndex"] = (...args) => this.request("crunchyroll-browse-index", ...args);
    this["categories"] = (...args) => this.request("crunchyroll-categories", ...args);
    this["collection"] = (...args) => this.request("crunchyroll-collection", ...args);
    this["episode"] = (...args) => this.request("crunchyroll-episode", ...args);
    this["episodes"] = (...args) => this.request("crunchyroll-episodes", ...args);
    this["homeFeed"] = (...args) => this.request("crunchyroll-home-feed", ...args);
    this["languages"] = (...args) => this.request("crunchyroll-languages", ...args);
    this["musicArtistConcerts"] = (...args) => this.request("crunchyroll-music-artist-concerts", ...args);
    this["musicArtistVideos"] = (...args) => this.request("crunchyroll-music-artist-videos", ...args);
    this["musicArtists"] = (...args) => this.request("crunchyroll-music-artists", ...args);
    this["musicConcerts"] = (...args) => this.request("crunchyroll-music-concerts", ...args);
    this["musicFeatured"] = (...args) => this.request("crunchyroll-music-featured", ...args);
    this["musicFeed"] = (...args) => this.request("crunchyroll-music-feed", ...args);
    this["musicVideos"] = (...args) => this.request("crunchyroll-music-videos", ...args);
    this["news"] = (...args) => this.request("crunchyroll-news", ...args);
    this["objects"] = (...args) => this.request("crunchyroll-objects", ...args);
    this["previousEpisode"] = (...args) => this.request("crunchyroll-previous-episode", ...args);
    this["rating"] = (...args) => this.request("crunchyroll-rating", ...args);
    this["releaseCalendar"] = (...args) => this.request("crunchyroll-release-calendar", ...args);
    this["search"] = (...args) => this.request("crunchyroll-search", ...args);
    this["seasonalTags"] = (...args) => this.request("crunchyroll-seasonal-tags", ...args);
    this["seasons"] = (...args) => this.request("crunchyroll-seasons", ...args);
    this["series"] = (...args) => this.request("crunchyroll-series", ...args);
    this["seriesMapping"] = (...args) => this.request("crunchyroll-series-mapping", ...args);
    this["similar"] = (...args) => this.request("crunchyroll-similar", ...args);
    this["sitemapUrls"] = (...args) => this.request("crunchyroll-sitemap-urls", ...args);
    this["sitemaps"] = (...args) => this.request("crunchyroll-sitemaps", ...args);
    this["subCategories"] = (...args) => this.request("crunchyroll-sub-categories", ...args);
    this["upNext"] = (...args) => this.request("crunchyroll-up-next", ...args);
  }
}

export { CrunchyrollClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CrunchyrollClient;
