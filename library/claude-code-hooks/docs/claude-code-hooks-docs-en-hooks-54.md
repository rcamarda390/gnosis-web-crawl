---
title: "Hooks reference: PostToolUse (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PostToolUse (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-53.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-55.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PostToolUse (cont. 2).

## PostToolUse (cont. 2)

| Field | Description |
| :- | :- |
| decision | "block" adds the reason next to the tool result. Claude still sees the original output; to replace it, use updatedToolOutput |
| reason | Explanation shown to Claude when decision is "block" |
| additionalContext | String added to Claude's context alongside the tool result. See Add context for Claude |
| classifierContext | Short note about this call's result for the [auto mode](https://code.claude.com/docs/en/permission-modes.md#eliminate-prompts-with-auto-mode) classifier rather than for Claude. See Annotate a result for the auto mode classifier. Requires Claude Code v2.1.236 or later |
| updatedToolOutput | Replaces the tool's output with the provided value before it is sent to Claude. The value must match the tool's output shape. In a [Cowork](https://claude.com/docs/cowork/overview) cloud session, Claude Code ignores this field and updatedMCPToolOutput for some tools, such as AskUserQuestion and ExitPlanMode. Claude then reads the original result |
| updatedMCPToolOutput | Replaces the output for MCP tools only. Prefer updatedToolOutput, which also works for built-in tools |

The example below replaces the output of a Bash call. The replacement value matches the Bash tool's output shape:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "Additional information for Claude",
    "updatedToolOutput": {
      "stdout": "[redacted]",
      "stderr": "",
      "interrupted": false,
      "isImage": false
    }
  }
}
```

## PostToolUse (cont. 3)

> [!WARNING]
>
> updatedToolOutput only changes what Claude sees. The tool has already run by the time the hook fires, so any files written, commands executed, or network requests sent have already taken effect. Telemetry such as OpenTelemetry tool spans and analytics events also captures the original output before the hook runs. To prevent or modify a tool call before it runs, use a PreToolUse hook instead.
>
> The replacement value must match the tool's output shape. Built-in tools return structured objects rather than plain strings. For example, Bash returns an object with stdout, stderr, interrupted, and isImage fields. For built-in tools, a value that doesn't match the tool's output schema is ignored and the original output is used. MCP tool output is passed through without schema validation. Stripping error details that Claude needs can cause it to proceed on a false assumption.

#### Annotate a result for the auto mode classifier

Return classifierContext to send a short note about the tool call's result to the [auto mode](https://code.claude.com/docs/en/permission-modes.md#eliminate-prompts-with-auto-mode) classifier rather than to Claude. The note is for the classifier's review of later actions. The field requires Claude Code v2.1.236 or later.

The example below tells the classifier where a query's output came from:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "classifierContext": "This query ran against the staging database, not production."
  }
}
```

How much weight the classifier gives the note depends on where you configured the hook:
