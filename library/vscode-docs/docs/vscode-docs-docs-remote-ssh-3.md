---
title: "Remote Development using SSH: Remember hosts and advanced settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development using SSH: Remember hosts and advanced settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-4.md
---

# Remote Development using SSH

> Source: https://code.visualstudio.com/docs/remote/ssh.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development using SSH: Remember hosts and advanced settings.

## Remember hosts and advanced settings

If you have a set of hosts you use frequently or you need to connect to a host using some additional options, you can add them to a local file that follows the [SSH config file format](https://man7.org/linux/man-pages/man5/ssh_config.5.html).

To make setup easy, the extension can guide you through adding a host without having to hand edit this file.

Start by selecting Remote-SSH: Add New SSH Host... from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)) or clicking on the Add New icon in the SSH Remote Explorer in the Activity Bar.

Remote Explorer Add New item

You'll then be asked to enter the SSH connection information. You can either enter a host name:

Remote Explorer SSH host input

Or the full ssh command you would use to connect to the host from the command line:

Remote Explorer SSH command input

Finally, you'll be asked to pick a config file to use. You can also set the "remote.SSH.configFile" property in your User settings.json file if you want to use a different config file than those listed. The extension takes care of the rest!

For example, entering ssh -i ~/.ssh/id_rsa-remote-ssh yourname@remotehost.yourcompany.com in the input box would generate this entry:

```ssh-config
Host remotehost.yourcompany.com
    User yourname
    HostName another-host-fqdn-or-ip-goes-here
    IdentityFile ~/.ssh/id_rsa-remote-ssh
```

See [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details on generating the key shown here. You can manually edit this file with anything the [SSH config file format](https://man7.org/linux/man-pages/man5/ssh_config.5.html) supports, so this is just one example.

From this point forward, the host will appear in the list of hosts when you select Remote-SSH: Connect to Host... from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)) or in the SSH Targets section of the Remote Explorer.

SSH targets in the Remote Explorer

## Remember hosts and advanced settings (cont. 1)

The Remote Explorer allows you to both open a new empty window on the remote host or directly open a folder you previously opened. Expand the host and click on the Open Folder icon next to the folder you want to open on the host.

Remote Explorer open folder

## Managing extensions

VS Code runs extensions in one of two places: locally on the UI / client side, or remotely on the SSH host. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside on the SSH host. This ensures you have smooth experience and allows you to install any needed extensions for a given workspace on an SSH host from your local machine. This way, you can pick up exactly where you left off, from a different machine complete with your extensions.

If you install an extension from the Extensions view, it will automatically be installed in the correct location. Once installed, you can tell where an extension is installed based on the category grouping.

There will be a category for your remote SSH host:

Workspace Extension Category

And also a Local - Installed category:

Local Extension Category

> Note: If you are an extension author and find that your extension is not working properly or installs in the wrong place, see [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host.

Disabled Extensions w/Install Button

You can also install all locally installed extensions on the SSH host by going to the Extensions view and selecting Install Local Extensions in SSH: {Hostname} using the cloud button at the right of the Local - Installed title bar. This will display a dropdown where you can select which locally installed extensions to install on your SSH host.
