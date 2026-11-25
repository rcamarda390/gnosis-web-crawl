---
title: "Move from the Local to the Copilot harness: Deploy your organization controls"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: Deploy your organization controls."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-6.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: Deploy your organization controls.

## Deploy your organization controls

Keep the existing controls that your organization still needs. Switching harnesses doesn't replace editor-specific device policies.

* Use [Copilot enterprise-managed settings](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) for supported runtime controls across clients. Follow GitHub's [setup guide](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/get-started) and [settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings) for schemas, delivery methods, supported clients, and minimum versions.
* Use [device policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) for editor-specific controls.
* Use GitHub organization and enterprise settings for account access, approved models, and feature availability. Check Editor preview features before piloting connectors or other features that require it.

Review [precedence](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) when controls overlap. Enterprise-managed settings take precedence over a device policy for the same control. Configure an overlapping control in one system where possible, and verify the effective value rather than assuming an existing policy is unchanged.

## Validate each execution environment

Check policy delivery, supported client versions, and enforcement on every approved client and execution host. Shared configuration doesn't guarantee identical coverage in the editor, Agents window, CLI, or other clients.

For remote and container sessions, check the machine or container where commands run, not only the connecting device. Confirm sandbox prerequisites and effective paths there. See [sandbox prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) and [sandboxing in Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).

Don't treat a sandbox device policy for the Local harness feature(local-harness) as a Copilot runtime control. Review [sandbox administration](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) and the [device-policy coverage differences](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Verify the workflow and controls

Before relying on the workflow in the Copilot harness:

1. Start a Copilot session in the intended environment and run the representative task. Check the actual edits, command results, and tests rather than only the agent's summary.
1. Confirm that the expected customizations load and that required tools are available. Exercise a migrated skill, hook, or MCP integration that your workflow depends on.
1. Run Developer: Policy Diagnostics from the Command Palette (kb(workbench.action.showCommands)). Check the effective policy values and their sources with your administrator.
1. In the Copilot session, run /sandbox policy. Check the execution host, sandbox state, file system access, and network restrictions. This report is also available when sandboxing is off.
1. With your administrator, test one approved operation and one harmless operation that policy should block. Use a disposable test path or an administrator-selected test destination. Confirm the restriction takes effect, not only that an approval prompt appears.
1. Repeat the checks on approved remote hosts and containers. If you also use another Copilot client, verify its supported controls separately.

Use the [effective sandbox policy report](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) and [policy diagnostics](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) to investigate unexpected results.
