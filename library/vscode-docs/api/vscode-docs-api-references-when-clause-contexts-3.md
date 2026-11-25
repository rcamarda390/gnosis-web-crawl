---
title: "when clause contexts: Available context keys (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/when-clause-contexts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use when clause contexts: Available context keys (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-4.md
---

# when clause contexts

> Source: https://code.visualstudio.com/api/references/when-clause-contexts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use when clause contexts: Available context keys (cont. 1).

## Available context keys (cont. 1)

Context name | True when
------------ | ------------
Editor contexts |
editorFocus | An editor has focus, either the text or a widget.
editorTextFocus | The text in an editor has focus (cursor is blinking).
textInputFocus | Any editor has focus (regular editor, debug REPL, etc.).
inputFocus | Any text input area has focus (editors or text boxes).
editorTabMovesFocus | Whether kbstyle(Tab) will move focus out of the editor.
editorHasSelection | Text is selected in the editor.
editorHasMultipleSelections | Multiple regions of text are selected (multiple cursors).
editorReadonly | The editor is read only.
editorLangId | True when the editor's associated [language ID](https://code.visualstudio.com/docs/languages/identifiers) matches.<br>Example: "editorLangId == typescript".
isInDiffEditor | The active editor is a difference editor.
isInEmbeddedEditor | True when the focus is inside an embedded editor.
Operating system contexts |
isLinux | True when the OS is Linux.
isMac | True when the OS is macOS.
isWindows | True when the OS is Windows.
isChromeOS | True when accessing the editor from a web browser on ChromeOS.
isWeb | True when accessing the editor from the Web.
List contexts |
listFocus | A list has focus.
listSupportsMultiselect | A list supports multi select.
listHasSelectionOrFocus | A list has selection or focus.
listDoubleSelection | A list has a selection of 2 elements.
listMultiSelection | A list has a selection of multiple elements.
Mode contexts |
inSnippetMode | The editor is in snippet mode.
inQuickOpen | The Quick Open dropdown has focus.
Resource contexts |
resourceScheme | True when the resource Uri scheme matches.<br>Example: "resourceScheme == file"
resourceFilename | True when the Explorer or editor filename matches.<br>Example: "resourceFilename == gulpfile.js"
resourceExtname | True when the Explorer or editor filename extension matches.<br>Example: "resourceExtname == .js"

## Available context keys (cont. 2)

resourceDirname | True when the Explorer or editor's resource absolute folder path matches.<br>Example: "resourceDirname == /users/alice/project/src"
resourcePath | True when the Explorer or editor's resource absolute path matches.<br>Example: "resourcePath == /users/alice/project/gulpfile.js"
resourceLangId | True when the Explorer or editor title [language ID](https://code.visualstudio.com/docs/languages/identifiers) matches.<br>Example: "resourceLangId == markdown"
isFileSystemResource | True when the Explorer or editor file is a file system resource that can be handled from a file system provider.
resourceSet | True when an Explorer or editor file is set.
resource | The full Uri of the Explorer or editor file.
Explorer contexts |
explorerViewletVisible | True if Explorer view is visible.
explorerViewletFocus | True if Explorer view has keyboard focus.
filesExplorerFocus | True if File Explorer section has keyboard focus.
openEditorsFocus | True if OPEN EDITORS section has keyboard focus.
explorerResourceIsFolder | True if a folder is selected in the Explorer.
Source control contexts |
scmProvider | True when the Source Control provider ID matches.<br>Example: "scmProvider == git".
scmResourceGroup | True when the Source Control resource group ID matches.<br>Example: "scmResourceGroup == merge".
originalResourceScheme | True when the original resource scheme in a Quick Diff editor matches.<br>Example: "originalResourceScheme == git".
Editor widget contexts |
findWidgetVisible | Editor Find widget is visible.
suggestWidgetVisible | Suggestion widget (IntelliSense) is visible.
suggestWidgetMultipleSuggestions | Multiple suggestions are displayed.
hasOtherSuggestions | An accepted tab completion has alternative suggestions that you can cycle through.
hasSnippetCompletions | A matching snippet completion is available when editor.tabCompletion is set to onlySnippets.
inlineSuggestionVisible | True when an inline suggestion (ghost text) is visible.
