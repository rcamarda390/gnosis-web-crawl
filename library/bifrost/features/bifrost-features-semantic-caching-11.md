---
title: "Semantic Caching: Troubleshooting (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Troubleshooting (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-10.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Troubleshooting (cont. 1).

## Troubleshooting (cont. 1)

> [accordion] Semantic mode never hits
>
> * Verify dimension exactly matches your embedding model's output size.
> * Lower the threshold (e.g. 0.8 → 0.75) if genuinely-similar prompts aren't matching.
> * Check cache_debug.similarity on a miss to see how close you got.

> [accordion] Writes fail / reads silently miss after changing the model
>
> You changed dimension/provider/embedding_model against an existing namespace. See the dimension-change warning — use a fresh namespace or drop the old class/index.

> [accordion] The "Direct + Semantic" tab is disabled in the UI
>
> No embedding-capable provider is configured. Add one under Providers first; its keys are inherited automatically.

> [accordion] The "Enable Caching" toggle is disabled
>
> No vector store is enabled. Configure and enable one in config.json (see Prerequisites).

## Next steps

* [Vector Store setup](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md) — configure Weaviate, Redis/Valkey, Qdrant, Pinecone, or pgvector.
* [Plugins overview](by-subject/bifrost/features/bifrost-features-plugins.md) — how Bifrost's plugin pipeline works.
* [Providers](by-subject/bifrost/general/bifrost-providers.md) — configure the embedding provider used for semantic mode.
