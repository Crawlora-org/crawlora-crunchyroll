import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class CrunchyrollClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browse(params?: OperationParamsMap["crunchyroll-browse"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browseIndex(params?: OperationParamsMap["crunchyroll-browse-index"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["crunchyroll-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["crunchyroll-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  episode(params: OperationParamsMap["crunchyroll-episode"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  episodes(params: OperationParamsMap["crunchyroll-episodes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  homeFeed(params?: OperationParamsMap["crunchyroll-home-feed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  languages(params?: OperationParamsMap["crunchyroll-languages"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicArtistConcerts(params: OperationParamsMap["crunchyroll-music-artist-concerts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicArtistVideos(params: OperationParamsMap["crunchyroll-music-artist-videos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicArtists(params: OperationParamsMap["crunchyroll-music-artists"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicConcerts(params: OperationParamsMap["crunchyroll-music-concerts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicFeatured(params: OperationParamsMap["crunchyroll-music-featured"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicFeed(params?: OperationParamsMap["crunchyroll-music-feed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicVideos(params: OperationParamsMap["crunchyroll-music-videos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["crunchyroll-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  objects(params: OperationParamsMap["crunchyroll-objects"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  previousEpisode(params: OperationParamsMap["crunchyroll-previous-episode"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rating(params: OperationParamsMap["crunchyroll-rating"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  releaseCalendar(params: OperationParamsMap["crunchyroll-release-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["crunchyroll-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonalTags(params?: OperationParamsMap["crunchyroll-seasonal-tags"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasons(params: OperationParamsMap["crunchyroll-seasons"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  series(params: OperationParamsMap["crunchyroll-series"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seriesMapping(params: OperationParamsMap["crunchyroll-series-mapping"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  similar(params: OperationParamsMap["crunchyroll-similar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemapUrls(params: OperationParamsMap["crunchyroll-sitemap-urls"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemaps(params?: OperationParamsMap["crunchyroll-sitemaps"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  subCategories(params: OperationParamsMap["crunchyroll-sub-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  upNext(params: OperationParamsMap["crunchyroll-up-next"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browse(params?: OperationParamsMap["crunchyroll-browse"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browseIndex(params?: OperationParamsMap["crunchyroll-browse-index"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["crunchyroll-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["crunchyroll-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  episode(params: OperationParamsMap["crunchyroll-episode"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  episodes(params: OperationParamsMap["crunchyroll-episodes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  homeFeed(params?: OperationParamsMap["crunchyroll-home-feed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  languages(params?: OperationParamsMap["crunchyroll-languages"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicArtistConcerts(params: OperationParamsMap["crunchyroll-music-artist-concerts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicArtistVideos(params: OperationParamsMap["crunchyroll-music-artist-videos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicArtists(params: OperationParamsMap["crunchyroll-music-artists"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicConcerts(params: OperationParamsMap["crunchyroll-music-concerts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicFeatured(params: OperationParamsMap["crunchyroll-music-featured"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicFeed(params?: OperationParamsMap["crunchyroll-music-feed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicVideos(params: OperationParamsMap["crunchyroll-music-videos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["crunchyroll-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  objects(params: OperationParamsMap["crunchyroll-objects"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  previousEpisode(params: OperationParamsMap["crunchyroll-previous-episode"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rating(params: OperationParamsMap["crunchyroll-rating"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  releaseCalendar(params: OperationParamsMap["crunchyroll-release-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["crunchyroll-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonalTags(params?: OperationParamsMap["crunchyroll-seasonal-tags"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasons(params: OperationParamsMap["crunchyroll-seasons"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  series(params: OperationParamsMap["crunchyroll-series"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seriesMapping(params: OperationParamsMap["crunchyroll-series-mapping"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  similar(params: OperationParamsMap["crunchyroll-similar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemapUrls(params: OperationParamsMap["crunchyroll-sitemap-urls"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemaps(params?: OperationParamsMap["crunchyroll-sitemaps"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  subCategories(params: OperationParamsMap["crunchyroll-sub-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  upNext(params: OperationParamsMap["crunchyroll-up-next"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  browse(...args: OperationRequestArgs<"crunchyroll-browse">): Promise<OperationResponseMap["crunchyroll-browse"]>;
  browseIndex(...args: OperationRequestArgs<"crunchyroll-browse-index">): Promise<OperationResponseMap["crunchyroll-browse-index"]>;
  categories(...args: OperationRequestArgs<"crunchyroll-categories">): Promise<OperationResponseMap["crunchyroll-categories"]>;
  collection(...args: OperationRequestArgs<"crunchyroll-collection">): Promise<OperationResponseMap["crunchyroll-collection"]>;
  episode(...args: OperationRequestArgs<"crunchyroll-episode">): Promise<OperationResponseMap["crunchyroll-episode"]>;
  episodes(...args: OperationRequestArgs<"crunchyroll-episodes">): Promise<OperationResponseMap["crunchyroll-episodes"]>;
  homeFeed(...args: OperationRequestArgs<"crunchyroll-home-feed">): Promise<OperationResponseMap["crunchyroll-home-feed"]>;
  languages(...args: OperationRequestArgs<"crunchyroll-languages">): Promise<OperationResponseMap["crunchyroll-languages"]>;
  musicArtistConcerts(...args: OperationRequestArgs<"crunchyroll-music-artist-concerts">): Promise<OperationResponseMap["crunchyroll-music-artist-concerts"]>;
  musicArtistVideos(...args: OperationRequestArgs<"crunchyroll-music-artist-videos">): Promise<OperationResponseMap["crunchyroll-music-artist-videos"]>;
  musicArtists(...args: OperationRequestArgs<"crunchyroll-music-artists">): Promise<OperationResponseMap["crunchyroll-music-artists"]>;
  musicConcerts(...args: OperationRequestArgs<"crunchyroll-music-concerts">): Promise<OperationResponseMap["crunchyroll-music-concerts"]>;
  musicFeatured(...args: OperationRequestArgs<"crunchyroll-music-featured">): Promise<OperationResponseMap["crunchyroll-music-featured"]>;
  musicFeed(...args: OperationRequestArgs<"crunchyroll-music-feed">): Promise<OperationResponseMap["crunchyroll-music-feed"]>;
  musicVideos(...args: OperationRequestArgs<"crunchyroll-music-videos">): Promise<OperationResponseMap["crunchyroll-music-videos"]>;
  news(...args: OperationRequestArgs<"crunchyroll-news">): Promise<OperationResponseMap["crunchyroll-news"]>;
  objects(...args: OperationRequestArgs<"crunchyroll-objects">): Promise<OperationResponseMap["crunchyroll-objects"]>;
  previousEpisode(...args: OperationRequestArgs<"crunchyroll-previous-episode">): Promise<OperationResponseMap["crunchyroll-previous-episode"]>;
  rating(...args: OperationRequestArgs<"crunchyroll-rating">): Promise<OperationResponseMap["crunchyroll-rating"]>;
  releaseCalendar(...args: OperationRequestArgs<"crunchyroll-release-calendar">): Promise<OperationResponseMap["crunchyroll-release-calendar"]>;
  search(...args: OperationRequestArgs<"crunchyroll-search">): Promise<OperationResponseMap["crunchyroll-search"]>;
  seasonalTags(...args: OperationRequestArgs<"crunchyroll-seasonal-tags">): Promise<OperationResponseMap["crunchyroll-seasonal-tags"]>;
  seasons(...args: OperationRequestArgs<"crunchyroll-seasons">): Promise<OperationResponseMap["crunchyroll-seasons"]>;
  series(...args: OperationRequestArgs<"crunchyroll-series">): Promise<OperationResponseMap["crunchyroll-series"]>;
  seriesMapping(...args: OperationRequestArgs<"crunchyroll-series-mapping">): Promise<OperationResponseMap["crunchyroll-series-mapping"]>;
  similar(...args: OperationRequestArgs<"crunchyroll-similar">): Promise<OperationResponseMap["crunchyroll-similar"]>;
  sitemapUrls(...args: OperationRequestArgs<"crunchyroll-sitemap-urls">): Promise<OperationResponseMap["crunchyroll-sitemap-urls"]>;
  sitemaps(...args: OperationRequestArgs<"crunchyroll-sitemaps">): Promise<OperationResponseMap["crunchyroll-sitemaps"]>;
  subCategories(...args: OperationRequestArgs<"crunchyroll-sub-categories">): Promise<OperationResponseMap["crunchyroll-sub-categories"]>;
  upNext(...args: OperationRequestArgs<"crunchyroll-up-next">): Promise<OperationResponseMap["crunchyroll-up-next"]>;
}
export { CrunchyrollClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CrunchyrollClient;
