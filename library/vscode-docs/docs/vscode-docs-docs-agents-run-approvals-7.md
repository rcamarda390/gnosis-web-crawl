---
title: "Manage approvals and permissions: Local permission levels"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions: Local permission levels."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-6.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions: Local permission levels.

## Local permission levels

In a Local session, open the permissions picker in the chat input:

| Permission level | What happens |
|---|---|
| Default permissions (default) | Uses your configured approval settings and asks when they don't approve an action. |
| Allow all | Automatically approves tool calls without asking. |
| Autopilot (Preview) | Automatically approves tool calls and continues working until the agent determines the task is complete. |

Unlike the Copilot harness, Local treats Autopilot as a permission level, not a separate mode. Assisted permissions isn't available. Use setting(chat.permissions.default) to set the starting level for new Local chats, rather than setting(chat.defaultConfiguration).

> [!CAUTION]
> Allow all and Autopilot skip ordinary tool confirmations. Agent mistakes or prompt injection can cause unintended changes. Use Default permissions when you want to review actions that aren't already approved.

## Local tool and terminal approvals

When a tool asks for approval, review its inputs before allowing it to run. Where supported, you can approve only the current call or save approval for the session, workspace, or user profile. Run Chat: Manage Tool Approval to review client-managed tool approvals.

For terminal commands, configure setting(chat.tools.terminal.autoApprove) in User or Workspace settings. Unlike the Copilot shell, the Local integrated terminal applies Workspace rules. The terminal prompt can also offer session-only rules or save a rule to User or Workspace settings.

Set a tool to false in setting(chat.tools.eligibleForAutoApproval) to require manual approval for that tool and remove its auto-approval option. Local also has [different sandbox behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). Turning off rule-based terminal approval doesn't force a prompt for commands already approved through sandboxing or the session's permission level.

## Local URL approvals

Local tools such as #web/fetch can ask for two separate approvals:

* Request approval: contact the URL or domain.
* Response approval: add the returned content to the chat context, where the model can use it.

Approving the request doesn't approve the response. A domain in [Trusted Domains](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) doesn't need request approval, but its response can still need review.

In setting(chat.tools.urls.autoApprove), use approveRequest and approveResponse to configure those decisions separately for a URL pattern. For example, approveRequest: true and approveResponse: false permit the request but retain review of its response. A boolean value sets both decisions.

Screenshot showing a URL approval dialog with the request destination and approval options.

## Related resources

* [Choose tools for an agent session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md)
* [Require approval for edits to sensitive files](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md)
* [Secure your development environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
