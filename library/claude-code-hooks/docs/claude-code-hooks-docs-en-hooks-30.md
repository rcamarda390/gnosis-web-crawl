---
title: "Hooks reference: JSON output (cont. 7)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: JSON output (cont. 7)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-29.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-31.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: JSON output (cont. 7).

## JSON output (cont. 7)

| Events | Decision pattern | Key fields |
| :- | :- | :- |
| Elicitation, ElicitationResult | hookSpecificOutput or top-level decision | action (accept/decline/cancel), content (form field values). decision: "block" also declines |
| MessageDisplay | hookSpecificOutput | displayContent replaces the displayed text on screen. Display-only: the transcript and what Claude sees keep the original |
| SessionStart, SubagentStart, PostModelSwitch | Context only | hookSpecificOutput.additionalContext adds context for Claude. SessionStart also accepts initialUserMessage, watchPaths, sessionTitle, and reloadSkills. No blocking or decision control |
| Setup, Notification, SessionEnd, PostCompact, InstructionsLoaded, StopFailure, CwdChanged, DirectoryAdded, FileChanged | None | No decision control. Used for side effects like logging or cleanup |

A few events can also rewrite content rather than only allow or block it:

* PreToolUse: updatedInput directly under hookSpecificOutput replaces a tool's arguments before it runs. See PreToolUse decision control
* PermissionRequest: updatedInput inside the decision object. See PermissionRequest decision control
* PostToolUse: updatedToolOutput replaces the tool's result. See PostToolUse decision control, including limits in a [Cowork](https://claude.com/docs/cowork/overview) cloud session
* UserPromptSubmit: can't replace the prompt; it only injects additionalContext alongside it

Here are examples of each pattern in action:

> [tab] Top-level decision
>
> The only value for decision is "block". To allow the action to proceed, omit decision from your JSON, or exit 0 without any JSON at all:
>
> ```json theme={null}
> {
>   "decision": "block",
>   "reason": "Test suite must pass before proceeding"
> }
> ```

## JSON output (cont. 8)

> [tab] PreToolUse
>
> Uses hookSpecificOutput for richer control: allow, deny, or escalate to the user. You can also modify tool input before it runs or inject additional context for Claude. See PreToolUse decision control for the full set of options.
>
> ```json theme={null}
> {
>   "hookSpecificOutput": {
>     "hookEventName": "PreToolUse",
>     "permissionDecision": "deny",
>     "permissionDecisionReason": "Database writes are not allowed"
>   }
> }
> ```

> [tab] PermissionRequest
>
> Uses hookSpecificOutput to allow or deny a permission request on behalf of the user. When allowing, you can also modify the tool's input or apply permission rules so the user isn't prompted again. See PermissionRequest decision control for the full set of options.
>
> ```json theme={null}
> {
>   "hookSpecificOutput": {
>     "hookEventName": "PermissionRequest",
>     "decision": {
>       "behavior": "allow",
>       "updatedInput": {
>         "command": "npm run lint"
>       }
>     }
>   }
> }
> ```

For extended examples including Bash command validation, prompt filtering, and auto-approval scripts, see [What you can automate](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md) in the guide and the [Bash command validator reference implementation](https://github.com/anthropics/claude-code/blob/main/examples/hooks/bash_command_validator_example.py).

## Hook events

Each event corresponds to a point in Claude Code's lifecycle where hooks can run. The sections below are ordered to match the lifecycle: from session setup through the agentic loop to session end. Each section describes when the event fires, what matchers it supports, the JSON input it receives, and how to control behavior through output.
