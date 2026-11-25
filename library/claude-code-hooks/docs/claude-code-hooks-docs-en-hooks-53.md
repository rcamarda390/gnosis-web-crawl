---
title: "Hooks reference: PostToolUse"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PostToolUse."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-52.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-54.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PostToolUse.

## PostToolUse

Runs immediately after a tool completes successfully. In the main conversation, PostToolUse hooks from [managed settings](https://code.claude.com/docs/en/managed-settings.md) also run after some failed calls, so write them to handle both.

Matches on tool name, same values as PreToolUse.

Match more broadly when the tool name isn't the right filter:

* To run a hook after any tool completes successfully, omit the matcher or set it to "*". Your hook can then discover what changed itself, for example by running git status --porcelain, which also lists untracked files that git diff misses. For tool calls that fail, add the same hook under PostToolUseFailure.
* To run a hook when a specific file changes on disk, whatever wrote it, use FileChanged. Claude Code doesn't run a PostToolUse hook matching Edit|Write when a Bash command or a process outside Claude Code rewrites the same file.

#### PostToolUse after an interrupt

If a PostToolUse hook stops early after you send a message or interrupt during a tool call, check whether you pressed Ctrl+Enter, Enter, or Esc:

* Ctrl+Enter: if pressing it [ends the turn](https://code.claude.com/docs/en/interactive-mode.md#when-claude-code-sends-what-you-queued) while a tool is running and the tool finishes, your PostToolUse hooks run on its result and have 10 seconds to finish. The key acts as Esc if you queued a ! command ahead of your messages or background tasks are disabled, for example with [CLAUDE_CODE_DISABLE_BACKGROUND_TASKS](https://code.claude.com/docs/en/env-vars#variables).
* Enter: a message you queue with Enter doesn't interrupt the turn, so the hooks keep their usual timeout.
* Esc: you cancel the hooks at once, so send the message with Enter or Ctrl+Enter when the hooks have to run.

## PostToolUse (cont. 1)

When the 10 seconds are up, Claude Code kills a command hook that is still running, whatever its timeout. To let a longer command hook finish, run it with async: true, which means the hook can't block or rewrite the result.

Before v2.1.319, the hooks didn't start after you interrupted the turn with a message, and a running hook was stopped.

#### PostToolUse input

The input includes both tool_input, the arguments sent to the tool, and tool_response, the result it returned. The exact schema for both depends on the tool. For a failed call, tool_response is the error text as a string. For an MCP tool, the input also carries the mcp_server object.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "permission_mode": "default",
  "hook_event_name": "PostToolUse",
  "tool_name": "Write",
  "tool_input": {
    "file_path": "/path/to/file.txt",
    "content": "file content"
  },
  "tool_response": {
    "filePath": "/path/to/file.txt",
    "type": "create"
  },
  "tool_use_id": "toolu_01ABC123...",
  "duration_ms": 12
}
```

| Field | Description |
| :- | :- |
| duration_ms | Optional. Tool execution time in milliseconds. Excludes time spent in permission prompts and PreToolUse hooks |

#### PostToolUse decision control

PostToolUse hooks can provide feedback to Claude after tool execution. In addition to the JSON output fields available to all hooks, your hook script can return these event-specific fields:
