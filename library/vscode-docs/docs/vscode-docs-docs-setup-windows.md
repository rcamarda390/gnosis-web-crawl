---
title: "Installing Visual Studio Code on Windows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/windows.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Windows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows-2.md
---

# Installing Visual Studio Code on Windows

> Source: https://code.visualstudio.com/docs/setup/windows.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Windows.

Visual Studio Code is available for Windows through a user installer, a system installer, and a ZIP archive. The User setup is the recommended installation for most people because it does not require administrator permissions and supports smoother background updates.

For an organization-managed rollout, follow [Deploy to managed devices](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) to choose the installation scope, configure policies, and validate a pilot.

## Choose User setup or System setup

VS Code provides both Windows user-level and system-level setups.

| Setup type | Use when | Notes |
|------------|----------|-------|
| [User setup](https://go.microsoft.com/fwlink/?LinkID=534107) | Install VS Code for your Windows account. | This setup does not require administrator permissions. It installs under %LOCALAPPDATA%\Programs\Microsoft VS Code and provides the smoothest update experience. Updates are disabled when VS Code runs as Administrator from a User setup installation. |
| [System setup](https://go.microsoft.com/fwlink/?linkid=852157) | Install VS Code for all users on the machine. | This setup requires administrator permissions and installs under Program Files. In-product updates also require elevation. |

See the [Download Visual Studio Code](https://code.visualstudio.com/download) page for the full list of installation options.

## Install with the Windows installer

1. Download the [Visual Studio Code User setup](https://go.microsoft.com/fwlink/?LinkID=534107) for Windows.

1. Run the installer, VSCodeUserSetup-{version}.exe.

    By default, the User setup installs VS Code under C:\Users\{Username}\AppData\Local\Programs\Microsoft VS Code.

> [!TIP]
> Setup adds Visual Studio Code to your %PATH% environment variable. Restart your console after installation, verify the setup by running code --version, and then run code . in a folder to open that folder in VS Code.

## Install with the System setup

1. Download the [Visual Studio Code System setup](https://go.microsoft.com/fwlink/?linkid=852157) for Windows.

1. Run the installer with administrator permissions.

The System setup makes VS Code available to all users on the machine.

## Run unattended setup

VS Code uses [Inno Setup](https://www.jrsoftware.org/isinfo.php) to create its Windows setup package. All [Inno Setup command-line switches](https://www.jrsoftware.org/ishelp/index.php?topic=setupcmdline) are available.

To prevent Setup from launching VS Code after completion, use /mergetasks=!runcode.

To choose how Setup sets up the copilot command in a silent installation, use /copilotcli=install, /copilotcli=onfirstuse, or /copilotcli=none. These values match the options on the GitHub Copilot CLI page. With install, the System setup adds the command without installing Copilot CLI. Without this switch, Setup adds copilot to %PATH% when it also adds VS Code to %PATH%, unless you made a different choice in an earlier installation. Setup doesn't download Copilot CLI unless you use /copilotcli=install.
