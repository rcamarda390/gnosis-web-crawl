---
title: "Plugins: Plugin Array Structure (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Plugin Array Structure (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins-3.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugin Array Structure (cont. 1).

## Plugin Array Structure (cont. 1)

> [tab] Semantic Cache
>
> ### Semantic Cache
>
> Caches LLM responses by semantic similarity. Returns a cached response when an incoming request is semantically close enough to a previous one.
>
> Requires a [vector store](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) to be configured.
>
> | Field | Required | Default | Description |
> | - | - | - | - |
> | config.dimension | Yes | - | Embedding dimension. Use 1 for hash-based (exact) caching without an embedding provider |
> | config.provider | No | - | Provider for generating embeddings (required for semantic mode) |
> | config.embedding_model | No | - | Model for embeddings (required when provider is set) |
> | config.threshold | No | 0.8 | Cosine similarity threshold for a cache hit (0.0–1.0) |
> | config.ttl | No | 300 | Cache entry TTL in seconds (or a duration string like "1h") |
> | config.cache_by_model | No | true | Include model in cache key |
> | config.cache_by_provider | No | true | Include provider in cache key |
> | config.exclude_system_prompt | No | false | Exclude system prompt from cache key |
> | config.conversation_history_threshold | No | 3 | Skip caching for requests with more messages than this |
> | config.default_cache_key | No | - | Default cache key when no x-bf-cache-key header is sent |
>
> Semantic mode (embedding-based similarity search):
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "semantic_cache",
>       "enabled": true,
>       "config": {
>         "provider": "openai",
>         "embedding_model": "text-embedding-3-small",
>         "dimension": 1536,
>         "threshold": 0.85,
>         "ttl": 300,
>         "cache_by_model": true,
>         "cache_by_provider": true
>       }
>     }
>   ]
> }
> ```
>
> Hash mode (exact-match caching, no embedding provider needed):
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "semantic_cache",
>       "enabled": true,
>       "config": {

## Plugin Array Structure (cont. 2)

>         "dimension": 1,
>         "ttl": 1800
>       }
>     }
>   ]
> }
> ```
>
> > [!NOTE]
> >
> > You must also configure a vector_store in config.json. See [Storage - vector\_store](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md).
