---
title: "Changelog: What happens on the first start"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: What happens on the first start."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-16.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-18.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: What happens on the first start.

## What happens on the first start

- Graph provenance is compacted once in the background. Every node, edge, superseded edge and the cached snapshot is trimmed to 32 observation ids in slices, without blocking boot, search or the viewer. Progress is saved and resumes after a restart. AGENTMEMORY_GRAPH_COMPACT_ON_BOOT=false skips it; POST /agentmemory/graph/compact runs it by hand (#1455).
- The audit log moves to monthly scopes (mem:audit:YYYY-MM) with a one-time background migration. A legacy scope larger than AGENTMEMORY_AUDIT_MIGRATE_MAX_BYTES (default 32 MiB) or unreadable is left frozen and reported as legacyFrozen (#1419).
- The vector index migrates to buckets (AGENTMEMORY_VECTOR_BUCKET_SIZE, default 500) by copying vectors, with no embedding calls. BM25 is no longer persisted and is rebuilt at every boot (#1416).
- State is saved every 2 s instead of 5 s, and agentmemory stop waits for the engine flush, so it takes a few seconds longer (#1457, #1449).
- Stale sessions are marked abandoned after AGENTMEMORY_SESSION_SWEEP_STALE_HOURS (default 24) by an hourly sweep that deletes nothing (#1453).
- Viewer stream groups. Observations stop writing to per-session mem-live groups and the shared viewer group is capped at AGENTMEMORY_VIEWER_STREAM_MAX (default 500). Existing per-session groups are left in place (#1420).

## Added

- Durable capture (#1460). Hooks send a stable event id with every observation (the host tool use id when present, otherwise a hash of the event). The server writes each event to a capture inbox before storing it, keeps completed ids for AGENTMEMORY_CAPTURE_DEDUP_HOURS, and answers a replay with the existing observation. Failed writes retry with backoff, also after a restart, and end as dead letters shown on /status, the viewer Health page and GET /agentmemory/capture, with POST /agentmemory/capture/retry to retry them.
- Offline hook spool (#1460, #1468). When the server is down, times out or returns a 5xx, hooks keep a copy of the observation in a bounded private spool under the data dir until the engine has saved it. The spool drains at boot and from the next hook that reaches the server. New: agentmemory capture [--drain] and POST /agentmemory/capture/drain.
- Vector pending log (#1467). Every vector added to or removed from the live index is also written to a small pending log. Boot replays it after the snapshot with 0 embedding calls, and whatever is still missing is re-embedded as a durable backlog that resumes after a restart instead of stopping at a 500 cap. /status and the viewer show the log size and a paused backfill.
- Release gate (#1463). npm run release:gate packs @agentmemory/agentmemory and @agentmemory/mcp, installs both tarballs into a clean home and runs named scenarios against the installed CLI: capture through the bundled hooks, offline capture recovered from the spool, replay dedup after a force kill, dead letters that survive a restart, vectors surviving a crash, stop and start, export and import, the MCP shim, the viewer and /status. A Release gate workflow runs it on Ubuntu and macOS.
