---
title: "Bounded graph indexes and legacy migration: Index size and memory use (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Bounded graph indexes and legacy migration: Index size and memory use (cont. 1)."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration-3.md
---

# Bounded graph indexes and legacy migration

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Bounded graph indexes and legacy migration: Index size and memory use (cont. 1).

## Index size and memory use (cont. 1)

1. finishes any index write that the old build left half done, so all of its entries can be found, then replaces the index control. At startup, a write that cannot be finished stops the upgrade until the next start. An explicit migrate --allow-legacy-scan goes on and removes that build's leftovers by listing its data scopes instead. Graph retrieval reports the build as in progress and is unavailable until it finishes. Keyword search, vector search and capture keep working, and canonical graph records are not touched;
2. removes the old index data as described above, so disk use and state worker memory go down before the migration indexes any record (graph writes made meanwhile still go into the new build);
3. discovers the canonical graph IDs and builds the new index. When it is ready, it runs again any cascade-update that was deferred because the index was unavailable, so graph facts of memories superseded during the rebuild are marked stale. Startup runs deferred cascades again too whenever the index is ready, so a replay that fails or is cut short is retried at the next start. This includes cascades deferred by earlier releases, which are matched to their memory by ID.

Each step saves its progress. If AgentMemory stops during the rebuild, the next start continues it. A paused index, or one with an unrecovered graph transaction, is not rebuilt automatically; it still needs graph-index migrate --allow-legacy-scan.

## Index size and memory use (cont. 2)

The CLI honors AGENTMEMORY_URL, local --port and --instance selection, and the existing credential resolution. Named instances sharing a home directory share its saved API credential by default. To use separate credentials, set a different AGENTMEMORY_SECRET for each instance and its clients, or use separate home directories. Equivalent authenticated endpoints are GET /agentmemory/graph/index, POST /agentmemory/graph/index/migrate, and POST /agentmemory/graph/index/resume. Mutation bodies accept only the boolean allowLegacyScan flag. Repeated start requests join the running job. Use one AgentMemory graph worker per state store; the writer lock coordinates operations within that worker.

The local packaged gate runs the installed CLI against the pinned native engine. It checks separate data directories for named instances sharing a home with explicit separate credentials, and generated credentials across separate homes:

```sh
npm run test:graph-index:packaged -- --tarball /path/to/agentmemory.tgz --engine /path/to/iii
```

It starts with 100 nodes and 300 edges. Use --nodes 1000 for a larger run after checking the smaller run's timing and graph scope file sizes. --dependencies /path/to/node_modules explicitly reuses cached dependencies without modifying the archive or installed CLI. The report distinguishes that mode from a fresh dependency installation. It records native migration throughput, disk sizes, bounded read latency and wire requests, and tests sealed crash recovery, writer reconciliation, credential isolation and restart recall using synthetic memories with model calls disabled.
