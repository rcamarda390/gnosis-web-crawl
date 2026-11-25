---
title: "Visual Studio Code Server"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/vscode-server.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code Server."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-server-2.md
---

# Visual Studio Code Server

> Source: https://code.visualstudio.com/docs/remote/vscode-server.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code Server.

The Visual Studio Code Server is a service you can run on a remote development machine, like your desktop PC or a virtual machine (VM). It allows you to securely connect to that remote machine from anywhere through a local VS Code client, without the requirement of SSH.

## What is the VS Code Server?

In VS Code, we want users to seamlessly leverage the environments that make them the most productive. The [VS Code Remote Development extensions](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) allow you to work in the Windows Subsystem for Linux (WSL), remote machines via SSH, and dev containers directly from VS Code. These extensions install a server on the remote environment, allowing local VS Code to smoothly interact with remote source code and runtimes.

We now provide a standalone "VS Code Server," which is a service built off the same underlying server used by the remote extensions, plus some additional functionality, like an interactive CLI and facilitating secure connections to vscode.dev.

vscode.dev connected to the VS Code Server

## Architecture

We want to provide a unified VS Code experience no matter how you use the editor, whether it's local or remote, in the desktop or in the browser.

Access to the VS Code Server is built in to the existing [code CLI](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

The CLI establishes a tunnel between a VS Code client and your remote machine. Tunneling securely transmits data from one network to another.

The VS Code Server architecture

The VS Code Server experience includes a few components:

* The VS Code Server: Backend server that makes VS Code remote experiences possible.
* [Remote - Tunnels extension](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md): Automatically loaded in your local VS Code client, it facilitates the connection to the remote machine.

## Scenarios

The VS Code Server allows you to use VS Code in new ways, such as:

* Developing on a remote machine where SSH support may be limited, or you need web-based access.
* Developing on a machine that doesn't support the installation of VS Code desktop, such as an iPad / tablet or Chromebook.
* Experiencing the client-side security benefit that all code can be executed in the browser sandbox.

## Getting Started

You can choose from two paths to enable tunneling, which are described in greater details in their respective docs content:

* [Run the tunnel command in the code CLI](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md)
* [Enable tunneling through the VS Code UI](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md)

## Things to try

### Licensing and other commands

Upon first run of the VS Code Server, you'll be prompted with the terms of the license. You can view the license for the VS Code Server [here](https://aka.ms/vscode-server-license).

```bash
* Visual Studio Code Server
*
* By using the software, you agree to
* the Visual Studio Code Server License Terms (https://aka.ms/vscode-server-license) and
* the Microsoft Privacy Statement (https://privacy.microsoft.com/en-US/privacystatement).
```

You can explore the CLI's other commands by running code -h, and specifically the tunneling commands by running code tunnel -help:

Output of tunnel help CLI command

### Extension commands

As with the CLI, the VS Code Remote Tunnels extension has additional commands you can explore by opening the Command Palette (F1) in VS Code and typing Remote Tunnels. You may learn more in the [Remote Tunnels documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md).

## Telemetry

If you want to disable telemetry, you can pass in --disable-telemetry when launching the VS Code Server: code tunnel --disable-telemetry. Alternatively, if you would like to specify an initial telemetry level, such as only collecting errors, you can pass in --telemetry-level followed by the level (for example, error).

If telemetry is not disabled via the CLI, the VS Code Server will begin respecting the client telemetry settings (your telemetry setting in vscode.dev or desktop) upon successful connection.

## Is the VS Code Server designed for multiple users to access the same remote instance?

No, an instance of the server is designed to be accessed by a single user.
