---
title: "Memory types"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/memory-types.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Memory types."
relates_to:
---

# Memory types

> Source: https://www.agent-memory.dev/docs/memory-types.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Memory types.

> How records relate and when each is written

Hooks turn session activity into observations. With an LLM provider, memories and procedures are distilled from sessions. You or your agent can also write memories, lessons, and crystals on request. In the next session, memory\_recall, memory\_smart\_search, memory\_lesson\_recall, and opt-in session context return them.

## What is written automatically

| Record | Written automatically | Written on request |
| - | - | - |
| Observations | Yes, when hooks or a native integration are installed | POST /agentmemory/observe |
| Memories | By automatic distillation, when an LLM provider is chosen | memory_save |
| Lessons | From crystals and from imported transcripts | memory_lesson_save |
| Procedures | By consolidation, when an LLM provider is chosen | No |
| Actions | No | memory_action_create, or a routine that the agent runs |
| Crystals | From completed actions, when consolidation runs after a session ends | memory_crystallize |
| Slots | No | The memory_slot_* tools, when AGENTMEMORY_SLOTS=true |

With MCP only and no hooks, nothing is written until the agent calls a tool. See [MCP only or hooks](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-capture-modes.md). Without a chosen LLM provider, consolidation does not run, so the automatic column applies to observations only. See [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md).

## Observations

Hooks post every prompt and tool call as an observation. Without an LLM key each is compressed synthetically (type, title, files, narrative). With a key the LLM writes richer titles, facts, and concepts.

## Memories

Saved explicitly through memory_save, the REST endpoint, or automatic distillation. A save that closely matches an existing memory supersedes it: the new record becomes v2 with a link to v1, and v1 leaves the search indexes while remaining in the version chain. A save that is similar but below the supersession threshold returns a similarTo hint so the caller can consolidate deliberately.

## Lessons

Rules the agent should keep applying. Confidence rises by reinforcement and decays weekly when unused; a lesson with no reinforcements that sits at the 0.05 confidence floor (including one saved by hand) is retired by the decay sweep. Recall is index-backed and ranks by relevance times confidence times recency. memory_diagnose and memory_heal with categories: ["lessons"] (dryRun: true to preview) find and reset older replay-imported fragment lessons pinned with inflated reinforcements so decay retires them.

## Procedures

Extracted from finished sessions by the consolidation pipeline, when consolidation is on and an LLM provider is configured. Recurring patterns seen across at least two sessions are summarized into named procedures with a trigger condition and steps; a repeated detection strengthens the existing procedure instead of duplicating it.

Consolidation decay weakens unused semantic facts and procedures over time, but applies at most once per decay period (CONSOLIDATION_DECAY_DAYS, default 30 days) even if the pipeline itself runs more often.

## Actions

Work items that an agent creates and completes with the action tools. agentmemory does not create actions from a session. If your agent never calls memory_action_create, the Actions tab stays empty, and this is normal. See [Actions](by-subject/agentmemory-site/docs/agentmemory-site-docs-actions.md).

## Crystals

A digest of completed work: narrative, key outcomes, files touched, lessons surfaced. A crystal is made from actions with the status done. When consolidation runs after a session ends, it also crystallizes done actions that have no crystal yet. With no done actions, no crystal is made. Imported JSONL transcripts derive crystals and lessons automatically. See [Crystals and replay](by-subject/agentmemory-site/docs/agentmemory-site-docs-crystals-and-replay.md).

## Slots

Small, size-limited text blocks with a label, such as persona, user_preferences, tool_guidelines, project_context, and guidance. The agent reads and edits them with the memory_slot_* tools, and they come first in the context that is injected at session start. Slots are off by default. Set AGENTMEMORY_SLOTS=true to turn them on.
