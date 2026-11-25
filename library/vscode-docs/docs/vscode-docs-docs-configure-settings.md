---
title: "User and workspace settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-2.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings.

You can configure Visual Studio Code to your liking through its various settings. Nearly every part of VS Code's editor, user interface, and functional behavior has options you can modify.

VS Code provides different scopes for settings:

* User settings - Settings that apply globally to any instance of VS Code you open.
* Workspace settings - Settings stored inside your workspace and only apply when the workspace is opened.

VS Code stores setting values in a settings JSON file. You can change settings values either by editing the settings JSON file or by using the Settings editor, which provides a graphical interface to manage settings.

## User settings

User settings are your personal settings for customizing VS Code. These settings apply globally to any instance of VS Code you open. For example, if you set the editor font size to 14 in your user settings, it will be 14 in all instances of VS Code on your computer.

You can access your user settings in a few ways:

* Select the Preferences: Open User Settings command in the Command Palette (kb(workbench.action.showCommands))
* Select the User tab in the Settings editor (kb(workbench.action.openSettings))
* Select the Preferences: Open User Settings (JSON) command in the Command Palette (kb(workbench.action.showCommands))

Settings editor with User tab highlighted

## Workspace settings

Workspace settings are specific to a project and override user settings. If you have specific settings that you want to apply to a specific project, you can use workspace settings. For example, for a backend server project, you might want to set the files.exclude setting to exclude the node_modules folder from the File Explorer.

> [!NOTE]
> A VS Code "workspace" is usually just your project root folder. You can also have more than one root folder in a VS Code workspace through a feature called [Multi-root workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md). Get more info about [VS Code workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md).

VS Code stores workspace settings at the root of the project in a .vscode folder. This makes it easy to share settings with others in a version-controlled (for example, Git) project.

You can access the workspace settings in a few ways:

* Select the Preferences: Open Workspace Settings command in the Command Palette (kb(workbench.action.showCommands))
* Select the Workspace tab in the Settings editor (kb(workbench.action.openSettings))
* Select the Preferences: Open Workspace Settings (JSON) command in the Command Palette (kb(workbench.action.showCommands))

Settings editor with Workspace tab highlighted

Not all user settings are available as workspace settings. For example, application-wide settings related to updates and security can not be overridden by Workspace settings.
