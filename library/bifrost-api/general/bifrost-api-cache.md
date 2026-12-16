---
title: "Cache"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cache
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cache."
relates_to:
---

# Cache

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cache · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cache.

Cache management endpoints

Operations: 2.

## DELETE /api/cache/clear-by-key/{cacheKey}

Clear cache by cache key

Clears a cache entry by its direct cache key.

Operation ID: clearCacheByCacheKey. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/cache/clear-by-key/{cacheKey}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| cacheKey | path | yes | string | Cache key to clear |

### DELETE /api/cache/clear-by-key/{cacheKey}: responses

Response 200: Cache cleared successfully

Content type: application/json. Schema: ClearCacheResponse
Clear cache response

- message: string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/cache/clear/{cacheId}

Clear cache entry by cache ID

Deletes a single cache entry by its storage ID. Read the cache ID from
extra_fields.cache_debug.cache_id on a prior response — it is populated
on both cache hits and cache misses.

Operation ID: clearCacheByCacheId. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/cache/clear/{cacheId}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| cacheId | path | yes | string | Storage ID of the cache entry to delete |

### DELETE /api/cache/clear/{cacheId}: responses

Response 200: Cache cleared successfully

Content type: application/json. Schema: ClearCacheResponse
Clear cache response

- message: string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
