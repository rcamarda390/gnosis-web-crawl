---
title: "Installing Visual Studio Code on Windows: Set up the copilot command"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/windows.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Windows: Set up the copilot command."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows-3.md
---

# Installing Visual Studio Code on Windows

> Source: https://code.visualstudio.com/docs/setup/windows.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Windows: Set up the copilot command.

## Set up the copilot command

Setup can add the copilot command to your %PATH% environment variable, so you can run [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli) from any terminal. Copilot CLI is a separate GitHub product with its own license terms, and it requires a GitHub Copilot subscription.

When Copilot CLI isn't installed, the User setup shows the GitHub Copilot CLI page with these options:

* Install GitHub Copilot CLI now: Setup adds copilot to %PATH%. After it installs VS Code, it downloads Copilot CLI from GitHub and installs it.
* Install GitHub Copilot CLI when I first run copilot: Setup adds copilot to %PATH%. Nothing is downloaded until you run copilot and confirm the installation.
* Don't add the copilot command: Setup doesn't add copilot to %PATH%. You can still run copilot in the VS Code integrated terminal.

The System setup offers only to add the command for all users or not. In that case, copilot asks each user before it downloads Copilot CLI the first time they run it. When the User setup can't reach GitHub, it also offers only to add the command or not.

Setup skips the page when Copilot CLI is already installed, when you run the User setup as an administrator, or when an administrator [disables the copilot command with a policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

Updates keep your choice and never download Copilot CLI. To change your choice, run setup again. Copilot CLI updates itself, and uninstalling VS Code doesn't remove Copilot CLI or its data.

> [!TIP]
> Open a new terminal after setup to use the copilot command.

## Install from a ZIP archive

1. Download the [Visual Studio Code ZIP archive](https://code.visualstudio.com/download) for Windows.

1. Extract the ZIP archive and run VS Code from the extracted folder.

> [!NOTE]
> When VS Code is installed from a ZIP archive, update it manually for each [release](https://code.visualstudio.com/updates).

## Updates

VS Code ships weekly [releases](https://code.visualstudio.com/updates) and supports auto-update when a new release is available. When VS Code prompts you for an update, accept the prompt to install the new version.

> [!NOTE]
> [Disable auto-update](https://code.visualstudio.com/docs/supporting/faq.md#how-do-i-opt-out-of-vs-code-auto-updates) if you prefer to update VS Code on your own schedule.

For managed devices, use [enterprise update policies and servicing guidance](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md). If the installed version or policy differs from your deployment, follow [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md).

## Develop on Windows

Windows works well as a cross-platform development environment. This section covers the [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/install) (WSL) and Windows Terminal.

> [!NOTE]
> Keep Windows up to date. Check Settings > Windows Update for available updates.

### Windows Subsystem for Linux

With WSL, install and run Linux distributions on Windows to develop and test source code on Linux while working locally on your Windows machine.

When paired with the [WSL extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl), VS Code provides editing and debugging support while running in the context of WSL.

See the [Developing in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md) documentation to learn more, or try the [Working in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial.md) introductory tutorial.

### Windows Terminal

[Windows Terminal](https://apps.microsoft.com/detail/9n0dx20hk701), available from the Microsoft Store, is a terminal application for command-line tools and shells like Command Prompt, PowerShell, and WSL. Its main features include multiple tabs, panes, Unicode and UTF-8 character support, a GPU-accelerated text rendering engine, custom themes, styles, and configurations.
