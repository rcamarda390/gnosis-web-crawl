---
title: "Configuration: CLI and runtime knobs"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: CLI and runtime knobs."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-5.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-7.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: CLI and runtime knobs.

## CLI and runtime knobs

| Variable | Effect |
| - | - |
| AGENTMEMORY_TOOLS | all (full 54-entry registry, default) or core (9 essentials) for daemon-backed MCP. Slot tools are gated separately |
| AGENTMEMORY_SLOTS=true | Enable pinned memory slots; off by default. See [Slots](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md) |
| AGENTMEMORY_DEBUG=1 | Trace MCP shim probe and standalone fallback decisions to stderr |
| AGENTMEMORY_FORCE_PROXY=1 | Require the daemon in the stdio shim: skip the liveness probe and disable local fallback |
| AGENTMEMORY_PROBE_TIMEOUT_MS | MCP shim livez probe timeout (2000) |
| AGENTMEMORY_URL | REST base URL honored by status, doctor, and the MCP shim (http://localhost:3111) |
| AGENTMEMORY_DATA_DIR | Relocate the state directory when --data-dir is not passed |
| AGENTMEMORY_WORKER_HEAP_MIB | Set the Compose worker's Node.js heap limit in MiB. Use a positive integer. This does not cap the full process or engine memory |
| AGENTMEMORY_VIEWER_URL | Override the viewer URL printed by agentmemory status |
| AGENTMEMORY_EXPORT_ROOT | Allowed root for Obsidian vault exports (default ~/.agentmemory) |
| STANDALONE_PERSIST_PATH | Path for the standalone shim's local fallback store (~/.agentmemory/standalone.json); the daemon does not read it |
| SNAPSHOT_ENABLED=true | Periodic git snapshots of memory state |
| SNAPSHOT_DIR | Snapshot destination (~/.agentmemory/snapshots) |
| SNAPSHOT_INTERVAL | Seconds between snapshots (3600) |
| TEAM_MODE=shared | Scope memories to (TEAM_ID, USER_ID) tuples |
| TEAM_ID | Team identifier for shared scoping |
| USER_ID | User identifier for shared scoping |

## Ports and engine

| Variable | Effect |
| - | - |
| III_REST_PORT | REST API and viewer event stream port (3111) |
| III_VIEWER_PORT | Viewer port (REST + 2, normally 3113) |
| III_ENGINE_PORT | Internal engine WebSocket port (REST + 46023, normally 49134) |
| III_ENGINE_URL | Engine URL for a self-managed worker; managed Compose supplies its own loopback URL |
| AGENTMEMORY_III_VERSION | Engine override for a compatible self-managed installation (default 0.25.1); automatic installation requires a known checksum |
| AGENTMEMORY_ENGINE_READY_TIMEOUT_MS | Engine readiness timeout (120000 ms) |
| AGENTMEMORY_READY_TIMEOUT_MS | AgentMemory worker readiness timeout (300000 ms) |
| III_TELEMETRY_ENABLED | iii's anonymous usage telemetry for the engine agentmemory spawns; off unless you set it to true. The engine also starts with --no-update-check, so it never looks up releases or advisories on GitHub at boot |

> [!WARNING]
>
> The engine, iii-sdk, and @iii-dev/helpers are pinned to 0.25.1. Worker Compose runs state@0.22.22 and http@0.22.8; registry worker versions are independent of the engine version. Startup refuses to adopt an incompatible engine.

The native CLI binds REST and the engine to loopback. For containers, use the [Docker deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md), which supplies its own Worker Compose manifest and publishes only REST and the viewer. Live viewer updates use authenticated SSE at /agentmemory/viewer/events on the REST port; there is no separate stream port.

## Runtime config is re-seeded on every start

The CLI generates <data dir>/compose/worker-compose.yaml on every start and stores Compose lifecycle state under <data dir>/compose-state. Set persistent options in ~/.agentmemory/.env; edits to the generated manifest are overwritten. Use --instance to isolate concurrent daemons.

Old iii-config.yaml files and AGENTMEMORY_III_CONFIG are no longer used by the CLI, and AGENTMEMORY_USE_DOCKER no longer starts a Docker engine. Stop the old runtime before upgrading and preserve its data directory and secret. See the [iii 0.25 upgrade guide](https://github.com/rohitg00/agentmemory/blob/main/docs/upgrades/iii-0.25.md) for native, Docker, and custom deployment migration.
