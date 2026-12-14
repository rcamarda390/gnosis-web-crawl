---
title: "agentmemory README: Environment Variables (cont. 7)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Environment Variables (cont. 7)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-32.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Environment Variables (cont. 7).

## Environment Variables (cont. 7)

Upgrading from v0.9.30: if you already reset the graph before upgrading, run POST /agentmemory/graph/reset again after the upgrade. Earlier reset timestamps are not used to infer a completed generation reset.

Compacting graph provenance. Legacy provenance compaction is deferred at startup because it reads complete legacy scopes. /agentmemory/status reports deferred, or off with AGENTMEMORY_GRAPH_COMPACT_ON_BOOT=false. Run the manual compaction below during maintenance. Retrieval index migration is separate: use agentmemory graph-index migrate --allow-legacy-scan as described in the [maintenance guide](by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md).

To run it by hand, call POST /agentmemory/graph/compact. It walks the name and edge-key indexes instead of listing every node and edge, and is safe to re-run. When it trims ids it writes a graph_compact audit entry.

```bash
curl -fsS -X POST http://localhost:3111/agentmemory/graph/compact -H "Authorization: Bearer ${AGENTMEMORY_SECRET:?missing server secret}" -H "Content-Type: application/json" -d '{}'
```

On a large store, or when the call returns 504, run it in slices. Send scope (nodes, edges or history), offset and limit, then call again with the returned nextOffset until it is null. Do this for nodes, edges and history, and finish with one {"scope":"snapshot"} call, because a sliced run does not touch the cached snapshot.

```bash
curl -fsS -X POST http://localhost:3111/agentmemory/graph/compact -H "Authorization: Bearer ${AGENTMEMORY_SECRET:?missing server secret}" -H "Content-Type: application/json" -d '{"scope":"nodes","offset":0,"limit":200}'
curl -fsS -X POST http://localhost:3111/agentmemory/graph/compact -H "Authorization: Bearer ${AGENTMEMORY_SECRET:?missing server secret}" -H "Content-Type: application/json" -d '{"scope":"snapshot"}'
```

## Environment Variables (cont. 8)

<h2 id="development"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-development.svg"><img src="assets/tags/section-development.svg" alt="Development" height="32" /></picture></h2>

```bash
npm run dev               # Run the worker from TypeScript
npm run build             # Production build
npm run skills:gen        # Refresh skill references
npm run docs:sync         # Update derived documentation
npm run skills:check      # Validate skills and generated content
npm run docs:check        # Check documentation for drift
npm test                  # 5,900+ tests
npm run test:integration  # API tests (requires running services)
npm run eval:workers      # Live handoff (requires uv, Go, Rust and the pinned iii binary)
```

Prerequisites: see Install. Contribution rules and release checks are in [CONTRIBUTING.md](https://github.com/rohitg00/agentmemory/blob/v0.9.36/CONTRIBUTING.md).

<h2 id="license"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-license.svg"><img src="assets/tags/section-license.svg" alt="License" height="32" /></picture></h2>

[Apache-2.0](https://github.com/rohitg00/agentmemory/blob/v0.9.36/LICENSE)
