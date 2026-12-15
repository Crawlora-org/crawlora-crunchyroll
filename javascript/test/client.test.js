import test from "node:test";
import assert from "node:assert/strict";
import {
  CrunchyrollClient, CrawloraClientError, CrawloraNetworkError,
  CrawloraServerError, groups, operations, operationCount
} from "../src/index.js";

const json = (data, status = 200, headers = {}) => new Response(JSON.stringify(data), {
  status, headers: { "content-type": "application/json", ...headers }
});

test("exports only this platform and exposes direct and grouped methods", async () => {
  const client = new CrunchyrollClient({ apiKey: "test-key", fetch: async () => json({ ok: true }) });
  assert.equal(operationCount, Object.keys(operations).length);
  assert.deepEqual(Object.keys(groups), ["crunchyroll"]);
  assert.equal(typeof client["collection"], "function");
  assert.equal(typeof client["crunchyroll"]["collection"], "function");
});

test("serializes required query/path values, adds API key and platform User-Agent", async () => {
  let seen;
  const client = new CrunchyrollClient({ apiKey: "secret", fetch: async (url, init) => {
    seen = { url: String(url), headers: init.headers };
    return json({ ok: true });
  } });
  await client.request("crunchyroll-collection", {"collection_id": "sample"});
  assert.match(seen.url, /\/crunchyroll\/collection/);
  assert.equal(seen.headers["x-api-key"], "secret");
  assert.equal(seen.headers["user-agent"], "crawlora-crunchyroll-js/0.1.0");
});

test("allows caller User-Agent override and response text mode", async () => {
  let seen;
  const client = new CrunchyrollClient({ apiKey: "key", userAgent: "custom-agent", fetch: async (_url, init) => {
    seen = init.headers;
    return new Response("caption text", { headers: { "content-type": "text/plain" } });
  } });
  const result = await client.request("crunchyroll-collection", {"collection_id": "sample"}, { responseType: "text" });
  assert.equal(seen["user-agent"], "custom-agent");
  assert.equal(result, "caption text");

  const rawFeed = "1~home|2~away\n";
  const autoClient = new CrunchyrollClient({ fetch: async () => new Response(rawFeed, {
    headers: { "content-type": "text/plain" }
  }) });
  assert.equal(await autoClient.request("crunchyroll-collection", {"collection_id": "sample"}), rawFeed);
});

test("maps API errors and retries server failures", async () => {
  let calls = 0;
  const client = new CrunchyrollClient({ apiKey: "key", retries: 1, retryDelay: 0, fetch: async () => {
    calls++;
    return calls === 1 ? json({ msg: "try again" }, 503) : json({ ok: true });
  } });
  assert.deepEqual(await client.request("crunchyroll-collection", {"collection_id": "sample"}), { ok: true });
  assert.equal(calls, 2);

  const bad = new CrunchyrollClient({ fetch: async () => json({ msg: "bad input" }, 400) });
  await assert.rejects(bad.request("crunchyroll-collection", {"collection_id": "sample"}), CrawloraClientError);
  const down = new CrunchyrollClient({ fetch: async () => json({ msg: "down" }, 503) });
  await assert.rejects(down.request("crunchyroll-collection", {"collection_id": "sample"}), CrawloraServerError);
});

test("reports timeout and caller cancellation as network errors", async () => {
  const hanging = (_url, { signal }) => new Promise((_resolve, reject) => {
    signal.addEventListener("abort", () => reject(new Error("aborted")), { once: true });
  });
  const timed = new CrunchyrollClient({ timeout: 5, fetch: hanging });
  await assert.rejects(timed.request("crunchyroll-collection", {"collection_id": "sample"}), CrawloraNetworkError);

  const controller = new AbortController();
  const aborted = new CrunchyrollClient({ fetch: hanging });
  const pending = aborted.request("crunchyroll-collection", {"collection_id": "sample"}, { signal: controller.signal });
  controller.abort();
  await assert.rejects(pending, CrawloraNetworkError);
});
