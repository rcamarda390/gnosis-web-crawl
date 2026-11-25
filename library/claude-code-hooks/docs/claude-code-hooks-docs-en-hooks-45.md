---
title: "Hooks reference: PreToolUse (cont. 6)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 6)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-44.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-46.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 6).

## PreToolUse (cont. 6)

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| url | string | "https://example.com/api" | URL to fetch content from |
| prompt | string | "Extract the API endpoints" | Prompt to run on the fetched content |
| offset | number | 100000 | Optional number of characters to skip from the start of the page. Claude sets it to keep reading a long page. Requires Claude Code v2.1.290 or later |

##### WebSearch

Searches the web.

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| query | string | "react hooks best practices" | Search query |
| allowed_domains | array | ["docs.example.com"] | Optional: only include results from these domains |
| blocked_domains | array | ["spam.example.com"] | Optional: exclude results from these domains |
| mode | string | "extended" | Optional: search type. "standard" requests a lighter search and "extended" the full search. Some sessions don't send mode, and a call without it runs the full search. Requires Claude Code v2.1.282 or later |

##### Agent

Spawns a [subagent](https://code.claude.com/docs/en/sub-agents.md).

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| prompt | string | "Find all API endpoints" | The task for the agent to perform |
| description | string | "Find API endpoints" | Short description of the task |
| subagent_type | string | "Explore" | Type of specialized agent to use |
| model | string | "sonnet" | Optional model alias to override the default |

When a foreground Agent call completes, your PostToolUse hook receives the subagent's result and run telemetry in tool_response. Read these fields to inspect the run; for token and cost rollups across subagents, use the [token and cost counters](https://code.claude.com/docs/en/monitoring-usage.md#token-counter) filtered to query_source "subagent", since totalTokens and usage cover the final request only:

## PreToolUse (cont. 7)

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| status | string | "completed" | "completed" for foreground subagents, "async_launched" for background subagents. For which subagents run each way, see [Run subagents in foreground or background](https://code.claude.com/docs/en/sub-agents.md#run-subagents-in-foreground-or-background) |
| agentId | string | "a4d2c8f1e0b3a297" | Identifier for the subagent run |
| content | array | [{"type": "text", "text": "Found 12 endpoints..."}] | The subagent's final text blocks, or, for a subagent whose report goes through SubagentHandback, a short note about that hand-back in their place |
| resolvedModel | string | "claude-sonnet-4-5" | Model the subagent started on, which may differ from the requested model |
| modelsUsed | array | ["claude-sonnet-4-5", "claude-haiku-4-5"] | Models used in order, with consecutive repeats collapsed; set only when the model was swapped mid-run |
| totalTokens | number | 12450 | Token count from the subagent's final API request: input, output, and cache tokens combined. This isn't a total across the whole run |
| totalDurationMs | number | 48211 | Wall-clock duration of the subagent run |
| totalToolUseCount | number | 7 | Count of tool calls the subagent made, excluding SubagentHandback |
| usage | object | {"input_tokens": 8320, ...} | Per-type token breakdown of the final API request: input_tokens, output_tokens, cache_creation_input_tokens, cache_read_input_tokens |
