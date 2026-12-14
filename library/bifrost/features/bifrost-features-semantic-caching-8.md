---
title: "Semantic Caching: Per-request overrides"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Per-request overrides."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-7.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-9.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Per-request overrides.

## Per-request overrides

Every plugin default can be overridden per request via headers (HTTP) or context keys (Go SDK).

| Header | Context key (Go) | Value | Effect |
| - | - | - | - |
| x-bf-cache-key | CacheKey | string | Scope this request to a cache partition. Required (or default_cache_key) for caching to engage. |
| x-bf-cache-ttl | CacheTTLKey | duration string or seconds | Override TTL for this request. Invalid values are ignored. |
| x-bf-cache-threshold | CacheThresholdKey | float (0–1) | Raise the semantic similarity threshold for this request (stricter matching, fewer hits). Clamped to [0,1]; a value below the plugin's configured threshold is floored at the configured value rather than loosening it - callers can only make matching stricter, never looser. |
| x-bf-cache-type | CacheTypeKey | direct or semantic | Limit lookup to a single path. |
| x-bf-cache-no-store | CacheNoStoreKey | true (any casing) | Skip writing the response (still serves cached hits). Any other value leaves writing on. |

> [tab] HTTP API
>
> ```bash theme={null}
> # Custom TTL and threshold
> curl -H "x-bf-cache-key: session-123" \
>      -H "x-bf-cache-ttl: 30s" \
>      -H "x-bf-cache-threshold: 0.9" ...
>
> # Force direct-only matching
> curl -H "x-bf-cache-key: session-123" \
>      -H "x-bf-cache-type: direct" ...
>
> # Read from cache but don't store the response
> curl -H "x-bf-cache-key: session-123" \
>      -H "x-bf-cache-no-store: true" ...
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx = context.WithValue(ctx, semanticcache.CacheKey, "session-123")
> ctx = context.WithValue(ctx, semanticcache.CacheTTLKey, 30*time.Second)
> ctx = context.WithValue(ctx, semanticcache.CacheThresholdKey, 0.9)
>
> // Force a single lookup path
> ctx = context.WithValue(ctx, semanticcache.CacheTypeKey, semanticcache.CacheTypeDirect)
> // or semanticcache.CacheTypeSemantic
>
> // Read-only: serve from cache but don't write this response
> ctx = context.WithValue(ctx, semanticcache.CacheNoStoreKey, true)
> ```

## Per-request overrides (cont. 1)

> [!NOTE]
>
> In direct-only mode (no embedding provider), x-bf-cache-type and x-bf-cache-threshold have no effect — every request uses direct matching.

## Cache management

Every cached or cache-checked response carries debug metadata so you can confirm caching is working and capture the entry's ID for management.

Location: response.ExtraFields.CacheDebug

| Field | When present | Description |
| - | - | - |
| cache_hit | always | true if served from cache, false otherwise. |
| cache_id | always | Storage ID of the entry — use it to invalidate later. |
| hit_type | on hit | "direct" or "semantic". |
| threshold | on semantic hit | Similarity threshold used. |
| similarity | on semantic hit | Actual cosine similarity score. |
| provider_used | when semantic search ran | Embedding provider used. |
| model_used | when semantic search ran | Embedding model used. |
| input_tokens | when semantic search ran | Tokens consumed computing the embedding. |

Examples:

```json theme={null}
// Direct hit
{
  "extra_fields": {
    "cache_debug": {
      "cache_hit": true,
      "hit_type": "direct",
      "cache_id": "550e8500-e29b-41d4-a725-446655440001"
    }
  }
}

// Semantic hit
{
  "extra_fields": {
    "cache_debug": {
      "cache_hit": true,
      "hit_type": "semantic",
      "cache_id": "550e8500-e29b-41d4-a725-446655440001",
      "threshold": 0.8,
      "similarity": 0.95,
      "provider_used": "openai",
      "model_used": "text-embedding-3-small",
      "input_tokens": 100
    }
  }
}

// Miss (semantic search ran but found nothing close enough)
{
  "extra_fields": {
    "cache_debug": {
      "cache_hit": false,
      "cache_id": "550e8500-e29b-41d4-a725-446655440001",
      "provider_used": "openai",
      "model_used": "text-embedding-3-small",
      "input_tokens": 20
    }
  }
}
```

> [!NOTE]
>
> On a streamed response, only the final chunk carries the full cache_debug payload.
