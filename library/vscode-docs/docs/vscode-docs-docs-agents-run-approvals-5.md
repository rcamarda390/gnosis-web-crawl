---
title: "Manage approvals and permissions: Advanced approval options"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions: Advanced approval options."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-6.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions: Advanced approval options.

## Advanced approval options

#### Customize Assisted permissions

With Assisted permissions, a model reviews proposed tool calls to decide whether they can run automatically or need your confirmation. Use setting(chat.permissions.assisted.instructions) to specify which actions it should ask you to approve and which it can approve automatically. For example, ask before installing packages or pushing changes, but approve test runs:

```json
{
  "chat.permissions.assisted.instructions": "Ask before installing packages or pushing to a remote. Running tests doesn't need my approval."
}
```

These instructions guide approval decisions, not the tasks the agent performs. Changes apply to open sessions using Assisted permissions. Your instructions take precedence over the reviewer's default guidance, but can't override permission rules, organization policy, or sandbox restrictions. They are model guidance, not guaranteed checks.

The reviewer also considers your answers to questions and plan reviews, including when you decline an action. It doesn't treat requests from automations or other agents as requests you made yourself.

#### Autopilot mode

In Autopilot mode, Copilot continues working across turns without waiting for you to send another prompt, until it determines that your request is complete. Select Autopilot from the mode picker in the chat input.

Autopilot doesn't replace the session's permission level. With Assisted permissions, tool calls still undergo model-based review rather than receiving unrestricted approval. Sandbox restrictions also remain in effect. If an unattended Assisted permissions session needs a person to approve running outside the sandbox, that command can't proceed outside it.

## Advanced approval options (cont. 1)

By default, Autopilot relies on the agent to signal that the task is complete. Turn on the experimental setting(chat.autopilot.advanced.enabled) setting to have a separate model check progress against your original request after each turn. If it finds unfinished work, its feedback guides the agent's next turn.

#### Allow all tools globally

To skip ordinary tool confirmations across workspaces, turn on setting(chat.tools.global.autoApprove) in User settings. Unlike selecting Allow all for one session, this setting affects work in other workspaces too. Prefer the session's Allow all level when you only need automatic approval for one task.

> [!CAUTION]
> Global auto-approval lets agents edit files, run commands, and call external tools without asking. Prompt injection in files or tool results, or an agent mistake, can cause unintended changes or actions on external services. Organization policies and sandbox restrictions still apply, but they don't eliminate these risks. Review the [security implications](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before turning it on.

#### Tool auto-approval restrictions

Your organization can use a policy for setting(chat.tools.eligibleForAutoApproval) to mark specific tools as ineligible for automatic approval. In Copilot sessions, this removes Allow all from the permissions picker for the entire session, not just for the listed tools.

This restriction doesn't require you to approve every call to those tools. Assisted permissions or saved approvals can still let them run automatically. The same policy behaves differently in the deprecated Local harness feature(local-harness). See [tool approval policy by harness](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) for details.
