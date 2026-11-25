---
title: "Hooks reference: PreToolUse (cont. 17)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 17)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-49.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-51.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 17).

## PreToolUse (cont. 17)

If the answer isn't ready when you resume, the hook can return "defer" again. If you sent a prompt with that resume, Claude answers it without the tool's result and doesn't run the call. Resume without a prompt until the hook returns "allow" or "deny".

> [!NOTE]
>
> To resume a deferred session in plan mode, pass [--permission-prompt-tool](https://code.claude.com/docs/en/cli-reference#cli-flags) along with --resume so that Claude Code can present the plan for approval. For the other conditions, see [Resume in plan mode with -p](https://code.claude.com/docs/en/sessions#resume-in-plan-mode-with-p). Requires Claude Code v2.1.246 or later.
>
> When you resume with -p, Claude Code doesn't restore any other stored permission mode. It starts the run in the permission mode a new claude -p run would start in, so pass --permission-mode or --dangerously-skip-permissions again if the deferred session used one.

##### Resume when a deferred tool is unavailable

A result with stop_reason: "tool_deferred_unavailable" means a deferred call's tool isn't available in the resumed session, for example because its MCP server isn't connected. Your PreToolUse hook doesn't fire, and the result's deferred_tool_use field names the tool.

While the call is pending, any prompt you send doesn't reach Claude and the run exits with code 1. The result field starts with <tool> isn't available, so its deferred call didn't run. Run the call, or drop it so that it doesn't run:

* To run the call: make the tool available and resume again.
* To drop the call: resume with a prompt and [CLAUDE_CODE_DROP_UNAVAILABLE_DEFERRED_TOOL](https://code.claude.com/docs/en/env-vars#variables) set to 1. Claude receives an error as the call's result and answers your prompt. When you resume later, no call is pending.

## PreToolUse (cont. 18)

When you drop the call, the run writes the tool_deferred_unavailable result with an empty result field, then Claude's answer in a second result. It exits with code 0 unless that answer is an error. If you set the variable and send no prompt, the run still drops the call and exits with code 1.

Before v2.1.319, Claude Code answered a prompt without the tool's result and dropped the call. On those versions, send a new prompt once the tool is available.

## PermissionRequest

Runs when Claude Code is about to ask you for permission to use a tool. For a call that reaches a --permission-prompt-tool or the Agent SDK's [canUseTool callback](https://code.claude.com/docs/en/agent-sdk/permissions), the hooks run alongside your host, and whichever decides first applies.
Use PermissionRequest decision control to allow or deny on behalf of the user.

In a -p run outside [dontAsk mode](https://code.claude.com/docs/en/permission-modes#allow-only-pre-approved-tools-with-dontask-mode) with neither a --permission-prompt-tool nor a canUseTool callback, nobody can answer a prompt. A call that would prompt you is denied there unless something approves it, such as a PermissionRequest hook.

Use this event when you need a signal the moment Claude asks for permission to use a tool. Claude Code runs a Notification hook with the permission_prompt type only after the prompt has waited about six seconds.

Claude Code doesn't run PermissionRequest hooks for a sandboxed command's [network request](https://code.claude.com/docs/en/sandboxing.md#network-isolation). To get a signal for that prompt, use the permission_prompt notification type.

Matches on tool name, same values as PreToolUse.

#### PermissionRequest input

PermissionRequest hooks receive tool_name and tool_input fields like PreToolUse hooks, but without tool_use_id. For an MCP tool, they also receive the mcp_server object. An optional permission_suggestions array contains the permission updates Claude Code suggests for this request, such as adding an allow rule or changing the permission mode.
