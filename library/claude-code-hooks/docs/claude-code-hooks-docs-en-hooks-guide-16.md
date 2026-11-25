---
title: "Automate actions with hooks: Limitations (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Limitations (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-15.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-17.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Limitations (cont. 1).

## Limitations (cont. 1)

* Command hooks communicate through stdout, stderr, and exit codes only. They can't trigger / commands or tool calls. Text returned via additionalContext is injected as a [system reminder](https://code.claude.com/docs/en/glossary.md#system-reminder) that Claude reads as plain text. HTTP hooks communicate through the response body instead.
* Hook timeouts vary by type. Override per hook with the timeout field in seconds.
  * command, http, mcp_tool: 10 minutes. Claude Code lowers this default to 30 seconds for UserPromptSubmit, PreModelSwitch, and PostModelSwitch hooks, and to 10 seconds for MessageDisplay.
  * prompt: 30 seconds.
  * agent: 60 seconds.
  * [SessionEnd](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) hooks of any type share a 1.5-second budget. If your settings set a longer per-hook timeout, Claude Code raises the budget to match, up to 60 seconds.
* PostToolUse hooks can't undo actions since the tool has already executed.
* [PermissionRequest](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) hooks fire when Claude Code is about to ask you for permission. In a [-p run](https://code.claude.com/docs/en/headless) with no [permission host](https://code.claude.com/docs/en/headless.md#turn-off-permission-prompts-in-unattended-runs), outside [dontAsk mode](https://code.claude.com/docs/en/permission-modes#allow-only-pre-approved-tools-with-dontask-mode), a call that would prompt you is denied unless something approves it, such as one of these hooks.
* Stop hooks fire whenever Claude finishes responding, not only at task completion. They don't fire on user interrupts. API errors fire [StopFailure](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) instead.
* When multiple PreToolUse hooks return [updatedInput](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) to rewrite a tool's input, Claude Code doesn't merge the rewrites or guarantee which rewrite the tool runs with. Avoid having more than one hook rewrite the same tool's input.

## Hooks and permission modes

With a hook in a settings file or a plugin's hooks/hooks.json you can't loosen restrictions past what permission rules allow, and a hook's "deny" holds in every permission mode:

* What still holds over "allow": a hook returning "allow" doesn't bypass deny rules from settings, and it can't suppress the prompt for:

  * Reads from [network paths](https://code.claude.com/docs/en/permissions.md#network-paths)
  * MCP tools marked [requiresUserInteraction](https://code.claude.com/docs/en/mcp#require-approval-for-a-specific-tool)
  * Calls to [tools an Agent SDK app marks always_ask](https://code.claude.com/docs/en/agent-sdk/custom-tools#require-approval-for-specific-tools), unless the [permission mode approves the call](https://code.claude.com/docs/en/agent-sdk/typescript.md#permission-modes-that-can-approve-an-always_ask-call)
  * Connector tools [your organization set to ask](https://code.claude.com/docs/en/mcp#organization-controls-on-connector-tools) in sessions where that setting reaches Claude Code

  In [plan mode](https://code.claude.com/docs/en/permissions.md#hook-approvals-in-plan-mode), if your PreToolUse hook returns "allow" for a file edit, you get the same prompt, block, or approval the edit would get with no hook. To lift this limit on hook approvals, [approve the plan](https://code.claude.com/docs/en/permission-modes.md#review-and-approve-a-plan) or switch to another permission mode.
* "deny" in every permission mode: a hook that returns permissionDecision: "deny" blocks the tool even in bypassPermissions mode or with --dangerously-skip-permissions. PreToolUse hooks fire before any permission-mode check, in every [permission mode](https://code.claude.com/docs/en/permission-modes.md), including dontAsk. This lets you enforce policy that users can't bypass by changing their permission mode.
