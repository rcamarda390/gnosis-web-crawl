---
title: "Custom Layout: Floating windows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/custom-layout.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Layout: Floating windows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-7.md
---

# Custom Layout

> Source: https://code.visualstudio.com/docs/configure/custom-layout.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Layout: Floating windows.

## Floating windows

You can open an editor, the terminal, or specific views in a floating window. This is useful in a multi-monitor setup, where you can move the editor to another monitor or even to a different location on the same monitor.

To open an editor in a floating window, drag it out of the main window and drop it anywhere outside of the current VS Code window.

<video src="images/custom-layout/floating-windows.mp4" title="Video showing dragging an editor tab outside the VS Code window to open the file in a floating window." autoplay loop controls muted></video>

Floating windows are capable of opening as many editors as you like in a grid layout. The windows will restore at their location after restart and reopen all the editors within.

Another way to detach an editor is to right-click on an editor tab, and select the option Move into New Window (workbench.action.moveEditorToNewWindow) or Copy into New Window (kb(workbench.action.copyEditorToNewWindow)).

Floating windows from editor tab menu

To move an entire editor group, use the Move Editor Group into New Window (kb(workbench.action.moveEditorGroupToNewWindow)) or Copy Editor Group into New Window (kb(workbench.action.copyEditorGroupToNewWindow)) commands.

#### Compact mode

To remove unnecessary UI elements from a floating window and make more room for the content, select the Set Compact Mode option the floating window title bar. Select it again to restore the floating window to its original mode.

Floating window title bar with Compact Mode option highlighted

#### Pin to top

You can pin a floating window to the top of the screen by selecting the Set Always on Top option in the floating window title bar. This can be useful to keep a terminal or preview window always visible while you work in the main VS Code window. Select it again to unpin the floating window.

Floating window title bar with Always on Top option highlighted

## Pinned tabs

If you'd like an editor tab to always be visible, you can pin it to the editor tab bar. You can pin an editor tab from either the context menu or using the command View: Pin Editor (kb(workbench.action.pinEditor)).

Pinned editor tab with pin button highlighted

Pinned tabs help access files that are important to you as:

* Pinned tabs always appear first before non-pinned tabs.
* They do not scroll out of view if you have many tabs opened.
* They do not close when using editor tab commands such as Close Others or Close All.
* They do not close even when you exceed a set limit of opened editors.

Unpin an editor by clicking on the pin icon, using the Unpin editor tab context menu item, or the View: Unpin Editor command.

You can choose how you'd like to display pinned editors with the Workbench > Editor: Pinned Tab Sizing (setting(workbench.editor.pinnedTabSizing)) setting. The options are:

* normal: A pinned tab inherits the look of other tabs (default)
* shrink: A pinned tab shrinks to a fixed size showing parts of the editor label.
* compact: A pinned tab will only show as icon or first letter of the editor label.

You can also show pinned editor tabs on a separate row above the regular editor tab bar by setting Workbench > Editor: Pinned Tabs On Separate Row. You can pin and unpin editors by dragging and dropping their tabs between the two rows.
