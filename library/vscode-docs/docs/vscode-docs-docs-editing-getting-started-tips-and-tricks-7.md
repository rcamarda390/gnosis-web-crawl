---
title: "Visual Studio Code tips and tricks: Column (box) selection"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Column (box) selection."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-8.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Column (box) selection.

## Column (box) selection

You can select blocks of text by holding kbstyle(Shift+Alt) (kbstyle(Shift+Option) on macOS) while you drag your mouse. A separate cursor will be added to the end of each selected line.

<video src="../images/tips-and-tricks/column-select.mp4" title="Video showing Column text selection." autoplay loop controls muted></video>

You can also use [keyboard shortcuts](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) to trigger column selection.

## Vertical rulers

You can add vertical column rulers to the editor with the setting(editor.rulers) setting, which takes an array of column character positions where you'd like vertical rulers.

```json
{
    "editor.rulers": [
        20, 40, 60
    ]
}
```

Editor rulers in the editor

## Fast scrolling

Pressing the kbstyle(Alt) key enables fast scrolling in the editor and Explorers. By default, fast scrolling uses a 5X speed multiplier but you can control the multiplier with the Editor: Fast Scroll Sensitivity (setting(editor.fastScrollSensitivity)) setting.

## Locked scrolling

You can synchronize scrolling across all visible editors by using the View: Toggle Locked Scrolling Across Editors command. This means that when you scroll in one editor, all the other editors scroll by the same amount, keeping everything aligned.

<video src="../images/tips-and-tricks/locked-scrolling.mp4" title="Video showing Locked scrolling in the editor." autoplay loop controls muted></video>

You can choose to only activate the scrolling sync when you're holding down a specific keyboard shortcut. Set up a keyboard shortcut for the workbench.action.holdLockedScrolling command to temporarily lock scrolling across editors.

## Copy line up / down

Keyboard Shortcut: kb(editor.action.copyLinesUpAction) or kb(editor.action.copyLinesDownAction)

> The commands Copy Line Up/Down are unbound on Linux because the VS Code default keyboard shortcuts would conflict with Ubuntu keyboard shortcuts, see [Issue #509](https://github.com/microsoft/vscode/issues/509). You can still set the commands editor.action.copyLinesUpAction and editor.action.copyLinesDownAction to your own preferred keyboard shortcuts.

<video src="../images/tips-and-tricks/copy_line_down.mp4" title="Video showing copy line down." autoplay loop controls muted></video>

## Move line up and down

Keyboard Shortcut: kb(editor.action.moveLinesUpAction) or kb(editor.action.moveLinesDownAction)

<video src="../images/tips-and-tricks/move_line.mp4" title="Video showing move line up and down." autoplay loop controls muted></video>

## Shrink / expand selection

Keyboard Shortcut: kb(editor.action.smartSelect.shrink) or kb(editor.action.smartSelect.expand)

<video src="../images/tips-and-tricks/shrink_expand_selection.mp4" title="Video showing shrink expand selection." autoplay loop controls muted></video>

You can learn more in the [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) documentation.

## Go to Symbol in File

Keyboard Shortcut: kb(workbench.action.gotoSymbol)

<video src="../images/tips-and-tricks/find_by_symbol.mp4" title="Video showing Find by symbol." autoplay loop controls muted></video>

You can group the symbols by kind by adding a colon, @:.

group symbols by kind

## Go to Symbol in Workspace

Keyboard Shortcut: kb(workbench.action.showAllSymbols)

go to symbol in workspace

## Outline view

The Outline view in the File Explorer (default collapsed at the bottom) shows you the symbols of the currently open file.

Outline view

You can sort by symbol name, category, and position in the file, allowing quick navigation to symbol locations.

## Navigate to a specific line

Keyboard Shortcut: kb(workbench.action.gotoLine)

## Undo cursor position

Keyboard Shortcut: kb(cursorUndo)

## Trim trailing whitespace

Keyboard Shortcut: kb(editor.action.trimTrailingWhitespace)

<video src="../images/tips-and-tricks/trim_whitespace.mp4" title="Video showing trailing whitespace." autoplay loop controls muted></video>

## Transform text commands

You can change selected text to uppercase, lowercase, and title case with the Transform commands from the Command Palette.

Transform text commands
