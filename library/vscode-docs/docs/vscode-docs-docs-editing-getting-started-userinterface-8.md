---
title: "User interface: Settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-9.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Settings.

## Settings

Most editor configurations are managed in settings, which you can modify directly. You can set options either globally through user settings, or per project/folder through workspace settings. Settings values are stored in a [settings.json file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

You can view and edit settings in the Settings Editor (select File > Preferences > Settings, or press kb(workbench.action.openSettings)). Use the User and Workspace tab to switch between user and workspace settings. You can filter settings by using the search box at the top.

Alternately, you can modify the user settings directly in the settings.json file. Use the Preferences: Open User Settings (JSON) command to open the settings.json file. For workspace settings, open the settings.json file in the .vscode folder in your workspace.

workspace settings

> [!NOTE]
> Workspace settings override user settings and are useful for sharing project-specific settings across a team.

## Zen Mode

Zen mode lets you focus on your code by hiding all UI elements, except for the editor, switching VS Code to full screen, and centering the editor. Zen mode can be toggled with the View > Appearance > Zen Mode menu, View: Toggle Zen Mode in the Command Palette, or with the shortcut kb(workbench.action.toggleZenMode). Double press kbstyle(Esc) to exit Zen mode. The transition to full screen can be disabled via setting(zenMode.fullScreen).

Zen Mode can be further tuned with the following settings:

* setting(zenMode.hideActivityBar)- Hide the Activity bar. Default true.
* setting(zenMode.hideStatusBar) - Hide the Status bar. Default true.
* setting(zenMode.hideLineNumbers) - Hide line numbers. Default true.
* setting(zenMode.showTabs) - Controls whether to show multiple, single, or no editors tabs. Default multiple.
* setting(zenMode.fullScreen) - Put workbench in full screen display. Default true.
* setting(zenMode.restore) - Restore Zen Mode on restart. Default true.
* setting(zenMode.centerLayout) - Use Centered editor layout. Default true.
* setting(zenMode.silentNotifications) - Do not display notifications. Default true.

## Reduce Notifications with Do Not Disturb Mode

If you are overwhelmed by notifications popping up, there is a way to reduce notifications, either for all notifications, or for notifications from a specific extension.

Select the bell icon in the Status Bar (or in the title bar, if notifications are positioned at top-right) to open the Notifications area. This is a place where you can access all notifications at any time, even if you have enabled Do Not Disturb Mode. You can change the notification position with the setting(workbench.notifications.position) setting. Learn more about [notification positions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md).

Notifications center

Find the crossed out bell icon to get access to a menu where you can selectively disable notifications from extensions or enable the global Do Not Disturb Mode to disable all notifications.

Notifications do not disturb menu

> [!NOTE]
> The global Do Not Disturb Mode also hides error notifications, while the extension-specific filter still allows error notifications to show.

## Centered editor layout

Centered editor layout allows you to center align the editor area. This is useful when working with a single editor on a large monitor. You can use the side borders to resize the view (hold down the Alt key to independently move the sides).
