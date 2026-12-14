---
title: "Semantic Caching: Configuration (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-3.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-5.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Configuration (cont. 2).

## Configuration (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "vector_store": {...},
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "semantic_cache",
>       "config": {
>         "provider": "openai",
>         "embedding_model": "text-embedding-3-small",
>         "dimension": 1536,
>
>         "ttl": "5m",
>         "threshold": 0.8,
>
>         "conversation_history_threshold": 3,
>         "exclude_system_prompt": false,
>
>         "cache_by_model": true,
>         "cache_by_provider": true,
>
>         "vector_store_namespace": "BifrostSemanticCachePlugin",
>         "default_cache_key": "",
>         "cache_tool_call_responses": false,
>         "disable_identity_scoping": false
>       }
>     }
>   ]
> }
> ```
>
> > Note: Provider API keys are inherited automatically from the global provider configuration. You do not need to (and cannot) specify keys inside the plugin config.
>
> TTL format options:
>
> * Duration strings: "30s", "5m", "1h", "24h"
> * Numeric seconds: 300 (5 minutes), 3600 (1 hour)

## Configuration (cont. 3)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   # The embedding provider's API key is inherited from bifrost.providers.
>   # Configure the provider here — the plugin config has no keys field.
>   providers:
>     openai:
>       keys:
>         - name: "embeddings"
>           value: "env.OPENAI_API_KEY"
>           weight: 1
>           models: ["text-embedding-3-small"]
>   plugins:
>     semanticCache:
>       enabled: true
>       config:
>         provider: "openai"
>         embedding_model: "text-embedding-3-small"
>         dimension: 1536
>
>         ttl: "5m"
>         threshold: 0.8
>
>         conversation_history_threshold: 3
>         exclude_system_prompt: false
>
>         cache_by_model: true
>         cache_by_provider: true
>
>         vector_store_namespace: "BifrostSemanticCachePlugin"
>         cache_tool_call_responses: false
>         disable_identity_scoping: false
> ```
>
> > [!NOTE]
> >
> > Enable a vector store separately (see Prerequisites) — vectorStore.enabled: true with a type. Provider API keys are inherited from bifrost.providers; the semantic cache config has no keys field. See the ready-to-run overlays in [helm-charts/bifrost/values-examples/](https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples) (e.g. sqlite-redis.yaml, postgres-weaviate.yaml).

## Configuration (cont. 4)

> [tab] Go SDK
>
> ```go theme={null}
> import (
>     "time"
>
>     bifrost "github.com/maximhq/bifrost/core"
>     "github.com/maximhq/bifrost/core/schemas"
>     "github.com/maximhq/bifrost/plugins/semanticcache"
> )
>
> cacheConfig := &semanticcache.Config{
>     // Embedding settings (semantic mode only)
>     Provider:       schemas.OpenAI,
>     EmbeddingModel: "text-embedding-3-small",
>     Dimension:      1536, // use 1 for direct-only mode
>
>     // Cache behavior
>     TTL:       5 * time.Minute, // default: 5m
>     Threshold: 0.8,             // default: 0.8
>
>     // Conversation behavior
>     ConversationHistoryThreshold: 3, // default: 3
>     ExcludeSystemPrompt:          bifrost.Ptr(false),
>
>     // Cache key composition
>     CacheByModel:    bifrost.Ptr(true),
>     CacheByProvider: bifrost.Ptr(true),
>
>     // Storage & default key (optional)
>     VectorStoreNamespace: "BifrostSemanticCachePlugin",
>     DefaultCacheKey:      "",
> }
>
> plugin, err := semanticcache.Init(context.Background(), cacheConfig, logger, vectorStore)
> if err != nil {
>     log.Fatal("Failed to create semantic cache plugin:", err)
> }
>
> bifrostConfig := schemas.BifrostConfig{
>     LLMPlugins: []schemas.LLMPlugin{plugin},
>     // ... other config
> }
> ```
