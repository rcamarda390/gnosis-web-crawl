---
title: "Visual Studio Code tips and tricks: Close the currently opened folder"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Close the currently opened folder."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-7.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Close the currently opened folder.

## Close the currently opened folder

Keyboard Shortcut: kb(workbench.action.closeFolder)

## Navigation history

Navigate entire history: kb(workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup)

Navigate back: kb(workbench.action.navigateBack)

Navigate forward: kb(workbench.action.navigateForward)

<video src="../images/tips-and-tricks/navigate_history.mp4" title="Video showing navigate history." autoplay loop controls muted></video>

## File associations

Create language associations for files that aren't detected correctly. For example, many configuration files with custom file extensions are actually JSON.

```json
"files.associations": {
    ".database": "json"
}
```

## Preventing dirty writes

VS Code will show you an error message when you try to save a file that cannot be saved because it has changed on disk. VS Code blocks saving the file to prevent overwriting changes that have been made outside of the editor.

To resolve the save conflict, select the Compare action in the notification popup to open a diff editor that shows you the contents of the file on disk (to the left) compared to the contents in VS Code (on the right):

dirty write

Use the actions in the editor toolbar to resolve the save conflict. You can either Accept your changes and thereby overwriting any changes on disk, or Revert to the version on disk. Reverting means that your changes will be lost.

Note: The file remains dirty and cannot be saved until you pick one of the two actions to resolve the conflict.

## Editing hacks

Here is a selection of common features for editing code. If you're more familiar with the keyboard shortcuts for another editor, consider installing a [keymap extension](https://marketplace.visualstudio.com/search?target=VSCode&category=Keymaps&sortBy=Installs).

Tip: You can see recommended keymap extensions in the Extensions view by filtering the search to @recommended:keymaps.

## Side by side editing

Keyboard Shortcut: kb(workbench.action.splitEditor)

You can also drag and drop editors to create new editor groups and move editors between groups.

<video src="../images/tips-and-tricks/split_editor.mp4" title="Video showing split editors." autoplay loop controls muted></video>

## Switch between editors

Keyboard Shortcut: kb(workbench.action.focusFirstEditorGroup), kb(workbench.action.focusSecondEditorGroup), kb(workbench.action.focusThirdEditorGroup)

<video src="../images/tips-and-tricks/navigate_editors.mp4" title="Video showing navigate editors." autoplay loop controls muted></video>

## Multi cursor selection

To add cursors at arbitrary positions, select a position with your mouse and use kbstyle(Alt+Click) (kbstyle(Option+Click) on macOS).

To set cursors above or below the current position use:

Keyboard Shortcut: kb(editor.action.insertCursorAbove) or kb(editor.action.insertCursorBelow)

<video src="../images/tips-and-tricks/multicursor.mp4" title="Video showing multi cursor." autoplay loop controls muted></video>

You can add additional cursors to all occurrences of the current selection with kb(editor.action.selectHighlights).

<video src="../images/tips-and-tricks/add_cursor_current_selection.mp4" title="Video showing add cursor to all occurrences of current selection." autoplay loop controls muted></video>

> Note: You can also change the modifier to kbstyle(Ctrl/Cmd) for applying multiple cursors with the setting(editor.multiCursorModifier) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) . See [Multi-cursor Modifier](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) for details.

If you do not want to add all occurrences of the current selection, you can use kb(editor.action.addSelectionToNextFindMatch) instead.
This only selects the next occurrence after the one you selected so you can add selections one by one.

<video src="../images/tips-and-tricks/add_cursor_current_selection_one_by_one.mp4" title="Video showing add cursor to next occurrences of current selection one by one." autoplay loop controls muted></video>
