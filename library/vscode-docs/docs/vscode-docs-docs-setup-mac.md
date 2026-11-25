---
title: "Installing Visual Studio Code on macOS"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/mac.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on macOS."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac-2.md
---

# Installing Visual Studio Code on macOS

> Source: https://code.visualstudio.com/docs/setup/mac.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on macOS.

Visual Studio Code is available for macOS through a downloadable disk image. VS Code supports Intel-based Macs and Macs with Apple silicon.

For an organization-managed rollout, follow [Deploy to managed devices](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) to plan application distribution, configuration profiles, and pilot validation.

## Install VS Code on macOS

1. [Download Visual Studio Code](https://go.microsoft.com/fwlink/?LinkID=534106) for macOS.

1. Open the downloaded .dmg file.

1. Drag Visual Studio Code.app to the Applications folder.

1. Open VS Code from the Applications folder by double-clicking the icon.

1. To keep VS Code in the Dock, Control-click the icon in the Dock, then select Options > Keep in Dock.

> [!NOTE]
> The [Download Visual Studio Code](https://code.visualstudio.com/download) page also lists Universal, Intel chip, and Apple silicon builds.

## Launch VS Code from the command line

To run VS Code from the terminal by typing code, add VS Code to the $PATH environment variable.

## Configure PATH with VS Code

1. Launch VS Code.

1. Open the Command Palette (kbstyle(Cmd+Shift+P)), type shell command, and run Shell Command: Install 'code' and optionally 'copilot' commands in PATH.

Screenshot showing the Shell Command command in the Command Palette on macOS.

1. When prompted to also install GitHub Copilot CLI, select an option:

    * Yes: start installation in the Install GitHub Copilot CLI integrated terminal and continue adding code to PATH.
    * No: add only code to PATH.

    Pressing kbstyle(Escape) dismisses the prompt without installing either command.

1. If you select Yes, follow the installation instructions in the terminal, including any instructions to update your shell profile or PATH. If Copilot CLI is already installed, the existing installation is reused.

    Copilot CLI installation runs separately from adding code to PATH. The success message for code does not confirm that Copilot CLI installation is complete. Check the installation terminal for the result.

1. Restart the terminal for the new $PATH value to take effect.

    Run code . in any folder to start editing files in that folder.

If you install Copilot CLI, run copilot to [start a session from the terminal](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

> [!NOTE]
> In [Insiders](https://code.visualstudio.com/insiders), the command uses code-insiders instead of code. If AI features are hidden or your organization disables Copilot CLI installation, the command keeps its original Shell Command: Install 'code' command in PATH label and does not offer to install Copilot CLI.

> [!NOTE]
> If an old code alias remains in .bash_profile or an equivalent shell profile from an earlier VS Code version, remove it and run the Shell Command installation command again.

## Manually configure PATH

To manually add VS Code to your path, run the command for your shell.

Zsh:

```zsh
cat << EOF >> ~/.zprofile
# Add Visual Studio Code (code)
export PATH="\$PATH:/Applications/Visual Studio Code.app/Contents/Resources/app/bin"
EOF
```

Bash:

```bash
cat << EOF >> ~/.bash_profile
# Add Visual Studio Code (code)
export PATH="\$PATH:/Applications/Visual Studio Code.app/Contents/Resources/app/bin"
EOF
```

> [!NOTE]
> The leading backslash in \$PATH prevents $PATH from expanding during concatenation. Remove the backslash when running the export command directly in a terminal.

Start a new terminal to pick up your changes. Run code . in any folder to start editing files in that folder.

## Updates

VS Code ships weekly [releases](https://code.visualstudio.com/updates) and supports auto-update when a new release is available. When VS Code prompts you for an update, accept the prompt to install the new version.

> [!NOTE]
> [Disable auto-update](https://code.visualstudio.com/docs/supporting/faq.md#how-do-i-opt-out-of-vs-code-auto-updates) if you prefer to update VS Code on your own schedule.

For managed devices, use [enterprise update policies and servicing guidance](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md). If the installed version or policy differs from your deployment, follow [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md).
