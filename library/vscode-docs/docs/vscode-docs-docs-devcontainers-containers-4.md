---
title: "Developing inside a Container: Open a WSL 2 folder in a container on Windows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/containers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing inside a Container: Open a WSL 2 folder in a container on Windows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-5.md
---

# Developing inside a Container

> Source: https://code.visualstudio.com/docs/devcontainers/containers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing inside a Container: Open a WSL 2 folder in a container on Windows.

## Open a WSL 2 folder in a container on Windows

If you are using [Windows Subsystem for Linux v2 (WSL 2)](https://learn.microsoft.com/windows/wsl/wsl2-about) and have enabled [Docker Desktop's WSL 2 back-end](https://aka.ms/vscode-remote/containers/docker-wsl2), you can work with source code stored inside WSL!

Once the WSL 2 engine is enabled, you can either:

* Use the Dev Containers: Reopen in Container command from a folder already opened using the [WSL](https://aka.ms/vscode-remote/download/wsl) extension.
* Select Dev Containers: Open Folder in Container... from the Command Palette (kbstyle(F1)) and choose a WSL folder using the local \\wsl$ share (from the Windows side).

The rest of the quick start applies as-is! You can learn more about the [WSL extension in its documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md).

## Open a folder on a remote SSH host in a container

If you are using a Linux or macOS SSH host, you can use the [Remote - SSH](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md) and Dev Containers extensions together. You do not even need to have a Docker client installed locally.

To do so:

1. Follow the [installation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md) and SSH [host setup](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md) steps for the Remote - SSH extension.
1. Optional: Set up SSH [key based authentication](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) to the server so you do not need to enter your password multiple times.
1. Install Docker on your SSH host. You do not need to install Docker locally.
1. Follow the [quick start](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md) for the Remote - SSH extension to connect to a host and open a folder there.
1. Use the Dev Containers: Reopen in Container command from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)).

The rest of the Dev Containers quick start applies as-is. You can learn more about the [Remote - SSH extension in its documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md). You can also see the [Develop on a remote Docker host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md) article for other options if this model does not meet your needs.

## Open a folder on a remote Tunnel host in a container

You can use the [Remote - Tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) and Dev Containers extensions together to open a folder on your remote host inside of a container. You do not even need to have a Docker client installed locally. This is similar to the SSH host scenario above, but uses Remote - Tunnels instead.

To do so:

1. Follow the [Getting Started](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) instructions for the Remote - Tunnels extension.
1. Install Docker on your tunnel host. You do not need to install Docker locally.
1. Follow the [steps](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) for the Remote - Tunnels extension to connect to a tunnel host and open a folder there.
1. Use the Dev Containers: Reopen in Container command from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)).

The rest of the Dev Containers quick start applies as-is. You can learn more about the [Remote - Tunnels extension in its documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md). You can also see the [Develop on a remote Docker host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md) article for other options if this model does not meet your needs.
