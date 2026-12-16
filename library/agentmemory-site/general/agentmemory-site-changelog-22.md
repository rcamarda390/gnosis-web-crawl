---
title: "Changelog: Added"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-21.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-23.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added.

## Added

- Two new skills (15 → 17).memory-discipline (reference) codifies the session loop the memory model expects: recall before nontrivial work, save decisions with their reasons at the moment they settle, route corrections into lessons. /lesson (invocable) distills a correction into a confidence-weighted rule via memory_lesson_save, echoing the saved rule back for veto.

- Devin support. New agentmemory connect devin adapter wires the MCP entry into Devin CLI's user config, and --with-hooks installs six native auto-capture hooks (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, SessionEnd) using Devin's lowercase tool matchers — the capitalized Claude Code matchers Devin also loads never match its tool names, so capture looked wired but never fired. A Devin plugin manifest at plugin/.devin-plugin/plugin.json registers all 17 skills as /agentmemory:<skill> slash commands plus the MCP server. Hook payloads now resolve the project from DEVIN_PROJECT_DIR, and session-start context injection answers each host in its own shape (Devin's hookSpecificOutput.additionalContext, Cursor's additional_context, Claude Code's raw stdout). Verified against Devin CLI 3000.1.23.

## Added (cont. 1)

- Cursor plugin. Full Cursor Marketplace plugin (.cursor-plugin/): 7 native auto-capture hooks (sessionStart, beforeSubmitPrompt, preToolUse, postToolUse, postToolUseFailure, stop, sessionEnd), all 17 skills, and the MCP server, with AGENTMEMORY_URL / AGENTMEMORY_SECRET declared as dashboard-managed plugin variables. Hook scripts accept Cursor's payload dialect (conversation_id session fallback, workspace_roots project attribution) without changing Claude Code behavior, and context injection answers each host in its own output shape. Cursor's CLI print mode never dispatches beforeSubmitPrompt, so session end backfills user prompts from the session transcript; server-side dedup absorbs the re-post where a live hook already captured the prompt. Verified end to end against Cursor 3.13.25, GUI and cursor-agent CLI.

## Added (cont. 2)

- Write-time provenance on every record. Each observation and memory carries an immutable origin block (channel user / agent / tool / import / shared, detail, capturedAt) stamped at capture, save, and import, and inherited through both compression paths. The base for trust-aware retrieval and ingest screening.
- similarTo advisory hint on save.mem::remember reports a near-miss similarity match (0.4 to 0.7) back to the caller so agents can spot near-duplicates without the write being blocked.
- AGENTMEMORY_LLM_NOTHINK=1 (opt-in): asks local reasoning models to skip their hidden thinking pass during graph extraction. Extraction runs faster; relation quality can drop slightly. Default behavior unchanged; documented in .env.example.
- Keyless graph extraction.mem::graph-extract always runs a deterministic structural pass first: files and concepts on compressed observations become nodes, and co-occurrence within an observation becomes a related_to edge. The graph now populates without any LLM key; GRAPH_EXTRACTION_ENABLED plus a provider key gates only the LLM pass that layers typed relations (fixes, depends\_on, causes) on top. Session end fires extraction unconditionally.
