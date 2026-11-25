---
title: "Basic editing: Column (box) selection"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Column (box) selection."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-3.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Column (box) selection.

## Column (box) selection

Place the cursor in one corner and then hold kbstyle(Shift+Alt) while dragging to the opposite corner:

<video src="images/codebasics/column-select.mp4" title="Video showing Column text selection." autoplay loop controls muted></video>

> [!NOTE]
> This changes to kbstyle(Shift+Ctrl/Cmd) when using kbstyle(Ctrl/Cmd) as multi-cursor modifier.

There are also default keyboard shortcuts for column selection on macOS and Windows, but not on Linux.

Key|Command|Command ID
---|-------|----------
kb(cursorColumnSelectDown)|Column Select Down|cursorColumnSelectDown
kb(cursorColumnSelectUp)|Column Select Up|cursorColumnSelectUp
kb(cursorColumnSelectLeft)|Column Select Left|cursorColumnSelectLeft
kb(cursorColumnSelectRight)|Column Select Right|cursorColumnSelectRight
kb(cursorColumnSelectPageDown)|Column Select Page Down|cursorColumnSelectPageDown
kb(cursorColumnSelectPageUp)|Column Select Page Up|cursorColumnSelectPageUp

You can [edit](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) your keybindings.json to bind them to something more familiar if you want.

## Paste a column selection

When you copy a column selection and paste it at a single cursor, the default spread value of setting(editor.multiCursorPaste) inserts each copied row on a successive line at the same visible column. To preserve the column, the editor pads shorter destination lines or copied rows with ordinary spaces as needed.

In this example, the copied rows are A, B, and C, and | represents the cursor:

```text
Before          After
abc|            abcA
x               x  B
123456          123C456
```

Set setting(editor.multiCursorPaste) to full to paste the copied text as normal multiline text at one destination.

When you paste at multiple cursors, rows are distributed in document order if the number of copied rows matches the number of cursors. Otherwise, the full copied text is pasted at each cursor.

## Column Selection mode

The user setting Editor: Column Selection controls this feature. Once this mode is entered, as indicated in the Status bar, the mouse gestures and the arrow keys will create a column selection by default. This global toggle is also accessible via the Selection > Column Selection Mode menu item. In addition, one can also disable Column Selection mode from the Status bar.

## Auto-closing brackets

When you type an opening bracket, VS Code can insert the matching closing bracket based on the active language configuration. The setting(editor.autoClosingBrackets) setting controls this behavior:

* languageDefined: Use the language configuration to determine when to insert a closing bracket. This value is the default.
* beforeWhitespace: Insert a closing bracket only when the cursor is before whitespace.
* always: Always insert a closing bracket.
* never: Do not insert a closing bracket.

For the languageDefined and beforeWhitespace values, if a matching unpaired closing bracket exists later in the document, VS Code does not insert a duplicate. Set setting(editor.autoClosingBrackets) to always to insert a closing bracket even when an unpaired closing bracket already exists.

> [!NOTE]
> Bracket balancing depends on token-aware bracket information. Until tokenization is complete, or for files too large for bracket-pair analysis, the editor uses its standard auto-closing behavior. With multiple cursors, if any cursor can pair with an unpaired closing bracket, the editor suppresses auto-closing at every cursor.

Auto-closing for quotes is controlled separately by the setting(editor.autoClosingQuotes) setting.
