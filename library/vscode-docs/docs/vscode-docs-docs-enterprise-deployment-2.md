---
title: "Deploy VS Code to managed devices: Configure required controls"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/deployment.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Deploy VS Code to managed devices: Configure required controls."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md
---

# Deploy VS Code to managed devices

> Source: https://code.visualstudio.com/docs/enterprise/deployment.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy VS Code to managed devices: Configure required controls.

## Configure required controls

Choose controls based on organizational requirements rather than deploying every policy in a sample file.

* Editor settings: Follow the deployment steps for [Windows Group Policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md), [macOS configuration profiles](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md), or a [Linux policy file](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).
* AI access and execution: [Choose a management solution](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) for each control. Check supported clients, harnesses, minimum versions, and precedence.
* Telemetry: Configure [product telemetry and feedback](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-telemetry.md). Review independent extension telemetry and agent monitoring separately.
* Servicing: Decide who manages [application and extension updates](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md). The application's update policy does not control package managers or an external installer.

Keep the configuration and the intended outcome for each control together. For example, distinguish setting a starting model from restricting which models developers can select.

## Validate a pilot

Use a test group that covers the installation methods and development environments in the rollout.

1. Install the approved package and deploy the selected controls through your management tools. Wait for the target devices to receive the configuration.

1. Launch VS Code as the intended developer, not only as the account that installed it. Confirm the [installed version](https://code.visualstudio.com/docs/supporting/faq.md#how-do-i-find-my-current-vs-code-version).

1. Run Developer: Policy Diagnostics from the Command Palette (kb(workbench.action.showCommands)). Compare effective values and sources with the intended configuration. See [Verify policy enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

1. Confirm the expected extensions and versions with code --list-extensions --show-versions under the developer account. Check the Extensions view for enablement and policy restrictions, then exercise the extensions your test project needs.

1. Complete the representative development tasks. For each important restriction, also test a harmless operation that the policy should block. A value in diagnostics alone does not prove that the restriction applies to that workflow.

1. For AI sessions, follow [Verify an AI rollout](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) on each approved client and execution host.

1. Verify that the chosen update mechanism behaves as intended. Check application, package-manager, and extension servicing separately.

If the pilot fails, pause the rollout and use [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md). Do not remove controls or bypass certificate checks as a general way to make the pilot pass.

## Expand and maintain the deployment

After the pilot passes, expand deployment through your management tools. Keep the approved package, configuration, validation results, and responsible teams recorded in your deployment process.

* Tell developers which capabilities are available, how to request an exception, and where to report a problem.
* Schedule [application and extension servicing](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md), including security updates when the application's updater is off.
* Repeat relevant pilot checks when a client version, extension, policy, or AI harness changes.
* Define a recovery process with the deployment team. Before using an earlier build, check that it supports the controls your organization requires.

## Related resources

* [Troubleshoot managed deployments](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md)
* [Roll out the Copilot harness in your organization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md)
