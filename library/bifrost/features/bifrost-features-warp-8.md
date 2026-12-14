---
title: "Warp: Every /api/warp route returns 404"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: Every /api/warp route returns 404."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-7.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: Every /api/warp route returns 404.

## Every /api/warp route returns 404

Cause: The warp feature flag is off. It is off by default in Enterprise.
Fix: Enable the feature flag.

## The Ask Warp button is missing

Cause: The feature flag is off, the deployment has no logs store, or (with RBAC) you lack View on Warp or WarpSession.
Fix: Check each in turn. Without a logs store, Warp has nothing to read and stays hidden.

## Chat returns 503

The response body has a reason field:

| reason | Meaning | Fix |
| - | - | - |
| not_configured | Warp is switched off or a required setting is missing. | Fill in the default model and the embedding settings, then turn on Enable Warp. |
| no_log_store | The deployment persists no logs. | Configure a logs store. |
| no_vector_store | No vector store is connected. | Configure a vector store. |

## The Enable Warp switch is disabled

Cause: No vector store is connected.
Fix: Configure a [vector store](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md). The settings page shows the connection status under Conversation search.

## Saving fails with "namespace must change"

Cause: You changed the embedding provider, model, or dimension but kept the old namespace.
Fix: Enter a new Log embedding namespace, save, then run a backfill to fill it.

## Server log shows "embedding dimension mismatch: got N, want M"

Cause: The embedding model returns vectors of size N, but Embedding dimension is set to M, so no log is indexed.
Fix: Set Embedding dimension to N, enter a new Log embedding namespace, and save. The new namespace starts empty and search reads only from it, so run a backfill over all the history you want searchable, not only the window that failed.

## Saving or starting a backfill returns 409

Cause: A backfill is already running.
Fix: Wait for it to finish, or cancel it from the settings page or [Background jobs](by-subject/bifrost/features/bifrost-features-observability-default.md).

## Semantic search misses recent conversations

Cause: Logs were dropped from the indexing queue during a burst, the logs had content logging turned off, or they were written before Warp was configured.
Fix: Run a backfill over the missing window. Logs without content cannot be indexed.

## Next steps

* [Built-in observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - The logs Warp reads, and the Background jobs panel
* [Content logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) - Control which logs keep content and can be indexed
* [Virtual keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Budgets and limits Warp can describe
* [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) - The Warp and WarpSession resources
