---
title: "Semantic Caching: Response headers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Response headers."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-8.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-10.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Response headers.

## Response headers

Every inference response the cache looked up also carries the same fields as x-bifrost-cache-* response headers, on every route. They are the only way to read them where the response body has no extra_fields: the Anthropic, GenAI, Bedrock and Cohere SDK routes (the Anthropic route includes extra_fields only when raw capture is on), and streams on those routes. Requests the cache did not look up, and error responses, carry no cache headers.

| Header | cache_debug field | Sent when |
| - | - | - |
| x-bifrost-cache-hit | cache_hit | the cache ran a lookup (true or false) |
| x-bifrost-cache-id | cache_id | the cache ran a lookup |
| x-bifrost-cache-hit-type | hit_type | on hit |
| x-bifrost-cache-hit-latency-ms | cache_hit_latency | on hit |
| x-bifrost-cache-requested-provider | requested_provider | on hit |
| x-bifrost-cache-requested-model | requested_model | on hit |
| x-bifrost-cache-similarity | similarity | on semantic hit |
| x-bifrost-cache-threshold | threshold | on semantic hit |
| x-bifrost-cache-provider-used | provider_used | when semantic search ran |
| x-bifrost-cache-model-used | model_used | when semantic search ran |
| x-bifrost-cache-input-tokens | input_tokens | when semantic search ran |

A stream sends its headers before the first chunk, so they report the lookup as it was recorded. They match the final chunk's cache_debug except x-bifrost-cache-hit-latency-ms, which is measured when the lookup outcome is recorded, before the first chunk.

```bash theme={null}
curl -si http://localhost:8080/anthropic/v1/messages \
  -H "x-bf-cache-key: session-123" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-haiku-4-5", "max_tokens": 64, "messages": [{"role": "user", "content": "Hi"}]}' \
  | grep -i '^x-bifrost-cache-'
```

Cache outcomes also surface in Logs without inspecting the raw response:

Log detail sheet showing the Semantic Cache badge and Caching Details block

## Response headers (cont. 1)

* Hit-type badge — a cache hit is tagged with a Direct Cache or Semantic Cache badge on the log entry.
* Cache row — each cached request shows a Cache (hit) / Cache (miss) row with the copyable cache_id.
* Caching Details block — expands to the cache_debug fields: cache type, and for semantic hits the embedding provider, embedding model, threshold, similarity score, and embedding input tokens.
* Local Caching filter — the logs filter sidebar lets you filter requests by hit type (Direct cache / Semantic cache).

## Invalidation

Use the cache_id from cache_debug to invalidate a single entry, or clear a whole cache key. Clearing a key removes the entries of every identity that wrote under it; to remove one identity's entry, clear it by its cache_id. Clearing a cache_id that does not exist, or has already expired, succeeds on every vector store.

> [tab] HTTP API
>
> ```bash theme={null}
> # Clear a specific cached entry by cache ID
> curl -X DELETE http://localhost:8080/api/cache/clear/550e8500-e29b-41d4-a725-446655440001
>
> # Clear all entries for a cache key
> curl -X DELETE http://localhost:8080/api/cache/clear-by-key/support-session-456
>
> # URL-encode a key that contains spaces, colons or slashes ("tenant a:session/42")
> curl -X DELETE http://localhost:8080/api/cache/clear-by-key/tenant%20a%3Asession%2F42
> ```

> [tab] Go SDK
>
> ```go theme={null}
> // Clear a specific entry by cache ID
> err := plugin.ClearCacheForCacheID("550e8500-e29b-41d4-a725-446655440001")
>
> // Clear all entries for a cache key
> err := plugin.ClearCacheForKey("support-session-456")
> ```
