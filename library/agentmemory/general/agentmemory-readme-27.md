---
title: "agentmemory README: Environment Variables (cont. 7)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Environment Variables (cont. 7)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-26.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Environment Variables (cont. 7).

## Environment Variables (cont. 7)

Compacting graph provenance. Legacy provenance compaction is deferred at startup because it reads complete legacy scopes. /agentmemory/status reports deferred, or off with AGENTMEMORY_GRAPH_COMPACT_ON_BOOT=false. Run the manual compaction below during maintenance. Retrieval index migration is separate: use agentmemory graph-index migrate --allow-legacy-scan as described in the [maintenance guide](by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md).

To run it by hand, call POST /agentmemory/graph/compact. It walks the name and edge-key indexes instead of listing every node and edge, and is safe to re-run. When it trims ids it writes a graph_compact audit entry.

```bash
curl -X POST http://localhost:3111/agentmemory/graph/compact -H "Authorization: Bearer <secret>" -H "Content-Type: application/json" -d '{}'
```

On a large store, or when the call returns 504, run it in slices. Send scope (nodes, edges or history), offset and limit, then call again with the returned nextOffset until it is null. Do this for nodes, edges and history, and finish with one {"scope":"snapshot"} call, because a sliced run does not touch the cached snapshot.

```bash
curl -X POST http://localhost:3111/agentmemory/graph/compact -H "Authorization: Bearer <secret>" -H "Content-Type: application/json" -d '{"scope":"nodes","offset":0,"limit":200}'
curl -X POST http://localhost:3111/agentmemory/graph/compact -H "Authorization: Bearer <secret>" -H "Content-Type: application/json" -d '{"scope":"snapshot"}'
```

<h2 id="development"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-development.svg"><img src="assets/tags/section-development.svg" alt="Development" height="32" /></picture></h2>

```bash
npm run dev               # Hot reload
npm run build             # Production build
npm test                  # 5,000+ tests
npm run test:integration  # API tests (requires running services)
```

## Environment Variables (cont. 8)

Prerequisites: see Install. Contribution rules and release checks are in [CONTRIBUTING.md](https://github.com/rohitg00/agentmemory/blob/HEAD/CONTRIBUTING.md).

<h2 id="license"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-license.svg"><img src="assets/tags/section-license.svg" alt="License" height="32" /></picture></h2>

[Apache-2.0](https://github.com/rohitg00/agentmemory/blob/HEAD/LICENSE)
