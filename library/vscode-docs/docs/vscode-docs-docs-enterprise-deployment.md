---
title: "Deploy VS Code to managed devices"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/deployment.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Deploy VS Code to managed devices."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment-2.md
---

# Deploy VS Code to managed devices

> Source: https://code.visualstudio.com/docs/enterprise/deployment.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy VS Code to managed devices.

As an IT admin, use this guide to choose an installation method, prepare required services and controls, and validate a pilot before deploying Visual Studio Code broadly. Use your organization's software distribution and device management tools to carry out the rollout.

## Define the rollout scope

Before choosing a package or policy:

* Check the [system requirements and supported deployment environments](https://code.visualstudio.com/docs/supporting/requirements.md), especially when planning virtual desktop or shared-machine deployments.
* Identify the operating systems, processor architectures, installation accounts, and developer accounts in the rollout.
* Choose a representative project and the development tasks that must work, such as installing an approved extension, building, debugging, or using an approved agent.
* Identify who owns software deployment, device policies, GitHub administration, and network access. Give pilot participants a support contact.

For AI work, include the clients and execution hosts your developers use. A policy on the connecting device does not establish runtime enforcement on a remote host or in a container.

## Choose an installation method

Use the platform guide for package acquisition and installation steps:

| Platform | Deployment decision |
|----------|---------------------|
| [Windows](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md) | Choose User setup for an individual account or System setup for a machine-wide installation. System setup requires administrator permissions. For automation, review [unattended setup](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md). |
| [macOS](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md) | Choose a build for the target architecture and plan how your software distribution tool installs the application bundle. |
| [Linux](by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md) | Choose the package for the distribution. Decide whether to use the Microsoft package repository, Snap, or a package distributed through your own deployment process. Repository configuration and signing keys are part of installation. |

If you need a specific approved build, use the [version-specific downloads](https://code.visualstudio.com/docs/supporting/faq.md#previous-release-versions). Record the version and installation type so the deployment team can reproduce the pilot.

A machine-wide installation does not replace extension configuration, device policies, or account-level AI controls.

## Prepare network access and extensions

Confirm that the installation and the intended developer account can reach the services needed for approved work:

* Coordinate [network access, proxy, and certificate requirements](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md) with your network team. Check installation and update services as well as the services developers use.
* Choose how developers obtain extensions. Use the public Marketplace or review the eligibility and deployment requirements for a [private marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md).
* Configure [allowed extensions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md) if your organization restricts installation or enablement.
* For a Windows image with preinstalled extension packages, follow [Preinstall extensions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md) and test first launch with a new user account.

An installed extension can still be disabled by policy or require additional tools. Include extension functionality in the pilot, not only installation.
