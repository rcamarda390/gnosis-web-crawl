---
title: "Legacy Local hooks reference: Common input"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Legacy Local hooks reference: Common input."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-3.md
---

# Legacy Local hooks reference

> Source: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Legacy Local hooks reference: Common input.

## Common input

Every hook receives a JSON object on standard input (stdin). The object contains these common fields in addition to the fields for the event:

| Field | Type | Description |
|-------|------|-------------|
| timestamp | string | ISO 8601 timestamp for when the hook fired. |
| cwd | string | Optional working directory for the agent execution. |
| session_id | string | Optional identifier for the current agent session. |
| hook_event_name | string | Hook event name, such as PreToolUse. |
| transcript_path | string | Optional absolute path to a file that contains the conversation transcript. |

> [!NOTE]
> The transcript file format is not a stable hook API and might change between VS Code releases. Use documented event fields such as tool_name, tool_input, or prompt when possible.

## Common output

A hook can write a JSON object to standard output (stdout). All events support these top-level fields:

```json
{
  "continue": false,
  "stopReason": "Security policy violation",
  "systemMessage": "Review the hook result."
}
```

| Field | Type | Description |
|-------|------|-------------|
| continue | boolean | Whether processing continues. The default is true. Set to false to stop the agent execution. |
| stopReason | string | Reason shown to the user when continue is false. |
| systemMessage | string | Warning message shown to the user. |

Events can also support fields such as decision or hookSpecificOutput. The event sections describe those fields.

### Exit codes

The hook command's exit code controls how the harness processes its result:

| Exit code | Behavior |
|-----------|----------|
| 0 | Treat the command as successful and process stdout. |
| 2 | Treat stderr as a blocking error and provide it to the model. |
| Any other value | Show a non-blocking warning to the user and continue processing. |

### Choose a control mechanism

Use the least disruptive output that meets the requirement:

* Use exit code 2 to block the current operation and provide stderr to the model.
* Use continue: false with stopReason to stop the entire agent execution.
* Use hookSpecificOutput for event-specific control, such as denying one tool call or adding context.
* Use systemMessage to show a warning without changing the event decision.

When outputs conflict, the most restrictive outcome takes precedence. For example, continue: false stops the agent execution even if a PreToolUse output also permits the tool call.
