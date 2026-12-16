---
title: "Changelog: Breaking changes"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Breaking changes."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-15.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-17.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Breaking changes.

## Breaking changes

- Auth is on by default (#1462). When AGENTMEMORY_SECRET is not set, the server generates a secret into ~/.agentmemory/secret (mode 0600) on first start. The CLI, viewer, hooks, MCP server and shim, agentmemory connect configs and the bundled integrations read it for loopback URLs, so they keep working with no change. Hand-written requests to :3111 now need Authorization: Bearer $(cat ~/.agentmemory/secret). An explicit AGENTMEMORY_SECRET still wins, and mesh sync still requires an explicit one.
- File import and export paths are confined (#1462). /compress-file, /replay/import-jsonl, /graph/import-graphify, the Obsidian export and /migrate resolve symlinks and only accept paths inside the data dir, ~/.agentmemory or a directory listed in AGENTMEMORY_IMPORT_ROOT. /replay/import-jsonl also keeps its default ~/.claude/projects.
- Browser writes need JSON and an allowed origin (#1462). POST, PUT, PATCH and DELETE requests with a body must send Content-Type: application/json, and a present Origin header must be a loopback origin for the configured ports, the viewer's own origin, or listed in VIEWER_ALLOWED_ORIGINS. Clients that send no Origin (CLI, hooks, MCP, curl) are unaffected.
- AGENTMEMORY_VECTOR_BACKFILL_MAX is now a batch size (#1467). Recovery re-embeds missing vectors in batches of this size until the backlog is empty, across restarts, instead of stopping at the cap once per boot.
- iii engine 0.22.1 (#1396, #1397). Keep the iii- prefixed builtin worker names (iii-http, iii-state, iii-queue, iii-pubsub, iii-cron) in any custom config: on 0.22.1 the bare names resolve to standalone registry workers.
- Hooks skip agentmemory's own tools (#1452). PostToolUse no longer captures memory_* MCP calls or toolsearch, listmcpresources and fetchmcpresource.
- Changed response shapes.

## Breaking changes (cont. 1)

  - mem::forget, mem::governance-delete and mem::governance-bulk count only records that were really deleted. Absent ids come back in notFound and failed deletes in failed and failures, with success: false when anything failed. governance-bulk refuses an empty filter and unsupported keys on both the dry run and the live call (#1449).
  - GET /agentmemory/audit and the memory_audit MCP tool return { entries, legacyFrozen, legacyFrozenBytes }; the MCP tool used to return a bare list (#1419).
  - GET /agentmemory/memories returns newest first and adds nextCursor (plus search and facets when requested) (#1433).
  - GET /agentmemory/export returns 413 with the refusal body (oversized, bytes, limitBytes, stoppedAt) instead of 200 when the export is too large (#1422, #1449).
  - POST /agentmemory/session/end for an unknown, malformed or already completed session returns 200 with ended: false and writes nothing (#1252).
  - memory_patterns / mem::patterns reads the 50 most recent sessions by default (limit, max 500) and stops after 5,000 observations (#1424).
  - Consolidation decay applies at most once per decay period, and results.decay reports { scanned, written } per tier (#1417).

## Upgrade notes

- Scripts or tools that call the REST API by hand on :3111: add Authorization: Bearer $(cat ~/.agentmemory/secret), or set your own AGENTMEMORY_SECRET and send that.
- Imports or exports from folders outside ~/.agentmemory and the data dir: list those folders in AGENTMEMORY_IMPORT_ROOT (separate several with :, or ; on Windows).
- A web page on another origin that writes through the viewer: add its origin to VIEWER_ALLOWED_ORIGINS.
- Nothing else is required. Stores load unchanged, and the one-time migrations below run by themselves.
