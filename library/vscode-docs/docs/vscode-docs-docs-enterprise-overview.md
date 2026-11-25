---
title: "VS Code for enterprise"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code for enterprise."
relates_to:
---

# VS Code for enterprise

> Source: https://code.visualstudio.com/docs/enterprise/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code for enterprise.

As an IT admin, deploy Visual Studio Code, configure your organization's controls, and verify that developers can complete approved work. Start with the task you need to accomplish, then follow the deployment and troubleshooting guides for the full workflow.

## Start with an admin task

* Deploy to managed devices: [Choose an installation method, configure controls, and validate a pilot](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) before expanding your rollout.
* Govern AI use: [Choose where to manage AI access, tools, and execution](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) based on the clients and accounts your organization uses.
* Manage extensions: [Approve extensions and configure distribution](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md), including a private marketplace or Windows extension preinstallation.
* Control updates: [Plan application and extension servicing](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md) and verify which update mechanism manages each installation.
* Manage telemetry: [Configure product telemetry and feedback](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-telemetry.md), and review agent monitoring separately.
* Configure network access: [Review service, proxy, and certificate requirements](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md) with your network team.
* Resolve a managed-device issue: [Check policy delivery, precedence, and enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md) and collect evidence for the responsible administrator.

## Choose the right management scope

Use [device policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) for supported editor settings on managed Windows, macOS, and Linux installations. These policies override the corresponding user and workspace settings.

AI controls can also come from Copilot enterprise-managed settings or GitHub organization and enterprise settings. These systems have different scopes and precedence. Follow [Choose a management solution](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) rather than assuming a device policy covers every client or agent session.

## Verify before expanding a rollout

Use a pilot group that represents your developers' devices, accounts, projects, and execution environments. Confirm both the effective configuration and its behavior: an approved workflow should succeed, and a harmless operation that policy prohibits should be blocked.

Follow the [deployment validation checklist](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) for the editor and [AI rollout checks](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) for agent sessions. Give developers a support contact and a process for requesting access to restricted capabilities.

## Help developers on managed devices

If you're a developer using a managed device, start with the [AI troubleshooting guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md). Contact your administrator about organization-managed restrictions rather than trying to override them in user or workspace settings.

## Related resources

* [System requirements and supported environments](https://code.visualstudio.com/docs/supporting/requirements.md)
* [Enterprise policy reference](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md)
