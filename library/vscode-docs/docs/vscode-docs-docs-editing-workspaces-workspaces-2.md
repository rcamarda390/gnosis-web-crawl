---
title: "What is a VS Code workspace?: Untitled multi-root workspaces"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/workspaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use What is a VS Code workspace?: Untitled multi-root workspaces."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces-3.md
---

# What is a VS Code workspace?

> Source: https://code.visualstudio.com/docs/editing/workspaces/workspaces.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is a VS Code workspace?: Untitled multi-root workspaces.

## Untitled multi-root workspaces

You can flexibly add or remove folders in your workspace. Start off by opening a folder in VS Code, and then later add more folders as you see fit.

File Explorer context menu, highlighting options to add or remove folders to the workspace

*File Explorer context menu for adding or removing a folder in a workspace*

Unless you have already opened a .code-workspace file, the first time you add a second folder to a workspace, VS Code automatically creates an *untitled* workspace. In the background, VS Code automatically maintains an untitled.code-workspace file for you that contains all the folders and workspace settings from your current session. The workspace remains *untitled* until you decide to save it to disk.

Untitled multi-root workspace

*An untitled multi-root workspace opened in VS Code*

> Note: There is no difference between an untitled workspace and a saved workspace, other than the fact that an untitled workspace is automatically created for you for your convenience, and will always restore until you save it. VS Code automatically deletes untitled workspaces (after asking you for confirmation) when you close a window in which an untitled workspace is opened.

## Workspace settings

Workspace settings enable you to configure settings in the context of the workspace you have opened. Workspace settings always override the global user settings. They are physically stored in a JSON file and their location depends on whether you opened a folder as a workspace, or whether you opened a .code-workspace file.

Refer to the [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) documentation for a comprehensive explanation of setting scopes and their file locations.

### Single-folder workspace settings

Workspace settings are stored in .vscode/settings.json when you open a folder as a workspace.

Single-folder workspace settings

*The Settings editor when a folder is opened as workspace*

### Multi-root workspace settings

When you open a .code-workspace as workspace, all workspace settings are added into the .code-workspace file.

You can still configure settings per root folder, and the Settings editor will present a third setting scope called Folder Settings:

Multi-root settings

*The Settings editor when a multi-root workspace is opened*

Settings configured per folder override settings defined in the .code-workspace.

## Workspace tasks and launch configurations

Similar to how workspace settings are specific to a workspace, tasks and launch configurations can also be scoped to a workspace.

Depending on whether you have a folder opened as workspace or a .code-workspace file, the location of workspace task and launch configurations is either inside the .vscode folder, or inside the .code-workspace file. In addition, task and launch configurations can always be defined at the level of a folder, even when you have opened a .code-workspace file.

Refer to [tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) and [debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) chapters for a more comprehensive overview of how to use tasks and launch configurations in VS Code.

## What is the benefit of multi-root workspace over a folder?

The most obvious advantage is that a multi-root workspace allows you to work with multiple projects that may not be stored inside the same parent folder on disk. You can pick folders from anywhere to add to the workspace.

Even if you are mainly working in a single-folder-based project, you can benefit from using .code-workspace files. You can store multiple .code-workspace files inside the folder to provide a scoped folder-view of certain aspects of the project depending on the scenario (for example client.code-workspace, server.code-workspace to filter out unrelated folders from the File Explorer). Since .code-workspace files support relative paths for the folders section, these workspace files work for everyone, independent of where the folder is stored.

Finally, if for some projects you want to apply the same set of workspace settings or tasks/launch configurations, consider adding these into a .code-workspace file and add or remove these folders from that workspace.
