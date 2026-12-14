---
title: "Semantic Caching: Direct-only setup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Direct-only setup."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-5.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-7.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Direct-only setup.

## Direct-only setup

Direct mode hashes each request deterministically from its normalized input, parameters, and stream flag. Identical requests hit; any difference is a miss. The deterministic cache ID keeps repeated lookups consistent across retries, streaming, and restarts.

To enable direct-only mode, set dimension: 1 and omit provider and embedding_model. In the UI, pick the Direct only tab.

> [!WARNING]
>
> If you set dimension: 1 and also provide a provider, Bifrost treats the config as semantic mode, not direct-only. To use direct-only mode, omit provider entirely.

> [tab] config.json
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "semantic_cache",
>       "config": {
>         "dimension": 1,
>         "ttl": "5m",
>         "cache_by_model": true,
>         "cache_by_provider": true
>       }
>     }
>   ]
> }
> ```

> [tab] Go SDK
>
> ```go theme={null}
> cacheConfig := &semanticcache.Config{
>     // No Provider or EmbeddingModel -- direct hash mode only.
>     Dimension: 1, // entries are stored as metadata-only (no embedding vectors).
>
>     TTL:             5 * time.Minute,
>     CacheByModel:    bifrost.Ptr(true),
>     CacheByProvider: bifrost.Ptr(true),
> }
>
> plugin, err := semanticcache.Init(ctx, cacheConfig, logger, store)
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   plugins:
>     semanticCache:
>       enabled: true
>       config:
>         dimension: 1
>         ttl: "5m"
>         cache_by_model: true
>         cache_by_provider: true
> ```

In direct-only mode, all requests use hash matching regardless of the x-bf-cache-type header — no embeddings are generated and no embedding credentials are needed.

## Vector stores in direct-only mode

Every vector store works in direct-only mode. Redis/Valkey-compatible stores are the lightest choice: they store no vector for metadata-only entries, and all cache fields are indexed as TAG fields for fast exact-match lookups. pgvector also stores no vector for metadata-only entries. Weaviate, Qdrant, Pinecone, and Chromem require a vector for every entry, so the plugin stores a fixed placeholder vector with each one; it needs no embedding provider, and lookups still match on the request hash alone.

## Triggering the cache

> [!WARNING]
>
> A cache key is mandatory. Caching only activates when a request carries a cache key. Without one (and without a configured default_cache_key), the request bypasses caching entirely.

The cache key is the partition every lookup and write is scoped to — it's part of the cache entry's identity alongside the model and provider. It exists for two reasons:

* Isolation (no cross-talk). Entries are only ever matched within the same key — and, on top of that, within the same identity (see the note below). A request under tenant-A can never be served a response cached under tenant-B, even if the prompts are identical. The key is how you draw sharing boundaries within an identity (per session, per feature, etc.).
* Explicit opt-in. Caching changes behavior — a response can be replayed instead of freshly generated. Requiring a key makes that a deliberate choice per request (or per deployment via default_cache_key), so you never accidentally serve a cached answer where you wanted a live one.

Pick a key granularity that matches how much you want to share: a coarse key (e.g. a feature name) maximizes hit rate across users; a fine key (e.g. a per-user or per-session ID) keeps caches private at the cost of fewer hits.
