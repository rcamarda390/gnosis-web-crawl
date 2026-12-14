---
title: "Semantic Caching: Field reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Field reference."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-4.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-6.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Field reference.

## Field reference

| Field | Type | Default | Description |
| - | - | - | - |
| provider | string | — | Embedding provider. Required for semantic mode; omit for direct-only. |
| embedding_model | string | — | Embedding model name. Required when provider is set. |
| dimension | integer | — | Vector size. Use 1 for direct-only mode; the embedding model's real dimension (> 1) for semantic mode. Required. |
| ttl | duration / seconds | 5m (300s) | How long entries live before they expire. Accepts a duration string ("5m") or numeric seconds (300). |
| threshold | number (0–1) | 0.8 | Minimum cosine similarity for a semantic hit. Semantic mode only. |
| conversation_history_threshold | integer | 3 | Skip caching when a conversation has more than this many messages. UI range: 1–50. |
| exclude_system_prompt | boolean | false | Exclude system messages from cache-key generation. |
| cache_by_model | boolean | true | Include the model name in the cache key (different models won't share entries). |
| cache_by_provider | boolean | true | Include the provider name in the cache key (different providers won't share entries). |
| vector_store_namespace | string | BifrostSemanticCachePlugin | Bucket/index where entries live. Changing it points the plugin at a different (possibly empty) bucket; old entries aren't deleted, just no longer queried. |
| default_cache_key | string | "" (empty) | Fallback cache key used when a request doesn't send x-bf-cache-key. Left empty, caching is disabled for any request without the header. Entries are also partitioned by identity on top of this, unless disable_identity_scoping is set (see Triggering the cache). |
| cache_tool_call_responses | boolean | false | Persist responses that carry tool calls. Off by default, since a replayed tool call runs in a later caller's agent loop with arguments chosen for someone else's prompt. |

## Field reference (cont. 1)

| Field | Type | Default | Description |
| - | - | - | - |
| disable_identity_scoping | boolean | false | Share entries across identities. Off by default: an entry is only served to the identity that wrote it, meaning the same virtual key and the same user, even when requests share a cache key. Set to true to let every identity share entries by cache key. |

## Direct vs. semantic mode

| | Direct only | Direct + Semantic |
| - | - | - |
| Matches | Exact (normalized) request | Exact and semantically similar |
| Embedding provider | Not needed | Required |
| Cost per miss | Zero embedding cost | One embedding call per miss |
| Added latency | One vector store round-trip per request | Store round-trip, plus an embedding call + similarity search on every direct miss |
| Best for | Stable, repeated prompts; strict dedup | Paraphrased / varied user queries |
| dimension | 1 | The model's real vector size (> 1) |
