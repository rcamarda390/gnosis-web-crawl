---
title: "Ruby in Visual Studio Code: Semantic syntax highlighting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/ruby.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Ruby in Visual Studio Code: Semantic syntax highlighting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby-3.md
---

# Ruby in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/ruby.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ruby in Visual Studio Code: Semantic syntax highlighting.

## Semantic syntax highlighting

Ruby LSP is able to use [semantic syntax highlighting](https://github.com/microsoft/vscode/wiki/Semantic-Highlighting-Overview) and styling due to its rich understanding of a project source code.

For example, it can highlight:

* Method invocations consistently, without confusing it with local variables.
* Local arguments (such as method, block or lambda arguments) consistently inside the scope in which they exist.

Ruby LSP semantic highlighting

>Note: This screenshot is using the Spinel theme included in the [Ruby extension pack](https://marketplace.visualstudio.com/items?itemName=Shopify.ruby-extensions-pack). Themes must use the information surfaced by the Ruby LSP in order to provide rich highlighting for Ruby files.

To use this feature, the editor must have semantic highlighting enabled.

```json
"editor.semanticHighlighting.enabled": true,
```

## Linting and formatting

By default, Ruby LSP provides linting and formatting through an integration with [RuboCop](https://github.com/rubocop/rubocop). You can format your Ruby file using kb(editor.action.formatDocument) or by running the Format Document command from the Command Palette (kb(workbench.action.showCommands)) or the context menu in the editor.

If your project does not use RuboCop, the Ruby LSP will format files using [SyntaxTree](https://ruby-syntax-tree.github.io/syntax_tree).

Linting a Ruby file

You can also run the formatter on each save (Editor: Format On Save) to keep your Ruby code properly formatted automatically while you are working. To do that, you must enable format on save.

```json
"editor.formatOnSave": true
```

The Ruby LSP extension also provides some convenient completions using format on type. For example, it will auto-continue comment lines and auto-close end tokens, pipes, or string interpolation curly braces. To use format on type, make sure it's enabled in the editor with:

```json
"editor.formatOnType": true
```

## Quick Fixes

When the linter finds errors and warnings in your source code, Ruby LSP can often provide suggested Quick Fixes (also called Code Actions), which are available via a light bulb hover in the editor. You can quickly open available Quick Fixes via the kb(editor.action.quickFix).

Quick Fixes for linting violations

Additionally, Code Action Widget: Include Nearby Quick Fixes (setting(editor.codeActionWidget.includeNearbyQuickFixes)) is a setting that is enabled on default, which will activate the nearest Quick Fix in a line from kb(editor.action.quickFix) (command ID editor.action.quickFix), no matter where your cursor is in that line.

The command highlights the source code that will be refactored or fixed with Quick Fixes. Normal Code Actions and non-fix refactorings can still be activated at the cursor location.

## Refactoring

In addition to Quick Fixes, the Ruby LSP also provides refactor options through Code Actions. For example, it can extract a Ruby expression into a local variable with a single click.

Refactor extract to variable
