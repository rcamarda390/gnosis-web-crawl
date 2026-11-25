---
title: "Developing in WSL: Open a remote folder or workspace (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/wsl.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing in WSL: Open a remote folder or workspace (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-3.md
---

# Developing in WSL

> Source: https://code.visualstudio.com/docs/remote/wsl.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing in WSL: Open a remote folder or workspace (cont. 1).

## Open a remote folder or workspace (cont. 1)

To open a WSL window directly from a Windows prompt use the --remote command line parameter:

code --remote wsl+<distro name> <path in WSL>

for example: code --remote wsl+Ubuntu /home/jim/projects/c

We need to do some guessing on whether the input path is a file or a folder. If it has a file extension, it is considered a file.

To force that a folder is opened, add slash to the path or use:

code --folder-uri vscode-remote://wsl+Ubuntu/home/ubuntu/folder.with.dot

To force that a file is opened add --goto or use:

code --file-uri vscode-remote://wsl+Ubuntu/home/ubuntu/fileWithoutExtension

## Working with Git

If you are working with the same repository in WSL and Windows, be sure to set up consistent line endings. See [tips and tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details.

You can also avoid passwords by configuring WSL to use the Windows Git credential manager. See [tips and tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details.

## Managing extensions

VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside WSL.

If you install an extension from the Extensions view, it will automatically be installed in the correct location. Once installed, you can tell where an extension is installed based on the category grouping. There will be Local - Installed category and one for WSL.

Workspace Extension Category

Local Extension Category

> Note: If you are an extension author and your extension is not working properly or installs in the wrong place, see [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host.

Disabled Extensions w/Install Button

You can also install all locally installed extensions inside WSL by going to the Extensions view and selecting Install Local Extensions in WSL: {Name} using the cloud button at the right of the Local - Installed title bar. This will display a dropdown where you can select which locally installed extensions to install in your WSL instance.

Install all extensions

## Opening a terminal in WSL

Opening a terminal in WSL from VS Code is simple. Once folder is opened in WSL, any terminal window you open in VS Code (Terminal > New Terminal) will automatically run in WSL rather than locally.

You can also use the code command line from this same terminal window to perform a number of operations such as opening a new file or folder in WSL. Type code --help to see what options are available from the command line.

Using the code CLI

### Using WSL over an existing SSH connection

You can connect to a WSL distribution on a remote Windows machine through Remote - SSH, without setting up an SSH server inside WSL.

Before you begin, make sure that:

* WSL and your target Linux distribution are installed on the remote Windows machine.
* The [WSL extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) and [Remote - SSH extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh) are installed locally.

To connect to the remote WSL distribution:

1. Use Remote - SSH to connect to the remote Windows machine, not directly to the WSL distribution.
1. In the SSH-connected window, open the Command Palette (kb(workbench.action.showCommands)) and run WSL: Connect to WSL using Distro....
1. Select the target WSL distribution on the remote Windows machine.

Alternatively, after connecting to the Windows machine over SSH, use the Remote Explorer view to connect to the target WSL distribution.
