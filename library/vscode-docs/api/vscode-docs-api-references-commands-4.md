---
title: "Built-in Commands: Commands (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/commands.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Built-in Commands: Commands (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-5.md
---

# Built-in Commands

> Source: https://code.visualstudio.com/api/references/commands.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Commands: Commands (cont. 5).

## Commands (cont. 5)

vscode.diff - Opens the provided resources in the diff editor to compare their contents.

* _left_ - Left-hand side resource of the diff editor
* _right_ - Right-hand side resource of the diff editor
* _title_ - Human readable title for the diff editor
* _options_ - (optional) Either the column in which to open, or editor options (see vscode.TextDocumentShowOptions)

vscode.changes - Opens a list of resources in the changes editor to compare their contents.

* _title_ - Human readable title for the changes editor
* _resourceList_ - List of resources to compare

vscode.prepareTypeHierarchy - Prepare type hierarchy at a position inside a document

* _uri_ - Uri of a text document
* _position_ - A position in a text document
* _(returns)_ - A promise that resolves to an array of TypeHierarchyItem-instances

vscode.provideSupertypes - Compute supertypes for an item

* _item_ - A type hierarchy item
* _(returns)_ - A promise that resolves to an array of TypeHierarchyItem-instances

vscode.provideSubtypes - Compute subtypes for an item

* _item_ - A type hierarchy item
* _(returns)_ - A promise that resolves to an array of TypeHierarchyItem-instances

vscode.revealTestInExplorer - Reveals a test instance in the explorer

* _testItem_ - A VS Code TestItem.
* _(returns)_ - no result

setContext - Set a custom context key value that can be used in when clauses.

* _name_ - The context key name
* _value_ - The context key value
* _(returns)_ - no result

cursorMove - Move cursor to a logical position in the view

## Commands (cont. 6)

* _Cursor move argument object_ - Property-value pairs that can be passed through this argument:
  * 'to': A mandatory logical position value providing where to move the cursor.
    ```
    'left', 'right', 'up', 'down', 'prevBlankLine', 'nextBlankLine',
    'wrappedLineStart', 'wrappedLineEnd', 'wrappedLineColumnCenter'
    'wrappedLineFirstNonWhitespaceCharacter', 'wrappedLineLastNonWhitespaceCharacter'
    'viewPortTop', 'viewPortCenter', 'viewPortBottom', 'viewPortIfOutside'
    ```
  * 'by': Unit to move. Default is computed based on 'to' value.
    ```
    'line', 'wrappedLine', 'character', 'halfLine'
    ```
  * 'value': Number of units to move. Default is '1'.
  * 'select': If 'true' makes the selection. Default is 'false'.

editorScroll - Scroll editor in the given direction

* _Editor scroll argument object_ - Property-value pairs that can be passed through this argument:
  * 'to': A mandatory direction value.
    ```
    'up', 'down'
    ```
  * 'by': Unit to move. Default is computed based on 'to' value.
    ```
    'line', 'wrappedLine', 'page', 'halfPage', 'editor'
    ```
  * 'value': Number of units to move. Default is '1'.
  * 'revealCursor': If 'true' reveals the cursor if it is outside view port.

revealLine - Reveal the given line at the given logical position

* _Reveal line argument object_ - Property-value pairs that can be passed through this argument:
  * 'lineNumber': A mandatory line number value.
  * 'at': Logical position at which line has to be revealed.
    ```
    'top', 'center', 'bottom'
    ```

editor.unfold - Unfold the content in the editor
