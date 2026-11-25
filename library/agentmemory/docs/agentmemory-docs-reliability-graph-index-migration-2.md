---
title: "Bounded graph indexes and legacy migration: Bounded graph indexes and legacy migration (continued 2)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/reliability/graph-index-migration.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Bounded graph indexes and legacy migration: Bounded graph indexes and legacy migration (continued 2)."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md
---

# Bounded graph indexes and legacy migration

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/reliability/graph-index-migration.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Bounded graph indexes and legacy migration: Bounded graph indexes and legacy migration (continued 2).

## Bounded graph indexes and legacy migration (continued 2)

Oversized source fields remain in canonical storage. Bounded projections record partial coverage when they cannot represent a field fully, and status exposes the affected record count. A ready index with partial coverage does not claim every graph fact is searchable. Search budgets and pagination can also truncate a request; callers should check its graph diagnostics.

Indexes add storage and write overhead. A replacement build isolates previous derived records by build ID; it does not reclaim their disk space. Repeated rebuilds and graph generations can therefore accumulate retained data. Bounded records and reads do not imply bounded total storage.

The CLI honors AGENTMEMORY_URL, local --port and --instance selection, and the existing credential resolution. Named instances sharing a home directory share its saved API credential by default. To use separate credentials, set a different AGENTMEMORY_SECRET for each instance and its clients, or use separate home directories. Equivalent authenticated endpoints are GET /agentmemory/graph/index, POST /agentmemory/graph/index/migrate, and POST /agentmemory/graph/index/resume. Mutation bodies accept only the boolean allowLegacyScan flag. Repeated start requests join the running job. Use one AgentMemory graph worker per state store; the writer lock coordinates operations within that worker.

The local packaged gate runs the installed CLI against the pinned native engine. It checks separate data directories for named instances sharing a home with explicit separate credentials, and generated credentials across separate homes:

```sh
npm run test:graph-index:packaged -- --tarball /path/to/agentmemory.tgz --engine /path/to/iii
```

## Bounded graph indexes and legacy migration (continued 3)

It starts with 100 nodes and 300 edges. Use --nodes 1000 for a larger run after checking the smaller run's timing and graph scope file sizes. --dependencies /path/to/node_modules explicitly reuses cached dependencies without modifying the archive or installed CLI. The report distinguishes that mode from a fresh dependency installation. It records native migration throughput, disk sizes, bounded read latency and wire requests, and tests sealed crash recovery, writer reconciliation, credential isolation and restart recall using synthetic memories with model calls disabled.
