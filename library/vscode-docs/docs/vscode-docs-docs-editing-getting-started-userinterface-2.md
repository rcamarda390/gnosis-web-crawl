---
title: "User interface: Side by side editing"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Side by side editing."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-3.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Side by side editing.

## Side by side editing

You can open as many editors as you like side by side vertically and horizontally. If you already have an editor open, there are multiple ways of opening another editor to the side:

* kbstyle(Alt) and select a file in the Explorer view.
* kb(workbench.action.splitEditor) to split the active editor into two.
* Open to the Side (kb(explorer.openToSide)) from the Explorer context menu on a file.
* Select the Split Editor button in the upper right of an editor.
* Drag and drop a file to any side of the editor region. Hold kbstyle(Ctrl) (kbstyle(Option) on macOS) while dragging to copy the tab instead of moving it.
* Press kb(explorer.openToSide) in the Quick Open (kb(workbench.action.quickOpen)) file list.

Side by Side editing

When you open another file, the editor that is active will display the content of that file. If you have two editors side by side and you want to open file 'foo.cs' into the right-hand editor, make sure that this editor is active (by clicking inside it) before opening file 'foo.cs'.

By default, editors open to the right-hand side of the active one. You can change this behavior with the setting(workbench.editor.openSideBySideDirection) setting to open new editors to the bottom of the active one instead.

When you have more than one editor open, you can switch between them quickly by holding the kbstyle(Ctrl) key (kbstyle(Cmd) on macOS) and pressing kbstyle(1), kbstyle(2), or kbstyle(3).

> [!TIP]
> You can resize editors and reorder them. Drag and drop the editor title area to reposition or resize the editor.

## Editor groups

When you split an editor (using the Split Editor or Open to the Side commands), a new editor region (edit group) is created which can hold a group of items. You can open as many editor groups as you like side by side vertically and horizontally.

You can see these clearly in the Open Editors section at the top of the Explorer view (toggle ... > Open Editors in the Explorer view).

tabs editor groups

You can drag and drop editor groups on the workbench, move individual tabs between groups, and quickly close entire groups (Close All).

> [!NOTE]
> VS Code uses editor groups whether or not you have enabled tabs. Without tabs, editor groups are a stack of your open items with the most recently selected item visible in the editor pane.

## Split in group

You can split the current editor without creating a new editor group with the View: Split Editor in Group command (kb(workbench.action.splitEditorInGroup)). To learn more about this editor mode and specific commands for navigating between the two sides, you can read the section in the [Custom Layout](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md) article.

## Floating windows

You can move editors, the terminal, or specific views into their own floating windows. This is useful if you have a multi-monitor setup and want to keep a file open on a different monitor.

Screenshot that shows the OS desktop with VS Code window and a CSV file opened in a floating window.

Drag an editor tab out of the current VS Code window to open it in a floating window. Alternatively, use the Move into New Window or Copy into New Window context options from the editor tab.

To pin a floating window to the top of the screen, select the Set Always on Top option (pin icon) from its title bar.

To learn more about floating windows, read the section in the [Custom Layout](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md) article.
