---
title: "Hooks reference: Stop"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Stop."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-64.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-66.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Stop.

## Stop

Runs when the main Claude Code agent has finished responding. Does not run if
the stoppage occurred due to a user interrupt. API errors fire
StopFailure instead.

> [!TIP]
>
> The [/goal](https://code.claude.com/docs/en/goal) command is a built-in shortcut for a session-scoped prompt-based Stop hook. Use it when you want Claude to keep working toward a condition without writing hook configuration.

#### Stop input

In addition to the common input fields, Stop hooks receive stop_hook_active, last_assistant_message, background_tasks, and session_crons. The stop_hook_active field is true when Claude Code is already continuing as a result of a stop hook. Check this value or process the transcript to avoid blocking on a condition that will never resolve.

Claude Code applies an 8-consecutive-continuation cap: after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn. The count of consecutive continuations resets each time Claude calls a tool. To raise the cap, set [CLAUDE_CODE_STOP_HOOK_BLOCK_CAP](https://code.claude.com/docs/en/env-vars).

The last_assistant_message field contains the text content of Claude's final response, so hooks can access it without parsing the transcript file. For hooks that act on the just-completed turn, such as read-aloud or notification hooks, use this field rather than reading transcript_path: the transcript file isn't guaranteed to include the final message at Stop time on all versions.

The background_tasks and session_crons arrays let hooks distinguish "session is done" from "session is paused waiting for background work to wake it back up". Both arrays are present when the task registry is reachable and are empty when nothing is in flight or scheduled.

Each entry in background_tasks describes one in-flight task and uses these fields:

## Stop (cont. 1)

| Field | Description |
| :- | :- |
| id | Task identifier |
| type | Friendly task-type label such as shell, subagent, monitor, workflow, teammate, cloud session, or MCP task. Each label identifies which Claude Code feature created the task. Falls back to the raw discriminant for unrecognized types |
| status | Current task status |
| description | Free-text description, capped at 1000 characters with an in-string … [+N chars] marker when clipped |
| command | Shell command line, capped at 1000 characters. Present only for shell tasks and monitor tasks that run a command |
| agent_type | Subagent type name. Present only for subagent tasks |
| server | MCP server name. Present only for monitor and MCP task tasks |
| tool | MCP tool name. Present only for monitor and MCP task tasks |
| name | Workflow name. Present only for workflow tasks |

Each entry in session_crons describes one session-scoped scheduled wakeup, sourced from CronCreate, ScheduleWakeup, and /loop:

| Field | Description |
| :- | :- |
| id | Cron task identifier |
| schedule | Cron expression, for example 0 9 * * 1-5 |
| recurring | false for one-shot wakeups whose schedule encodes a single fire time, true for tasks that re-fire on every match |
| prompt | Prompt submitted when the cron fires, capped at 1000 characters with the same … [+N chars] marker |

This example shows a Stop input with one in-flight shell task and one recurring cron:
