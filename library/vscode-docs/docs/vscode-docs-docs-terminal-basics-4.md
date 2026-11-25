---
title: "Terminal Basics: Using the mouse"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/basics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Basics: Using the mouse."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-5.md
---

# Terminal Basics

> Source: https://code.visualstudio.com/docs/terminal/basics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Basics: Using the mouse.

## Using the mouse

### Right-click behavior

The right-click behavior differs based on the platform:

* Linux: Show the context menu.
* macOS: Select the word under the cursor and show the context menu.
* Windows: Copy and drop selection if there is a selection, otherwise paste.

This can be configured using the setting(terminal.integrated.rightClickBehavior) setting. The options are:

* default - Show the context menu.
* copyPaste - Copy when there is a selection, otherwise paste.
* paste - Paste on right-click.
* selectWord - Select the word under the cursor and show the context menu.
* nothing - Do nothing and pass event to terminal.

### Column selection

Press kbstyle(Alt) and left-click drag to select a rectangle of text inside the terminal instead of the regular selection of a line.

### Reposition the cursor with Alt

kbstyle(Alt) and left-click will reposition the cursor to underneath the mouse. This works by simulating arrow keystrokes, which may not work reliably for some shells or programs. This feature can be disabled with the setting(terminal.integrated.altClickMovesCursor) setting.

### Mouse events mode

When applications running in the terminal turn on mouse events mode, such as Vim mouse mode, mouse interaction is sent to the application instead of the terminal. This means that clicking and dragging will no longer create a selection. Terminal selection can be forced by holding the kbstyle(Alt) key on Windows and Linux, this can also be done with the kbstyle(Option) key on macOS but requires enabling the setting(terminal.integrated.macOptionClickForcesSelection) setting first.

## Find

The integrated terminal has find functionality that can be triggered with kb(workbench.action.terminal.focusFind).

Find in the terminal will highlight all text matching the query

> [!TIP]
> kbstyle(Ctrl+F) can be sent to the shell by removing the workbench.action.terminal.focusFind command from [commands to skip shell](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced.md).

## Run selected text

To use the runSelectedText command, select text in an editor and run the command Terminal: Run Selected Text in Active Terminal via the Command Palette (kb(workbench.action.showCommands)), the terminal will attempt to run the selected text. If no text is selected in the active editor, the entire line that the cursor is on will run in the terminal.

> [!TIP]
> Also run the active file using the command workbench.action.terminal.runActiveFile.

## Maximizing the terminal

The terminal view can be maximized by clicking the maximize panel size button with the upwards chevron icon. This will temporarily hide the editors and maximize the panel. This is useful to temporarily focus on a large amount of output. Some developers use VS Code as a standalone terminal by opening a new window, maximizing the panel, and hiding the side bar.

Note that the panel can only be maximized if its [alignment](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md) option is set to Center.

## Select all

There is a Terminal: Select All command, which is bound to kbstyle(Cmd+A) on macOS, but does not have a default keyboard shortcut on Windows and Linux as it may conflict with shell hotkeys. To use kbstyle(Ctrl+A) to select all, add this custom keyboard shortcut:

```json
{
  "key": "ctrl+a",
  "command": "workbench.action.terminal.selectAll",
  "when": "terminalFocus && !isMac"
},
```

## Drag and drop file paths

Dragging a file into the terminal will input the path into the terminal, with escaping to match the active shell.
