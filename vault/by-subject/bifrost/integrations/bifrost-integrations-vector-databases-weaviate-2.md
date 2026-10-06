---
title: "Weaviate: Production Considerations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/weaviate.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Weaviate: Production Considerations."
relates_to: ["bifrost-integrations-vector-databases-weaviate"]
---

# Weaviate

> Source: https://docs.getbifrost.ai/integrations/vector-databases/weaviate.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Weaviate: Production Considerations.

## Production Considerations

<Info>
  **Performance**: For production environments, consider using gRPC configuration for better performance and enable appropriate authentication mechanisms for your Weaviate deployment.
</Info>

<Warning>
  **Authentication**: Always use API keys for Weaviate Cloud deployments and configure proper authentication for self-hosted instances in production.
</Warning>

For the VectorStore interface API and usage examples, see [Vector Store Architecture](/architecture/framework/vector-store). For semantic caching setup, see [Semantic Caching](/features/semantic-caching).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
