---
title: "Visual Studio Code tips and tricks: Floating windows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Floating windows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-3.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Floating windows.

## Floating windows

You can open an editor, the terminal, or specific views in a floating window, for example to move the editor to another place on your monitor or even to another monitor.

Screenshot that shows the OS desktop with VS Code window and a CSV file opened in a floating window.

Drag an editor tab out of the current VS Code window to open it in a floating window. Alternatively, use the Move into New Window or Copy into New Window context options from the editor tab.

## Integrated terminal

Keyboard Shortcut: kb(workbench.action.terminal.toggleTerminal)

Integrated terminal

You can select another terminal shell from the dropdown. Depending on your operating system and system configuration, you might see different shells listed.

Further reading:

* [Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) documentation
* [Mastering VS Code's Terminal article](https://www.growingwiththeweb.com/2017/03/mastering-vscodes-terminal.html)

## Toggle Sidebar

Keyboard Shortcut: kb(workbench.action.toggleSidebarVisibility)

<video src="../images/tips-and-tricks/toggle_side_bar.mp4" title="Video showing toggle side bar." autoplay loop controls muted></video>

## Toggle Panel

Keyboard Shortcut: kb(workbench.action.togglePanel)

<video src="../images/tips-and-tricks/toggle_panel.mp4" title="Video showing toggle panel." autoplay loop controls muted></video>

## Zen mode

Enter distraction-free Zen mode.

Keyboard Shortcut: kb(workbench.action.toggleZenMode)

<video src="../images/tips-and-tricks/zen_mode.mp4" title="Video showing zen mode." autoplay loop controls muted></video>

Press kbstyle(Esc) twice to exit Zen Mode.

## Command line

VS Code has a powerful command line interface (CLI) which enables you to customize how the editor is launched to support various scenarios. For example, you can start VS Code from the command line to open a diff editor for comparing two files.

> Make sure the VS Code binary is on your path so you can simply type 'code' to launch VS Code. See the platform specific setup topics if VS Code is added to your environment path during installation ([Running VS Code on Linux](by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md), [macOS](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md), [Windows](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md)).

```bash
# open code with current directory
code .

# open the current directory in the most recently used code window
code -r .

# create a new window
code -n

# change the language
code --locale=es

# open diff editor
code --diff <file1> <file2>

# open file at specific line and column <file:line[:character]>
code --goto package.json:10:5

# see help options
code --help

# disable all extensions
code --disable-extensions .
```

### .vscode folder

Workspace-specific configuration files are in a .vscode folder at the root of your workspace. For example, tasks.json for the [Task Runner](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) and launch.json for the [debugger](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

## Status Bar

### Errors and warnings

Keyboard Shortcut: kb(workbench.actions.view.problems)

Quickly jump to errors and warnings in the project.

Cycle through errors with kb(editor.action.marker.nextInFiles) or kb(editor.action.marker.prevInFiles)

<video src="../images/tips-and-tricks/Errors_Warnings.mp4" title="Video showing errors and warnings." autoplay loop controls muted></video>

You can filter problem list either by type ('info', 'errors', 'warnings') or by matching text.

### Change language mode

The language mode in the Status Bar indicates the language (for example, Markdown, Python, and more) that is associated with the active editor. You can change the language mode for the current editor by selecting the Status Bar language mode indicator, or by using the keyboard shortcut.

Keyboard Shortcut: kb(workbench.action.editor.changeLanguageMode)

<video src="../images/tips-and-tricks/change_syntax.mp4" title="Video showing change syntax." autoplay loop controls muted></video>

If you want to persist the new language mode for a file type, use the Configure File Association for command to associate the current file extension with an installed language.
