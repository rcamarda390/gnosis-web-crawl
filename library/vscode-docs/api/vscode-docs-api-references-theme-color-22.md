---
title: "Theme Color: Status Bar colors (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Status Bar colors (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-21.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-23.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Status Bar colors (cont. 2).

## Status Bar colors (cont. 2)

- statusBarItem.focusBorder: Status bar item border color when focused on keyboard navigation. The status bar is shown in the bottom of the window.
- statusBar.focusBorder: Status bar border color when focused on keyboard navigation. The status bar is shown in the bottom of the window.
- statusBarItem.offlineBackground: Status bar item background color when the workbench is offline.
- statusBarItem.offlineForeground: Status bar item foreground color when the workbench is offline.
- statusBarItem.offlineHoverForeground: Status bar item foreground hover color when the workbench is offline.
- statusBarItem.offlineHoverBackground: Status bar item background hover color when the workbench is offline.

Prominent items stand out from other Status Bar entries to indicate importance. One example is the Toggle Tab Key Moves Focus command change mode indicator.

## Title Bar colors

- titleBar.activeBackground: Title Bar background when the window is active.
- titleBar.activeForeground: Title Bar foreground when the window is active.
- titleBar.inactiveBackground: Title Bar background when the window is inactive.
- titleBar.inactiveForeground: Title Bar foreground when the window is inactive.
- titleBar.border: Title bar border color.

## Menu Bar colors

- menubar.selectionForeground: Foreground color of the selected menu item in the menubar.
- menubar.selectionBackground: Background color of the selected menu item in the menubar.
- menubar.selectionBorder: Border color of the selected menu item in the menubar.
- menu.foreground: Foreground color of menu items.
- menu.background: Background color of menu items.
- menu.selectionForeground: Foreground color of the selected menu item in menus.
- menu.selectionBackground: Background color of the selected menu item in menus.
- menu.selectionBorder: Border color of the selected menu item in menus.
- menu.separatorBackground: Color of a separator menu item in menus.
- menu.border: Border color of menus.

## Command Center colors

- commandCenter.foreground: Foreground color of the Command Center.
- commandCenter.activeForeground: Active foreground color of the Command Center.
- commandCenter.background: Background color of the Command Center.
- commandCenter.activeBackground: Active background color of the Command Center.
- commandCenter.border: Border color of the Command Center.
- commandCenter.inactiveForeground: Foreground color of the Command Center when the window is inactive.
- commandCenter.inactiveBorder: Border color of the Command Center when the window is inactive.
- commandCenter.activeBorder: Active border color of the Command Center.
- commandCenter.debuggingBackground: Command Center background color when a program is being debugged.

## Notification colors

Notification toasts slide up from the bottom-right of the workbench.

Notification Toasts

Once opened in the Notification Center, they are displayed in a list with a header:

Notification Center

- notificationCenter.border: Notification Center border color.
- notificationCenterHeader.foreground: Notification Center header foreground color.
- notificationCenterHeader.background: Notification Center header background color.
- notificationToast.border: Notification toast border color.
- notifications.foreground: Notification foreground color.
- notifications.background: Notification background color.
- notifications.border: Notification border color separating from other notifications in the Notification Center.
- notificationLink.foreground: Notification links foreground color.
- notificationsErrorIcon.foreground: The color used for the notification error icon.
- notificationsWarningIcon.foreground: The color used for the notification warning icon.
- notificationsInfoIcon.foreground: The color used for the notification info icon.

## Banner colors

The banner appears below the title bar and spans the entire width of the workbench when visible.

- banner.background: Banner background color.
- banner.foreground: Banner foreground color.
- banner.iconForeground: Color for the icon in front of the banner text.
