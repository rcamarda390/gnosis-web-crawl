---
title: "Remote Development using SSH"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development using SSH."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-2.md
---

# Remote Development using SSH

> Source: https://code.visualstudio.com/docs/remote/ssh.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development using SSH.

The Visual Studio Code Remote - SSH extension allows you to open a remote folder on any remote machine, virtual machine, or container with a running SSH server and take full advantage of VS Code's feature set. Once connected to a server, you can interact with files and folders anywhere on the remote filesystem.

No source code needs to be on your local machine to gain these benefits since the extension runs commands and other extensions directly on the remote machine.  The extension will install VS Code Server on the remote OS; the server is independent of any existing VS Code installation on the remote OS.

SSH Architecture

This lets VS Code provide a local-quality development experience - including full IntelliSense (completions), code navigation, and debugging - regardless of where your code is hosted.

## Getting started

Note: After reviewing this topic, you can get started with the introductory [SSH tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial.md).

## System requirements

Local:  A supported [OpenSSH compatible SSH client](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) must also be installed.

Remote SSH host: A running [SSH server](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) on:

- x86_64 Debian 8+, Ubuntu 16.04+, CentOS / RHEL 7+.
- ARMv7l (AArch32) Raspberry Pi OS (previously called Raspbian) Stretch/9+ (32-bit).
- ARMv8l (AArch64) Ubuntu 18.04+ (64-bit).
- Windows 10 / Server 2016/2019 (1803+) using the [official OpenSSH Server](https://learn.microsoft.com/windows-server/administration/openssh/openssh_install_firstuse).
- macOS 10.14+ (Mojave) SSH hosts with [Remote Login enabled](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac).
- 1 GB RAM is required for remote hosts, but at least 2 GB RAM and a 2-core CPU is recommended.

Other glibc based Linux distributions for x86_64, ARMv7l (AArch32), and ARMv8l (AArch64) should work if they have the needed prerequisites. See the [Remote Development with Linux](by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md) article for information prerequisites and tips for getting community supported distributions up and running.

While ARMv7l (AArch32) and ARMv8l (AArch64) support is available, some extensions installed on these devices may not work due to the use of x86 native code in the extension.

## Installation

To get started, you need to:

1. Install an [OpenSSH compatible SSH client](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) if one is not already present.

2. Install [Visual Studio Code](https://code.visualstudio.com/) or [Visual Studio Code Insiders](https://code.visualstudio.com/insiders/).

3. Install the [Remote-SSH extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh). If you plan to work with other remote extensions in VS Code, you may choose to install the [Remote Development extension pack](https://aka.ms/vscode-remote/download/extension).

## SSH host setup

1. If you do not have an SSH host set up, follow the directions for [Linux](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md), [Windows 10 / Server (1803+)](https://learn.microsoft.com/windows-server/administration/openssh/openssh_install_firstuse), or [macOS](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac) SSH host or create a [VM on Azure](https://learn.microsoft.com/azure/virtual-machines/linux/quick-create-portal).

2. Optional: If your Linux or macOS SSH host will be accessed by multiple users at the same time, consider enabling Remote.SSH: Remote Server Listen On Socket in VS Code [User settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) for improved security.

    In the Settings editor:

Listen on socket VS Code setting

    See the [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) article for details.

3. Optional: While password-based authentication is supported, we recommend setting up key based authentication for your host. See the [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) article for details.
