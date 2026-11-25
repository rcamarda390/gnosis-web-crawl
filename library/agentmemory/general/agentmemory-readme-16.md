---
title: "agentmemory README: Windows (cont. 2)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Windows (cont. 2)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-15.md
  - by-subject/agentmemory/general/agentmemory-readme-17.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Windows (cont. 2).

## Windows (cont. 2)

```text
Session 1: "Add auth to the API"
  Agent writes code, runs tests, fixes bugs
  Connected hooks capture supported tool events
  Observations become searchable project history

Session 2: "Now add rate limiting"
  Agent recalls:
    - Auth uses JWT middleware in src/middleware/auth.ts
    - Tests in test/auth.test.ts cover token validation
    - You chose jose over jsonwebtoken for Edge compatibility
  Continues with the earlier decisions in context.
```

## vs built-in agent memory

Agent instructions and memory files remain useful for stable project guidance. AgentMemory adds searchable session history, source-linked memories and coordination across connected agents.

| | Built-in (CLAUDE.md) | agentmemory |
|---|---|---|
| Upkeep | Manually curated instructions | Indexed session history and memories |
| Search | Loads everything into context | BM25 + vector + graph (top-K only) |
| Context budget | Depends on the files included | Configurable recall budget with source expansion |
| Cross-agent | Per-agent files | MCP + REST (any agent) |
| Coordination | Depends on the agent | Leases, signals, actions, routines |
| Observability | Read files manually | Real-time viewer on :3113 |

<h2 id="how-it-works"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-how.svg"><img src="assets/tags/section-how.svg" alt="How It Works" height="32" /></picture></h2>

## Memory Pipeline

The architecture diagrams show the same flow.

```text
PostToolUse hook fires
  -> Stable event ID, durable capture inbox, offline spool when unavailable
  -> Privacy filter (strip secrets, API keys)
  -> Store raw observation
  -> Synthetic compression by default
     (LLM-written compression only with a provider + AGENTMEMORY_AUTO_COMPRESS=true)
  -> Vector embedding when an embedding provider is active
  -> Index in BM25, plus vectors when enabled

Stop / SessionEnd hook fires
  -> Incremental summary when new observations are available
  -> Knowledge graph extraction (if GRAPH_EXTRACTION_ENABLED=true)
  -> Slot reflection (if AGENTMEMORY_SLOTS=true and AGENTMEMORY_REFLECT=true)

SessionStart hook fires
  -> Load project profile (top concepts, files, patterns)
  -> Hybrid search (BM25 + vector + graph)
  -> Token budget (default: 2000 tokens)
  -> Inject context when enabled by the integration
```

## 4-Tier Memory Consolidation

Modeled on how human brains process memory, including sleep consolidation.

| Tier | What | Analogy |
|------|------|---------|
| Working | Raw observations from tool use | Short-term memory |
| Episodic | Compressed session summaries | "What happened" |
| Semantic | Extracted facts and patterns | "What I know" |
| Procedural | Workflows and decision patterns | "How to do it" |

Memories decay over time (Ebbinghaus curve). Frequently accessed memories strengthen. Stale memories auto-evict. Contradictions are detected and resolved.

## What Gets Captured

The table below describes the Claude Code hook surface. Other integrations capture the events their host provides; see the individual setup guides. Automatic context injection through the shared hooks is opt-in with AGENTMEMORY_INJECT_CONTEXT=true.

| Hook | Captures |
|------|----------|
| SessionStart | Project path, session ID |
| UserPromptSubmit | User prompts (privacy-filtered) |
| PreToolUse | File access patterns + enriched context |
| PostToolUse | Tool name, input, output |
| PostToolUseFailure | Error context |
| PreCompact | Re-injects memory before compaction |
| SubagentStart/Stop | Sub-agent lifecycle |
| Stop | Assistant's final reply of each turn (privacy-filtered) |
| SessionEnd | Session complete marker |
