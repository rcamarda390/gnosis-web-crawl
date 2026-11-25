---
title: "Developing with Remote Tunnels: What is the relationship between the Remote Tunnels, VS Code Server, and Remote Developm"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/tunnels.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Developing with Remote Tunnels: What is the relationship between the Remote Tunnels, VS Code Server, and Remote Developm."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels-4.md
---

# Developing with Remote Tunnels

> Source: https://code.visualstudio.com/docs/remote/tunnels.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Developing with Remote Tunnels: What is the relationship between the Remote Tunnels, VS Code Server, and Remote Developm.

## What is the relationship between the Remote Tunnels, VS Code Server, and Remote Development?

Visual Studio Code [Remote Development](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) allows you to use a container, remote machine, or the Windows Subsystem for Linux (WSL) as a full-featured development environment.

Remote Development lets your local VS Code installation transparently interact with source code and runtime environments on other machines (whether virtual or physical) by moving the execution of certain commands to a "remote server", the VS Code Server. The VS Code Server is quickly installed by VS Code when you connect to a remote endpoint and can host extensions that interact directly with the remote workspace, machine, and file system.

We've released this VS Code Server backend component as a service you can run yourself (which you may read more about in [its documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-server.md)), rather than it only being solely installed and managed by the Remote Development extensions.

Accessing the VS Code Server involves a few components:

* The VS Code Server: Backend server that makes VS Code remote experiences possible.
* Remote - Tunnels extension: Extension that facilitates the connection to the remote machine, where you have an instance of the server running.

## As an extension author, what do I need to do?

The VS Code extension API abstracts away local/remote details so most extensions will work without modification. However, given extensions can use any node module or runtime they want, there are situations where adjustments may need to be made. We recommend you test your extension to be sure that no updates are required. See [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

## Can multiple users or clients access the same remote instance simultaneously?

No, an instance of the server is designed to be accessed by one user or client at a time.

## How do I remove a tunnel or machine?

If you'd like to stop a tunnel you're running via the CLI, you may use kbstyle(Ctrl + C) to end the active tunnel. If you've enabled tunneling through the VS Code UI, you can run the command Remote Tunnels: Turn off Remote Tunnel Access... in VS Code.

You can remove a machine's association with tunneling by running code tunnel unregister on that machine. You can also open any VS Code client, select the Remote Explorer view, right-click on the machine you'd like to remove, and select unregister.

## How are tunnels secured?

Both hosting and connecting to a tunnel requires authentication with the same Github or Microsoft account on each end. In both cases, VS Code will make outbound connections to a service hosted in Azure; no firewall changes are generally necessary, and VS Code doesn't set up any network listeners.

Once you connect from a remote VS Code instance, an SSH connection is created over the tunnel in order to provide end-to-end encryption. The current preferred cipher for this encryption is AES 256 in CTR mode, and the code that implements this is [open source](https://github.com/microsoft/dev-tunnels).

You can learn more about the security of the underlying dev tunnels service in its [documentation](https://learn.microsoft.com/azure/developer/dev-tunnels/security).

## Are there usage limits for the tunneling service?

To avoid abuse of the underlying tunneling service, there are usage limits in place for resources like number of tunnels and bandwidth. We anticipate most users to never reach these limits.

For instance, right now you can have 10 tunnels registered for your account. If you'd like to create a new tunnel and already have 10 others registered, the CLI will pick a random unused tunnel and delete it. Please note this limit is subject to change.
