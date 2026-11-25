---
title: "Hooks reference: PreToolUse (cont. 11)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 11)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-46.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-48.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 11).

## PreToolUse (cont. 11)

| Field | Description |
| :- | :- |
| permissionDecision | "allow" skips the permission prompt, except for [actions no mode auto-approves](https://code.claude.com/docs/en/permission-modes.md#actions-no-mode-auto-approves) and [reads from network paths](https://code.claude.com/docs/en/permissions.md#network-paths). It doesn't skip approval for calls to [tools an Agent SDK app marks always_ask](https://code.claude.com/docs/en/agent-sdk/custom-tools#require-approval-for-specific-tools) either, unless the [permission mode approves the call](https://code.claude.com/docs/en/agent-sdk/typescript.md#permission-modes-that-can-approve-an-always_ask-call). AskUserQuestion and ExitPlanMode need updatedInput paired with "allow". For plan mode, see [Hook approvals in plan mode](https://code.claude.com/docs/en/permissions.md#hook-approvals-in-plan-mode). "deny" prevents the tool call. "ask" prompts the user to confirm. "defer" ends the turn so the tool can be resumed later, and requires non-interactive mode with the -p flag. [Deny and ask rules](https://code.claude.com/docs/en/permissions.md#manage-permissions) are still evaluated regardless of what the hook returns |
| permissionDecisionReason | For "ask", shown to the user in the permission prompt. When Claude Code [denies the call](https://code.claude.com/docs/en/headless.md#turn-off-permission-prompts-in-unattended-runs) in a -p run where no one can answer that prompt, Claude reads the reason in the tool result instead. For "deny", shown to Claude. For "allow" and "defer", written to the debug log only |

## PreToolUse (cont. 12)

| Field | Description |
| :- | :- |
| updatedInput | Modifies the tool's input parameters before execution. Replaces the entire input object, so include unchanged fields alongside modified ones. Claude Code evaluates permission rules and a Bash command's [auto-background eligibility](https://code.claude.com/docs/en/tools-reference.md#foreground-commands-that-move-to-the-background) against the input your hook returns, not the input Claude sent. Combine with "allow" to auto-approve, or "ask" to show the modified input to the user. For "defer", ignored. With no permissionDecision, auto mode can deny the changed call |
| additionalContext | String added to Claude's context alongside the tool result. Ignored when permissionDecision is "defer". See Add context for Claude |

When multiple PreToolUse hooks return different decisions, precedence is deny > defer > ask > allow.

A hook that blocks by exiting 2 routes the same way as "deny": Claude sees the stderr message as the denial reason.

When a hook returns "ask", the permission prompt displayed to the user includes a label identifying where the hook came from: [settings] for a hook from any settings file or from agent frontmatter, [plugin:<name>] for a plugin's hook, or [skill] for a hook from skill frontmatter. This helps users understand which configuration source is requesting confirmation.

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "permissionDecisionReason": "My reason here",
    "updatedInput": {
      "field_to_modify": "new value"
    },
    "additionalContext": "Current environment: production. Proceed with caution."
  }
}
```
