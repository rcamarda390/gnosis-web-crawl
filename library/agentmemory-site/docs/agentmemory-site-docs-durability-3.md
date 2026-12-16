---
title: "Durability: Health report"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/durability.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Durability: Health report."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-durability-2.md
---

# Durability

> Source: https://www.agent-memory.dev/docs/durability.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Durability: Health report.

## Health report

GET /agentmemory/status is one report of what is wrong and how to fix it, with the same bearer auth described in [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

| Field | Reports |
| - | - |
| service | Version, configured engine pin (enginePinnedVersion), uptime, state backend, state store check, ports |
| health | Memory, CPU, and event loop lag alerts |
| provider | LLM and embedding provider, circuit breaker state, functions that are off without an LLM key |
| index | BM25 and vector document counts, missing observations, pending vector backfill and its state |
| graph | Node and edge counts, snapshot age |
| graphCompaction | Compaction state: deferred (default), off, pending, running, done, or failed |
| capture | Inbox counts, dead letters, and spool summaries |
| problems | Every warning or error, each with a fix |

The viewer's Health tab renders the same report. GET /agentmemory/consolidation/status backs the viewer's "Memory layers" panel: summary, recurring pattern, semantic fact, procedure, and relation counts, plus the last consolidation run and its schedule.

```bash theme={"dark"}
curl -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" http://localhost:3111/agentmemory/status
```

## Release gate

npm run release:gate packs @agentmemory/agentmemory and @agentmemory/mcp, installs both tarballs into a clean home, and runs named scenarios against the installed CLI: capture through the bundled hooks, offline capture recovered from the spool, replay dedup after a force kill, dead letters that survive a restart, vectors surviving a crash, stop and start, export and import, the MCP shim, the viewer, and /status. A Release gate workflow runs it on Ubuntu and macOS, so every path on this page is exercised before a release ships.
