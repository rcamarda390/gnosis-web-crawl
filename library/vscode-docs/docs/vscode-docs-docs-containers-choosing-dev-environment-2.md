---
title: "Your development environment: Remote machine"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/choosing-dev-environment.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Your development environment: Remote machine."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-choosing-dev-environment.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-choosing-dev-environment-3.md
---

# Your development environment

> Source: https://code.visualstudio.com/docs/containers/choosing-dev-environment.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Your development environment: Remote machine.

## Remote machine

The recommended way to enable container development with a remote machine is to do [a full Docker installation](https://docs.docker.com/install/) on the machine, including Docker daemon.

>Note: Docker Desktop product is supported only on physical Windows and macOS machines, not virtual machines. If you want to use a virtual machine as a remote development environment, we recommend using a Linux VM with [Docker Engine](https://docs.docker.com/engine/).

After Docker is installed and working on the remote machine, you can use VS Code's [Remote - SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh) extension from the [Remote Development](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.vscode-remote-extensionpack) extension pack to connect to your remote machine and work there.

1. Open VS Code Command Palette (kb(workbench.action.showCommands)) and run command Remote-SSH: Add new SSH host.... Follow the prompts to set up a connection to the target host.

1. Run command Remote-SSH: Connect to host... and connect to the host.

1. A new VS Code window opens, running in the context of the target machine. If you're using password authentication, the password will be prompted here. We strongly recommend that you set up [SSH key authentication](https://www.ssh.com/ssh/public-key-authentication), for ease of use.

1. In the Extensions view, install the Container Tools extension (on the remote host) (a reload may be required after this step):

Screenshot - Installing the Container Tools extension

>Note: If you are using the Container Tools extension to build container images and have source code, the approach above probably means you have your source enlistment on the remote host, rather than on your developer workstation. If you are just using the Container Tools extension for the Container Explorer features, then you can disregard this.

## Local Linux VM

To use a Linux virtual machine running on your developer workstation, you should [install Docker](https://docs.docker.com/install/) on the VM in the same way as you would install it on a remote machine, and use the [VS Code Remote-SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh) extension to connect to the VM.

Alternatively, you can install just the Docker CLI inside your development environment and point the CLI to the Docker host (engine) running on the developer workstation using the [Docker context mechanism](https://docs.docker.com/engine/context/working-with-contexts/). The main concern with this approach is to ensure network connectivity from the VM to the Docker engine on the host, and to do so in a secure way. One option is to use [SSH tunneling](https://code.visualstudio.com/docs/containers/ssh.md) or [Remote - Tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) to the developer workstation. Another option is to [have the Docker engine listen on an HTTPS port](https://docs.docker.com/engine/security/https/). You need to be proficient with SSH and public-key infrastructure (PKI) to use the host Docker engine from the Docker CLI running inside the VM. For most users, we recommend full Docker installation inside the virtual machine.
