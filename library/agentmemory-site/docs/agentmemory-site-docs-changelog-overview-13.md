---
title: "agentmemory changelog and release notes: New features (cont. 2)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: New features (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-12.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-14.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: New features (cont. 2).

## New features (cont. 2)

\*\*Antigravity CLI (agy) adapter.\*\* agentmemory connect antigravity-cli wires the agy CLI to agentmemory over MCP, and --with-hooks installs native auto-capture hooks for SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, and SessionEnd. The existing IDE-side connect antigravity is unchanged. See [Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md).
\*\*Droid (Factory.ai) native hooks.\*\* agentmemory connect droid --with-hooks merges native five-event hooks into Droid's hooks.json, so Droid sessions capture memory automatically without polling. See [Droid](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-droid.md).
\*\*DeepSeek Harness (dsh) connector.\*\* agentmemory connect dsh wires DeepSeek Harness via its home-level patch layer, so the memory MCP tools register before the first turn. --with-hooks adds full auto-capture through Harness's Claude Code hook bridge (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop). Honors DSH\_HOME.
\*\*connect pi now actually installs.\*\* The pi adapter was a manual-copy stub in the previous release. It now ships the extension source and copies it into ~/.pi/agent/extensions/agentmemory/, which pi auto-discovers — /reload picks it up live, no settings.json edit needed.
\*\*pi extension capture parity.\*\* The pi extension now captures on session start, prompt submit (with client-side dedup), per-tool observations, turn slices, session end, and one consolidate run on real quit. memory\_save is scoped to the current project. Opt out of tool observations with AGENTMEMORY\_TOOL\_OBSERVE=0.
\*\*Project-name override for OpenCode.\*\* The OpenCode capture plugin now reads AGENTMEMORY\_PROJECT\_NAME first, matching the Claude hooks. Set the same value across agents to have OpenCode and Claude sessions share a memory scope. See [OpenCode](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md).

## New features (cont. 3)

\*\*Guidelines file for hookless agents.\*\* agentmemory connect writes a memory-usage guideline block into each hookless agent's native rules file across 12 agents (Cursor, Cline, Continue, Zed, Warp, Kiro, Gemini CLI, Qwen, OpenCode, Droid, Copilot CLI, Antigravity). Opt out with --no-guidelines. See [Connectors](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).
\*\*Graphify graph import.\*\* New POST /agentmemory/graph/import-graphify endpoint (and matching MCP tool) imports a graph.json from graphify, carrying confidence tags over as edge weights and remapping edges so merged nodes never leave dangling or duplicate references. See [REST API](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md) and [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
\*\*--data-dir flag and AGENTMEMORY\_DATA\_DIR.\*\* Engine state can now live outside your repositories, with gated legacy ./data adoption and Docker-volume preservation.
\*\*AGENTMEMORY\_LLM\_NOTHINK=1.\*\* Opt-in flag that asks local reasoning models to skip their hidden thinking pass during graph extraction. Extraction runs several times faster with a slight quality tradeoff. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
