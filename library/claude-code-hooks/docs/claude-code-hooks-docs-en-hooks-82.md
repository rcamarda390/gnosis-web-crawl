---
title: "Hooks reference: ElicitationResult"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: ElicitationResult."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-81.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-83.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: ElicitationResult.

## ElicitationResult

Runs after a user responds to an MCP elicitation. Hooks can observe, modify, or block the response before it is sent back to the MCP server.

When an Elicitation hook answers a request, Claude Code sends that answer to the server without running ElicitationResult hooks.

The matcher field matches against the MCP server name.

#### ElicitationResult input

In addition to the common input fields, ElicitationResult hooks receive mcp_server_name, action, and optional mode, elicitation_id, and content fields.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "ElicitationResult",
  "mcp_server_name": "my-mcp-server",
  "action": "accept",
  "content": { "username": "alice" },
  "mode": "form"
}
```

#### ElicitationResult output

An ElicitationResult hook can let the user's response through, change its values, or block it. To change or block the response, exit 0 and print a hookSpecificOutput object with an action. Each row of this table shows what to return for one outcome and what the MCP server receives:

| To | Return | The server receives |
| :- | :- | :- |
| Let the response through | No output, with exit code 0 | The user's response, unchanged |
| Change the submitted values | "action": "accept", with the new values in content | accept with your content in place of the user's values |
| Block the response | "action": "decline" | decline, without the user's values |
| Cancel the request | "action": "cancel" | cancel. To withhold the values the user submitted, return "decline" |

This output changes the response shown under ElicitationResult input, so the server receives alice@example.com where the user submitted alice:

## ElicitationResult (cont. 1)

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "ElicitationResult",
    "action": "accept",
    "content": {
      "username": "alice@example.com"
    }
  }
}
```

Your content replaces the user's whole content object, so include the fields you aren't changing. Return action along with it, because Claude Code ignores a hookSpecificOutput that has no action.

ElicitationResult hooks also run when the user declines or cancels, and your action replaces theirs. Check that the input's action is accept before you return accept, or your hook turns a declined request into an accepted one. This script makes the same change when the user accepted, keeps the other fields, and prints nothing otherwise:

```bash theme={null}
#!/bin/bash
input=$(cat)

if [ "$(jq -r '.action' <<<"$input")" = "accept" ]; then
  jq '{hookSpecificOutput: {hookEventName: "ElicitationResult", action: "accept", content: (.content + {username: (.content.username + "@example.com")})}}' <<<"$input"
fi
```

This output blocks the response:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "ElicitationResult",
    "action": "decline"
  }
}
```

Exit code 2 and a top-level "decision": "block" also block the response. Other ways to decline an elicitation covers which one takes effect when a hook combines them, what the user sees, and which versions ignored decision.

Claude Code discards reason, systemMessage, and continue from an ElicitationResult hook's JSON output, whichever action you return.
