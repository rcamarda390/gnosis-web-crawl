---
title: "Remote development over SSH"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote development over SSH."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial-2.md
---

# Remote development over SSH

> Source: https://code.visualstudio.com/docs/remote/ssh-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote development over SSH.

This tutorial walks you through creating and connecting to a virtual machine (VM) on Azure using the Visual Studio Code [Remote - SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh) extension. You'll create a Node.js Express web app to show how you can edit and debug on a remote machine with VS Code just like you could if the source code was local.

> Note: Your Linux VM can be hosted anywhere - on your local host, on premise, in Azure, or in any other cloud, as long as the chosen Linux distribution meets these [prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md).

## Prerequisites

To get started, you need to have done the following steps:

1. Install an [OpenSSH compatible SSH client](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) (PuTTY is not supported).
2. Install [Visual Studio Code](https://code.visualstudio.com).
3. Have an Azure subscription (If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/free/?WT.mc_id=A261C142F) before you begin).

### Install the extension

The Remote - SSH extension is used to connect to SSH hosts.

> <a class="install-extension-btn" href="vscode:extension/ms-vscode-remote.remote-ssh">Install the Remote - SSH extension</a>

Remote - SSH extension

### Remote - SSH

With the Remote - SSH extension installed, you will see a new Status bar item at the far left.

Remote Status bar item

The Remote Status bar item can quickly show you in which context VS Code is running (local or remote) and clicking on the item will bring up the Remote - SSH commands.

Remote - SSH commands

## Create a virtual machine

If you don't have an existing Linux virtual machine, you can create a new VM through the [Azure portal](https://portal.azure.com). In the Azure portal, search for "Virtual Machines", and choose Add. From there, you can select your Azure subscription and create a new resource group, if you don't already have one.

> Note: In this tutorial, we are using Azure, but your Linux VM can be hosted anywhere, as long as the Linux distribution meets these [prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md).

Create a virtual machine

Now you can specify details of your VM, such as the name, the size, and the base image. Choose Ubuntu Server 18.04 LTS for this example, but you can choose recent versions of other Linux distros and look at VS Code's [supported SSH servers](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md).

Virtual machine instance details

## Set up SSH

There are several authentication methods into a VM, including an SSH public/private key pair or a username and password. We recommend using key-based authentication (if you use a username/password, you'll be prompted to enter your credentials more than once by the extension). If you're on Windows and have already created keys using PuttyGen, you can [reuse them](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md).

### Create an SSH key

If you don't have an SSH key pair, open a bash shell or the command line and type in:

```bash
ssh-keygen -t ed25519
```

This will generate the SSH key. Press kbstyle(Enter) at the following prompt to save the key in the default location (under your user directory as a folder named .ssh).

ssh-keygen output

You will then be prompted to enter a secure passphrase, but you can leave that blank. You should now have an id_ed25519.pub file which contains your new public SSH key.

>Note: If you are using a legacy system that doesn't support the Ed25519 algorithm, you can use rsa instead: ssh-keygen -t rsa -b 4096.
