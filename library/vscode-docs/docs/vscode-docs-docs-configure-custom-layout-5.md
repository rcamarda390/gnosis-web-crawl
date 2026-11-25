---
title: "Custom Layout: Minimap and breadcrumbs"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/custom-layout.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Layout: Minimap and breadcrumbs."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-6.md
---

# Custom Layout

> Source: https://code.visualstudio.com/docs/configure/custom-layout.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Layout: Minimap and breadcrumbs.

## Minimap and breadcrumbs

The View > Appearance menu has a section for customizing the editor region. There you'll find toggles for:

* Minimap - A [visual overview](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) of your current file. View: Toggle Minimap.
* Breadcrumbs - Display [folder, file, and current symbol](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) information for the active file. View: Toggle Breadcrumbs.
* Sticky Scroll - Display [nested symbol scopes](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) in the active file. View: Toggle Sticky Scroll.

## Editor groups

By default, each opened editor goes into the same editor group and adds a new editor tab to the right. You can create new editor groups in order to group similar or related files,  or to allow [side by side editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) of the same file.

Create a new editor group by dragging an editor to the side, or by using one of the Split commands in the editor tab context menu to duplicate the current editor into a new editor group to the left, right, above, or below.

Split editor commands in the editor tab context menu

The Split editor commands are also available from the View > Editor Layout menu and through the Command Palette.

If you'd like to go quickly between vertical and horizontal editor group layout, you can use the Toggle Vertical/Horizontal Editor Layout command (kb(workbench.action.toggleEditorGroupLayout)).

## Maximize and expand an editor group

When you work with multiple editor groups, you can temporarily give the active group more space. Double-click an editor tab to toggle the size of its editor group, or use the View: Toggle Maximize Editor Group command (kb(workbench.action.toggleMaximizeEditorGroup)).

The Workbench > Editor: Double Click Tab To Toggle Editor Group Sizes (setting(workbench.editor.doubleClickTabToToggleEditorGroupSizes)) setting controls how the editor group is resized when you double-click a tab:

* expand: The editor group takes as much space as possible by making all other editor groups as small as possible. This is the default.

* maximize: All other editor groups are hidden and the current editor group is maximized to fill the entire editor area.

* off: No editor group is resized when you double-click a tab.

This setting applies only when setting(workbench.editor.showTabs) is set to multiple.

## Split in group

You can also split an editor in the same group for side by side editing with the View: Split Editor in Group command (kb(workbench.action.splitEditorInGroup)).

When using the split in group feature, there are specific commands for toggling this mode and navigating between the two split editors:

* View: Split Editor in Group - Split the current editor.
* View: Toggle Split Editor in Group - Toggle between split mode for the active editor.
* View: Join Editor in Group - Go back to a single editor for the active file.
* View: Toggle Layout of Split Editor in Group - Toggle between horizontal and vertical layout.

To navigate between the sides:

* View: Focus First Side in Active Editor - Move focus to the first (left or top) side of split editor.
* View: Focus Second Side in Active Editor - Move focus to the second (right or bottom) side.
* View: Focus Other Side in Active Editor - Toggle between the split editor sides.

The Workbench > Editor: Split in Group Layout (setting(workbench.editor.splitInGroupLayout)) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) lets you set the preferred split editor layout to either horizontal (default) or vertical.

## Grid layout

If you'd like more control over the editor group layout, you can use the [grid layout](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md), where you can have multiple rows and columns of editor groups visible. The View > Editor Layout menu lists various editor layout options (for example, Two Columns, Three Columns, Grid (2x2)) and you can adjust the group sizes by grabbing and moving the sash between them.

Editor Grid 2x2 layout with the sash highlighted
