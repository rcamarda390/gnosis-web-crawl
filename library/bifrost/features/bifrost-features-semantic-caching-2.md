---
title: "Semantic Caching: How it works (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: How it works (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-3.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: How it works (cont. 1).

## How it works (cont. 1)

What gets cached: chat completions, text completions, the Responses API (including WebSocket), embeddings, transcriptions, speech, and image generation — including their streaming variants.

> [!WARNING]
>
> Latency overhead. The cache lookup itself adds latency to every cache-enabled request, and the cost differs per path:
>
> * Direct lookup — one vector store round-trip per request, hit or miss. Sub-millisecond to a few milliseconds with a local Redis/Valkey; higher with remote or managed stores. (Computing the request hash itself is in-process and takes microseconds — the round-trip is the only real cost.)
> * Semantic lookup — runs on every direct miss, and must embed the incoming request *before* it can search. That means one embedding API call to your provider (typically tens to a few hundred milliseconds) plus a vector similarity search, paid upfront regardless of the outcome. A semantic hit therefore costs roughly an embedding round-trip — not the near-instant replay of a direct hit — and a semantic miss pays the embedding call *on top of* the full LLM call, making it slower than running without the cache.
> * Cache writes — asynchronous; they add no latency to the response.

## Prerequisites

1. A vector store is required as the storage backend for *both* modes — even direct-only mode stores its entries there. Bifrost supports:

> [card] [Redis / Valkey](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-redis.md)
>
> In-memory, RediSearch-compatible. Recommended for direct-only mode.

> [card] [Weaviate](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-weaviate.md)
>
> Production-ready vector database with gRPC support.

> [card] [Qdrant](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-qdrant.md)
>
> Rust-based vector search engine with advanced filtering.

> [card] [Pinecone](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pinecone.md)
>
> Managed, serverless vector database service.

> [card] [pgvector](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector.md)
>
> Vector search in PostgreSQL, alongside Bifrost's other stores.

2. An embedding-capable provider — only if you want semantic mode. Direct-only mode needs no provider.

> [!NOTE]
>
> See the [Vector Store documentation](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md) for per-store setup. The vector store must be enabled in config.json before the Enable Caching toggle becomes available in the UI.

Minimal vector store config (Redis/Valkey):

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "redis",
    "config": {
      "addr": "localhost:6379"
    }
  }
}
```

> [!NOTE]
>
> For Valkey, keep vector_store.type as "redis" and point config.addr at your Valkey endpoint.
