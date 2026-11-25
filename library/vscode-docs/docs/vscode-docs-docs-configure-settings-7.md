---
title: "User and workspace settings: Settings and security"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User and workspace settings: Settings and security."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-8.md
---

# User and workspace settings

> Source: https://code.visualstudio.com/docs/configure/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User and workspace settings: Settings and security.

## Settings and security

Some settings allow you to specify an executable that VS Code will run to perform certain operations. For example, you can choose which shell the Integrated Terminal should use. For enhanced security, such settings can only be defined in user settings and not at workspace scope.

Here is the list of settings not supported in workspace settings:

* setting(git.path)
* setting(terminal.external.windowsExec)
* setting(terminal.external.osxExec)
* setting(terminal.external.linuxExec)

The first time you open a workspace that defines any of these settings, VS Code will warn you and then always ignore the values after that.

## Settings Sync

You can share your user settings across your VS Code instances with the [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) feature. This feature lets you share settings, keyboard shortcuts, and installed extensions across your VS Code installs on various machines. You can enable Settings Sync via the Backup and Sync Settings command on the right of the Settings editor or on the Accounts Activity Bar context menu.

Turn on Settings Sync command in the Accounts Activity Bar menu

You can learn more about turning on and configuring Settings Sync in the [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) user guide.

> [!NOTE]
> VS Code does not synchronize your extensions to or from a [remote](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) window, such as when you're connected to SSH, a development container (devcontainer), or WSL.

## Feature lifecycle

Features and their corresponding settings can be in one of the following states. Depending on the state, you might be cautious about using the feature or setting in your workflow.

* Experimental - Exploratory features available for early adopters. These features might change or be removed in the future. In the Settings editor, these settings have an Experimental label. You can also search experimental settings by entering @tag:experimental in the search box.

Settings editor filtered with '@tag:experimental' showing experimental settings.

* Preview - Preview features and settings have the final functionality but might still be iterated on for stability and polishing. Usually, preview features are disabled by default. In the Settings editor, these settings have a Preview label. You can also search preview settings by entering @tag:preview in the search box.

Settings editor filtered with '@tag:preview' showing preview settings.

* Stable - The feature is stable and fully supported in VS Code.

Experimental and preview features enable you to try out new features and provide feedback. Share your feedback in [our VS Code issues](https://github.com/microsoft/vscode/issues).

## Related resources

* [VS Code default settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-default-settings.md)
* [Synchronize settings across machines](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md)
