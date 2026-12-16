---
title: "Troubleshooting: Common failures (cont. 3)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting: Common failures (cont. 3)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-4.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting: Common failures (cont. 3).

## Common failures (cont. 3)

> [accordion] Hybrid search stops returning known records
>
> Check the record in the viewer and confirm the query uses its project, agentId, and search layer. On restart, BM25 rebuilds from persisted records; vector data recovers from its checkpoint and pending log. A restart cannot recover a state write that was never flushed. If the status report identifies a vector dimension mismatch after a provider change, follow that diagnostic before using AGENTMEMORY_DROP_STALE_INDEX=true; rebuilding missing vectors can require provider calls and explicit backfill. POST /agentmemory/graph/snapshot-rebuild rebuilds the graph snapshot separately.

> [accordion] Memories missing vectors
>
> /agentmemory/status and the viewer show pending vector work. Boot replays available vectors from the pending log without provider calls. To embed existing records that still lack vectors, configure an embedding provider, set AGENTMEMORY_VECTOR_BACKFILL=all, and restart. Full backfill processes at most AGENTMEMORY_VECTOR_BACKFILL_MAX records per start (default 500). Remaining work stays pending, and each later start requires the same opt-in to continue. Check status after each run. Keyword search works without an embedding provider and while backfill is paused.

## Common failures (cont. 4)

> [accordion] Index messages at startup
>
> The worker prints these lines while it loads the search indexes. Start with --verbose to see them.
>
> | Message | Meaning |
> | - | - |
> | Loaded persisted vector index (N vectors) | The saved vector checkpoint loaded |
> | Recovered N vectors and M removals written after the last index save, without calling the embedding provider | Vector changes after the last checkpoint were replayed from the pending log |
> | Rebuilt BM25 index from stored content (N docs in M ms) | The keyword index was built again from stored records. This happens at every start |
> | Vector backfill needs N embeddings (set AGENTMEMORY_VECTOR_BACKFILL=all to opt in). See /agentmemory/status. | Records lack vectors. Nothing is embedded until you opt in |
> | Backfilling N missing vectors, M per batch in the background | Embedding of missing vectors started |
> | Vector index backfilled: N entries | The backfill added N vectors |
> | Vector backfill has N additional documents beyond this start's limit; restart to resume. | The per-start limit (AGENTMEMORY_VECTOR_BACKFILL_MAX) was reached |
> | Vector recovery remains incomplete (N documents pending); it resumes on the next start. | The backfill stopped before it finished |
> | Embedding provider: none (BM25-only mode) | No EMBEDDING_PROVIDER is set, so no vectors are made |
>
> GET /agentmemory/status shows the same work under index: the BM25 and vector counts, pending vectors, and the backfill state (running, paused, waiting-for-opt-in, or idle). Keyword search works during all of these states.

## Common failures (cont. 5)

> [accordion] Keyword rebuild is incomplete
>
> The viewer's Health tab shows Keyword rebuild: incomplete, and agentmemory status reports the problem bm25-rebuild-incomplete. The keyword (BM25) index is not saved to disk. agentmemory builds it again from stored records at every start. incomplete means that some sessions or memories did not load during that build, so those records are missing from keyword search.
>
> You do not have to do anything first. agentmemory tries the failed loads again in the background and clears the state when they succeed. The Health tab shows how many sessions failed and the time of the next retry.
>
> It is not normal for the state to stay for hours. If it does:
>
> 1. Read the worker log for keyword index loading errors. Start with --verbose to see them.
> 2. Check that the state store answers: agentmemory status shows the state backend and its check.
> 3. Restart agentmemory. The index is built again from the stored records. A restart does not delete data.
>
> Missing from index on the same card counts stored observations that are not searchable yet. A number that does not go down has the same cause.
