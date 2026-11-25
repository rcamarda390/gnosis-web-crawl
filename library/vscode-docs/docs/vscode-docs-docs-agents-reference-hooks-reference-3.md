---
title: "Legacy Local hooks reference: PreToolUse"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Legacy Local hooks reference: PreToolUse."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-4.md
---

# Legacy Local hooks reference

> Source: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Legacy Local hooks reference: PreToolUse.

## PreToolUse

The PreToolUse hook fires before the agent invokes a tool.

### Input

In addition to the common input, the hook receives:

```json
{
  "tool_name": "<local-tool-name>",
  "tool_input": {},
  "tool_use_id": "tool-123"
}
```

| Field | Type | Description |
|-------|------|-------------|
| tool_name | string | Name of the tool. |
| tool_input | object | Arguments for the tool call. |
| tool_use_id | string | Identifier for the tool call. |

Tool names and input schemas differ between harnesses. Open the [agent debug logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) to inspect the tool schema for the Local harness feature(local-harness) session before you filter or modify a tool call.

### Output

Use hookSpecificOutput to control the tool call:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Destructive command blocked by policy.",
    "additionalContext": "Production files are read-only."
  }
}
```

| Field | Values or type | Description |
|-------|----------------|-------------|
| hookEventName | "PreToolUse" | Identifies the event-specific output. |
| permissionDecision | "allow", "deny", or "ask" | Allows the tool call, denies it, or requires user confirmation. |
| permissionDecisionReason | string | Reason shown to the user. |
| updatedInput | object | Optional replacement tool input. The value must match the tool schema for the Local harness feature(local-harness) session. |
| additionalContext | string | Additional context for the model. |

When multiple hooks return a permission decision for the same tool call, the most restrictive decision wins:

1. deny blocks the tool call.
1. ask requires user confirmation.
1. allow approves the tool call.

If updatedInput does not match the tool schema for the Local harness feature(local-harness) session, the harness ignores it.

## PostToolUse

The PostToolUse hook fires after a tool completes successfully.

### Input

In addition to the common input, the hook receives:

```json
{
  "tool_name": "<local-tool-name>",
  "tool_input": {},
  "tool_use_id": "tool-123",
  "tool_response": "<tool-result>"
}
```

| Field | Type | Description |
|-------|------|-------------|
| tool_name | string | Name of the Local tool. |
| tool_input | object | Arguments for the tool call. |
| tool_use_id | string | Identifier for the tool call. |
| tool_response | string or object | Result returned by the tool. |

### Output

The hook can add context or block further processing:

```json
{
  "decision": "block",
  "reason": "Post-processing validation failed.",
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "The edited file has lint errors."
  }
}
```

| Field | Values or type | Description |
|-------|----------------|-------------|
| decision | "block" | Optional decision that blocks further processing. |
| reason | string | Reason provided to the model when processing is blocked. |
| hookSpecificOutput.hookEventName | "PostToolUse" | Identifies the event-specific output. |
| hookSpecificOutput.additionalContext | string | Additional context for the model. |

## UserPromptSubmit

The UserPromptSubmit hook fires when the user submits a prompt.

### Input

In addition to the common input, the hook receives:

```json
{
  "prompt": "Add input validation to the sign-up form."
}
```

| Field | Type | Description |
|-------|------|-------------|
| prompt | string | Text submitted by the user. |

The hook supports the common output.
