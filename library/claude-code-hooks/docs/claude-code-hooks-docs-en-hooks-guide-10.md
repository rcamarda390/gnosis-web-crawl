---
title: "Automate actions with hooks: Read input and return output (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Read input and return output (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-9.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-11.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Read input and return output (cont. 1).

## Read input and return output (cont. 1)

With an exit code besides 0 and 2 and no valid JSON output, the action proceeds on most events, unless the hook is one [whose failure blocks the action](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md). A hook with onFailure set to "block" is one example. Exit 0 to report no objection, or exit 2 to block the action:

* Exit 0: if you exit 0 from a PreToolUse hook, the tool call still goes through the normal [permission flow](https://code.claude.com/docs/en/permissions.md), because exit 0 doesn't approve it. For UserPromptSubmit, UserPromptExpansion, SessionStart, and PostModelSwitch hooks, Claude Code adds stdout it [treats as plain text](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) to Claude's context.
* Exit 2: write a reason to stderr. Depending on the event, Claude receives it as feedback so it can adjust, the user sees it, or no message appears, as with ConfigChange and Elicitation. Some events can't be blocked: for SessionStart and others, exit 2 shows stderr to the user and execution continues. See [exit code 2 behavior per event](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for the full list.

To look up the outcome for a combination of exit code and stdout on an event such as PreToolUse, see [Exit code output](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md). Check the same section for events with their own exit code rules, such as WorktreeCreate.

#### Structured JSON output

Exit codes only let you block or stay silent. For more control, exit 0 and print a JSON object to stdout instead.

> [!NOTE]
>
> Use exit 2 to block with a stderr message, or exit 0 with JSON for structured control. Choose one approach per hook. For what happens when you mix them, see [Exit code output](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md).

For example, a PreToolUse hook can deny a tool call and tell Claude why, or escalate it to the user for approval:

## Read input and return output (cont. 2)

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Use rg instead of grep for better performance"
  }
}
```

With "deny", Claude Code cancels the tool call and feeds permissionDecisionReason back to Claude.

On PreToolUse, you can also return "ask" to show the user the normal permission prompt, or "allow" to skip the interactive permission prompt. With "allow", deny and ask rules, including enterprise managed deny lists, still apply, as do prompts for:

* Reads from [network paths](https://code.claude.com/docs/en/permissions.md#network-paths)
* MCP tools marked [requiresUserInteraction](https://code.claude.com/docs/en/mcp#require-approval-for-a-specific-tool)
* Calls to [tools an Agent SDK app marks always_ask](https://code.claude.com/docs/en/agent-sdk/custom-tools#require-approval-for-specific-tools), unless the [permission mode approves the call](https://code.claude.com/docs/en/agent-sdk/typescript.md#permission-modes-that-can-approve-an-always_ask-call)
* Connector tools [your organization set to ask](https://code.claude.com/docs/en/mcp#organization-controls-on-connector-tools) in sessions where that setting reaches Claude Code

For what "allow" does in plan mode, see [Hook approvals in plan mode](https://code.claude.com/docs/en/permissions.md#hook-approvals-in-plan-mode).

A fourth value, "defer", is available in [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the -p flag. Returning it ends the turn with the tool call preserved, so an Agent SDK wrapper can collect input and resume. See [Defer a tool call for later](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference.
