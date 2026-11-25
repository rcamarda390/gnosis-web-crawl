---
title: "Terminal Basics"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/basics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Basics."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-2.md
---

# Terminal Basics

> Source: https://code.visualstudio.com/docs/terminal/basics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Basics.

Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and [error detection](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md). The integrated terminal can run commands such as mkdir and git just like a standalone terminal.

> [!NOTE]
> Opening a terminal is blocked when a workspace is in [Restricted Mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) to prevent shells from automatically executing code based on workspace contents.

You can open a terminal as follows:

* From the menu, use the Terminal > New Terminal or View > Terminal menu commands.
* From the Command Palette (kb(workbench.action.showCommands)), use the View: Toggle Terminal command.
* In the Explorer, you can use the Open in Integrated Terminal context menu command to open a new terminal from a folder.
* To toggle the terminal panel, use the kb(workbench.action.terminal.toggleTerminal) keyboard shortcut.
* To create a new terminal, use the kb(workbench.action.terminal.new) keyboard shortcut.

VS Code's terminal has additional functionality called shell integration that tracks where commands are run with decorations on the left of a command and in the scrollbar:

The integrated terminal can run commands such as mkdir and git just like a standalone terminal. VS Code's terminal has additional functionality called shell integration that tracks where commands are run with decorations on the left of a command and in the scrollbar.

> [!NOTE]
> If you prefer to work outside VS Code, open an external terminal with the kb(workbench.action.terminal.openNativeConsole) keyboard shortcut

## Terminal shells

The integrated terminal can use various shells installed on your machine, with the default being pulled from your system defaults. Shells are detected and presented in the terminal profiles dropdown.

A detected profile can be chosen in the dropdown next to the new terminal button. Some examples on Windows include PowerShell, Command Prompt, Git Bash and WSL

You can learn more about configuring terminal shells in the [terminal profiles](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles.md) article.

## Managing terminals

The terminal tabs UI is on the right side of the terminal view. Each terminal has an entry with its name, icon, color, and group decoration (if any).

Activating the Launch Profile button will show all detected and manually configured profiles

Add terminal instances by selecting the + icon on the top-right of the TERMINAL panel, selecting a profile from the terminal dropdown, or by triggering the kb(workbench.action.terminal.new) command. This action creates another entry in the tab list associated with that terminal.

Remove terminal instances by hovering a tab and selecting the Trash Can button, selecting a tab item and pressing kbstyle(Delete), using Terminal: Kill the Active Terminal Instance command, or via the right-click context menu.

Navigate between terminal groups using focus next kb(workbench.action.terminal.focusNext) and focus previous kb(workbench.action.terminal.focusPrevious).

Icons may appear to the right of the terminal title on the tab label when a terminal's status changes. Some examples are a bell (macOS) and for tasks, displaying a check mark when there are no errors and an X otherwise. Hover the icon to read status information, which may contain actions.
