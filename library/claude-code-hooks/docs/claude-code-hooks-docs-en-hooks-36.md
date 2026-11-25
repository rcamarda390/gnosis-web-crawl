---
title: "Hooks reference: UserPromptSubmit"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: UserPromptSubmit."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-35.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-37.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: UserPromptSubmit.

## UserPromptSubmit

Runs when a prompt is submitted, before Claude processes it. This allows you
to add additional context based on the prompt/conversation, validate prompts, or
block certain types of prompts.

UserPromptSubmit hooks don't fire only on prompts you type. Claude Code also runs them on:

* A [session-scoped scheduled task](https://code.claude.com/docs/en/scheduled-tasks.md) firing, including a /loop iteration
* A [background subagent](https://code.claude.com/docs/en/sub-agents.md#run-subagents-in-foreground-or-background) reporting back to the session that started it
* A [message another session sends](https://code.claude.com/docs/en/cross-session-messaging.md) to your main conversation
* Before v2.1.328, the output of code that Claude runs in a [Code Mode](https://code.claude.com/docs/en/code-mode.md#code-output-withheld-by-a-hook) session, for command, http, and mcp_tool hooks, when code can run in the background

UserPromptSubmit hooks have a default timeout of 30 seconds for command, http, and mcp_tool types, shorter than the 600-second default for those types on most other events. Because this hook runs before every prompt and blocks model processing until it completes, a stuck hook stalls the session. If your hook needs more time, set the timeout field in the hook entry.

Apart from a command hook you run with async: true, a UserPromptSubmit command, HTTP, or MCP tool hook that reaches its timeout is canceled and its output, including any additionalContext, is discarded. The prompt still reaches Claude without that context. To block the prompt instead, set onFailure: "block". The transcript shows a notice naming the hook, the timeout that fired, and that the output was discarded.

## UserPromptSubmit (cont. 1)

An [Agent SDK callback hook](https://code.claude.com/docs/en/agent-sdk/hooks.md) on UserPromptSubmit that reaches its timeout blocks the prompt with a message naming the hook and the timeout, because a callback there can be acting as a policy gate that must not fail open. The session continues.

#### Esc during a prompt check

If you press Esc or interrupt the session while hooks are still checking a prompt, the check stops and the prompt doesn't reach Claude. Text you typed at the terminal returns to the prompt input, and the hooks check it again when you resend it.

A hook can block the prompt at the same moment you interrupt. The prompt then stays blocked: you see that hook's block message, and the text doesn't return to the input.

#### UserPromptSubmit input

In addition to the common input fields, UserPromptSubmit hooks receive the prompt field containing the submitted text. Pasted content that collapsed to a [Pasted text #N] placeholder arrives expanded in place. In sessions where Claude Code [marks pasted text for Claude](https://code.claude.com/docs/en/terminal-config.md#how-claude-treats-pasted-text), that expanded content sits between a <pasted_content id="…"> line and a </pasted_content id="…"> line, so account for those lines if your hook parses the prompt.

UserPromptSubmit hooks also receive session_title when the session has a custom title, with the same meaning as the SessionStart session_title field.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "permission_mode": "default",
  "hook_event_name": "UserPromptSubmit",
  "prompt": "Write a function to calculate the factorial of a number"
}
```
