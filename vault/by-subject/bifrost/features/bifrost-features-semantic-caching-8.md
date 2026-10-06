---
title: "Semantic Caching: Cache management"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: Cache management."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-7", "bifrost-features-semantic-caching-9"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: Cache management.

## Cache management

Every cached or cache-checked response carries debug metadata so you can confirm caching is working and capture the entry's ID for management.

**Location:** `response.ExtraFields.CacheDebug`

| Field | When present | Description |
| - | - | - |
| `cache_hit` | always | `true` if served from cache, `false` otherwise. |
| `cache_id` | always | Storage ID of the entry — use it to invalidate later. |
| `hit_type` | on hit | `"direct"` or `"semantic"`. |
| `threshold` | on semantic hit | Similarity threshold used. |
| `similarity` | on semantic hit | Actual cosine similarity score. |
| `provider_used` | when semantic search ran | Embedding provider used. |
| `model_used` | when semantic search ran | Embedding model used. |
| `input_tokens` | when semantic search ran | Tokens consumed computing the embedding. |

**Examples:**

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

<Note>
  On a streamed response, only the **final** chunk carries the full `cache_debug` payload.
</Note>

Cache outcomes also surface in **Logs** without inspecting the raw response:

## Cache management (cont. 1)

<img src="https://mintcdn.com/bifrost/SMvW0KeHmyViG1cB/media/ui-semantic-cache-log-details.png?fit=max&auto=format&n=SMvW0KeHmyViG1cB&q=85&s=87d7bc6950a374277d5023860039401c" alt="Log detail sheet showing the Semantic Cache badge and Caching Details block" width="4308" height="2628" data-path="media/ui-semantic-cache-log-details.png" />

* **Hit-type badge** — a cache hit is tagged with a **Direct Cache** or **Semantic Cache** badge on the log entry.
* **Cache row** — each cached request shows a `Cache (hit)` / `Cache (miss)` row with the copyable `cache_id`.
* **Caching Details block** — expands to the `cache_debug` fields: cache type, and for semantic hits the embedding provider, embedding model, threshold, similarity score, and embedding input tokens.
* **Local Caching filter** — the logs filter sidebar lets you filter requests by hit type (**Direct cache** / **Semantic cache**).

***

## Invalidation

Use the `cache_id` from `cache_debug` to invalidate entries.

<Tabs group="cache-clear">
  <Tab title="HTTP API">
    ```bash theme={null}
    # Clear a specific cached entry by cache ID
    curl -X DELETE http://localhost:8080/api/cache/clear/550e8500-e29b-41d4-a725-446655440001

    # Clear all entries for a cache key
    curl -X DELETE http://localhost:8080/api/cache/clear-by-key/support-session-456
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    // Clear a specific entry by cache ID
    err := plugin.ClearCacheForCacheID("550e8500-e29b-41d4-a725-446655440001")

    // Clear all entries for a cache key
    err := plugin.ClearCacheForKey("support-session-456")
    ```
  </Tab>
</Tabs>
