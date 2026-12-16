---
title: "Changelog: Added (cont. 1)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-17.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-19.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added (cont. 1).

## Added (cont. 1)

- Capture cost bench (#1464). npm run bench:capture-costs measures disk bytes per state scope, engine and worker memory and CPU, hook latency, provider requests, agent-visible context bytes and force-kill recovery, with separate capture and recovery budgets in benchmark/capture-costs-budgets.json and a figure in docs/benchmarks/capture-costs.svg. Optional Ollama, Redis and crash-offline variants.
- Codex plugin package (#1459). The Codex plugin bundles a small stdio bridge that forwards tools, resources and prompts to the configured agentmemory daemon and reports connection errors instead of falling back to a separate store. Authenticated non-loopback connections require HTTPS. npm run plugin:pack:codex builds a local package with the six Codex hooks and a review package without lifecycle hooks, and npm run plugin:verify:published refuses a release whose runtime, MCP shim and iii versions do not match.
- Rebuilt viewer that streams every page (#1433, #1407). One snapshot on connect (GET /agentmemory/viewer/snapshot, GET /agentmemory/counts), then live <entity>.created/updated/deleted events with no polling. 12 tabs in four groups with live counts, deep links, keyboard shortcuts and a mobile menu, a memories detail panel with version chain, diff and provenance, sessions with an inline timeline, and a searchable graph. Cursor pagination and facets on memories, sessions and observations, GET /graph/node and GET /observations/locate back it.
- GET /agentmemory/status and a Health tab in the viewer (#1408). One report of what is wrong and how to fix it: providers and circuit breaker, failing functions, observations missing from the search index, index save state per leg (#1415), the state backend, graph compaction progress, capture inbox and spool, ports, the pinned engine version and every feature flag. HTML for browsers, JSON otherwise.
- GET /agentmemory/consolidation/status and a "Memory layers" panel (#1407).

## Added (cont. 2)

- Opt-in Redis backend for state and streams: AGENTMEMORY_STATE_BACKEND=file|redis and AGENTMEMORY_REDIS_URL (#1425). Use one Redis server per instance, and move data with agentmemory export and import when switching.
- POST /agentmemory/graph/compact trims oversized node, edge, edge history and snapshot provenance in slices (#1454, carries #1445 by david-waltermire), and AGENTMEMORY_GRAPH_COMPACT_ON_BOOT runs it once after upgrade (#1455).
- Stale session sweep: AGENTMEMORY_SESSION_SWEEP_ENABLED and AGENTMEMORY_SESSION_SWEEP_STALE_HOURS (#1453, carries #1411 by cristianbdev).
- Capture filters for hooks: AGENTMEMORY_CAPTURE_ALLOW, AGENTMEMORY_CAPTURE_DENY, AGENTMEMORY_CAPTURE_OUTPUT_MAX (default 8000) and AGENTMEMORY_PRE_COMPACT_BUDGET (default 1500, 0 disables) (#1452, carries #994 by joyjit).
- AGENTMEMORY_AUDIT_INDEX_PERSIST (off by default) re-enables index persistence audit rows for debugging (#1182 by dmazhukov).
- AGENTMEMORY_AUDIT_RETENTION_MONTHS and AGENTMEMORY_AUDIT_MIGRATE_MAX_BYTES for the monthly audit log (#1419).
- AGENTMEMORY_STATE_SAVE_INTERVAL_MS, AGENTMEMORY_INDEX_SAVE_INTERVAL_MS, AGENTMEMORY_VECTOR_BUCKET_SIZE, AGENTMEMORY_VECTOR_BACKFILL and AGENTMEMORY_VIEWER_STREAM_MAX (#1457, #1415, #1416, #1420).
- agentmemory console launches the iii web console through the pinned engine; the "install iii console?" prompt and the skipConsoleInstall preference are gone (#1397).
- Multi-instance installs: --instance N gets its own port quartet, data directory and lifecycle state, and --port derives the other ports (#892).
- Procedures are extracted from finished sessions when consolidation is on and an LLM provider is configured (#1407).
- memory_patterns takes an optional limit (#1424). POST /lessons accepts sourceIds, and mem::evolve returns 409, 400 and 404 errors (#1433).
