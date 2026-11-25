---
title: "Plugins: Plugins (continued 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Plugins (continued 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-4.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugins (continued 4).

## Plugins (continued 4)

> [tab] Semantic Cache
>
> ### Semantic Cache
>
> Caches LLM responses using vector similarity so semantically equivalent prompts return cached answers.
>
> Two modes:
>
> * Semantic mode (dimension > 1): uses an embedding model + vector store for similarity search
> * Direct / hash mode (dimension: 1): exact-match hash-based caching, no embedding model needed
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.plugins.semanticCache.enabled | Enable semantic caching | false |
> | bifrost.plugins.semanticCache.config.provider | Embedding provider | "openai" |
> | bifrost.plugins.semanticCache.config.embedding_model | Embedding model name | "text-embedding-3-small" |
> | bifrost.plugins.semanticCache.config.dimension | Embedding dimension (1 = direct/hash mode) | 1536 |
> | bifrost.plugins.semanticCache.config.threshold | Cosine similarity threshold (0–1) | 0.8 |
> | bifrost.plugins.semanticCache.config.ttl | Cache entry TTL (Go duration) | "5m" |
> | bifrost.plugins.semanticCache.config.conversation_history_threshold | Number of past messages to include in cache key | 3 |
> | bifrost.plugins.semanticCache.config.cache_by_model | Include model name in cache key | true |
> | bifrost.plugins.semanticCache.config.cache_by_provider | Include provider name in cache key | true |
> | bifrost.plugins.semanticCache.config.exclude_system_prompt | Exclude system prompt from cache key | false |
> | bifrost.plugins.semanticCache.config.cache_tool_call_responses | Cache responses that carry tool calls. Off by default, since a replayed tool call runs in a later caller's agent loop with arguments chosen for someone else's prompt | false |
>
> Semantic mode (with OpenAI embeddings + Weaviate):
>
> ```bash theme={null}
> kubectl create secret generic semantic-cache-secret \
>   --from-literal=openai-key='sk-your-openai-embedding-key'
> ```
>
> ```yaml theme={null}
> # semantic-cache-values.yaml
> image:
>   tag: "v1.4.11"
>
> vectorStore:
>   enabled: true

## Plugins (continued 5)

>   type: weaviate
>   weaviate:
>     enabled: true
>     persistence:
>       size: 20Gi
>
> bifrost:
>   plugins:
>     semanticCache:
>       enabled: true
>       config:
>         provider: "openai"
>         keys:
>           - value: "env.SEMANTIC_CACHE_OPENAI_KEY"
>             weight: 1
>         embedding_model: "text-embedding-3-small"
>         dimension: 1536
>         threshold: 0.85
>         ttl: "1h"
>         conversation_history_threshold: 5
>         cache_by_model: true
>         cache_by_provider: true
>
>   providerSecrets:
>     semantic-cache-key:
>       existingSecret: "semantic-cache-secret"
>       key: "openai-key"
>       envVar: "SEMANTIC_CACHE_OPENAI_KEY"
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f semantic-cache-values.yaml
> ```
>
> Direct / hash mode (no embedding provider needed):
>
> ```yaml theme={null}
> bifrost:
>   plugins:
>     semanticCache:
>       enabled: true
>       config:
>         dimension: 1          # triggers hash-based exact matching
>         ttl: "30m"
>         cache_by_model: true
>         cache_by_provider: true
> ```
>
> > [!NOTE]
> >
> > The vector store (vectorStore.*) must be configured and enabled for semantic mode. Direct/hash mode works without a vector store but still requires a storage backend.
