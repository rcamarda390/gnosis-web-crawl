---
title: "Installing Visual Studio Code on Linux: Updates"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Linux: Updates."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-4.md
---

# Installing Visual Studio Code on Linux

> Source: https://code.visualstudio.com/docs/setup/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Linux: Updates.

## Updates

VS Code ships weekly [releases](https://code.visualstudio.com/updates). If the VS Code repository is installed correctly, the system package manager handles auto-update the same way it handles other packages on the system.

> [!NOTE]
> Updates are automatic and run in the background for the Snap package.

For managed devices, configure package-manager servicing separately from [application and extension update policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md). If an unexpected update or policy result affects your deployment, use [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md).

## Configure VS Code as the default text editor

### xdg-open

Set VS Code as the default text editor for text files, text/plain, used by xdg-open:

```bash
xdg-mime default code.desktop text/plain
```

### Debian alternatives system

Debian-based distributions support setting a default editor through the [Debian alternatives system](https://wiki.debian.org/DebianAlternatives), without concern for the MIME type. Set VS Code as the default editor with this command:

```bash
sudo update-alternatives --set editor /usr/bin/code
```

If VS Code was installed with the Snap package, use this command instead:

```bash
sudo update-alternatives --set editor /snap/bin/code
```

If VS Code doesn't show up as an alternative to the default editor, register it:

```bash
sudo update-alternatives --install /usr/bin/editor editor $(which code) 10
```

## Use the custom title bar

The custom title bar provides theming support and better accessibility through keyboard navigation and screen readers. These benefits might not always translate as well to Linux because desktop environments and window managers vary. For this reason, the custom title bar isn't enabled by default on Linux.

For accessibility improvements while using a screen reader, enable the custom title bar when running in accessibility mode.

Configure the title bar with the Window: Title Bar Style (setting(window.titleBarStyle)) setting:

* custom: Use the custom title bar.
* native: Use the operating system title bar.

## Develop on Linux with WSL

Another option for Linux development with VS Code is to use a Windows machine with the [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/install) (WSL).

With WSL, install and run Linux distributions on Windows to develop and test source code on Linux while working locally on a Windows machine. WSL supports Linux distributions such as Ubuntu, Debian, SUSE, and Alpine from the Microsoft Store.

When paired with the [WSL extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl), VS Code provides editing and debugging support while running in the context of a Linux distro on WSL.

See the [Developing in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md) documentation to learn more, or try the [Working in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial.md) introductory tutorial.

## After installation

After you install VS Code, finish setup for your development workflow:

* [Install additional components](by-subject/vscode-docs/docs/vscode-docs-docs-setup-additional-components.md), including Git, Node.js, TypeScript, language runtimes, and command-line tools.
* [Install extensions from the Visual Studio Marketplace](https://marketplace.visualstudio.com/VSCode) to add themes, formatters, debuggers, and language support.
* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) to use AI features in VS Code.
* [Start the VS Code tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md) for a hands-on tour of the user interface and key features.
