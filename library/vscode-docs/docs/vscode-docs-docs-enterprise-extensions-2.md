---
title: "Manage extensions in enterprise environments: Preinstall extensions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage extensions in enterprise environments: Preinstall extensions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions-3.md
---

# Manage extensions in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage extensions in enterprise environments: Preinstall extensions.

## Preinstall extensions

On Windows, you can prepare a VS Code installation with extension packages that install in the background when a user first launches the application (*bootstrap*). Use this when preparing a machine image, virtual machine, or cloud workstation.

Follow these steps to bootstrap extensions:

1. Create a folder bootstrap\extensions in the VS Code installation directory.

1. Download the [VSIX files](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) for the extensions that you want to preinstall and place them in the bootstrap\extensions folder.

1. When a user launches VS Code for the first time, all extensions in the bootstrap\extensions folder are installed silently in the background.

Users can still uninstall extensions that were preinstalled. Restarting VS Code after uninstalling an extension will not reinstall the extension.

Before distributing the image, test it with an account that has not previously launched that installation. After the background installation completes, confirm the expected extensions in the Extensions view. Run code --list-extensions --show-versions under that account to compare installed IDs and versions with your approved list. Installation alone does not confirm that an extension is enabled or permitted by policy.

For other installation workflows, see [command-line extension management](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md). Bootstrap does not control ongoing extension servicing; review [extension auto-update](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) separately.

## Host a private extension marketplace

Use a private marketplace to host and distribute extensions within your organization. It integrates with the VS Code extensions experience, giving users discovery and automatic updates of private extensions.

Before planning a deployment, confirm these client requirements:

* VS Code desktop version 1.99 or later on Windows, macOS, or Linux.
* A signed-in account with an active GitHub Enterprise, GitHub Copilot Enterprise, or GitHub Copilot Business subscription.
* VS Code Server and VS Code for the Web are not supported.

Key features of the private marketplace:

* Self-hosting: Host internal extensions on your own infrastructure, such as Azure or Kubernetes.
* Upstreaming: Automatically include public extensions from the [Visual Studio Marketplace](https://marketplace.visualstudio.com), even in environments with restricted internet connectivity. Allow or deny select extensions by setting up an allow list.
* Rehosting: Download and host public extensions on your own infrastructure, including in air-gapped environments.
* Simple deployment: Deploy as a stateless Docker container, no external database required.
* Flexible storage: Publish and manage extensions using any file system or Azure Artifacts.
* Centralized rollout: Configure clients through [device policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) on Windows, macOS, and Linux.
* Integrated installation and updates: Search for and install extensions directly from VS Code, with automatic updates for new versions.
* Cross-platform support: Compatible with VS Code desktop on Windows, macOS, and Linux.

Rehosting extension files does not remove the subscription and sign-in requirements. Review the deployment guide's [recommended setups](https://aka.ms/private-marketplace/readme#recommended-setup) and [client connection requirements](https://aka.ms/private-marketplace/readme#5-connect-vs-code-to-the-private-marketplace) before planning a restricted-network deployment.

## Host a private extension marketplace (cont. 1)

Get started with the [deployment and feature guide](https://aka.ms/private-marketplace/readme), which includes deployment instructions, scripts, and development environment configuration. For questions or assistance, contact [private marketplace support](https://aka.ms/vspm/support).
