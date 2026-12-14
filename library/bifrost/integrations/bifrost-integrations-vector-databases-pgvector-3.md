---
title: "pgvector: Production Considerations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/pgvector.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use pgvector: Production Considerations."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector.md
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector-2.md
---

# pgvector

> Source: https://docs.getbifrost.ai/integrations/vector-databases/pgvector.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use pgvector: Production Considerations.

## Production Considerations

* Connections. pgvector opens its own pool, in addition to the config and logs stores' pools. A pod's connection ceiling is the sum of their max_open_conns, which matters on a small managed instance.
* Shared load. On the same database as the logs store, vector searches and writes share its CPU, memory, and I/O with request logging.
* Multiple replicas. Replicas coordinate namespace creation and deletion through PostgreSQL advisory locks, so they can start together against an empty database.
* Session settings. pgvector sets the settings each search needs, such as hnsw.iterative_scan, on the transaction, and pins READ COMMITTED where it depends on it, so it does not rely on the database user's defaults.

> [!NOTE]
>
> For Kubernetes deployments, see [Helm storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md). The chart's bundled PostgreSQL image does not include pgvector by default.

For the VectorStore interface API and usage examples, see [Vector Store Architecture](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md). For semantic caching setup, see [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md).
