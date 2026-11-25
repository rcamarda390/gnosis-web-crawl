---
title: "Custom Layout: Command Palette position"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/custom-layout.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Layout: Command Palette position."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-3.md
---

# Custom Layout

> Source: https://code.visualstudio.com/docs/configure/custom-layout.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Layout: Command Palette position.

## Command Palette position

You can move the Command Palette to another location by grabbing the top edge with the mouse cursor and dragging it somewhere else. You can also select the Customize Layout control in the title bar, and then select one of the preconfigured Quick Input Positions.

Screenshot that shows the Command Palette in a different location, highlighting the Customize Layout control in the title bar and the preconfigured position options.

## Activity Bar position

By default, the Activity Bar moves with the Primary Side Bar and remains on the outer edge of the workbench. You can also choose to hide the Activity Bar, or move it to the top or bottom of the Primary Side Bar.

The Activity Bar Position menu is available from the Activity Bar context menu, or under View > Appearance > Activity Bar Position has the options Default, Top, Bottom, or Hidden.

When the Activity Bar is in the top or bottom position, the Account and Manage buttons, usually at the bottom of the Activity Bar, move to the right side of the title bar.

Activity Bar in top position with Account and Manage buttons on the right of the title bar

## Activity Bar size

The Activity Bar supports two sizes: the larger default size and a compact size that matches the classic Activity Bar appearance. To switch to compact mode, set setting(workbench.activityBar.compact) to true.

You can also toggle between sizes by right-clicking the Activity Bar and selecting Default or Compact from the Activity Bar Size submenu.

Screenshot of the Activity Bar context menu showing the Activity Bar Size submenu with Default and Compact options.

> [!NOTE]
> The Activity Bar Size submenu only appears when the Activity Bar is in its default (side) position. If the Activity Bar is moved to the top or bottom, the size option is not available.

## Customize Layout control

The VS Code title bar also has buttons to toggle the visibility of the main UI elements (Side bars and Panel region).

Title bar buttons to toggle main UI elements, with hover on Toggle Panel

The rightmost button brings up the Customize Layout dropdown, where you can further change the visibility and layout of various UI elements and includes several layout modes:

Customize Layout dropdown shown via the Customize Layout button in the title bar

The layout modes are:

* Full Screen - Set the editor to fill the full display screen. View: Toggle Full Screen (kb(workbench.action.toggleFullScreen)).
* Zen Mode - Hide all UI except for the editor area. View: Toggle Zen Mode (kb(workbench.action.toggleZenMode)).
* Centered Layout - Centers the editor inside the editor region. View: Toggle Centered Layout.
