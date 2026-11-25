---
title: "JavaScript in Visual Studio Code: Update imports on file move"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use JavaScript in Visual Studio Code: Update imports on file move."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-4.md
---

# JavaScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/javascript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JavaScript in Visual Studio Code: Update imports on file move.

## Update imports on file move

When you move or rename a file that is imported by other files in your JavaScript project, VS Code can automatically update all import paths that reference the moved file:

<video src="images/javascript/update-imports.mp4" placeholder="images/javascript/update-imports-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

The setting(js/ts.updateImportsOnFileMove.enabled) setting controls this behavior. Valid settings values are:

* "prompt" - The default. Asks if paths should be updated for each file move.
* "always" - Always automatically update paths.
* "never" - Do not update paths automatically and do not prompt.

## Formatting

VS Code's built-in JavaScript formatter provides basic code formatting with reasonable defaults.

The js/ts.format.* [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) configure the built-in formatter. Or, if the built-in formatter is getting in the way, set "js/ts.format.enable" to false to disable it.

For more specialized code formatting styles, try installing one of the JavaScript formatting extensions from the [Marketplace](https://marketplace.visualstudio.com/vscode).

## JSX and auto closing tags

All of VS Code's JavaScript features also work with [JSX](https://reactjs.org/docs/introducing-jsx.html):

JSX IntelliSense

You can use JSX syntax in both normal *.js files and in *.jsx files.

VS Code also includes JSX-specific features such as autoclosing of JSX tags:

<video src="images/javascript/tag-complete.mp4" placeholder="images/javascript/tag-complete-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

Set "js/ts.autoClosingTags" to false to disable JSX tag closing.

## Code navigation

Code navigation lets you quickly navigate JavaScript projects.

* Go to Definition kb(editor.action.revealDefinition) - Go to the source code of a symbol definition.
* Peek Definition kb(editor.action.peekDefinition) - Bring up a Peek window that shows the definition of a symbol.
* Go to References kb(editor.action.goToReferences) - Show all references to a symbol.
* Go to Type Definition - Go to the type that defines a symbol. For an instance of a class, this will reveal the class itself instead of where the instance is defined.

You can navigate via symbol search using the Go to Symbol commands from the Command Palette (kb(workbench.action.showCommands)).

* Go to Symbol in File kb(workbench.action.gotoSymbol)
* Go to Symbol in Workspace kb(workbench.action.showAllSymbols)

## Rename

Press kb(editor.action.rename) to rename the symbol under the cursor across your JavaScript project:

Renaming a variable

## Refactoring

VS Code includes some handy refactorings for JavaScript such as Extract function and Extract constant. Just select the source code you'd like to extract and then click on the lightbulb in the gutter or press (kb(editor.action.quickFix)) to see available refactorings.

JavaScript refactoring

Available refactorings include:

* Extract to method or function.
* Extract to constant.
* Convert between named imports and namespace imports.
* Move to new file.

See [Refactorings](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md) for more information about refactorings and how you can configure keyboard shortcuts for individual refactorings.

Additionally, Code Action Widget: Include Nearby Quick Fixes (setting(editor.codeActionWidget.includeNearbyQuickFixes)) is a setting that is enabled on default, which will activate the nearest Quick Fix in a line from kb(editor.action.quickFix) (command ID editor.action.quickFix), no matter where your cursor is in that line.

The command highlights the source code that will be refactored or fixed with Quick Fixes. Normal Code Actions and non-fix refactorings can still be activated at the cursor location.
