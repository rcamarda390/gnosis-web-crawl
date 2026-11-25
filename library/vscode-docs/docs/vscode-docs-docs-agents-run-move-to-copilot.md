---
title: "Move from the Local to the Copilot harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-2.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness.

The Copilot harness brings the shared coding agent runtime behind Copilot CLI and the Copilot app into VS Code. Your editor workflows benefit from the same ongoing work on model integration, context efficiency, and tool use as those products. You can work alongside your code in the editor or use the Agents window to supervise tasks across projects.

For organizations, the shared runtime provides a common approach to governing agents across supported clients and development environments. Administrators can manage permissions and sandbox restrictions that the legacy Local harness feature(local-harness) cannot enforce, while developers use approved tools and services in their workflows.

> [!IMPORTANT]
> The Local harness feature(local-harness) is deprecated and will be removed by February 2027. Move your workflows to the Copilot harness before then. The temporary vscode.temporaryDefaultToLocalHarness enterprise-managed setting will also be removed.

Use this guide to review the customizations and integrations your work depends on, continue existing conversations where needed, and verify your organization's controls. The goal is a working setup for your daily tasks, not just a different session target.

## Why move to the Copilot harness

An agent's ability to complete a task depends on more than the model you choose. The harness prepares the context the model receives, coordinates tool calls and approvals, and maintains the conversation as the work progresses. Changing the harness can change how the agent carries out your request, even when you use the same model.

With the Copilot harness, you can:

* Run builds, tests, and other agent commands within the file system and network boundaries you configure with [local sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).
* Let [Copilot Fusion](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) choose models and coordinate drafting and review for your task.
* Delegate tasks across projects in the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), then continue the same session in the editor when you want to edit, debug, or test. Both interfaces stay in sync.
* Spend less time approving routine tool calls with [assisted permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). Calls that the risk assessment doesn't approve still come to you for confirmation.
* Delegate work to a [cloud sandbox](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) and close your laptop. Reconnect later to review progress and continue the task.
* Bring context from your team's services into agent tasks through [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors), without configuring MCP servers yourself.
* Plan work on a task board or explore an interactive diagram with your agent through [canvases](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md) feature(canvases).

For organizations, the Copilot harness adds governance that the Local harness feature(local-harness) cannot enforce. Administrators can:

## Why move to the Copilot harness (cont. 1)

* Enforce file system and network restrictions through [managed sandbox policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
* Block operations your organization doesn't permit and control which [approval levels](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) developers can use. The runtime enforces these restrictions, rather than relying on the model to follow instructions.
* Give the team a consistent [starting model and effort level](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), while letting developers choose another available option for a particular task.

Administrators can also distribute approved skills, tools, and hooks through [required plugins and controlled marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) across supported clients, without individual setup.

To put these capabilities and controls into practice, follow the organization rollout steps.
