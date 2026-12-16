---
title: "Configuration: Storage and durability"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Storage and durability."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-4.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-6.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Storage and durability.

## Storage and durability

| Variable | Effect |
| - | - |
| AGENTMEMORY\_STATE\_BACKEND | file (default) or redis. Switch using GET /agentmemory/export and POST /agentmemory/import; data is not copied automatically |
| AGENTMEMORY\_REDIS\_URL | Required when the backend is redis; plain redis:// only, one Redis server per instance |
| AGENTMEMORY\_STATE\_SAVE\_INTERVAL\_MS | File-backed state save interval in milliseconds (2000; allowed 100 to 3600000). Abrupt shutdown can lose writes not yet flushed |
| AGENTMEMORY\_INDEX\_SAVE\_INTERVAL\_MS | Minimum time between search index saves; shutdown and deletes still save at once (600000) |
| AGENTMEMORY\_GRAPH\_COMPACT\_ON\_BOOT=false | Disable the boot compaction check. Legacy scans are deferred even when enabled; use POST /agentmemory/graph/compact explicitly during maintenance |
| AGENTMEMORY\_VECTOR\_BUCKET\_SIZE | Vectors per fill-and-roll bucket in the on-disk index (500) |
| AGENTMEMORY\_VECTOR\_BACKFILL=all | Opt into embedding existing records that lack vectors on this start; required again on each start while the backlog remains |
| AGENTMEMORY\_VECTOR\_BACKFILL\_MAX | Maximum full-backfill records processed per start (500); remaining work stays pending |

## Audit log

| Variable | Effect |
| - | - |
| AGENTMEMORY\_AUDIT\_RETENTION\_MONTHS | Drop monthly audit scopes (mem:audit:YYYY-MM) older than N months; 0 keeps all (0) |
| AGENTMEMORY\_AUDIT\_MIGRATE\_MAX\_BYTES | Max size of a legacy audit scope the one-time migration will move; larger or unreadable scopes are left frozen and reported as legacyFrozen (32 MiB) |
| AGENTMEMORY\_AUDIT\_INDEX\_PERSIST=true | Record index persistence audit rows for debugging; off by default |

## Sessions

| Variable | Effect |
| - | - |
| AGENTMEMORY\_SESSION\_SWEEP\_ENABLED | Hourly sweep that marks sessions idle past the stale threshold as abandoned; deletes nothing (default true, set false to disable) |
| AGENTMEMORY\_SESSION\_SWEEP\_STALE\_HOURS | Hours of inactivity before the sweep marks a session abandoned (24) |

## CLI and runtime knobs

| Variable | Effect |
| - | - |
| AGENTMEMORY\_TOOLS | all (full 54-entry registry, default) or core (9 essentials) for daemon-backed MCP. Slot tools are gated separately |
| AGENTMEMORY\_SLOTS=true | Enable pinned memory slots; off by default. See [Slots](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md) |
| AGENTMEMORY\_DEBUG=1 | Trace MCP shim probe and standalone fallback decisions to stderr |
| AGENTMEMORY\_FORCE\_PROXY=1 | Require the daemon in the stdio shim: skip the liveness probe and disable local fallback |
| AGENTMEMORY\_PROBE\_TIMEOUT\_MS | MCP shim livez probe timeout (2000) |
| AGENTMEMORY\_URL | REST base URL honored by status, doctor, and the MCP shim (http://localhost:3111) |
| AGENTMEMORY\_DATA\_DIR | Relocate the state directory when --data-dir is not passed |
| AGENTMEMORY\_WORKER\_HEAP\_MIB | Set the Compose worker's Node.js heap limit in MiB. Use a positive integer. This does not cap the full process or engine memory |
| AGENTMEMORY\_VIEWER\_URL | Override the viewer URL printed by agentmemory status |
| AGENTMEMORY\_EXPORT\_ROOT | Allowed root for Obsidian vault exports (default ~/.agentmemory) |
| STANDALONE\_PERSIST\_PATH | Path for the standalone shim's local fallback store (~/.agentmemory/standalone.json); the daemon does not read it |
| SNAPSHOT\_ENABLED=true | Periodic git snapshots of memory state |
| SNAPSHOT\_DIR | Snapshot destination (~/.agentmemory/snapshots) |
| SNAPSHOT\_INTERVAL | Seconds between snapshots (3600) |
| TEAM\_MODE=shared | Scope memories to (TEAM\_ID, USER\_ID) tuples |
| TEAM\_ID | Team identifier for shared scoping |
| USER\_ID | User identifier for shared scoping |
