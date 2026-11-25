---
title: "Snippets in Visual Studio Code: File pattern scope (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Snippets in Visual Studio Code: File pattern scope (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-4.md
---

# Snippets in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Snippets in Visual Studio Code: File pattern scope (cont. 1).

## File pattern scope (cont. 1)

```json
{
  "Travis CI Node": {
    "prefix": "travis-node",
    "body": [
      "language: node_js",
      "node_js:",
      "  - ${1:18}"
    ],
    "description": "Travis CI Node.js configuration",
    "scope": "yaml",
    "include": ["travis.yml"]
  }
}
```

</details>

Using include and exclude patterns helps reduce clutter in IntelliSense by showing snippets only where they are relevant.

## Snippet syntax

The body of a snippet can use special constructs to control cursors and the text being inserted. The following are supported features and their syntaxes:

## Tabstops

With tabstops, you can make the editor cursor move inside a snippet. Use $1, $2 to specify cursor locations. The number is the order in which tabstops will be visited, whereas $0 denotes the final cursor position. Multiple occurrences of the same tabstop are linked and updated in sync.

## Placeholders

Placeholders are tabstops with values, like ${1:foo}. The placeholder text will be inserted and selected such that it can be easily changed. Placeholders can be nested, like ${1:another ${2:placeholder}}.

## Choice

Placeholders can have choices as values. The syntax is a comma-separated enumeration of values, enclosed with the pipe-character, for example ${1|one,two,three|}. When the snippet is inserted and the placeholder selected, choices will prompt the user to pick one of the values.

## Variables

With $name or ${name:default}, you can insert the value of a variable. When a variable isn't set, its default or the empty string is inserted. When a variable is unknown (that is, its name isn't defined) the name of the variable is inserted and it is transformed into a placeholder.

The following variables can be used:

* TM_SELECTED_TEXT The currently selected text or the empty string
* TM_CURRENT_LINE The contents of the current line
* TM_CURRENT_WORD The contents of the word under cursor or the empty string
* TM_LINE_INDEX The zero-index based line number
* TM_LINE_NUMBER The one-index based line number
* TM_FILENAME The filename of the current document
* TM_FILENAME_BASE The filename of the current document without its extensions
* TM_DIRECTORY The directory of the current document
* TM_FILEPATH The full file path of the current document
* RELATIVE_FILEPATH The relative (to the opened workspace or folder) file path of the current document
* CLIPBOARD The contents of your clipboard
* WORKSPACE_NAME The name of the opened workspace or folder
* WORKSPACE_FOLDER The path of the opened workspace or folder
* CURSOR_INDEX The zero-index based cursor number
* CURSOR_NUMBER The one-index based cursor number

For inserting the current date and time:
