---
title: "AI settings reference: Approvals and permissions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Approvals and permissions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-9.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Approvals and permissions.

## Approvals and permissions

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.tools.riskAssessment.enabled)<br/>Show an AI-generated risk badge on terminal command confirmations, indicating whether a command is safe, requires caution, or should be reviewed carefully. | true |
| setting(chat.tools.terminal.autoApprove) <br/>Configure rule-based [terminal command approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). Set commands to true to approve them or false to require confirmation when the rule engine is reached. Regular expressions can be wrapped in / characters. For Copilot shell tools, local User and policy rules apply to the local Agent Host. They aren't copied to remote Agent Hosts. The integrated terminal tool uses its effective configuration scopes. | { "rm": false, "rmdir": false, "del": false, "kill": false, "curl": false, "wget": false, "eval": false, "chmod": false, "chown": false, "/^Remove-Item\\b/i": false } |
| setting(chat.tools.terminal.enableAutoApprove) <br/>Turn [rule-based terminal approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) on or off. When off, the Copilot shell doesn't use saved command approvals or offer to save new ones. The session permission level, runtime, or sandbox can still allow commands to run without a prompt. | true |
| setting(chat.tools.edits.autoApprove) <br/>Configure which files require approval before edits are applied. Uses glob patterns to match file paths in your workspace. | {} |
| setting(chat.tools.terminal.ignoreDefaultAutoApproveRules) _(Experimental)_<br/>Ignore built-in terminal rules. Explicit rules and saved command approvals still apply when rule-based approval is on. | false |
| setting(chat.tools.global.autoApprove)<br/>Automatically approve all tools - this setting [disables critical security protections](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md). | false |

## Approvals and permissions (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.defaultConfiguration)<br/>Set the starting [permission level](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) and mode for new Copilot sessions. Set approvals to manual, assisted, or allowAll. Set mode separately to interactive, plan, or autopilot. | { "mode": "interactive", "approvals": "manual" } |
| setting(chat.permissions.default)<br/>Set the starting permission level for new [Local harness sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) feature(local-harness). Options: default, autoApprove, or autopilot (Preview). This setting doesn't set the Copilot harness default. | "default" |
| setting(chat.autopilot.advanced.enabled) _(Experimental)_<br/>Enable [Advanced Autopilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md), where a separate model evaluates whether your request is complete after each Autopilot turn and guides the next turn, instead of relying on the agent to signal completion. | false |
| setting(chat.tools.urls.autoApprove) <br/>Control which [URL requests and responses are auto-approved](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). | [] |
| setting(chat.agent.thinking.collapsedTools) _(Experimental)_<br/>Configure how tool calls are grouped with thinking content: off keeps tool calls separate, withThinking groups them only when thinking is present, and always always groups tool calls in collapsible sections. | always |
| setting(chat.agent.thinkingStyle) _(Experimental)_<br/>Configure how thinking is rendered in chat: collapsed collapses thinking by default and can separate reasoning from grouped tool calls, collapsedPreview starts expanded and collapses after non-thinking content appears, and fixedScrolling shows thinking in a fixed-height auto-scrolling panel that you can expand. | fixedScrolling |
| setting(chat.tools.eligibleForAutoApproval)<br/>Configure which tools require manual approval before they can be used by agents. | [] |
