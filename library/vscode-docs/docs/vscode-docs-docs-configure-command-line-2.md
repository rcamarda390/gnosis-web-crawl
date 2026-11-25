---
title: "Command Line Interface (CLI): Opening Files and Folders"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/command-line.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Command Line Interface (CLI): Opening Files and Folders."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line-3.md
---

# Command Line Interface (CLI)

> Source: https://code.visualstudio.com/docs/configure/command-line.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command Line Interface (CLI): Opening Files and Folders.

## Opening Files and Folders

Sometimes you will want to open or create a file. If the specified file does not exist, VS Code will create them for you along with any new intermediate folders:

```bash
code index.html style.css documentation\readme.md
```

For both files and folders, you can use absolute or relative paths. Relative paths are relative to the current directory of the command prompt where you run code.

If you specify more than one file at the command line, VS Code will open only a single instance.

If you specify more than one folder at the command line, VS Code will create a [Multi-root Workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) including each folder.

Argument|Description
------------------|-----------
file | Name of a file to open. If the file doesn't exist, it will be created and marked as edited. You can specify multiple files by separating each file name with a space.
file:line[:character] | Used with the -g argument. Name of a file to open at the specified line and optional character position.
folder | Name of a folder to open. You can specify multiple folders and a new [Multi-root Workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) is created.
--skip-add-to-recently-opened | Prevent the opened files and folders from being added to the recently opened list.

go to line and column

## Select a profile

You can launch VS Code with a specific [profile](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) via the --profile command-line interface option. You pass the name of the profile after the --profile argument and open a folder or a workspace using that profile. The command line below opens the web-sample folder with the "Web Development" profile:

code ~/projects/web-sample --profile "Web Development"

If the profile specified does not exist, a new empty profile with the given name is created.

## Working with extensions

You can install and manage VS Code [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) from the command line.

Argument|Description
------------------|-----------
--install-extension <extension-id> \| <extension-vsix-path> | Install or update an extension. Provide either the full extension name publisher.extension or the path to a VSIX file as an argument. To install a specific version provide append @{version}. For example: vscode.csharp@1.2.3. Use --force argument to avoid prompts. Use --profile argument to install for a certain profile.
--uninstall-extension <extension-id> | Uninstall an extension. Provide the full extension name publisher.extension as an argument. Use --profile argument to uninstall for a certain profile.
--disable-extensions | Disable all installed extensions. Extensions will still be visible in the Disabled section of the Extensions view but they will never be activated.
--list-extensions | List the installed extensions. --profile argument can be used to list for a certain profile.
--show-versions | Show versions of installed extensions, when using --list-extensions
--enable-proposed-api <ext> | Enables proposed api features for an extension. Provide the full extension name publisher.extension as an argument.
--update-extensions | Update installed extensions and exit.

install extension
