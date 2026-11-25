---
title: "Refactoring TypeScript: Unused variables and unreachable code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Refactoring TypeScript: Unused variables and unreachable code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring.md
---

# Refactoring TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Refactoring TypeScript: Unused variables and unreachable code.

## Unused variables and unreachable code

Unused TypeScript code, such as the else block of an if statement that is always true or an unreferenced import, is faded out in the editor:

Unreachable source code faded out

You can quickly remove this unused code by placing the cursor on it and triggering the Quick Fix command (kb(editor.action.quickFix)) or clicking on the light bulb.

To disable fading out of unused code, set "editor.showUnused" to false. You can also disable fading of unused code only in TypeScript by setting:

```json
"[typescript]": {
    "editor.showUnused":  false
},
"[typescriptreact]": {
    "editor.showUnused":  false
},
```

## Organize Imports

The Organize Imports source code action sorts the imports in a TypeScript file and removes unused imports:

<video src="images/refactoring/organize-imports.mp4" placeholder="images/refactoring/organize-imports-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

You can run Organize Imports from the Source Action context menu or with the kb(editor.action.organizeImports) keyboard shortcut.

Organize imports can also be done automatically when you save a TypeScript file by setting:

```json
"editor.codeActionsOnSave": {
    "source.organizeImports": "explicit"
}
```

## Update imports on file move

When you move or rename a file that is imported by other files in your TypeScript project, VS Code can automatically update all import paths that reference the moved file.

The js/ts.updateImportsOnFileMove.enabled setting controls this behavior. Valid settings values are:

* "prompt" - The default. Asks if paths should be updated for each file move.
* "always" - Always automatically update paths.
* "never" - Do not update paths automatically and do not prompt.

## Code Actions on Save

The editor.codeActionsOnSave setting lets you configure a set of Code Actions that are run when a file is saved. For example, you can enable Organize Imports on save by setting:

```json
// On explicit save, run fixAll source action. On auto save (window or focus change), run organizeImports source action.
"editor.codeActionsOnSave": {
    "source.fixAll": "explicit",
    "source.organizeImports": "always",
}
```

As of today, the following enums are supported:
* explicit (default): Triggers Code Actions when explicitly saved. Same as true.
* always: Triggers Code Actions when explicitly saved and on Auto Saves from window or focus changes.
* never: Never triggers Code Actions on save. Same as false.

You can also set editor.codeActionsOnSave to an array of Code Actions to execute in order.

Here are some source actions:

* "organizeImports" -  Enables organize imports on save.
* "fixAll" - Auto Fix on Save computes all possible fixes in one round (for all providers including ESLint).
* "fixAll.eslint" -  Auto Fix only for ESLint.
* "addMissingImports" - Adds all missing imports on save.

See [TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial.md) for more information.

## Code suggestions

VS Code automatically suggests some common code simplifications such as converting a chain of .then calls on a promise to use async and await

<video src="images/refactoring/code-suggestions-convert-async.mp4" placeholder="images/refactoring/code-suggestions-convert-async-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

Set "js/ts.suggestionActions.enabled" to false to disable suggestions.

## Next steps

Read on to find out about:

* [Editing TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-editing.md) - Learn about VS Code editing features for TypeScript.
* [Debugging TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging.md) - Configure the debugger for your TypeScript project.
