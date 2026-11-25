---
title: "Settings Sync"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings-sync.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Settings Sync."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync-2.md
---

# Settings Sync

> Source: https://code.visualstudio.com/docs/configure/settings-sync.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Settings Sync.

Settings Sync keeps your Visual Studio Code preferences consistent across devices. Use this article to turn on synchronization, choose which data to sync, restore or delete synced data, and troubleshoot synchronization and credential-storage issues.

## Turn on Settings Sync

To turn on Settings Sync, follow these steps:

1. Select Backup and Sync Settings... from the Manage gear menu or the Accounts menu at the bottom of the Activity Bar.

Screenshot showing the Manage menu with the Backup and Sync Settings command highlighted.

1. Select the data that you want to synchronize.

Screenshot showing the Settings Sync configuration picker with data categories selected.

1. Select Sign in, and then select a Microsoft or GitHub account.

Screenshot showing the Settings Sync account picker with Microsoft and GitHub options.

1. If you are not already signed in with the selected account, complete the authentication flow in the browser.

After you sign in, Settings Sync automatically merges your local and cloud data and continues to synchronize changes in the background. If it cannot merge the data, you are prompted to resolve the conflicts.

## Configure synced data

Run the Settings Sync: Configure... command or select Settings Sync is On > Settings Sync: Configure... from the Manage gear menu. Choose from the following data categories:

| Data category | Synchronized data and behavior |
|---------------|--------------------------------|
| Settings | [User settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md), except settings with the machine or machine-overridable scope and settings that you exclude. |
| Keyboard Shortcuts | User-defined keyboard shortcuts. Shortcuts are synchronized separately for each operating system by default. |
| Snippets | [User snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md). |
| Tasks | [User-level tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md). Workspace tasks are not synchronized. |
| MCP Servers | [User-profile MCP server configurations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). |
| UI State | Display language, Activity Bar and Panel entries, view layout and visibility, recently used commands, and 'Do not show again' notification choices. |
| Extensions | Installed extensions and the global enablement state of built-in and installed extensions. |
| Profiles | [Profiles](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) and their data for the selected categories. You can synchronize up to 20 profiles. |
| Prompts and Instructions | [User prompt files](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md) and [Local agent instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) that are stored in your user profile. |

> [!NOTE]
> VS Code does not synchronize your extensions to or from a [remote](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) window, such as when you're connected to SSH, a development container (devcontainer), or WSL.

## Exclude settings and extensions

To exclude a user setting from synchronization, use the setting's actions in the Settings editor or add the setting to the setting(settingsSync.ignoredSettings) setting.

Screenshot showing ignored settings in the Settings editor.

To exclude an extension, use the extension's actions in the Extensions view (kb(workbench.view.extensions)) or add the extension to the setting(settingsSync.ignoredExtensions) setting.

Screenshot showing the context menu action for excluding an extension from synchronization.

## Use the same keyboard shortcuts across operating systems

To use the same keyboard shortcuts on every operating system, clear the setting(settingsSync.keybindingsPerPlatform) setting.
