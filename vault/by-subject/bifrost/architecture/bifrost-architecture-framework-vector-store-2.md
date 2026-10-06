---
title: "Vector Store: Supported Vector Stores"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/vector-store.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vector Store: Supported Vector Stores."
relates_to: ["bifrost-architecture-framework-vector-store"]
---

# Vector Store

> Source: https://docs.getbifrost.ai/architecture/framework/vector-store.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vector Store: Supported Vector Stores.

## Supported Vector Stores

<CardGroup cols={2}>
  <Card title="Weaviate" icon="database" href="/integrations/vector-databases/weaviate">
    Production-ready vector database with gRPC support.
  </Card>

  <Card title="Redis / Valkey" icon="database" href="/integrations/vector-databases/redis">
    High-performance in-memory vector store.
  </Card>

  <Card title="Qdrant" icon="database" href="/integrations/vector-databases/qdrant">
    Rust-based vector search engine with advanced filtering.
  </Card>

  <Card title="Pinecone" icon="database" href="/integrations/vector-databases/pinecone">
    Managed vector database with serverless options.
  </Card>
</CardGroup>

***

## Use Cases

### [Semantic Caching](../../features/semantic-caching)

Build intelligent caching systems that understand query intent rather than just exact matches.

**Applications:**

* Customer support systems with FAQ matching
* Code completion and documentation search
* Content management with semantic deduplication

### Knowledge Base & Search

Create intelligent search systems that understand user queries contextually.

**Applications:**

* Document search and retrieval systems
* Product recommendation engines
* Research paper and knowledge discovery platforms

### Content Classification

Automatically categorize and tag content based on semantic similarity.

**Applications:**

* Email classification and routing
* Content moderation and filtering
* News article categorization and clustering

### Recommendation Systems

Build personalized recommendation engines using vector similarity.

**Applications:**

* Product recommendations based on user preferences
* Content suggestions for media platforms
* Similar document or article recommendations

## Related Documentation

| Topic | Documentation | Description |
| - | - | - |
| **Framework Overview** | [What is Framework](./what-is-framework) | Understanding the framework package and VectorStore interface |
| **Semantic Caching** | [Semantic Caching](../../features/semantic-caching) | Using VectorStore for AI response caching |

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
