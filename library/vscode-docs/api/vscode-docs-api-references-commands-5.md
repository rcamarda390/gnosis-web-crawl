---
title: "Built-in Commands: Commands (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/commands.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Built-in Commands: Commands (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-6.md
---

# Built-in Commands

> Source: https://code.visualstudio.com/api/references/commands.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Commands: Commands (cont. 7).

## Commands (cont. 7)

* _Unfold editor argument_ - Property-value pairs that can be passed through this argument:
  * 'levels': Number of levels to unfold. If not set, defaults to 1.
  * 'direction': If 'up', unfold given number of levels up otherwise unfolds down.
  * 'selectionLines': Array of the start lines (0-based) of the editor selections to apply the unfold action to. If not
  set, the active selection(s) will be used.

editor.fold - Fold the content in the editor

* _Fold editor argument_ - Property-value pairs that can be passed through this argument:
  * 'levels': Number of levels to fold.
  * 'direction': If 'up', folds the given number of levels up. Otherwise, folds down.
  * 'selectionLines': Array of the start lines (0-based) of the editor selections to apply the fold action to. If not set, the active selection(s) will be used.
  If no levels or direction is set, folds the region at the locations or if already collapsed, the first uncollapsed parent instead.

editor.toggleFold - Folds or unfolds the content in the editor depending on its current state

editor.actions.findWithArgs - Open a new In-Editor Find Widget with specific options.

* searchString - String to prefill the find input
* replaceString - String to prefill the replace input
* isRegex - enable regex
* preserveCase - try to keep the same case when replacing
* findInSelection - restrict the find location to the current selection
* matchWholeWord
* isCaseSensitive

editor.action.goToLocations - Go to locations from a position in a file

* _uri_ - The text document in which to start
* _position_ - The position at which to start
* _locations_ - An array of locations.
* _multiple_ - Define what to do when having multiple results, either peek, gotoAndPeek, or `goto
* _noResultsMessage_ - Human readable message that shows when locations is empty.

editor.action.peekLocations - Peek locations from a position in a file

## Commands (cont. 8)

* _uri_ - The text document in which to start
* _position_ - The position at which to start
* _locations_ - An array of locations.
* _multiple_ - Define what to do when having multiple results, either peek, gotoAndPeek, or `goto

workbench.action.quickOpen - Quick access

* _prefix_ -

notebook.cell.toggleOutputs - Toggle Outputs

* _options_ - The cell range options

notebook.fold - Fold Cell

* _index_ - The cell index

notebook.unfold - Unfold Cell

* _index_ - The cell index

notebook.selectKernel - Notebook Kernel Args

* _kernelInfo_ - The kernel info

notebook.cell.changeLanguage - Change Cell Language

* _range_ - The cell range
* _language_ - The target cell language

notebook.execute - Run All

* _uri_ - The document uri

notebook.cell.execute - Execute Cell

* _options_ - The cell range options

notebook.cell.executeAndFocusContainer - Execute Cell and Focus Container

* _options_ - The cell range options

notebook.cell.cancelExecution - Stop Cell Execution

* _options_ - The cell range options

workbench.action.findInFiles - Open a workspace search

* _A set of options for the search_ -

_interactive.open - Open Interactive Window

* _showOptions_ - Show Options
* _resource_ - Interactive resource Uri
* _controllerId_ - Notebook controller ID
* _title_ - Notebook editor title

interactive.execute - Execute the Contents of the Input Box

* _resource_ - Interactive resource Uri

search.action.openNewEditor - Open a new search editor. Arguments passed can include variables like ${relativeFileDirname}.

* _Open new Search Editor args_ -

search.action.openEditor - Open a new search editor. Arguments passed can include variables like ${relativeFileDirname}.

* _Open new Search Editor args_ -

search.action.openNewEditorToSide - Open a new search editor. Arguments passed can include variables like ${relativeFileDirname}.

* _Open new Search Editor args_ -
