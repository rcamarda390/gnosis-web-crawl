---
title: "Terminal Basics: Groups (split panes)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/basics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Basics: Groups (split panes)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-3.md
---

# Terminal Basics

> Source: https://code.visualstudio.com/docs/terminal/basics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Basics: Groups (split panes).

## Groups (split panes)

Place multiple terminals side-by-side and create a group by splitting a terminal:

* Hover over an entry in the list of terminals on the right and select the inline split button.
* Right-click the context menu and select the Split menu option.
* kbstyle(Alt) and click on a tab, the + button, or the single tab on the terminal panel.
* Trigger the kb(workbench.action.terminal.split) command.

> [!TIP]
> The working directory for the new terminal depends on the setting(terminal.integrated.splitCwd) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

Navigate between terminals in a group by focusing the previous pane, kb(workbench.action.terminal.focusPreviousPane), or the next pane, kb(workbench.action.terminal.focusNextPane).

Dragging and dropping tabs in the list rearranges them. Dragging a tab into the main terminal area allows moving a terminal from one group to another.

Moving a terminal into its own group can be done with the Terminal: Unsplit Terminal command through the Command Palette or in the right-click context menu.

## Terminals in editor area

You can open terminals in the editor area (terminal editors) with the Terminal: Create New Terminal in Editor Area command, the Terminal: Create New Terminal in Editor Area to the Side command, or by dragging a terminal from the terminal view into the editor area. Terminal editors are presented like regular editor tabs:

Terminal editors are presented like regular text file tabs

You can have terminal editors on either side or arranged in multiple dimensions using the editor group layout system, e.g. PowerShell and WSL terminals stacked to the right of file editors:

Terminal editors are can be laid out using the editor group layout system, for example 2 terminals could sit to the right of a text editor

The setting(terminal.integrated.defaultLocation) setting can change the default view or editor area terminal location.

## Terminals in new windows

Opening a terminal in a new VS Code window is possible in a few different ways:

* Use kb(workbench.action.terminal.newInNewWindow)
* Right-click the terminal tab if you have multiple terminals, or left-click the tab if you only have a single terminal opened. Then select Move Terminal to New Window
* Select the New Terminal Window entry that's available in several different menus

## Navigating the buffer

The content in the terminal is called the buffer, with the section right above the bottom viewport being called "scrollback". The amount of scrollback kept is determined by the setting(terminal.integrated.scrollback) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) and defaults to 1000 lines.

There are various commands available to navigate around the terminal buffer:

* Scroll up a line - kb(workbench.action.terminal.scrollUp)
* Scroll down a line - kb(workbench.action.terminal.scrollDown)
* Scroll up a page - kb(workbench.action.terminal.scrollUpPage)
* Scroll down a page - kb(workbench.action.terminal.scrollDownPage)
* Scroll to the top - kb(workbench.action.terminal.scrollToTop)
* Scroll to the bottom - kb(workbench.action.terminal.scrollToBottom)

Command navigation is also available (see [shell integration](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md)):

* Scroll to the previous command - kb(workbench.action.terminal.scrollToPreviousCommand)
* Scroll to the next command - kb(workbench.action.terminal.scrollToNextCommand)

Scrolling will happen instantaneously, but can be configured to animate over a short duration with the setting(terminal.integrated.smoothScrolling) setting.
