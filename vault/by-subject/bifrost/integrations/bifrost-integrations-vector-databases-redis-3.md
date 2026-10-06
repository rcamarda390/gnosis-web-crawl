---
title: "Redis / Valkey: Production Considerations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/redis.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Redis / Valkey: Production Considerations."
relates_to: ["bifrost-integrations-vector-databases-redis", "bifrost-integrations-vector-databases-redis-2"]
---

# Redis / Valkey

> Source: https://docs.getbifrost.ai/integrations/vector-databases/redis.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Redis / Valkey: Production Considerations.

## Production Considerations

<Info>
  **TLS and Cluster Mode**: Set `use_tls: true` to enable TLS encryption for the Redis connection, and `insecure_skip_verify: true` if using self-signed certificates. Set `cluster_mode: true` when connecting to a Redis Cluster endpoint. When cluster mode is enabled, the `db` field must be `0` (Redis Cluster does not support database selection).
</Info>

<Info>
  **Search Module Required**: Redis/Valkey integration requires a search module/API that supports `FT.*` commands (index creation and vector search). If `FT.INFO` or `FT.SEARCH` is unavailable, semantic caching will not work.
</Info>

<Warning>
  **Production Considerations**:

  * Use Redis AUTH for production deployments
  * Configure appropriate connection timeouts
  * Monitor memory usage and set appropriate TTL values
</Warning>

For the VectorStore interface API and usage examples, see [Vector Store Architecture](/architecture/framework/vector-store). For semantic caching setup, see [Semantic Caching](/features/semantic-caching).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
