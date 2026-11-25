---
title: "Basic editing"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-2.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing.

Visual Studio Code is an editor first and foremost, and includes the features you need for highly productive source code editing. This topic takes you through the basics of the editor and helps you get moving with your code.

## Keyboard shortcuts

Being able to keep your hands on the keyboard when writing code is crucial for high productivity. VS Code has a rich set of default keyboard shortcuts as well as allowing you to customize them.

* [Keyboard Shortcuts Reference](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) - Learn the most commonly used and popular keyboard shortcuts by downloading the reference sheet.
* [Install a Keymap extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) - Use the keyboard shortcuts of your old editor (such as Sublime Text, Atom, and Vim) in VS Code by installing a Keymap extension.
* [Customize Keyboard Shortcuts](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) - Change the default keyboard shortcuts to fit your style.

## Multiple selections (multi-cursor)

VS Code supports multiple cursors for fast, simultaneous edits. You can add secondary cursors (rendered thinner) with kbstyle(Alt+Click). Each cursor operates independently based on the context it sits in. A common way to add more cursors is with kb(editor.action.insertCursorBelow) or kb(editor.action.insertCursorAbove) that insert cursors below or above.

> [!NOTE]
> Your graphics card driver (for example NVIDIA) might overwrite these default shortcuts.

<video src="images/codebasics/multicursor.mp4" title="Video showing Multi-cursor." autoplay loop controls muted></video>

kb(editor.action.addSelectionToNextFindMatch) selects the word at the cursor, or the next occurrence of the current selection.

>[!TIP]
> You can skip the next matching occurrence while using multi-cursor find by running
> kb(editor.action.moveSelectionToNextFindMatch). This helps you avoid adding unwanted
> selections when editing repeated text.

<video src="images/codebasics/multicursor-word.mp4" title="Video showing Multi-cursor-next-word." autoplay loop controls muted></video>

> [!TIP]
> You can also add more cursors with kb(editor.action.selectHighlights), which will add a selection at each occurrence of the current selected text.

## Multi-cursor modifier

If you'd like to change the modifier key for applying multiple cursors to kbstyle(Cmd+Click) on macOS and kbstyle(Ctrl+Click) on Windows and Linux, you can do so with the setting(editor.multiCursorModifier) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). This lets users coming from other editors such as Sublime Text or Atom continue to use the keyboard modifier they are familiar with.

The setting can be set to:

* ctrlCmd - Maps to kbstyle(Ctrl) on Windows and kbstyle(Cmd) on macOS.
* alt - The existing default kbstyle(Alt).

There's also a menu item Selection > Switch to Ctrl+Click for Multi-Cursor or Selection > Switch to Alt+Click for Multi-Cursor to quickly toggle this setting.

The Go to Definition and Open Link gestures will also respect this setting and adapt such that they do not conflict. For example, when the setting is ctrlCmd, multiple cursors can be added with kbstyle(Ctrl/Cmd+Click), and opening links or going to definition can be invoked with kbstyle(Alt+Click).

## Shrink/expand selection

Quickly shrink or expand the current selection. Trigger it with kb(editor.action.smartSelect.shrink) and kb(editor.action.smartSelect.expand).

Here's an example of expanding the selection with kb(editor.action.smartSelect.expand):

<video src="images/codebasics/expandselection.mp4" title="Video showing Expand selection." autoplay loop controls muted></video>
