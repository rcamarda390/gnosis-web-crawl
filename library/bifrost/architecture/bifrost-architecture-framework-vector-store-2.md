---
title: "Vector Store: Supported Vector Stores"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/vector-store.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Vector Store: Supported Vector Stores."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md
---

# Vector Store

> Source: https://docs.getbifrost.ai/architecture/framework/vector-store.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Vector Store: Supported Vector Stores.

## Supported Vector Stores

> [card] [Weaviate](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-weaviate.md)
>
> Production-ready vector database with gRPC support.

> [card] [Redis / Valkey](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-redis.md)
>
> High-performance in-memory vector store.

> [card] [Qdrant](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-qdrant.md)
>
> Rust-based vector search engine with advanced filtering.

> [card] [Pinecone](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pinecone.md)
>
> Managed vector database with serverless options.

## Use Cases

### [Semantic Caching](https://docs.getbifrost.ai/features/semantic-caching.md)

Build intelligent caching systems that understand query intent rather than just exact matches.

Applications:

* Customer support systems with FAQ matching
* Code completion and documentation search
* Content management with semantic deduplication

### Knowledge Base & Search

Create intelligent search systems that understand user queries contextually.

Applications:

* Document search and retrieval systems
* Product recommendation engines
* Research paper and knowledge discovery platforms

### Content Classification

Automatically categorize and tag content based on semantic similarity.

Applications:

* Email classification and routing
* Content moderation and filtering
* News article categorization and clustering

### Recommendation Systems

Build personalized recommendation engines using vector similarity.

Applications:

* Product recommendations based on user preferences
* Content suggestions for media platforms
* Similar document or article recommendations

## Related Documentation

| Topic | Documentation | Description |
| - | - | - |
| Framework Overview | [What is Framework](by-subject/bifrost/architecture/bifrost-architecture-framework-what-is-framework.md) | Understanding the framework package and VectorStore interface |
| Semantic Caching | [Semantic Caching](https://docs.getbifrost.ai/features/semantic-caching.md) | Using VectorStore for AI response caching |
