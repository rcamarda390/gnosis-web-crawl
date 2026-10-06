---
title: "Semantic Caching: Per-request overrides"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: Per-request overrides."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-6", "bifrost-features-semantic-caching-8"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: Per-request overrides.

## Per-request overrides

Every plugin default can be overridden per request via headers (HTTP) or context keys (Go SDK).

| Header | Context key (Go) | Value | Effect |
| - | - | - | - |
| `x-bf-cache-key` | `CacheKey` | string | Scope this request to a cache partition. Required (or `default_cache_key`) for caching to engage. |
| `x-bf-cache-ttl` | `CacheTTLKey` | duration string or seconds | Override TTL for this request. Invalid values are ignored. |
| `x-bf-cache-threshold` | `CacheThresholdKey` | float (0–1) | Raise the semantic similarity threshold for this request (stricter matching, fewer hits). Clamped to `[0,1]`; a value below the plugin's configured threshold is floored at the configured value rather than loosening it - callers can only make matching stricter, never looser. |
| `x-bf-cache-type` | `CacheTypeKey` | `direct` or `semantic` | Limit lookup to a single path. |
| `x-bf-cache-no-store` | `CacheNoStoreKey` | `true` | Skip writing the response (still serves cached hits). |

<Tabs group="per-request-overrides">
  <Tab title="HTTP API">
    ```bash theme={null}
    # Custom TTL and threshold
    curl -H "x-bf-cache-key: session-123" \
         -H "x-bf-cache-ttl: 30s" \
         -H "x-bf-cache-threshold: 0.9" ...

    # Force direct-only matching
    curl -H "x-bf-cache-key: session-123" \
         -H "x-bf-cache-type: direct" ...

    # Read from cache but don't store the response
    curl -H "x-bf-cache-key: session-123" \
         -H "x-bf-cache-no-store: true" ...
    ```
  </Tab>

## Per-request overrides (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    ctx = context.WithValue(ctx, semanticcache.CacheKey, "session-123")
    ctx = context.WithValue(ctx, semanticcache.CacheTTLKey, 30*time.Second)
    ctx = context.WithValue(ctx, semanticcache.CacheThresholdKey, 0.9)

    // Force a single lookup path
    ctx = context.WithValue(ctx, semanticcache.CacheTypeKey, semanticcache.CacheTypeDirect)
    // or semanticcache.CacheTypeSemantic

    // Read-only: serve from cache but don't write this response
    ctx = context.WithValue(ctx, semanticcache.CacheNoStoreKey, true)
    ```
  </Tab>
</Tabs>

<Note>
  In direct-only mode (no embedding provider), `x-bf-cache-type` and `x-bf-cache-threshold` have no effect — every request uses direct matching.
</Note>

***
