---
title: "Semantic Caching: How it works (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: How it works (cont. 1)."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-3"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: How it works (cont. 1).

## How it works (cont. 1)

  * **Direct lookup** — one vector store round-trip per request, hit or miss. Sub-millisecond to a few milliseconds with a local Redis/Valkey; higher with remote or managed stores. (Computing the request hash itself is in-process and takes microseconds — the round-trip is the only real cost.)
  * **Semantic lookup** — runs on every direct miss, and must embed the incoming request *before* it can search. That means one embedding API call to your provider (typically tens to a few hundred milliseconds) plus a vector similarity search, paid upfront regardless of the outcome. A semantic **hit** therefore costs roughly an embedding round-trip — not the near-instant replay of a direct hit — and a semantic **miss** pays the embedding call *on top of* the full LLM call, making it slower than running without the cache.
  * **Cache writes** — asynchronous; they add no latency to the response.
</Warning>

***

## Prerequisites

1. **A vector store** is required as the storage backend for *both* modes — even direct-only mode stores its entries there. Bifrost supports:

<CardGroup cols={2}>
  <Card title="Redis / Valkey" icon="database" href="/integrations/vector-databases/redis">
    In-memory, RediSearch-compatible. Recommended for direct-only mode.
  </Card>

  <Card title="Weaviate" icon="database" href="/integrations/vector-databases/weaviate">
    Production-ready vector database with gRPC support.
  </Card>

  <Card title="Qdrant" icon="database" href="/integrations/vector-databases/qdrant">
    Rust-based vector search engine with advanced filtering.
  </Card>

  <Card title="Pinecone" icon="database" href="/integrations/vector-databases/pinecone">
    Managed, serverless vector database service.
  </Card>
</CardGroup>

2. **An embedding-capable provider** — only if you want semantic mode. Direct-only mode needs no provider.

<Info>
  See the [Vector Store documentation](/architecture/framework/vector-store) for per-store setup. The vector store must be enabled in `config.json` before the **Enable Caching** toggle becomes available in the UI.
</Info>

**Minimal vector store config (Redis/Valkey):**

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

<Info>
  For Valkey, keep `vector_store.type` as `"redis"` and point `config.addr` at your Valkey endpoint.
</Info>

***
