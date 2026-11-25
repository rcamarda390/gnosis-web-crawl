---
title: "Custom Layout: Window and menu style"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/custom-layout.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Layout: Window and menu style."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-4.md
---

# Custom Layout

> Source: https://code.visualstudio.com/docs/configure/custom-layout.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Layout: Window and menu style.

## Window and menu style

You can customize the appearance of the VS Code window and menu bar with the following settings:

* setting(window.titleBarStyle): adjust the appearance of the VS Code window title bar to be native by the OS or custom. Changes require a full restart to apply.

* setting(window.title): configure the VS Code window title based on the current context such as the opened workspace or active editor. Variables are substituted based on the context. For example, ${activeEditorShort} will show the file name of the currently active editor. You can combine multiple variables, for example, ${dirty}${activeEditorShort}${separator}${rootName}${separator}${profileName}${separator}${appName}.

* setting(window.titleSeparator): the separator character that is used in the setting(window.title) setting.

* setting(window.menuStyle): adjust the menu style to either be native by the OS, custom, or inherited from the title bar style (defined in setting(window.titleBarStyle)). This also affects the context menu appearance. Changes require a full restart to apply.

* setting(window.menuBarVisibility): configure the visibility of the menu bar.

    * classic: the menu bar is shown at the top of the window, and only hidden when the window is in full screen mode.
    * visible: the menu bar is always visible, also when the window is in full screen mode.
    * toggle: the menu bar is hidden and a single press of the Alt key makes it visible.
    * compact: the menu is moved into the Side Bar.
    * hidden: the menu bar is always hidden.

## Panel

The Panel region displays UI elements such as the Problems, Terminal, and Output panels and by default is located under the editor region.

## Panel position

You can move the region to the left, right, bottom, or top of the editor. You can configure these options in the menu under View > Appearance > Panel Position, or via the Panel title bar context menu.

Panel title bar context menu with Panel Position options

You can also use the Move Panel commands in the Command Palette:

* View: Move Panel Left (workbench.action.positionPanelLeft)
* View: Move Panel Right (workbench.action.positionPanelRight)
* View: Move Panel To Bottom (workbench.action.positionPanelBottom)
* View: Move Panel To Top (workbench.action.positionPanelTop)

## Panel alignment

This option lets you configure how far the bottom Panel spans across your window. There are four options:

* Center - This is the default behavior. The panel spans the width of the editor area only.
* Justify - The panel spans the full width of the window.
* Left - The panel spans from the left edge of the window to the right edge of the editor area.
* Right - The panel spans from the right edge of the window to the left edge of the editor area.

With all Panel alignment options, the Activity Bar is considered the edge of the window.

You can configure these options in the menu under View > Appearance > Align Panel, Panel title context menu, or using the new Set Panel Alignment to... commands.

Align Panel options from Panel title context menu

## Maximize Panel size

When the Panel alignment is Center, you can quickly toggle the Panel region to fill the entire editor area with the Maximize Panel Size chevron button in the upper right of the Panel region. The chevron button points downwards in the maximized panel to restore the panel to the original size.

Maximize Panel Size button in the upper right of the Panel region

You can also maximize the Panel region via the View: Toggle Maximized Panel command.

> [!NOTE]
> Besides customizing the overall Panel region display, individual panels may have their own layout customizations. For example, the Terminal lets you have [multiple open tabs](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) and [split existing terminals](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md).
