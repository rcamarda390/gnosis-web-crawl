---
title: "Secure development with AI in VS Code: Respond to unexpected behavior"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/security.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Secure development with AI in VS Code: Respond to unexpected behavior."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-4.md
---

# Secure development with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/security.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure development with AI in VS Code: Respond to unexpected behavior.

## Respond to unexpected behavior

If the agent attempts unrelated work, uses an unexpected destination, or makes changes you didn't intend:

1. Stop the active request. Check whether background commands, other sessions, or scheduled automations are still running. Closing a chat or disconnecting from a host isn't a substitute for stopping work.
1. Inspect what happened. Review tool inputs and outputs, changed and untracked files, and any actions on external services. Distinguish a proposed action from one that already completed.
1. Review access before continuing. Check saved approvals, enabled tools, connected accounts, and sandbox exceptions. If an action was driven by untrusted content, don't approve follow-up requests solely because that content asks for them.
1. Recover at the appropriate scope. Use [file and checkpoint recovery](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) for supported workspace changes. Use the external service's recovery controls for deployments or other remote effects.
1. Follow your incident process if information might have been exposed. Contact your organization's security team when required, and revoke or rotate exposed credentials through the affected service. Resetting approval preferences doesn't revoke credentials.

Stopping a request doesn't undo completed commands or network requests. Inspect the result before restarting the task.

## Enterprise policies

Your organization can restrict available harnesses, permission levels, tools, and network access. If a control is locked or required access is denied, contact the administrator rather than trying another harness to avoid the restriction.

Policy behavior differs by harness. For example, a policy that marks a tool ineligible for automatic approval doesn't necessarily require a person to confirm each call in a Copilot session. Check [harness-specific policy behavior](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

Claude and Codex can't enforce Copilot's enterprise-managed controls. They are disabled when those controls apply unless an administrator permits them. An exception doesn't make them enforce the same restrictions. See [Claude and Codex availability](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

Administrators should follow [Manage AI settings in enterprise environments](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) for configuration, deployment, and verification.

## Related resources

* [Understand trust and safety for AI agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md)
* [GitHub Copilot Trust Center](https://resources.github.com/copilot-trust-center/)
