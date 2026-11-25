---
title: "JavaScript in Visual Studio Code: Unused variables and unreachable code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use JavaScript in Visual Studio Code: Unused variables and unreachable code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-5.md
---

# JavaScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/javascript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JavaScript in Visual Studio Code: Unused variables and unreachable code.

## Unused variables and unreachable code

Unused JavaScript code, such as the else block of an if statement that is always true or an unreferenced import, is faded out in the editor:

Unreachable source code faded out

You can quickly remove this unused code by placing the cursor on it and triggering the Quick Fix command (kb(editor.action.quickFix)) or clicking on the lightbulb.

To disable fading out of unused code, set "editor.showUnused" to false. You can also disable fading of unused code only in JavaScript by setting:

```json
"[javascript]": {
    "editor.showUnused":  false
},
"[javascriptreact]": {
    "editor.showUnused":  false
},
```

## Code Actions on Save

The setting(editor.codeActionsOnSave) setting lets you configure a set of Code Actions that are run when a file is saved. For example, you can enable organize imports on save by setting:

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

You can also set setting(editor.codeActionsOnSave) to an array of Code Actions to execute in order.

Here are some source actions:

* "organizeImports" -  Enables organize imports on save.
* "fixAll" - Auto Fix on Save computes all possible fixes in one round (for all providers including ESLint).
* "fixAll.eslint" -  Auto Fix only for ESLint.
* "addMissingImports" - Adds all missing imports on save.

See [Node.js/JavaScript](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md) for more information.

## Code suggestions

VS Code automatically suggests some common code simplifications such as converting a chain of .then calls on a promise to use async and await

<video src="images/javascript/code-suggestions-convert-async.mp4" placeholder="images/javascript/code-suggestions-convert-async-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

Set "js/ts.suggestionActions.enabled" to false to disable suggestions.

## Enhance completions with AI

GitHub Copilot can give you AI-powered inline suggestions that help you write code faster and smarter. GitHub Copilot provides suggestions for numerous languages and a wide variety of frameworks, and it works especially well for Python, JavaScript, TypeScript, Ruby, Go, C# and C++.Learn more about how to [get started with Copilot in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md).

Create a new file - you can use the File: New File command in the Command Palette (kbstyle(F1)).

In the JavaScript file, type the following function header:

```js
function calculateDaysBetweenDates(begin, end) {
```

Copilot will provide a suggestion like the following - use kbstyle(Tab) to accept the suggestion:

Copilot JavaScript ghost text suggestion
