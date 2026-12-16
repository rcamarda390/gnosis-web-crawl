---
title: "Changelog: Fixed (cont. 1)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-12.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-14.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed (cont. 1).

## Fixed (cont. 1)

- Copilot CLI subagent reports are stored with their reply. The subagentStop hook reads Copilot's camelCase fields, so a report is no longer empty and a retry is no longer stored twice. The reply is redacted before it is cut to 4000 characters (#1599 by @dmazhukov).
- The Hermes project git probe no longer inherits the worker's stdin, which could hang on Windows (#1663). The Cline CLI MCP configuration uses its native settings path (#1633).
- A superseded memory gets a strictly later updatedAt, so mesh sync carries the change to peers (#1665 by @egantz).
- pi includes recalled lessons in search and can read a full lesson by ID, scoped to its project (#1605 by @YeChenglin8888).
- npm run build works under the Windows cmd.exe shell (#1362 by @mattamundson).
- .env.example names the Agent SDK route and documents MAX_OBS_PER_SESSION as a hard per-session cap (#1675, from #1503 by @Rex57).
- The Claude Code plugin passes its URL and secret settings to the MCP server as CLAUDE_PLUGIN_OPTION_AGENTMEMORY_URL and CLAUDE_PLUGIN_OPTION_AGENTMEMORY_SECRET, the names the plugin directory accepts. An empty URL setting no longer hides AGENTMEMORY_URL from the environment, and an empty secret setting still never sends AGENTMEMORY_SECRET from the environment.

## Changed

- The Claude Code plugin hooks run in exec form (command plus args), so the plugin path reaches Node as one argument with no shell quoting. The plugin and connect claude-code --with-hooks now need Claude Code 2.1.139 or later.

## Known issues

- On Windows, agentmemory stop takes about 60 s and each start opens empty console windows for the engine and workers. Both come from iii (iii-hq/iii#2430).

## [v0.9.31](https://www.agent-memory.dev/changelog\#v0.9.31)

Oct 25, 2026

## Upgrade notes

- The runtime moves to iii 0.25.0 and Worker Compose. Stop the existing instance with its old CLI before upgrading, then restart with the same instance, port and data directory. File state, the daemon secret and Docker data volumes are preserved. The CLI no longer uses AGENTMEMORY_USE_DOCKER, AGENTMEMORY_III_CONFIG or custom iii-config.yaml files; Docker deployments use the shared deployment image. Follow the upgrade guide for these installation changes.
- Viewer updates use authenticated SSE on the REST port at /agentmemory/viewer/events; port 3112 is unused. agentmemory console now prints migration guidance and the viewer URL. The viewer remains on port 3113 by default. Status reports the configured engine pin as service.enginePinnedVersion instead of engineVersion.
- Narrative recall now returns structured JSON through MCP. Read the text field for the narrative and the accompanying budget metadata for omitted or shortened results. See recall guidance.
- Full historical vector recovery requires AGENTMEMORY_VECTOR_BACKFILL=all on each start and processes at most AGENTMEMORY_VECTOR_BACKFILL_MAX missing records per start. Keyword search remains available while recovery is paused. See vector recovery before rebuilding an old index.
- Re-run agentmemory connect pi --with-mcp or agentmemory connect omp --with-mcp after upgrading to refresh their bundled paths and skills. Existing DSH hook-bridge installations migrate with agentmemory connect dsh --with-hooks --force; the connector backs up configuration and preserves unrelated entries.
