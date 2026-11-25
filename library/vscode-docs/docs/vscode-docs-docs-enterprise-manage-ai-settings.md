---
title: "Manage AI settings in enterprise environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-2.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments.

As an IT or Copilot admin, choose where to manage AI access, tools, and execution in VS Code, then verify the controls in the clients and environments your developers use.

You can use Copilot enterprise-managed settings, VS Code device policies, and GitHub organization or enterprise settings. These solutions control different layers of the AI experience. Configure an overlapping control in only one system when possible.

## Start with an admin task

* Plan an AI rollout: Choose a management solution and verify the workflow and controls.
* Restrict access: Review approved accounts, harness selection, and GitHub service-side controls.
* Govern tools and customizations: Configure permission levels, MCP server access, or plugins and marketplaces.
* Constrain agent execution: Review sandboxing and network filtering on the execution host.
* Configure models and data handling: Set managed model defaults, review dictation data, or configure managed telemetry.
* Resolve an unexpected restriction or policy result: Follow [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md).

If you're a developer rather than an administrator, start with the [AI troubleshooting guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).

## Choose a management solution

Choose the solution for each control based on its scope. An organization can use all three solutions.

| Control you need | Where to manage it |
|------------------|--------------------|
| Consistent Copilot guardrails across supported clients and keys. | Use enterprise-managed settings with GitHub-supported server, MDM, or file delivery. |
| An editor-specific control on managed VS Code installations. | Use device policies through operating system or device management tools. |
| Copilot access, model availability, or GitHub-hosted organization behavior. | Use GitHub organization and enterprise settings for account-level and service-side controls. |

Some controls are available through more than one solution. Review the order of precedence before you combine them.

## Verify an AI rollout

Follow the [deployment pilot checklist](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) before expanding access. For AI workflows, record the client, signed-in account, harness, and execution host used in each test.

* Confirm the effective policy values and their sources with Developer: Policy Diagnostics. A delivered value does not establish that every harness enforces it in the same way.
* Test an approved workflow and a harmless operation that policy should block in the intended harness. Check actual execution and approval behavior, not only the agent's response.
* For sandbox requirements, inspect the [effective sandbox policy](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) where commands run. Repeat checks on approved remote hosts and containers.
* Give developers a support contact. Use [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md) when delivery, account eligibility, or enforcement differs from expectations.

For an existing Local deployment, follow [Move from the Local to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md) for the compatibility checklist and migration procedure.

## Understand the three management solutions

Before you choose a solution, understand where each one is configured and what it controls.
