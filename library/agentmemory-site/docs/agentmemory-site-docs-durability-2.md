---
title: "Durability: Vector pending log and bucketed index"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/durability.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Durability: Vector pending log and bucketed index."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-durability-3.md
---

# Durability

> Source: https://www.agent-memory.dev/docs/durability.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Durability: Vector pending log and bucketed index.

## Vector pending log and bucketed index

Vector additions and removals are recorded in a pending log. Boot replays available vector data without embedding calls. Records still missing vectors remain pending for recovery. The vector index is stored in buckets of AGENTMEMORY\_VECTOR\_BUCKET\_SIZE; BM25 is rebuilt from stored records at every boot.
> [!NOTE]
>
> Set AGENTMEMORY\_VECTOR\_BACKFILL=all to embed existing records that lack vectors. Full backfill processes at most AGENTMEMORY\_VECTOR\_BACKFILL\_MAX records per start, then leaves the remainder pending. Each later start requires the same opt-in to continue. This can call your configured embedding provider; keyword recall remains available while backfill is paused.
| Variable | Default | Effect |
| - | - | - |
| AGENTMEMORY\_VECTOR\_BUCKET\_SIZE | 500 | Vectors per storage bucket |
| AGENTMEMORY\_VECTOR\_BACKFILL\_MAX | 500 | Maximum full-backfill records processed per start |
| AGENTMEMORY\_VECTOR\_BACKFILL | unset | Set to all on each start that should continue full backfill |
A fresh vector index schedules its first checkpoint within five seconds of completed vector work. Startup can replay persisted pending vector changes without calling the embedding provider, and checkpoints clear the entries they cover. The five seconds is a scheduling bound, not a disk-durability guarantee: both the log and checkpoints depend on the state backend's persistence window, so a crash can lose changes that have not yet persisted.

## State and index save intervals

The state worker saves file-backed state every AGENTMEMORY\_STATE\_SAVE\_INTERVAL\_MS (2000 ms by default, allowed 100 to 3600000). The vector index checkpoints on a separate cadence: at most every AGENTMEMORY\_INDEX\_SAVE\_INTERVAL\_MS (600000 ms, 10 minutes), with changed vector entries saved rather than the whole index rewritten. BM25 is rebuilt at boot. Viewer events use an in-process SSE hub; reconnecting clients fetch a fresh snapshot.
agentmemory stop shuts down the managed Compose project and preserves data. Graceful shutdown allows pending writes to flush; abrupt termination can lose writes not yet saved. Redis durability follows the Redis server's own persistence settings.

## First start after an upgrade

Existing stores have these upgrade and maintenance paths:
| Migration | What happens |
| - | - |
| Graph provenance compaction | Legacy scans are deferred at boot. POST /agentmemory/graph/compact explicitly trims older provenance to 32 observation ids per record; run it during maintenance with scope, offset, and limit |
| Audit log migration | Moves the audit log to monthly scopes (mem:audit:YYYY-MM). A legacy scope larger than AGENTMEMORY\_AUDIT\_MIGRATE\_MAX\_BYTES (32 MiB) or unreadable is left frozen and reported as legacyFrozen |
| Vector bucket migration | Copies existing vectors into AGENTMEMORY\_VECTOR\_BUCKET\_SIZE buckets with no embedding calls; BM25 is rebuilt at this same boot |
| Graph retrieval index layout | Indexes use a compact sharded layout (schema 5, about 2.6 KB per graph record vs 19.1 KB in 0.9.34). At startup, agentmemory automatically rebuilds a ready or building index from 0.9.34 or earlier (schema 2, 3, or 4) without a command: it removes old index data record by record first, builds the new index while keyword search, vector search, and capture keep working, resumes after an interruption, and replays deferred cascade-update runs once ready. A paused index or one with an unrecovered graph transaction still needs agentmemory graph-index migrate --allow-legacy-scan. Version 0.9.34 and earlier cannot read schema 5, so a downgrade needs a rebuild |
Without a usable graph index, search and diagnostics do not start a full scan. Use [explicit graph-index migration](https://github.com/rohitg00/agentmemory/blob/main/docs/reliability/graph-index-migration.md) during a maintenance window. Graph views and lookups may return partial results when they hit their read or projection limits; an unavailable index means graph counts are unknown, not zero.
