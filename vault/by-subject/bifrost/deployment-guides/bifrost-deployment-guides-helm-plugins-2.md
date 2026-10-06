---
title: "Plugins: Plugins (continued 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugins (continued 2)."
relates_to: ["bifrost-deployment-guides-helm-plugins", "bifrost-deployment-guides-helm-plugins-3"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugins (continued 2).

## Plugins (continued 2)

    <Note>
      Governance is **always active** for OSS deployments. You do not need to set `bifrost.plugins.governance.enabled`.
    </Note>

    Virtual key enforcement is controlled by the `client` block:

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.client.enforceAuthOnInference` | Require a virtual key (`x-bf-vk`) on every inference request | `false` |

    ```yaml theme={null}
    bifrost:
      client:
        enforceAuthOnInference: true   # require virtual key on all inference requests
    ```

    Define virtual keys, budgets, rate limits, and routing rules in `bifrost.governance.*`. See the [Governance](/deployment-guides/helm/governance) page.
  </Tab>

  <Tab title="Semantic Cache">
    ### Semantic Cache

    Caches LLM responses using vector similarity so semantically equivalent prompts return cached answers.

    Two modes:

    * **Semantic mode** (`dimension > 1`): uses an embedding model + vector store for similarity search
    * **Direct / hash mode** (`dimension: 1`): exact-match hash-based caching, no embedding model needed

## Plugins (continued 3)

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.plugins.semanticCache.enabled` | Enable semantic caching | `false` |
    | `bifrost.plugins.semanticCache.config.provider` | Embedding provider | `"openai"` |
    | `bifrost.plugins.semanticCache.config.embedding_model` | Embedding model name | `"text-embedding-3-small"` |
    | `bifrost.plugins.semanticCache.config.dimension` | Embedding dimension (`1` = direct/hash mode) | `1536` |
    | `bifrost.plugins.semanticCache.config.threshold` | Cosine similarity threshold (0–1) | `0.8` |
    | `bifrost.plugins.semanticCache.config.ttl` | Cache entry TTL (Go duration) | `"5m"` |
    | `bifrost.plugins.semanticCache.config.conversation_history_threshold` | Number of past messages to include in cache key | `3` |
    | `bifrost.plugins.semanticCache.config.cache_by_model` | Include model name in cache key | `true` |
    | `bifrost.plugins.semanticCache.config.cache_by_provider` | Include provider name in cache key | `true` |
    | `bifrost.plugins.semanticCache.config.exclude_system_prompt` | Exclude system prompt from cache key | `false` |

    **Semantic mode (with OpenAI embeddings + Weaviate):**

    ```bash theme={null}
    kubectl create secret generic semantic-cache-secret \
      --from-literal=openai-key='sk-your-openai-embedding-key'
    ```
