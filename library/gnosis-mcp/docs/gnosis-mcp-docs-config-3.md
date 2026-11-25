---
title: "Configuration Reference: Reranking"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Configuration Reference: Reranking."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config-2.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config-4.md
---

# Configuration Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Configuration Reference: Reranking.

## Reranking

### GNOSIS_MCP_RERANK_ENABLED

true | false — default false.

Opt-in cross-encoder reranker (22M-param ONNX) applied to the top candidates
from search_docs before returning. Requires the [reranking] extra.

Typical cost: ~20 ms per query for the default top-20 pool on laptop CPU.

### GNOSIS_MCP_RERANK_MODEL

Default cross-encoder/ms-marco-MiniLM-L6-v2. The cross-encoder to download
and run. It must be a genuine cross-encoder (a BertForSequenceClassification
style model that scores a query/passage pair) — pointing it at an embedding model
produces no usable scores. A model that cannot be fetched is reported at startup
and searches then return unranked results, so verify it on your corpus.

### GNOSIS_MCP_RERANK_POOL

Integer — default 20. How many candidates are fetched and re-scored before
the top limit are returned. A larger pool is more accurate and slower.

## Web crawl

### GNOSIS_MCP_CRAWL_EXTRACT_TIMEOUT_S

Default 30. Seconds before we abandon the HTML-to-markdown extraction
for a given page. Prevents pathological pages from freezing the crawl loop.

## Webhooks

### GNOSIS_MCP_WEBHOOK_URL

Fires a fire-and-forget POST on every write tool. Body is a small JSON
envelope: {tool, path, ts}. Useful for invalidating downstream caches.

### GNOSIS_MCP_WEBHOOK_TIMEOUT

Default 5. Seconds. Minimum 1.

### GNOSIS_MCP_WEBHOOK_ALLOW_PRIVATE

true | false — default false.

By default the webhook target must resolve to a public IP. Requests to
private, loopback, link-local, multicast, or reserved addresses are refused
with a warning log. Set true for intentional loopback CI setups.

## REST API

Enable with the --rest flag on gnosis-mcp serve or GNOSIS_MCP_REST=true.
Lives alongside MCP on the same HTTP port. See [rest-api.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md)
for the endpoint reference.

### GNOSIS_MCP_REST

true | false — default false.

### GNOSIS_MCP_API_KEY

Optional. When set, every endpoint (except /health) requires
Authorization: Bearer <key>. Comparison is timing-safe.

### GNOSIS_MCP_PUBLIC_PATHS

Not implemented — reading this variable has no effect. It is documented
here only so the absence is explicit.

/health is the one unauthenticated path, always. Every other route,
including anything under /api/ and POST /v1/embed, requires
Authorization: Bearer <key> whenever GNOSIS_MCP_API_KEY is set. There is
no way to add a second public path by configuration today.

The setting was documented in the pre-launch docs commit but the env-var
read was never written: GnosisMcpConfig has no public_paths field, and
the auth middleware is constructed as ApiKeyMiddleware(app, config.api_key)
with no public_paths argument, so it falls back to its built-in
("/health",) default. (The middleware does accept a public_paths
parameter, so the hook exists for a future release — it is simply never
supplied.) If you need extra probes to bypass auth, terminate them at your
reverse proxy rather than at gnosis-mcp.

### GNOSIS_MCP_CORS_ORIGINS

Comma-separated origins, or *. No CORS response headers unless set.

## Access log

### GNOSIS_MCP_ACCESS_LOG

true | false — default true.

When enabled, records which documents are retrieved via search_docs
(top 3 results) and get_doc. Used by get_context to surface
frequently-read documentation. Writes to search_access_log table; set to
false to disable tracking entirely.

Each row also carries the MCP client that made the call (from the session's
initialize handshake) and the token counts that back [savings](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md);
[usage](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md) reads all of it, including misses — a search_docs
call that matched nothing is logged with an empty file_path, so a query the
index could not answer is still a row.

If the table predates those columns, init-db retrofits them (`ALTER TABLE …
ADD COLUMN IF NOT EXISTS`) on the next run. Until it does, logging succeeds with
no error while client/token attribution stays empty — silently. Re-running
init-db after an upgrade is always safe: every statement is idempotent.
