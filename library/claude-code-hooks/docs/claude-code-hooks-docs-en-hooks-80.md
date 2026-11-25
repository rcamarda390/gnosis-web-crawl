---
title: "Hooks reference: Elicitation"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Elicitation."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-79.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-81.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Elicitation.

## Elicitation

Runs when an MCP server requests user input mid-task. By default, Claude Code shows an interactive dialog for the user to respond. Hooks can intercept this request and respond programmatically, skipping the dialog entirely.

For a complete hook with its settings entry and script, see Answer a form request from a script.

The matcher field matches against the MCP server name.

#### Elicitation input

In addition to the common input fields, Elicitation hooks receive mcp_server_name, message, and optional mode, url, elicitation_id, and requested_schema fields.

For form-mode elicitation, the most common case:

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "Elicitation",
  "mcp_server_name": "my-mcp-server",
  "message": "Please provide your username",
  "mode": "form",
  "requested_schema": {
    "type": "object",
    "properties": {
      "username": { "type": "string", "title": "Username" }
    }
  }
}
```

For URL-mode elicitation, used for browser-based authentication:

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "Elicitation",
  "mcp_server_name": "my-mcp-server",
  "message": "Please authenticate",
  "mode": "url",
  "url": "https://auth.example.com/login"
}
```

#### Elicitation output

An Elicitation hook can answer the request for the user, decline or cancel it, or leave it to the dialog. To answer, decline, or cancel, exit 0 and print a hookSpecificOutput object with an action. The server gets your answer and no dialog appears. Each row of this table shows what to return for one outcome and what the MCP server receives:

## Elicitation (cont. 1)

| To | Return | The server receives |
| :- | :- | :- |
| Answer for the user | "action": "accept", with the form field values in content | accept with your content |
| Decline the request | "action": "decline" | decline |
| Cancel the request | "action": "cancel" | cancel |
| Leave the request to the user | No output, with exit code 0 | The user's answer from the [dialog](https://code.claude.com/docs/en/mcp.md#respond-to-mcp-elicitation-requests) |

This output answers the form-mode request shown under Elicitation input. The keys in content are the property names from that request's requested_schema:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "Elicitation",
    "action": "accept",
    "content": {
      "username": "alice"
    }
  }
}
```

This output declines a request:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "Elicitation",
    "action": "decline"
  }
}
```

For a URL-mode request, a hook that returns accept skips the dialog, so the URL never opens.

Claude Code discards reason, systemMessage, and continue from an Elicitation hook's JSON output, whichever action you return.

#### Other ways to decline an elicitation

Your hook can also decline in these ways. The server receives the same decline as for "action": "decline":

* Exits with code 2: Claude Code ignores a hookSpecificOutput printed by the same hook
* Prints a top-level "decision": "block": the block overrides an action in the same output

When several hooks match the same request, a decline from one of them overrides an accept or cancel from another.

This script declines URL-mode requests and leaves form requests to the dialog:

```bash theme={null}
#!/bin/bash
if [ "$(jq -r '.mode')" = "url" ]; then
  exit 2
fi
```

Neither the user nor the server sees why your hook declined, because Claude Code doesn't show your stderr or your reason.
