---
title: "Bounded graph indexes and legacy migration: Index data scopes and the 1 GiB save limit"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Bounded graph indexes and legacy migration: Index data scopes and the 1 GiB save limit."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration-2.md
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration-4.md
---

# Bounded graph indexes and legacy migration

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Bounded graph indexes and legacy migration: Index data scopes and the 1 GiB save limit.

## Index data scopes and the 1 GiB save limit

The file-backed state worker saves each scope as one file and cannot save a scope larger than 1 GiB. A scope past that size stays in memory, but its file stops changing, and the worker retries the failed save on every save interval.

Indexes built by 0.9.34 or later store their data in 64 shard scopes named mem:graph:retrieval-data:shard:00 to mem:graph:retrieval-data:shard:3f, so one save rewrites only the shards that changed. Indexes built by earlier releases keep all data in the single mem:graph:retrieval-data scope and continue to work there. One reported graph of about 68,000 nodes and 133,000 edges filled that scope.

GET /agentmemory/status and the viewer Health page report graph-index-scope-limit when the single data file passes 512 MiB, and report it as an error near 1 GiB. The agentmemory status command does not show this warning. agentmemory graph-index status --json shows the file size as singleScopeBytes. The check needs the file backend and a readable data directory.

AgentMemory moves an older index to the current layout by itself; see the next section. When its cleanup completes, the upgrade empties the single data scope, so its file shrinks to a few bytes at the next save. If graph-index status reports a scope it could not list, leftovers stay in that file. An older AgentMemory release rejects a shard-layout index and asks for a new migration.

## Index size and memory use

The file-backed state worker keeps every scope in memory as parsed data, so the index costs memory as well as disk. One report measured about 2.6 times the on-disk size in the worker. Check free memory before you migrate a large graph.

Indexes built by 0.9.34 store one linked entry for every posting, about 460 bytes each. One reported graph of about 150,000 nodes and 225,000 edges produced 13.6 million postings: 6.3 GB of index data on disk and a state worker footprint of about 23 GB.

Indexes built by 0.9.35 and later use a compact layout (schema 5):

- A posting list of up to 32 records (up to 4 KiB) is stored inside its root. Only longer lists write linked entries.
- Digests are 22 characters instead of 64.
- A record stores its projected row only. Its posting digests are derived from that row when they are needed, instead of being stored with it.
- Keys start with a 10-character build tag instead of the 36-character build ID.

On a synthetic graph of 1,500 nodes and 2,250 edges where each record cites 32 observations, the index takes 2.6 KB per graph record, against 19.1 KB in the 0.9.34 layout. Lists longer than 32 records, mainly the per-character lists used for partial name search, still use linked entries.

agentmemory graph-index status --json shows the layout as schema: 2 for a single-scope index, 3 for the 0.9.34 layout, 4 for an interim layout that only development builds wrote, and 5 for the current one. At startup, AgentMemory rebuilds a schema 2, 3 or 4 index that is ready or building in the current layout, without a command. agentmemory graph-index migrate --allow-legacy-scan starts the same rebuild at once. The rebuild:
