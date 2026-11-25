---
title: "Basic editing: Search Editor"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Search Editor."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-8.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Search Editor.

## Search Editor

Search Editors let you view workspace search results in a full-sized editor, complete with syntax highlighting and optional lines of surrounding context.

Below is a search for the word 'SearchEditor' with two lines of text before and after the match for context:

Search Editor overview

The Open Search Editor command opens an existing Search Editor if one exists, or to otherwise create a new one. The New Search Editor command will always create a new Search Editor.

In the Search Editor, results can be navigated to using Go to Definition actions, such as kb(editor.action.revealDefinition) to open the source location in the current editor group, or kb(editor.action.revealDefinitionAside) to open the location in an editor to the side. Additionally, you can configure the behavior for single-clicking or double-clicking a search result with the setting(search.searchEditor.singleClickBehaviour) and setting(search.searchEditor.doubleClickBehaviour) settings. For example, to open a peek definition window or to open the source location.

You can also use the Open New Search Editor button at the top of the Search view, and can copy your existing results from a Search view over to a Search Editor with the Open in editor link at the top of the results tree, or the Search Editor: Open Results in Editor command.

Search Editor Button

The Search Editor above was opened by selecting the Open New Search Editor button (third button) on the top of the Search view.

## Search Editor commands and arguments

* search.action.openNewEditor - Opens the Search Editor in a new tab.
* search.action.openInEditor - Copy the current Search results into a new Search Editor.
* search.action.openNewEditorToSide - Opens the Search Editor in a new window next to the window you currently have opened.

There are two arguments that you can pass to the Search Editor commands (search.action.openNewEditor, search.action.openNewEditorToSide) to allow keyboard shortcuts to configure how a new Search Editor should behave:

* triggerSearch - Whether a search be automatically run when a Search Editor is opened. Default is true.
* focusResults - Whether to put focus in the results of a search or the query input. Default is true.

For example, the following keyboard shortcut runs the search when the Search Editor is opened but leaves the focus in the search query control.

```json
{
    "key": "ctrl+o",
    "command": "search.action.openNewEditor",
    "args": { "query": "VS Code", "triggerSearch":true, "focusResults": false }
}
```

## Search Editor context default

The setting(search.searchEditor.defaultNumberOfContextLines) setting has a default value of 1, meaning one context line will be shown before and after each result line in the Search Editor.

## Reuse last Search Editor configuration

The setting(search.searchEditor.reusePriorSearchConfiguration) setting (default is false) lets you reuse the last active Search Editor's configuration when creating a new Search Editor.
