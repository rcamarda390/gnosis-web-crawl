---
title: "Automate actions with hooks: Get notified when Claude needs input (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Get notified when Claude needs input (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-2.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-4.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Get notified when Claude needs input (cont. 2).

## Get notified when Claude needs input (cont. 2)

| Matcher | Fires when |
| :- | :- |
| permission_prompt | Claude needs you to approve a tool use or a sandboxed command's [network request](https://code.claude.com/docs/en/sandboxing.md#network-isolation), and the prompt has waited about six seconds |
| idle_prompt | Claude finished responding about 60 seconds ago and you haven't typed since |
| auth_success | Authentication completes |
| auth_storage_failure | Your sign-in completes, but Claude Code can't save the new credentials to its [credential storage](https://code.claude.com/docs/en/authentication.md#credential-management). Fires in place of auth_success |
| elicitation_dialog | An MCP server opens an elicitation form and you haven't typed for about six seconds |
| elicitation_url_dialog | An MCP server asks you to open a browser URL and you haven't typed for about six seconds |
| elicitation_complete | An MCP server reports that a [URL-mode elicitation](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) is complete |
| elicitation_response | An MCP elicitation response is sent back to the server |
| agent_needs_input | A background session starts waiting on your input while [agent view](https://code.claude.com/docs/en/agent-view.md) is open. Also fires when a terminal session shows you an [agent team teammate's terminal setup question](https://code.claude.com/docs/en/agent-teams.md#choose-a-display-mode) or auto mode's notice about [classifier request charges](https://code.claude.com/docs/en/auto-mode-classifier-billing.md) and you haven't typed for about six seconds |
| agent_completed | A background session finishes or fails. Fires only while [agent view](https://code.claude.com/docs/en/agent-view.md) is open |

## Get notified when Claude needs input (cont. 3)

| Matcher | Fires when |
| :- | :- |
| quota_auto_resume_fired | Claude Code continues your task after a claude.ai usage limit paused it: at the reset, or sooner when something you do in Claude Code during the wait, such as adding usage credits, upgrading your plan, or switching models, makes usage available again, with the [model-setting exception](https://code.claude.com/docs/en/interactive-mode.md#wait-for-a-usage-limit-to-reset) |
| quota_auto_resume_stale | A claude.ai usage limit reset while your computer slept for more than about 30 minutes. Claude Code waits for you to press Enter instead of continuing. After a shorter sleep it continues and fires quota_auto_resume_fired instead |
| quota_auto_resume_disabled | Claude Code ends its wait for a claude.ai usage limit without continuing your task: [autoContinueAtUsageLimit](https://code.claude.com/docs/en/settings-reference#autocontinueatusagelimit) turned off or the reset moved more than 24 hours away during a wait Claude Code started on its own, the continued task kept hitting the limit, or the continuation was blocked before it reached the model. Doesn't fire when you press Esc or Ctrl+C, or pick Don't continue automatically |
| plugin_notification | A [mod](https://code.claude.com/docs/en/plugins/mods/api.md#show-something-without-starting-a-turn) raises a notification with $.ui.notify. The hook's title is the mod's name unless the mod set one |

Claude Code times permission_prompt differently in a terminal and in Claude Desktop, the VS Code extension, and other hosts that answer permission requests through the Agent SDK. See [when each notification type fires](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for both timings.

The quota_auto_resume_fired, quota_auto_resume_stale, and quota_auto_resume_disabled matchers require Claude Code v2.1.234 or later. The auth_storage_failure matcher requires v2.1.288 or later.

## Get notified when Claude needs input (cont. 4)

In terminal sessions, permission_prompt for a sandboxed command's network request requires Claude Code v2.1.246 or later.

agent_needs_input for a teammate's terminal setup question requires Claude Code v2.1.248 or later.

Type /hooks at the Claude Code prompt and confirm the hook appears under Notification.
