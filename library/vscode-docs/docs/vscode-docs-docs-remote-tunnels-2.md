---
title: "Developing with Remote Tunnels: Using the VS Code UI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/tunnels.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Developing with Remote Tunnels: Using the VS Code UI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels-3.md
---

# Developing with Remote Tunnels

> Source: https://code.visualstudio.com/docs/remote/tunnels.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Developing with Remote Tunnels: Using the VS Code UI.

## Using the VS Code UI

1. Open VS Code on the remote machine where you'd like to turn on tunnel access.

2. In the VS Code Account menu, select the option to Turn on Remote Tunnel Access, as demonstrated in the image below. You may also open the Command Palette (kbstyle(F1)) in VS Code and run the command Remote Tunnels: Turn on Remote Tunnel Access....

Turn on Remote Tunnel Access via the VS Code Account menu

3. You'll be prompted to log into GitHub. Once you're logged in, a tunnel will start up on your current machine, and you'll be able to connect to this machine remotely.

Prompt that remote tunnel access is enabled

4. In a client of your choice, you may open the vscode.dev link from the notification above and start coding!

>Note: The remote machine will only be reachable through a tunnel while VS Code remains running there. Once you exit VS Code it will no longer be possible to tunnel to it until you start VS Code there again or run the code tunnel CLI command.

## Remote Tunnels extension

The vscode.dev instances you open through the code CLI or VS Code UI come with the Remote - Tunnels extension preinstalled.

If you're already working in VS Code (desktop or web) and would like to connect to a remote tunnel, you can install and use the [Remote - Tunnels](https://marketplace.visualstudio.com/items?itemName=ms-vscode.remote-server) extension directly. Once you install the extension, open the Command Palette (kbstyle(F1)) and run the command Remote Tunnels: Connect to Tunnel. You'll be able to connect to any remote machines with an active tunnel.

You can also view your remote machines in the Remote Explorer, which you may focus on through the command Remote Explorer: Focus on Remote View:

Remote Explorer view with Tunnels

Like the other Remote Development extensions, the name of your remote machine will be listed in the lower left green remote indicator. Clicking on this indicator is another way to explore Remote Tunnels commands, along with options to close your remote connection or install VS Code Desktop.

VS Code remote indicator connected to a remote tunnel

## Open a folder on a Remote Tunnels host in a container

You can use the Remote - Tunnels and [Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) extensions together to open a folder on your remote host inside of a container. You do not even need to have a Docker client installed locally.

To do so:

1. Follow the [installation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) steps for installing Docker on your remote host and VS Code and the Dev Containers extension locally.
1. Follow the Getting Started instructions for the Remote - Tunnels extension to set up a tunnel, connect to it and open a folder there.
1. Use the Dev Containers: Reopen in Container command from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)).

The rest of the [Dev Containers quick start](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) applies as-is. You can learn more about the [Dev Containers extension in its documentation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md). You can also see the [Develop on a remote Docker host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md) article for other options if this model does not meet your needs.
