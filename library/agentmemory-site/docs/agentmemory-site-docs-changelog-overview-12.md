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
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-11.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-13.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: New features.

## New features

Cursor plugin. Full Cursor Marketplace plugin: 7 native auto-capture hooks (sessionStart, beforeSubmitPrompt, preToolUse, postToolUse, postToolUseFailure, stop, sessionEnd), all 17 skills, and the MCP server, with AGENTMEMORY_URL / AGENTMEMORY_SECRET managed in Cursor's plugin dashboard. Works in the Cursor IDE and the cursor-agent CLI; CLI print-mode prompts are backfilled from the session transcript at session end. See [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md).

MCP protocol version negotiation. The standalone MCP server now negotiates the protocolVersion its client asks for instead of hardcoding 2024-11-05. Supported versions are 2025-11-25, 2025-06-18, 2025-03-26, and 2024-11-05, and the server falls back to the newest supported version when a client requests something outside that set. Newer clients (Codex, Antigravity CLI, and other post-2024 MCP hosts) now handshake cleanly on first connect. See [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).

memory-discipline skill. A new plugin skill that codifies the session loop the memory model expects: recall before starting nontrivial work, save at the moment a decision settles, and route corrections into lessons instead of memories. Loaded on demand by the agent (not user-invocable), so it fires automatically at task start and at decision points. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md) and [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md).

/lesson invocable skill. New user-invocable slash-command that distills a correction into a confidence-weighted lesson via memory_lesson_save, sets context to the trigger situation, defaults confidence to 0.7 for direct corrections, and echoes the saved rule back for veto. Repeating the same content strengthens the existing lesson instead of forking a variant. Plugin skill count is now 17. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md).

## New features (cont. 1)

Write-time provenance on every record. Every observation and memory carries an immutable origin block (channel user, agent, tool, import, or shared, plus detail and timestamp) stamped at capture, save, and import, and inherited through compression. This is the base for trust-aware retrieval and ingest screening. See [Provenance](by-subject/agentmemory-site/docs/agentmemory-site-docs-provenance.md).

Hybrid ranking on the primary recall path. memory_recall now ranks through the full BM25 + vector + graph fusion when the vector index is populated. Previously only smart-search got hybrid ranking. Fusion weights normalize per item over the streams that actually matched it, with a cross-stream agreement bonus. Result order is deterministic. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md).

Indexed lesson recall. Lessons now have a dedicated in-memory BM25 index built lazily and maintained incrementally on save, delete, and decay. Lesson recall no longer scans the whole corpus per query.

Keyless graph extraction. mem::graph-extract always runs a deterministic structural pass: files and concepts on compressed observations become nodes, and co-occurrence becomes a related_to edge. The knowledge graph now populates without any LLM key. GRAPH_EXTRACTION_ENABLED plus a provider key gates only the LLM pass that layers typed relations on top. See [How it works](by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works.md).

similarTo advisory hint on save. mem::remember reports a near-miss similarity match (0.4 to 0.7) back to the caller so agents can spot near-duplicates without blocking the write.

Antigravity CLI (agy) adapter. agentmemory connect antigravity-cli wires the agy CLI to agentmemory over MCP, and --with-hooks installs native auto-capture hooks for SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, and SessionEnd. The existing IDE-side connect antigravity is unchanged. See [Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md).
