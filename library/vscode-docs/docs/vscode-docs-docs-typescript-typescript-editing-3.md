---
title: "Editing TypeScript: Code navigation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Editing TypeScript: Code navigation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-editing-2.md
---

# Editing TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-editing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Editing TypeScript: Code navigation.

## Code navigation

Code navigation lets you quickly navigate TypeScript projects.

* Go to Definition kb(editor.action.revealDefinition) - Go to the source code of a symbol definition.
* Peek Definition kb(editor.action.peekDefinition) - Bring up a Peek window that shows the definition of a symbol.
* Go to References kb(editor.action.goToReferences) - Show all references to a symbol.
* Go to Type Definition - Go to the type that defines a symbol. For an instance of a class, this will reveal the class itself instead of where the instance is defined.
* Go to Implementation kb(editor.action.goToImplementation) - Go to the implementations of an interface or abstract method.

You can navigate via symbol search using the Go to Symbol commands from the Command Palette (kb(workbench.action.showCommands)).

* Go to Symbol in File kb(workbench.action.gotoSymbol)
* Go to Symbol in Workspace kb(workbench.action.showAllSymbols)

## Formatting

VS Code includes a TypeScript formatter that provides basic code formatting with reasonable defaults.

Use the js/ts.format.* [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) to configure the built-in formatter, such as making braces appear on their own line. Or, if the built-in formatter is getting in the way, set "js/ts.format.enable" to false to disable it.

For more specialized code formatting styles, try installing one of the formatting extensions from the Visual Studio Marketplace.

## Syntax highlighting and semantic highlighting

In addition to syntax highlighting, TypeScript and JavaScript also provide semantic highlighting.

Syntax highlighting colors the text based on lexical rules. Semantic highlighting enriches the syntax coloring based on resolved symbol information from the language service.

Whether semantic highlighting is visible depends on the current color theme. Each theme can [configure](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) whether to display semantic highlighting and how it styles the semantic tokens.

If semantic highlighting is enabled and the color theme has a corresponding styling rule defined, different colors and styles can be seen.

Semantic highlighting can change colors based on:

* The resolved type of a symbol: namespace, variable, property, variable, class, interface, typeParameter.
* Whether the variable/property is read-only (const) or modifiable.
* Whether the variable/property type is callable (a function type) or not.

## Next steps

Read on to find out about:

* [Refactor TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring.md) - Learn about the useful refactorings available for TypeScript.
* [Debugging TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging.md) - Configure the debugger for your TypeScript project.
