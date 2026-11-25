---
title: "Secure development with AI in VS Code: Remote and unattended work"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/security.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Secure development with AI in VS Code: Remote and unattended work."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-5.md
---

# Secure development with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/security.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure development with AI in VS Code: Remote and unattended work.

## Remote and unattended work

Remote execution changes where actions happen. It doesn't remove the need to review access, credentials, and results.

## Remote connections and GitHub environments

[GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) let supported clients connect to sessions on a development machine. Those clients receive trusted-owner access to sessions, tools, and workspace resources, not just one conversation. Only connect from clients and devices you trust, and protect the account used to register the host.

Session actions are mirrored to GitHub for catalog and history storage, and conversation content is not end-to-end encrypted. Review the sharing disclosure and your organization's data-handling requirements before registering a host.

For SSH or dev tunnels, protect the credentials and require tunnel authentication. Don't expose an agent host through anonymous access.

Disconnecting a client doesn't stop host tasks. To stop sharing, select Remote Connections > Off on the host. To halt active work, stop the task in its session. Neither action undoes completed effects. See [disconnect or stop sharing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md).

## Cloud sessions

[Cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) run tools in a managed environment. Check the repository, session permissions, credentials, and data-handling requirements before sending code or task context. Local editor state, extension tools, and uncommitted changes aren't automatically transferred.

Don't assume local sandbox or approval settings configure the cloud service. Review the cloud session's actual controls, changes, and test results. Cloud execution separates work from your local machine, but can still affect services the session can access.

Closing the client or marking a task done isn't a cloud-resource shutdown action. Deleting a task also shouldn't be treated as confirmation that its compute was deleted. Follow [cloud session lifecycle guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md).

## Unattended cloud automations

Before enabling a [cloud automation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) feature(cloud-automations), test its prompt with a manual run. Restrict its allowed tools and event filters, and use Require write access to trigger where appropriate. Local approval and sandbox settings don't configure the cloud service.

Keep secrets out of automation prompts. An Only me definition can be private while its run sessions and logs remain visible to people with repository access. Check [cloud automation security and usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md).

Closing the application doesn't disable triggers. Disable the automation to prevent future runs, and use Stop separately to request cancellation of an active run. Neither action reverses completed changes.
