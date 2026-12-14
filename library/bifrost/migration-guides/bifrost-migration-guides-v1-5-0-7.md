---
title: "Migrating to v1.5.0: Why it was removed"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Why it was removed."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-6.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-8.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Why it was removed.

## Why it was removed

The direct-key path bypassed Bifrost's key management entirely, which meant:

* No governance — virtual key budgets, rate limits, provider/model allow-lists, and routing rules were not applied to direct-key traffic
* No rotation or fallback — direct keys were used as-is with no retry across alternate keys
* No observability attribution — header-provided keys had a synthetic key_id: "header-provided" that defeated per-key cost and usage analytics
* Security surface area — a misconfigured HTTP deployment could leak provider credentials through logs or proxy chains; the Go SDK equivalent had the same hazard for any caller logging context contents

The supported BifrostContextKeyAPIKeyID / BifrostContextKeyAPIKeyName path covers the "pick a specific key per request" use case without the governance and observability gaps.

## Breaking Change 15: Semantic Cache Clear API is Now Cache-ID Based

The semantic cache "clear by request ID" API has been removed. Storage IDs in the cache are deterministic UUIDv5 hashes derived from the request payload (so the same prompt across many requests maps to a single cache entry), which made the previous request-ID-based delete unable to match anything written by the direct-search path.

The replacement is keyed on the cache entry's storage ID, which is now stamped on every response in extra_fields.cache_debug.cache_id — on cache hits and cache misses. Hold onto that ID from the response if you ever need to invalidate the entry.

## REST API

| Before (v1.4.x) | After (v1.5.0) |
| - | - |
| DELETE /api/cache/clear/{requestId} | DELETE /api/cache/clear/{cacheId} |

The path parameter name and meaning both changed. The cache key endpoint (DELETE /api/cache/clear-by-key/{cacheKey}) is unchanged.

Before:

```bash theme={null}
curl -X DELETE localhost:8080/api/cache/clear/req-aaa-bbb-ccc
```

After:

```bash theme={null}
# Read the cache ID from a prior response
CACHE_ID=$(curl ... | jq -r '.extra_fields.cache_debug.cache_id')

curl -X DELETE localhost:8080/api/cache/clear/$CACHE_ID
```

## Go SDK

The ClearCacheForRequestID method on *semanticcache.Plugin has been removed and replaced by ClearCacheForCacheID.

Before:

```go theme={null}
err := plugin.ClearCacheForRequestID(requestID)
```

After:

```go theme={null}
// On hit or miss, the storage ID is exposed via CacheDebug.CacheID
cacheID := response.ExtraFields.CacheDebug.CacheID
if cacheID != nil {
    err := plugin.ClearCacheForCacheID(*cacheID)
}
```

## Why the rename

A single cache entry is reused across many request IDs (that is the point of caching). A request-ID-based delete only ever made sense for the original writer of the entry, and even that broke once direct search switched to deterministic storage IDs. The cache ID is the only stable handle that works for both writers and readers, so the API now reflects that.

## CacheDebug on misses

extra_fields.cache_debug is now populated on cache misses too — previously it was only emitted when semantic search ran. The new fields on a miss:

* cache_hit: false
* cache_id: the storage ID where the entry was written (use this with ClearCacheForCacheID)
* provider_used / model_used / input_tokens: only present when semantic search actually ran (i.e. embedding model was invoked)

If you parse cache_debug and assumed it was either absent or had cache_hit: true, update your consumer to handle the cache_hit: false shape.
