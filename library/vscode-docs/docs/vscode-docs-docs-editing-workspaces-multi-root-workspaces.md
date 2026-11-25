---
title: "Multi-root Workspaces"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Multi-root Workspaces."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces-2.md
---

# Multi-root Workspaces

> Source: https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Multi-root Workspaces.

You can work with multiple project folders in Visual Studio Code with multi-root workspaces. This can be helpful when you are working on several related projects at one time. For example, you might have a repository with a product's documentation that you like to keep current when you update the product source code.

multi-root hero

>Note: If you'd like to learn more about the VS Code "workspace" concept, you can review [What is a VS Code "workspace"?](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md) Unless you are explicitly creating a multi-root workspace, a "workspace" is just your project's single root folder.

## Adding folders

It is easy to add another folder to your existing workspace. There are several gestures for adding folders:

### Add Folder to Workspace

The File > Add Folder to Workspace command brings up an Open Folder dialog to select the new folder.

Add Root Folder

Once a root folder is added, the Explorer will show the new folder as a root in the File Explorer. You can right-click on any of the root folders and use the context menu to add or remove folders.

Remove Root Folder

The File Explorer should work and behave as before. You can move files between root folders and use any of the typical file operation actions provided in the context menu and the Explorer view.

Settings like setting(files.exclude) are supported for each root folder if configured, and across all folders if configured as global user setting.

### Drag and drop

You can use drag and drop to add folders to a workspace. Drag a folder to the File Explorer to add it to the current workspace. You can even select and drag multiple folders.

>Note: Dropping a single folder into the editor region of VS Code will still open the folder in single folder mode. If you drag and drop multiple folders into the editor region, a new multi-root workspace will be created.

You can also use drag and drop to reorder folders in the workspace.

### Multiple selection native file open dialogs

Opening multiple folders with your platform's native file open dialog will create a multi-root workspace.

### command line --add

Add a folder or multiple folders to the last active VS Code instance for a multi-root workspace.

```bash
  code --add vscode vscode-docs
```

### Removing folders

You can remove a folder from a Workspace with the Remove Folder from Workspace context menu command.

## Workspace file

When you add multiple folders, they are initially placed in a Workspace titled UNTITLED WORKSPACE and that name will remain until you save the workspace. You do not need to save a Workspace until you want to have it in a permanent location, for example, on your Desktop. Untitled Workspaces are present as long as the VS Code instance they are using is open. Once you completely close an instance with an untitled workspace, you will be asked to save it if you plan to open it again in the future:

save workspace dialog

When you save your workspace, it will create a .code-workspace file and the file name will be displayed in the File Explorer.

## Save Workspace As...

If you want to move your Workspace file to a new location, you can use the File > Save Workspace As command, which will automatically set the correct folder paths relative to the new Workspace file location.

## Opening workspace files

To reopen a Workspace, you can:

* Double-click the .code-workspace file in your platform's Explorer.
* Use the File > Open Workspace command and select the Workspace file.
* Select the Workspace from the File > Open Recent (kb(workbench.action.openRecent)) list.
  * Workspaces have a (Workspace) suffix to differentiate them from folders.

open recent workspace list

Just like Close Folder when a single folder is open in VS Code, there is a Close Workspace (kb(workbench.action.closeFolder)) command to close the active Workspace.
