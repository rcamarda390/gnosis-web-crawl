---
title: "Hooks reference: SessionEnd"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: SessionEnd."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-78.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-80.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: SessionEnd.

## SessionEnd

Runs when a Claude Code session ends. Useful for cleanup tasks, logging session
statistics, or saving session state. Supports matchers to filter by exit reason.

The reason field in the hook input indicates why the session ended:

| Reason | Description |
| :- | :- |
| clear | Session cleared with /clear command |
| resume | Session switched via interactive /resume |
| logout | User logged out |
| prompt_input_exit | User exited while prompt input was visible |
| other | Other exit reasons |
| bypass_permissions_disabled | Removed in v2.1.234; Claude Code doesn't send it. Drop it from your SessionEnd matchers |

#### SessionEnd input

In addition to the common input fields, SessionEnd hooks receive a reason field indicating why the session ended. See the reason table above for all values.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "SessionEnd",
  "reason": "other"
}
```

SessionEnd hooks have no decision control. They can't block session termination but can perform cleanup tasks. Claude Code discards their JSON output fields, such as systemMessage.

SessionEnd hooks have a default timeout of 1.5 seconds. It applies when you exit, run /clear, or switch sessions with interactive /resume. You can give a hook more time in two ways:

* Per-hook timeout: set timeout in that hook's configuration. The overall budget rises automatically to match the highest per-hook timeout in your settings files, up to 60 seconds. If you raise the budget this way, a hook without its own timeout still keeps the default. Timeouts set on plugin-provided hooks don't raise the budget.
* CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS: set this environment variable in milliseconds to override the budget explicitly. The value you set also becomes the timeout for each hook without its own timeout.

## SessionEnd (cont. 1)

This example sets the budget to 5 seconds:

```bash theme={null}
CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS=5000 claude
```

Before v2.1.268, CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS raised only the overall budget, and a hook without its own timeout was still canceled after 1.5 seconds.
