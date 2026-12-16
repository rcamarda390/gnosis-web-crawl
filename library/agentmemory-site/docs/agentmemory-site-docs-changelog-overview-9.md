---
title: "agentmemory changelog and release notes: Updates"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Updates."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-8.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-10.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Updates.

## Updates

\* \*\*Clearer provider status.\*\* agentmemory status names the active LLM provider, model, endpoint and embedding provider. agentmemory doctor judges the LLM provider the same way the server does.
\* \*\*Status field rename.\*\* The engine pin is reported as service.enginePinnedVersion instead of engineVersion. See [Durability](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).
\* \*\*Vector recovery is opt-in for full history.\*\* Set AGENTMEMORY\_VECTOR\_BACKFILL=all to rebuild an old index. Keyword search keeps working meanwhile. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
\* \*\*Git worktrees\*\* are filed under the main checkout's project. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md).
\* \*\*Devin plugin\*\* gets a display name and logo, and pins @agentmemory/mcp to the matching release. See [Devin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-devin.md).
\* \*\*@agentmemory/mcp pins the exact runtime release\*\*, so the shim never resolves a newer runtime.
\* \*\*Verified publishing.\*\* Releases check tarball integrity and signed provenance before publishing.

## Bug fixes

\* Session summaries and graph extraction cover the whole session again, not just the first turn. Idle sessions finalize after 2 minutes.
\* Summaries are incremental. A session end with nothing new makes no LLM call.
\* The Devin plugin now captures sessions.
\* Saved-memory recall keeps project and agent scope when a token budget trims results.
\* Vector recovery survives checkpoints, provider failures and restarts.
\* Replace imports validate the file before deleting stored data.
\* JSONL imports keep real session times and no longer duplicate on re-import.
\* Subagent, task and notification events are no longer merged together.
\* Secret redaction preserves identifiers.
\* MCP keeps logs off stdout and reports when a write only reached its local fallback store.
\* The viewer loads actions beyond the first page.
\* Deleting a memory also removes its facets.
\* Claude Code prompts are back-filled from transcripts.
\* connect --with-hooks works when a hook handler has no command.
\* Hermes and OpenClaw plugins are hardened. See [Hermes](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) and [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md).
\*\*October 6, 2026\*\*
A scale, durability and safety release. Capture survives restarts and server outages, vectors survive a force-kill, the REST API requires auth by default, and the viewer is rebuilt with a new Health page. The iii engine moves from 0.11.2 to 0.22.1.

## Upgrade notes

\* \*\*Auth is on by default.\*\* Scripts that call the REST API on :3111 directly must send Authorization: Bearer $(cat ~/.agentmemory/secret), or your own AGENTMEMORY\_SECRET. The CLI, viewer, hooks, MCP server and bundled integrations handle this for you. See [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).
\* \*\*Imports and exports outside ~/.agentmemory\*\* need their folders listed in AGENTMEMORY\_IMPORT\_ROOT.
\* \*\*Web pages on another origin\*\* that write through the viewer need their origin in VIEWER\_ALLOWED\_ORIGINS.
\* \*\*AGENTMEMORY\_VECTOR\_BACKFILL\_MAX is now a batch size.\*\* Recovery keeps going until the backlog is empty.
\* \*\*Custom engine configs\*\* must keep the iii- prefixed worker names (iii-http, iii-state, and so on). See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
\* Everything else is automatic. One-time migrations run on first start, and agentmemory stop takes a few seconds longer while it flushes. See [Durability](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).
