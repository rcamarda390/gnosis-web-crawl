---
title: "Editing TypeScript"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Editing TypeScript."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-editing-2.md
---

# Editing TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-editing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Editing TypeScript.

Visual Studio Code has great editing support for [TypeScript](https://www.typescriptlang.org). This article goes into depth on the editing and programming language features that come built-in to VS Code. If you'd like to know more about general editing features in VS Code, such as keyboard shortcuts, multi-cursors, search, and find and replace, you can read [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md).

## IntelliSense

IntelliSense shows you intelligent code completion, hover information, and signature help so that you can write code more quickly and correctly.

TypeScript small completions for String type

VS Code provides IntelliSense for individual TypeScript files as well as TypeScript tsconfig.json projects.

### Hover information

Hover over a TypeScript symbol to quickly see its type information and relevant documentation:

Hover for a lodash function

You can also show the hover information at the current cursor position with the kb(editor.action.showHover) keyboard shortcut.

### Signature help

As you write a TypeScript function call, VS Code shows information about the function signature and highlights the parameter that you are currently completing:

Signature help for the lodash capitalize function

Signature help is shown automatically when you type a ( or , within a function call. Use kb(editor.action.triggerParameterHints)  to manually trigger signature help.

## Snippets

VS Code includes basic TypeScript [snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) that are suggested as you type;

Typescript snippets

You can install extensions to get additional snippets or define your own snippets for TypeScript. See [User Defined Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) for more information.

> [!TIP]
> You can disable snippets by setting editor.snippetSuggestions to "none" in your [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) file. If you'd like to see snippets, you can specify the order relative to suggestions; at the top ("top"), at the bottom ("bottom"), or inlined ordered alphabetically ("inline"). The default is "inline".

## Inlay hints

Inlay hints add additional inline information to source code to help you understand what the code does.

Parameter name inlay hints show the names of parameters in function calls:

Parameter name inlay hints

This can help you understand the meaning of each argument at a glance, which is especially helpful for functions that take Boolean flags or have parameters that are easy to mix up.

To enable parameter name hints, set js/ts.inlayHints.parameterNames.enabled. There are three possible values:

* none — Disable parameter inlay hints.
* literals — Only show inlay hints for literals (string, number, Boolean).
* all — Show inlay hints for all arguments.

Variable type inlay hints show the types of variables that don't have explicit type annotations.

Setting: js/ts.inlayHints.variableTypes.enabled

Variable type inlay hints

Property type inlay hints show the type of class properties that don't have an explicit type annotation.

Setting: js/ts.inlayHints.propertyDeclarationTypes.enabled

Property type inlay hints

Parameter type hints  show the types of implicitly typed parameters.

Setting: js/ts.inlayHints.parameterTypes.enabled

Parameter type inlay hints

Return type inlay hints show the return types of functions that don't have an explicit type annotation.

Setting: js/ts.inlayHints.functionLikeReturnTypes.enabled

Return type inlay hints

## References CodeLens

The TypeScript references CodeLens displays an inline count of reference for classes, interfaces, methods, properties, and exported objects:

TypeScript references CodeLens

You can enable this by setting "js/ts.referencesCodeLens.enabled": true in the User Settings file.

Click on the reference count to quickly browse a list of references:

TypeScript references CodeLens peek
