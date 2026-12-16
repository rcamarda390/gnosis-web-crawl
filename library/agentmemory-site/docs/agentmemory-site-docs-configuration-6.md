---
title: "Configuration: Ports and engine"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Ports and engine."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-5.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Ports and engine.

## Ports and engine

| Variable | Effect |
| - | - |
| III\_REST\_PORT | REST API and viewer event stream port (3111) |
| III\_VIEWER\_PORT | Viewer port (REST + 2, normally 3113) |
| III\_ENGINE\_PORT | Internal engine WebSocket port (REST + 46023, normally 49134) |
| III\_ENGINE\_URL | Engine URL for a self-managed worker; managed Compose supplies its own loopback URL |
| AGENTMEMORY\_III\_VERSION | Engine override for a compatible self-managed installation (default 0.25.1); automatic installation requires a known checksum |
| AGENTMEMORY\_ENGINE\_READY\_TIMEOUT\_MS | Engine readiness timeout (120000 ms) |
| AGENTMEMORY\_READY\_TIMEOUT\_MS | AgentMemory worker readiness timeout (300000 ms) |
| III\_TELEMETRY\_ENABLED | iii's anonymous usage telemetry for the engine agentmemory spawns; off unless you set it to true. The engine also starts with --no-update-check, so it never looks up releases or advisories on GitHub at boot |
> [!WARNING]
>
> The engine, iii-sdk, and @iii-dev/helpers are pinned to 0.25.1. Worker Compose runs state@0.22.22 and http@0.22.8; registry worker versions are independent of the engine version. Startup refuses to adopt an incompatible engine.
The native CLI binds REST and the engine to loopback. For containers, use the [Docker deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md), which supplies its own Worker Compose manifest and publishes only REST and the viewer. Live viewer updates use authenticated SSE at /agentmemory/viewer/events on the REST port; there is no separate stream port.

## Runtime config is re-seeded on every start

The CLI generates /compose/worker-compose.yaml on every start and stores Compose lifecycle state under /compose-state. Set persistent options in ~/.agentmemory/.env; edits to the generated manifest are overwritten. Use --instance to isolate concurrent daemons.
Old iii-config.yaml files and AGENTMEMORY\_III\_CONFIG are no longer used by the CLI, and AGENTMEMORY\_USE\_DOCKER no longer starts a Docker engine. Stop the old runtime before upgrading and preserve its data directory and secret. See the [iii 0.25 upgrade guide](https://github.com/rohitg00/agentmemory/blob/main/docs/upgrades/iii-0.25.md) for native, Docker, and custom deployment migration.

## Bridges

| Variable | Effect |
| - | - |
| CLAUDE\_MEMORY\_BRIDGE=true | Mirror compressed memories into Claude Code's memory file |
| CLAUDE\_PROJECT\_PATH | Required when the bridge is on; selects which project's memory file to sync |
| CLAUDE\_MEMORY\_LINE\_BUDGET | Lines of memory the bridge file may hold (200) |
| OBSIDIAN\_AUTO\_EXPORT=true | Auto-export memories to an Obsidian vault on every consolidation |
