---
title: "Configuration: Capture"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Capture."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-4.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-6.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Capture.

## Capture

Hooks send each observation to POST /agentmemory/observe with an event id. The server holds it in a capture inbox until it is stored, retries failures with backoff, and keeps completed ids for dedup. When the server is unreachable, hooks keep a local offline spool and send it later; agentmemory capture [--drain] and POST /agentmemory/capture/drain show and flush it. See [How it works](by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works.md) for the full flow.

| Variable | Effect |
| - | - |
| AGENTMEMORY_CAPTURE_DEDUP_HOURS | How long an accepted event id is remembered, so a replay after a timeout or restart is answered as a duplicate (168) |
| AGENTMEMORY_CAPTURE_EVENTS_MAX | Max accepted event ids kept for dedup (100000) |
| AGENTMEMORY_CAPTURE_INBOX_MAX | Max pending entries in the capture inbox before new observations are rejected with a retryable 503 (10000) |
| AGENTMEMORY_CAPTURE_RETRY_INTERVAL_MS | Base interval between dead-letter retries, with doubling backoff (10000) |
| AGENTMEMORY_CAPTURE_MAX_ATTEMPTS | Retries before a failed capture becomes a dead letter shown on /agentmemory/status (5) |
| AGENTMEMORY_CAPTURE_SPOOL=false | Turn off the offline hook spool; on by default |
| AGENTMEMORY_CAPTURE_SPOOL_DIR | Override the spool folder (default <data dir>/capture-spool/) |
| AGENTMEMORY_CAPTURE_SPOOL_MAX_BYTES | Max size of one host's spool file (5 MiB) |
| AGENTMEMORY_CAPTURE_SPOOL_MAX_AGE_HOURS | Drop spooled entries older than this (168) |
| AGENTMEMORY_CAPTURE_ALLOW | Comma or space list of tool names or globs; when set, only these are captured by hooks |
| AGENTMEMORY_CAPTURE_DENY | Extra tool names or globs for hooks to skip, added to the built-in memory_*, toolsearch, listmcpresources, fetchmcpresource |
| AGENTMEMORY_CAPTURE_OUTPUT_MAX | Max characters of tool output kept per observation (8000) |
| AGENTMEMORY_PRE_COMPACT_BUDGET | Token budget for PreCompact context; 0 disables (1500) |

## Storage and durability

| Variable | Effect |
| - | - |
| AGENTMEMORY_STATE_BACKEND | file (default) or redis. Switch using GET /agentmemory/export and POST /agentmemory/import; data is not copied automatically |
| AGENTMEMORY_REDIS_URL | Required when the backend is redis; plain redis:// only, one Redis server per instance |
| AGENTMEMORY_STATE_SAVE_INTERVAL_MS | File-backed state save interval in milliseconds (2000; allowed 100 to 3600000). Abrupt shutdown can lose writes not yet flushed |
| AGENTMEMORY_INDEX_SAVE_INTERVAL_MS | Minimum time between search index saves; shutdown and deletes still save at once (600000) |
| AGENTMEMORY_GRAPH_COMPACT_ON_BOOT=false | Disable the boot compaction check. Legacy scans are deferred even when enabled; use POST /agentmemory/graph/compact explicitly during maintenance |
| AGENTMEMORY_VECTOR_BUCKET_SIZE | Vectors per fill-and-roll bucket in the on-disk index (500) |
| AGENTMEMORY_VECTOR_BACKFILL=all | Opt into embedding existing records that lack vectors on this start; required again on each start while the backlog remains |
| AGENTMEMORY_VECTOR_BACKFILL_MAX | Maximum full-backfill records processed per start (500); remaining work stays pending |

## Audit log

| Variable | Effect |
| - | - |
| AGENTMEMORY_AUDIT_RETENTION_MONTHS | Drop monthly audit scopes (mem:audit:YYYY-MM) older than N months; 0 keeps all (0) |
| AGENTMEMORY_AUDIT_MIGRATE_MAX_BYTES | Max size of a legacy audit scope the one-time migration will move; larger or unreadable scopes are left frozen and reported as legacyFrozen (32 MiB) |
| AGENTMEMORY_AUDIT_INDEX_PERSIST=true | Record index persistence audit rows for debugging; off by default |

## Sessions

| Variable | Effect |
| - | - |
| AGENTMEMORY_SESSION_SWEEP_ENABLED | Hourly sweep that marks sessions idle past the stale threshold as abandoned; deletes nothing (default true, set false to disable) |
| AGENTMEMORY_SESSION_SWEEP_STALE_HOURS | Hours of inactivity before the sweep marks a session abandoned (24) |
