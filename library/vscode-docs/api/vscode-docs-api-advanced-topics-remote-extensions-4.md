---
title: "Supporting Remote Development and GitHub Codespaces: Debugging using SSH"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Debugging using SSH."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-5.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Debugging using SSH.

## Debugging using SSH

Follow steps:

1. After [installing and configuring the Remote - SSH extension](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md), select Remote-SSH: Connect to Host... from the Command Palette (kbstyle(F1)) in VS Code to connect to a host.

2. Once connected, either use File > Open... / Open Folder... to select the remote folder with your extension source code in it or select Git: Clone from the Command Palette (kbstyle(F1)) to clone it and open it on the remote host.

3. Install any required dependencies that might be missing (for example using yarn install or apt-get) in a new VS Code terminal window (kb(workbench.action.terminal.new)).

4. Finally, press kb(workbench.action.debug.start) or use the Run and Debug view to launch the extension inside on the remote host and attach the debugger.

    > Note: You will not be able to open the extension source code folder in the window that appears, but you can open a sub-folder or somewhere else on the SSH host.

The extension development host window that appears will include your extension running on the SSH host with the debugger attached to it.

## Debugging using WSL

Follow these steps:

1. After [installing and configuring the WSL extension](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md), select WSL: New Window from the Command Palette (kbstyle(F1)) in VS Code.

2. In the new window that appears, either use File > Open... / Open Folder... to select the remote folder with your extension source code in it or select Git: Clone from the Command Palette (kbstyle(F1)) to clone it and open it in WSL.

    > Tip: You can select the /mnt/c folder to access any cloned source code you have on the Windows side.

3. Install any required dependencies that might be missing (for example using apt-get) in a new VS Code terminal window (kb(workbench.action.terminal.new)). You will at least want to run yarn install or npm install to ensure Linux versions of native Node.js dependencies are available.

4. Finally, press kb(workbench.action.debug.start) or use the Run and Debug view to launch the extension and attach the debugger as you would locally.

    > Note: You will not be able to open the extension source code folder in the window that appears, but you can open a sub-folder or somewhere else in WSL.

The extension development host window that appears will include your extension running in WSL with the debugger attached to it.

## Installing a development version of your extension

Anytime VS Code automatically installs an extension on an SSH host, inside a container or WSL, or through GitHub Codespaces, the Marketplace version is used (and not the version already installed on your local machine).

While this makes sense in most situations, you may want to use (or share) an unpublished version of your extension for testing without having to set up a debugging environment. To install an unpublished version of your extension, you can package the extension as a VSIX and manually install it into a VS Code window that is already connected to a running remote environment.

Follow these steps:

1. If this is a published extension, you may want to add "extensions.autoUpdate": false to settings.json to prevent it from auto-updating to the latest Marketplace version.
2. Next, use vsce package to package your extension as a VSIX.
3. Connect to a [codespace](https://docs.github.com/github/developing-online-with-codespaces), [Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md), [SSH host](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md), or [WSL environment](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md).
4. Use the Install from VSIX... command available in the Extensions view More Actions (...) menu to install the extension in this specific window (not a local one).
5. Reload when prompted.

> Tip: Once installed, you can use the Developer: Show Running Extensions command to see whether VS Code is running the extension locally or remotely.
