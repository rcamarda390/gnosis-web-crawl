---
title: "Semantic Caching: Field reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: Field reference."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-4", "bifrost-features-semantic-caching-6"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: Field reference.

## Field reference

| Field | Type | Default | Description |
| - | - | - | - |
| `provider` | string | — | Embedding provider. **Required for semantic mode**; omit for direct-only. |
| `embedding_model` | string | — | Embedding model name. Required when `provider` is set. |
| `dimension` | integer | — | Vector size. Use `1` for direct-only mode; the embedding model's real dimension (`> 1`) for semantic mode. **Required.** |
| `ttl` | duration / seconds | `5m` (300s) | How long entries live before they expire. Accepts a duration string (`"5m"`) or numeric seconds (`300`). |
| `threshold` | number (0–1) | `0.8` | Minimum cosine similarity for a semantic hit. Semantic mode only. |
| `conversation_history_threshold` | integer | `3` | Skip caching when a conversation has **more than** this many messages. UI range: 1–50. |
| `exclude_system_prompt` | boolean | `false` | Exclude system messages from cache-key generation. |
| `cache_by_model` | boolean | `true` | Include the model name in the cache key (different models won't share entries). |
| `cache_by_provider` | boolean | `true` | Include the provider name in the cache key (different providers won't share entries). |
| `vector_store_namespace` | string | `BifrostSemanticCachePlugin` | Bucket/index where entries live. Changing it points the plugin at a different (possibly empty) bucket; old entries aren't deleted, just no longer queried. |
| `default_cache_key` | string | `""` (empty) | Fallback cache key used when a request doesn't send `x-bf-cache-key`. **Left empty, caching is disabled for any request without the header.** |

***

## Direct vs. semantic mode

| | Direct only | Direct + Semantic |
| - | - | - |
| **Matches** | Exact (normalized) request | Exact **and** semantically similar |
| **Embedding provider** | Not needed | Required |
| **Cost per miss** | Zero embedding cost | One embedding call per miss |
| **Added latency** | One vector store round-trip per request | Store round-trip, plus an embedding call + similarity search on every direct miss |
| **Best for** | Stable, repeated prompts; strict dedup | Paraphrased / varied user queries |
| **`dimension`** | `1` | The model's real vector size (`> 1`) |

## Direct-only setup

Direct mode hashes each request deterministically from its normalized input, parameters, and stream flag. Identical requests hit; any difference is a miss. The deterministic cache ID keeps repeated lookups consistent across retries, streaming, and restarts.

To enable direct-only mode, set `dimension: 1` and **omit** `provider` and `embedding_model`. In the UI, pick the **Direct only** tab.

<Warning>
  If you set `dimension: 1` **and** also provide a `provider`, Bifrost treats the config as semantic mode, not direct-only. To use direct-only mode, omit `provider` entirely.
</Warning>

<Tabs group="direct-hash-setup">
  <Tab title="config.json">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "semantic_cache",
          "config": {
            "dimension": 1,
            "ttl": "5m",
            "cache_by_model": true,
            "cache_by_provider": true
          }
        }
      ]
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    cacheConfig := &semanticcache.Config{
        // No Provider or EmbeddingModel -- direct hash mode only.
        Dimension: 1, // entries are stored as metadata-only (no embedding vectors).

        TTL:             5 * time.Minute,
        CacheByModel:    bifrost.Ptr(true),
        CacheByProvider: bifrost.Ptr(true),
    }

    plugin, err := semanticcache.Init(ctx, cacheConfig, logger, store)
    ```
  </Tab>

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      plugins:
        semanticCache:
          enabled: true
          config:
            dimension: 1
            ttl: "5m"
            cache_by_model: true
            cache_by_provider: true
    ```
  </Tab>
</Tabs>

In direct-only mode, all requests use hash matching regardless of the `x-bf-cache-type` header — no embeddings are generated and no embedding credentials are needed.
