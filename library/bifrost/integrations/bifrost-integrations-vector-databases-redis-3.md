---
title: "Redis / Valkey: Production Considerations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/redis.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Redis / Valkey: Production Considerations."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-redis.md
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-redis-2.md
---

# Redis / Valkey

> Source: https://docs.getbifrost.ai/integrations/vector-databases/redis.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Redis / Valkey: Production Considerations.

## Production Considerations

> [!NOTE]
>
> TLS and Cluster Mode: Set use_tls: true to enable TLS encryption for the Redis connection, and insecure_skip_verify: true if using self-signed certificates. Set cluster_mode: true when connecting to a Redis Cluster endpoint. When cluster mode is enabled, the db field must be 0 (Redis Cluster does not support database selection).

> [!NOTE]
>
> Search Module Required: Redis/Valkey integration requires a search module/API that supports FT.* commands (index creation and vector search). If FT.INFO or FT.SEARCH is unavailable, semantic caching will not work.

> [!WARNING]
>
> Production Considerations:
>
> * Use Redis AUTH for production deployments
> * Configure appropriate connection timeouts
> * Monitor memory usage and set appropriate TTL values

For the VectorStore interface API and usage examples, see [Vector Store Architecture](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md). For semantic caching setup, see [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md).
