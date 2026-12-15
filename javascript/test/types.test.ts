import { CrunchyrollClient } from "../src/index.js";

const client = new CrunchyrollClient({ apiKey: "test-key" });
void client.collection({"collection_id": "sample"});
void client.request("crunchyroll-collection", {"collection_id": "sample"});
const streamResponse: Promise<Response> = client.request("crunchyroll-collection", {"collection_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("crunchyroll-collection", {"collection_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collection({"collection_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("crunchyroll-collection", {"collection_id": "sample", "locale": "en-US", "country": "US"}, { responseType: "text" });
const rawText: Promise<string> = client.request("crunchyroll-collection", {"collection_id": "sample"}, { responseType: "text" });
void rawText;


void client.browse();
void client.request("crunchyroll-browse");
// @ts-expect-error The selected operation requires its documented params.
void client.collection();
