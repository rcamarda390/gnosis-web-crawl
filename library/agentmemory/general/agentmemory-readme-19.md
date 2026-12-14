---
title: "agentmemory README: Memory Pipeline"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Memory Pipeline."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-18.md
  - by-subject/agentmemory/general/agentmemory-readme-20.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Memory Pipeline.

## Memory Pipeline

The architecture diagrams show the same flow.

```text
PostToolUse hook fires
  -> Stable event ID and privacy filtering (strip secrets, API keys)
  -> Capture inbox in the state store; local spool when unavailable
  -> Build and store a searchable synthetic observation
  -> Index in BM25, plus vectors when an embedding provider is active
  -> Optional LLM compression of retained source
     (requires a provider + AGENTMEMORY_AUTO_COMPRESS=true; empty source is skipped)

Stop / SessionEnd hook fires
  -> Incremental summary when new observations are available
  -> Heuristic graph extraction (LLM extraction additionally needs GRAPH_EXTRACTION_ENABLED=true and a provider)
  -> Slot reflection (if AGENTMEMORY_SLOTS=true and AGENTMEMORY_REFLECT=true)

SessionStart hook fires
  -> Load project profile (top concepts, files, patterns)
  -> Gather lessons, recent summaries or important observations, and pinned slots if enabled
  -> Token budget (default: 2000 tokens)
  -> Inject context when enabled by the integration
```

<a id="consolidation"></a>

## 4-Tier Memory Consolidation

Automatic consolidation follows the configured LLM provider by default. Set CONSOLIDATION_ENABLED=false to disable it, then restart. Check the viewer’s Health tab to see which stages have enough evidence to run. Keyless capture and explicit saves work independently.

| Tier | What | Analogy |
|------|------|---------|
| Working | Raw observations from tool use | Short-term memory |
| Episodic | Compressed session summaries | "What happened" |
| Semantic | Extracted facts and patterns | "What I know" |
| Procedural | Workflows and decision patterns | "How to do it" |

Memories decay over time (Ebbinghaus curve). Frequently accessed memories strengthen. Stale memories auto-evict. Auto-forget checks contradictions only between memories with the same agent scope, excluding pairs with different explicit projects; an unscoped project can still be compared with a scoped one.

## Knowledge graph

AgentMemory derives entities and relationships from observations using local rules. To add model-based extraction, choose an LLM provider, set GRAPH_EXTRACTION_ENABLED=true and restart the daemon. The Graph tab lets you inspect an entity and follow its links back to source observations.

If an older graph is missing from search, check agentmemory graph-index status. Review the [migration guide](by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md) before starting a scan. See [graph search limits](by-subject/agentmemory/docs/agentmemory-docs-graph-search.md) for partial results and freshness.

## What Gets Captured

The table below describes the Claude Code hook surface. Other integrations capture the events their host provides; see the individual setup guides. Automatic context injection through the shared hooks is opt-in with AGENTMEMORY_INJECT_CONTEXT=true in the host agent's environment.

| Hook | Captures |
|------|----------|
| SessionStart | Project path, session ID |
| UserPromptSubmit | User prompts (privacy-filtered) |
| PreToolUse | Requests context for supported file operations when injection is enabled |
| PostToolUse | Tool name, input, output |
| PostToolUseFailure | Error context |
| PreCompact | Requests context before compaction when injection is enabled |
| SubagentStart / SubagentStop | Subagent lifecycle |
| Notification | Permission prompts |
| TaskCompleted | Task ID, subject, description and team metadata |
| Stop | Assistant's final reply of each turn (privacy-filtered) |
| SessionEnd | Session complete marker |
