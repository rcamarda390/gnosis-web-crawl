---
title: "Remote Development FAQ: Can VS Code Server be installed or used on its own?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development FAQ: Can VS Code Server be installed or used on its own?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq-3.md
---

# Remote Development FAQ

> Source: https://code.visualstudio.com/docs/remote/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development FAQ: Can VS Code Server be installed or used on its own?.

## Can VS Code Server be installed or used on its own?

No. The VS Code Server is a component of the Remote Development extensions and is managed by a VS Code client. It is installed and updated automatically by VS Code when it connects to an endpoint and if installed separately could become quickly out of date. It is not intended or licensed for use by other clients.

## What are the connectivity requirements for VS Code Server?

Installation of VS Code Server requires that your local machine have outbound HTTPS (port 443) connectivity to:

- update.code.visualstudio.com
- vscode.download.prss.microsoft.com

By default, the Remote - SSH will attempt to download on the remote host, and fail back to downloading VS Code Server locally and transferring it remotely once a connection is established. You can change this behavior with the setting(remote.SSH.localServerDownload) setting to always download locally and then transfer it, or to never download locally.

The Dev Containers extension always downloads locally and transfers into the container.

You can install extensions manually without an internet connection using the Extensions: Install from VSIX... command, but if you use the extension panel or devcontainer.json to install extensions, your local machine and VS Code Server will need outbound HTTPS (port 443) access to:

- marketplace.visualstudio.com
- *.gallerycdn.vsassets.io (Azure CDN)

Finally, some extensions (like C#) download secondary dependencies from download.microsoft.com or download.visualstudio.microsoft.com. Others (like [Visual Studio Live Share](https://learn.microsoft.com/visualstudio/liveshare/reference/connectivity#requirements-for-connection-modes)) may have additional connectivity requirements. Consult the extension's documentation for details if you run into trouble.

All other communication between the server and the VS Code client is accomplished through the following transport channels depending on the extension:

* SSH: An authenticated, secure SSH tunnel.
* Containers: Docker's configured communication channel (via docker exec).
* WSL: A random local port.

You can find a list of locations VS Code itself needs access to in the [network connections article](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md).

## Why can't I see my local containers in the Container Tools extension when using the Remote - extensions?

By default, the Container Tools extension will run remotely. While this is a sensible default in some cases, it means the extension may not show local containers when VS Code is connected to a remote SSH host, container, or WSL.

You can use one of the following solutions to resolve this problem:

* Open a new local window (File > New Window) and use it to work with local containers.

* Install the [Dev Containers](https://aka.ms/vscode-remote/download/containers) extension and use the [Remote Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) in situations when you need to see your local containers.

* WSL only:  Use the [Docker Technical Preview for WSL 2](https://docs.docker.com/docker-for-windows/wsl-tech-preview/) or [configure Docker Desktop for use in WSL 1](https://nickjanetakis.com/blog/setting-up-docker-for-windows-and-wsl-to-work-flawlessly).

* Dev Containers only: Forward the [Docker socket and install the Docker CLI](https://github.com/devcontainers/templates/tree/main/src/docker-outside-of-docker) (only) in the container.

* Use the [extensionKind property](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) to force the extension to be ui. However, this will prevent some commands from working.
