---
title: "Refactoring TypeScript"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Refactoring TypeScript."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring-2.md
---

# Refactoring TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Refactoring TypeScript.

[Source code refactoring](https://en.wikipedia.org/wiki/Code_refactoring) can improve the quality and maintainability of your project by restructuring your code while not modifying the runtime behavior. Visual Studio Code supports refactoring operations (refactorings) such as [Extract Method](https://refactoring.com/catalog/extractMethod.html) and [Extract Variable](https://refactoring.com/catalog/extractVariable.html) to improve your code base from within your editor.

Visual Studio Code has built-in support for TypeScript refactoring through the [TypeScript](https://www.typescriptlang.org/) language service and in this topic we'll demonstrate refactoring support with the TypeScript language service.

## Rename

One of the simplest refactorings is to rename a method or variable. Press kb(editor.action.rename) to rename the symbol under the cursor across your TypeScript project:

Renaming a method

## Refactoring

To see the available TypeScript refactorings, put your cursor on a region of your source code and either right-click to bring up the editor context menu and select Refactor or press kb(editor.action.refactor) directly.

TypeScript refactoring

See [Refactorings](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md) for more information about refactorings and how you can configure keyboard shortcuts for individual refactorings.

Available TypeScript refactorings include:

* Extract to method or function - Extract the selected statements or expressions to either a new method or a new function in the file.

Triggering the extract method refactoring on a selection

   After selecting the Extract to method or Extract to function refactoring, enter the name of the extracted method/function.

* Extract to constant - Extract the selected expression to a new constant in the file.

Extracting a constant from a selection

* Extract type to interface or type alias - Extract the selected complex type to either an interface or a type alias.

Extract an inline type to an interface

* Move to new file - Move one or more classes, functions, constants, or interfaces in the top-level scope of the file to a new file. The new file's name is inferred from the selected symbol's name.

Moving a class to a new file

* Convert between named imports and namespace imports - Convert between named imports (import { Name } from './foo') and namespace imports (import * as foo from './foo').

Converting a named import to a namespace import

* Convert between default export and named export - Convert from using an export default and having a named export (export const Foo = ...).

* Convert parameters to destructured object - Rewrite a function that takes a long list of arguments to take a single arguments object.

* Generate get and set accessors - Encapsulate a selected class property by generating a getter and setter for it.

Generating getters and setters from class property

## Refactoring (cont. 1)

* Infer function return types - Adds explicit return type annotations to functions.

The Infer function return type refactoring in action

* Add/remove braces from arrow function - Converts single line arrow function to multiline and back.

## Quick Fixes

Quick Fixes are suggested edits that address simple coding errors. Example Quick Fixes include:

* Adding a missing this to a member access.
* Fixing a misspelled property name.
* Removing unreachable code or unused imports
* Declaring

When you move your cursor on to a TypeScript error, VS Code shows a light bulb that indicates that Quick Fixes are available. Click the light bulb or press kb(editor.action.quickFix) to show a list of available Quick Fixes and refactorings.

Additionally, Code Action Widget: Include Nearby Quick Fixes (editor.codeActionWidget.includeNearbyQuickFixes) is a setting that is enabled on default, which will activate the nearest Quick Fix in a line from kb(editor.action.quickFix) (command ID editor.action.quickFix), no matter where your cursor is in that line.

The command highlights the source code that will be refactored or fixed with Quick Fixes. Normal Code Actions and non-fix refactorings can still be activated at the cursor location.
