---
title: "Built-in Commands: Commands (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/commands.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Built-in Commands: Commands (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-4.md
---

# Built-in Commands

> Source: https://code.visualstudio.com/api/references/commands.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Commands: Commands (cont. 3).

## Commands (cont. 3)

* _uri_ - Uri of a text document
* _range_ - (optional) A range in a text document
* _(returns)_ - A promise that resolves to SemanticTokensLegend.

vscode.provideDocumentRangeSemanticTokens - Provide semantic tokens for a document range

* _uri_ - Uri of a text document
* _range_ - A range in a text document
* _(returns)_ - A promise that resolves to SemanticTokens.

vscode.executeCompletionItemProvider - Execute completion item provider.

* _uri_ - Uri of a text document
* _position_ - A position in a text document
* _triggerCharacter_ - (optional) Trigger completion when the user types the character, like , or (
* _itemResolveCount_ - (optional) Number of completions to resolve (too large numbers slow down completions)
* _(returns)_ - A promise that resolves to a CompletionList-instance.

vscode.executeSignatureHelpProvider - Execute signature help provider.

* _uri_ - Uri of a text document
* _position_ - A position in a text document
* _triggerCharacter_ - (optional) Trigger signature help when the user types the character, like , or (
* _(returns)_ - A promise that resolves to SignatureHelp.

vscode.executeCodeLensProvider - Execute code lens provider.

* _uri_ - Uri of a text document
* _itemResolveCount_ - (optional) Number of lenses that should be resolved and returned. Will only return resolved lenses, will impact performance
* _(returns)_ - A promise that resolves to an array of CodeLens-instances.

vscode.executeCodeActionProvider - Execute code action provider.

* _uri_ - Uri of a text document
* _rangeOrSelection_ - Range in a text document. Some refactoring provider requires Selection object.
* _kind_ - (optional) Code action kind to return code actions for
* _itemResolveCount_ - (optional) Number of code actions to resolve (too large numbers slow down code actions)
* _(returns)_ - A promise that resolves to an array of Command-instances.

vscode.executeDocumentColorProvider - Execute document color provider.

## Commands (cont. 4)

* _uri_ - Uri of a text document
* _(returns)_ - A promise that resolves to an array of ColorInformation objects.

vscode.executeColorPresentationProvider - Execute color presentation provider.

* _color_ - The color to show and insert
* _context_ - Context object with uri and range
* _(returns)_ - A promise that resolves to an array of ColorPresentation objects.

vscode.executeInlayHintProvider - Execute inlay hints provider

* _uri_ - Uri of a text document
* _range_ - A range in a text document
* _(returns)_ - A promise that resolves to an array of Inlay objects

vscode.executeFoldingRangeProvider - Execute folding range provider

* _uri_ - Uri of a text document
* _(returns)_ - A promise that resolves to an array of FoldingRange objects

vscode.resolveNotebookContentProviders - Resolve Notebook Content Providers

* _(returns)_ - A promise that resolves to an array of NotebookContentProvider static info objects.

vscode.executeInlineValueProvider - Execute inline value provider

* _uri_ - Uri of a text document
* _range_ - A range in a text document
* _context_ - An InlineValueContext
* _(returns)_ - A promise that resolves to an array of InlineValue objects

vscode.open - Opens the provided resource in the editor. Can be a text or binary file, or an http(s) URL. If you need more control over the options for opening a text file, use vscode.window.showTextDocument instead.

* _uri_ - Uri of a text or binary file, or an http(s) URL
* _columnOrOptions_ - (optional) Either the column in which to open, or editor options, see vscode.TextDocumentShowOptions
* _label_ - Editor label (optional)
* _(returns)_ - no result

vscode.openWith - Opens the provided resource with a specific editor.

* _resource_ - Resource to open
* _viewId_ - Custom editor view id or 'default' to use VS Code's default editor
* _columnOrOptions_ - (optional) Either the column in which to open or editor options, see vscode.TextDocumentShowOptions
* _(returns)_ - no result
