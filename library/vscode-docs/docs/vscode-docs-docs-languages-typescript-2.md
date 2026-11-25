---
title: "TypeScript in Visual Studio Code: Errors and warnings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/typescript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use TypeScript in Visual Studio Code: Errors and warnings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript-3.md
---

# TypeScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/typescript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use TypeScript in Visual Studio Code: Errors and warnings.

## Errors and warnings

The TypeScript language service will analyze your program for coding problems and report errors and warnings:

* In the Status bar, there is a summary of all errors and warnings counts.
* You can click on the summary or press kb(workbench.actions.view.problems) to display the PROBLEMS panel with a list of all current errors.
* If you open a file that has errors or warnings, they will be rendered inline with the text and in the overview ruler.

Error in the editor and Problems panel

To loop through errors or warnings in the current file, you can press kb(editor.action.marker.nextInFiles) or kb(editor.action.marker.prevInFiles) which will show an inline zone detailing the problem and possible Code Actions (if available):

Error inline in the editor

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

## Refactoring

VS Code includes some handy refactorings for TypeScript such as Extract function and Extract constant. Just select the source code you'd like to extract and then click on the light bulb in the gutter or press (kb(editor.action.quickFix)) to see available refactorings.

TypeScript refactoring

See [Refactoring TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring.md) for more information about refactorings and how you can configure keyboard shortcuts for individual refactorings.

### Rename

One of the simplest refactorings is to rename a method or variable. Press kb(editor.action.rename) to rename the symbol under the cursor across your TypeScript project:

Renaming a method

## Debugging

VS Code comes with great debugging support for TypeScript, including support for sourcemaps. Set breakpoints, inspect objects, navigate the call stack, and execute code in the Debug Console. See [Debugging TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging.md) and the overall [Debugging topic](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) to learn more.

### Debug client side

You can debug your client-side code using a browser debugger such as the [built-in Edge and Chrome debugger](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md), or the [Debugger for Firefox](https://marketplace.visualstudio.com/items?itemName=hbenl.vscode-firefox-debug).

### Debug server side

Debug Node.js in VS Code using the built-in debugger. Setup is easy and there is a [Node.js debugging tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md) to help you.

<video src="images/javascript/debug_data_inspection.mp4" title="Video showing debug data inspection." autoplay loop controls muted></video>
