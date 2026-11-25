---
title: "Built-in Commands"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/commands.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Built-in Commands."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-2.md
---

# Built-in Commands

> Source: https://code.visualstudio.com/api/references/commands.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Commands.

This document lists a subset of Visual Studio Code commands that you might use with vscode.commands.executeCommand API.

Read the [Commands guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) for how to use the commands API.

The following is a sample of how to open a new folder in VS Code:

```javascript
let uri = Uri.file('/some/path/to/folder');
let success = await commands.executeCommand('vscode.openFolder', uri);
```

>Note: You can review the full set of VS Code commands via the Keyboard Shortcuts editor File > Preferences > Keyboard Shortcuts. The Keyboard Shortcuts editor lists all commands built into VS Code or contributed by extensions, along with their keybindings and visibility when clauses.

## Commands

vscode.executeDataToNotebook - Invoke notebook serializer

* _notebookType_ - A notebook type
* _data_ - Bytes to convert to data
* _(returns)_ - Notebook Data

vscode.executeNotebookToData - Invoke notebook serializer

* _notebookType_ - A notebook type
* _NotebookData_ - Notebook data to convert to bytes
* _(returns)_ - Bytes

notebook.selectKernel - Trigger kernel picker for specified notebook editor widget

* _options_ - Select kernel options
* _(returns)_ - no result

interactive.open - Open interactive window and return notebook editor and input URI

* _showOptions_ - Show Options
* _resource_ - Interactive resource Uri
* _controllerId_ - Notebook controller ID
* _title_ - Interactive editor title
* _(returns)_ - Notebook and input URI

vscode.editorChat.start - Invoke a new editor chat session

* _Run arguments_ -
* _(returns)_ - no result

vscode.executeDocumentHighlights - Execute document highlight provider.

* _uri_ - Uri of a text document
* _position_ - A position in a text document
* _(returns)_ - A promise that resolves to an array of DocumentHighlight-instances.

vscode.executeDocumentSymbolProvider - Execute document symbol provider.

* _uri_ - Uri of a text document
* _(returns)_ - A promise that resolves to an array of SymbolInformation and DocumentSymbol instances.

vscode.executeFormatDocumentProvider - Execute document format provider.

* _uri_ - Uri of a text document
* _options_ - Formatting options
* _(returns)_ - A promise that resolves to an array of TextEdits.

vscode.executeFormatRangeProvider - Execute range format provider.

* _uri_ - Uri of a text document
* _range_ - A range in a text document
* _options_ - Formatting options
* _(returns)_ - A promise that resolves to an array of TextEdits.

vscode.executeFormatOnTypeProvider - Execute format on type provider.
