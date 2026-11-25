---
title: "Use the Tailscale extension for Visual Studio Code"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/vscode-extension.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use the Tailscale extension for Visual Studio Code."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-vscode-extension-2.md
---

# Use the Tailscale extension for Visual Studio Code

> Source: https://tailscale.com/docs/integrations/vscode-extension.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Tailscale extension for Visual Studio Code.

Last validated Jan 5, 2026

The Tailscale extension for [Visual Studio Code][xt-vs-code] lets you interact with resources in your tailnet from within the VS Code IDE.

## Download and install the extension

You can find the extension in the [VS Code Marketplace][xt-visualstudio-tailscale-ext], or [open the extension in VS Code][xt-vscode-extension-download].

## Using the Machine explorer

You can interact with the machines in your tailnet from the primary sidebar in VS Code. Select the Tailscale icon, open the Tailscale Machine explorer, then select the machine that you want to access.

VS Code with the Tailscale Funnel and Machine explorer panels.

> Note:
>
> [Tailscale SSH][docs-tailscale-ssh] must be enabled on a machine to connect to it. Currently, this is only available on Linux devices or macOS devices running our [open source tailscale + tailscaled CLI][docs-macos-variants].

## Connecting to a machine in your tailnet

You can start a new terminal session or attach VS Code to a machine for remote development in one selection. Hover over the machine you'd like to connect to, then select either the  icon to start a terminal session, or the  icon to attach the VS Code window to the machine.

#### Resolving common issues with SSH usernames

If you are using the VS Code remote connection feature and your username on the remote instance is different from your local username, you'll need to specify the remote username in your local SSH configuration. Otherwise, you may encounter connection issues.

Follow the steps below to configure your SSH settings:

1. Find the remote instance by opening the Tailscale machine explorer. Right-click on the node you want to connect to, and select Copy DNS name.
2. Edit your SSH configuration by opening your local SSH configuration file. This is typically located in ~/.ssh/config.
3. Add the remote user configuration by inserting a new section into the configuration file for the remote server. Replace my-server.example.ts.net with the copied DNS name from the first step and alice with your remote username.

```
Host my-server.example.ts.net
  User alice
```

By configuring the SSH settings with the correct remote username, you should be able to successfully connect to the remote instance using VS Code.

## Editing files on a machine in your tailnet

To read and edit files on a machine in your tailnet, expand the machine, then select the File explorer item. You must have [enabled Tailscale SSH][docs-tailscale-ssh] on the machine to use the file explorer.

The first time you open the file explorer for a machine, the extension will prompt you for an SSH username to use for that machine. This username will be locally cached to use for future connections to this machine. If you'd like to change the SSH username later, right-click on the machine and select Change SSH username from the context menu.

You can add new files or directories in the file explorer by right-clicking on a directory and selecting New file or New directory. To rename or delete an existing file or directory, right-click on the item and select Rename or Delete from the context menu.

> Note:
>
> Deleting a file or folder from the file explorer is a permanent action and cannot be undone.

#### Changing the root directory

By default, the File explorer will open the home folder (~/) of the username you provided. You can change the root folder by right-clicking on the machine and selecting Change root directory from the context menu.
