---
title: "Basic editing: Next steps"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Next steps."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-10.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Next steps.

## Next steps

You've covered the basic user interface - there is a lot more to VS Code.  Read on to find out about:

* [Intro Video - Setup and Basics](https://code.visualstudio.com/docs/introvideos/basics.md) - Watch a tutorial on the basics of VS Code.
* [User/Workspace Settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) - Learn how to configure VS Code to your preferences through user and workspace settings.
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Peek and Goto Definition, and more.
* [Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) - Learn about the integrated terminal for quickly performing command-line tasks from within VS Code.
* [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) - VS Code brings smart code completions.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - This is where VS Code really shines.

## Is it possible to globally search and replace?

Yes, expand the Search view text box to include a replace text field. You can search and replace across all the files in your workspace. Note that if you did not open VS Code on a folder, the search will only run on the currently open files.

global search and replace

## How do I turn on word wrap?

You can control word wrap through the setting(editor.wordWrap) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). By default, setting(editor.wordWrap) is off but if you set to it to on, text will wrap on the editor's viewport width.

```json
    "editor.wordWrap": "on"
```

You can toggle word wrap for the VS Code session with kb(editor.action.toggleWordWrap).

You can also add vertical column rulers to the editor with the setting(editor.rulers) setting, which takes an array of column character positions where you'd like vertical rulers.

As in other editors, commands such as Cut and Copy apply to the whole wrapped line. Triple-click selects the whole wrapped line. Pressing kbstyle(Home) twice moves the cursor to the very beginning of the line. Pressing kbstyle(End) twice moves the cursor to the very end of the line.

## How can I avoid placing extra cursors in word wrapped lines?

If you'd like to ignore line wraps when adding cursors above or below your current selection, you can pass in { "logicalLine": true } to args on the keyboard shortcut like this:

```json
{
  "key": "shift+alt+down",
  "command": "editor.action.insertCursorBelow",
  "when": "textInputFocus",
  "args": { "logicalLine": true },
},
{
  "key": "shift+alt+up",
  "command": "editor.action.insertCursorAbove",
  "when": "textInputFocus",
  "args": { "logicalLine": true },
},
```

## Why is search slow or consuming excessive CPU?

Search in VS Code is driven by ripgrep (rg). If multiple rg processes are running or search is slow, check that the Use Exclude Settings and Ignore Files toggle button is turned on in the Search view details, verify that setting(search.useIgnoreFiles) is enabled, and exclude heavy directories like node_modules or build caches in setting(search.exclude). For step-by-step instructions, see troubleshoot search performance.
