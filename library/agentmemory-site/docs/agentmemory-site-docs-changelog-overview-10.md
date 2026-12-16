---
title: "agentmemory changelog and release notes: New features"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: New features."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-9.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-11.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: New features.

## New features

\* \*\*Durable capture.\*\* Every observation gets a restart-safe event id and lands in a persistent inbox, so replays are deduplicated and failed writes retry. Failures show up as dead letters you can retry. See [Durability](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).
\* \*\*Offline hook spool.\*\* When the server is down, hooks keep observations locally and send them once it is back. Drain manually with agentmemory capture --drain. See [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md).
\* \*\*Vectors survive a force-kill.\*\* Recent vector changes are replayed at boot with no embedding calls, and anything missing is re-embedded in the background.
\* \*\*Health page and GET /agentmemory/status.\*\* One report of what is wrong and how to fix it: providers, search index, capture, ports, engine version and feature flags. See [Viewer](by-subject/agentmemory-site/docs/agentmemory-site-docs-viewer.md).
\* \*\*Rebuilt viewer.\*\* Live updates without polling, 12 tabs with live counts, deep links, keyboard shortcuts, a mobile menu, memory version history and a searchable graph. See [Viewer](by-subject/agentmemory-site/docs/agentmemory-site-docs-viewer.md).
\* \*\*Opt-in Redis backend.\*\* Set AGENTMEMORY\_STATE\_BACKEND=redis and AGENTMEMORY\_REDIS\_URL. See [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
\* \*\*Graph compaction.\*\* Oversized graph provenance is trimmed once after upgrade, which stops large graphs from crashing search.
\* \*\*Capture filters.\*\* Allow or deny tools with AGENTMEMORY\_CAPTURE\_ALLOW and AGENTMEMORY\_CAPTURE\_DENY, and cap output size. agentmemory no longer captures its own memory\_\* tool calls. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md).
\* \*\*Stale session sweep.\*\* Sessions idle for 24 hours are marked abandoned. Nothing is deleted. See [Governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md).

## New features (cont. 1)

\* \*\*Codex plugin package.\*\* The Codex plugin connects to your agentmemory daemon and reports connection errors instead of using a separate store. See [Codex CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md).
\* \*\*OpenCode 2 support.\*\* The OpenCode plugin captures prompts, tool calls, answers and compaction on OpenCode 2 and keeps working on 1.x. See [OpenCode](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md).
\* \*\*agentmemory console.\*\* Opens the iii web console for workers, queues and traces. See [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md).
\* \*\*Multi-instance installs.\*\* --instance N gets its own ports, data directory and lifecycle. See [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md).
\* \*\*Procedures\*\* are extracted from finished sessions when consolidation and an LLM provider are on. See [Memory types](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md).
\* \*\*New integration guides\*\* for [Hermes](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md), [pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md), [Warp](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-warp.md), [Zed](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-zed.md), [Kiro](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kiro.md), [Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md), [Cline](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cline.md) and [Continue](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue.md).
