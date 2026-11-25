---
title: "Refactoring"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Refactoring."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring-2.md
---

# Refactoring

> Source: https://code.visualstudio.com/docs/editing/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Refactoring.

[Source code refactoring](https://en.wikipedia.org/wiki/Code_refactoring) can improve the quality and maintainability of your project by restructuring your code, while not modifying the runtime behavior. Visual Studio Code supports refactoring operations (*refactorings*) such as [Extract Method](https://refactoring.com/catalog/extractMethod.html) and [Extract Variable](https://refactoring.com/catalog/extractVariable.html) to improve your codebase from within the editor.

refactoring hero image

For example, a common refactoring used to avoid duplicating code (a maintenance headache) is the [Extract Method](https://refactoring.com/catalog/extractMethod.html) refactoring, where you select source code and pull it out into its own shared method, so that you can reuse the code elsewhere.

Refactorings are provided by a language service. VS Code has built-in support for TypeScript and JavaScript refactoring through the [TypeScript](https://www.typescriptlang.org/) language service. Refactoring support for other programming languages is enabled through VS Code [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) that contribute language services.

The UI elements and VS Code commands for refactoring are the same across the different languages. This article demonstrates refactoring support in VS Code with the TypeScript language service.

## Code Actions = Quick Fixes and refactorings

In VS Code, Code Actions can provide both refactorings and Quick Fixes for detected issues (highlighted with red squiggles). When the cursor is on a squiggle or on a selected text region, VS Code shows a light bulb icon in the editor to indicate that a Code Action is available. If you select the Code Action light bulb or use the Quick Fix command kb(editor.action.quickFix), the Quick Fixes and refactorings control is presented.

If you prefer to only see refactorings without Quick Fixes, then you can use the Refactor command (kb(editor.action.refactor)).

>Note: You can completely disable Code Action lightbulbs in the editor with the editor.lightbulb.enable [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). You can still open Quick Fixes through Quick Fix command and kb(editor.action.quickFix) keyboard shortcut.

## Code Actions on save

With the setting(editor.codeActionsOnSave) setting, you can configure a set of Code Actions that are automatically applied when you save a file, for example to organize imports. Based on your workspace files and active extensions, IntelliSense provides a list of available Code Actions.

Screenshot of settings.json, showing IntelliSense suggestions for the editor.codeActionsOnSave setting.

You can configure one or more Code Actions for setting(editor.codeActionsOnSave). The Code Actions are then run in the order they're listed.

The following example shows how to configure multiple Code Actions on save:

```json
// On explicit save, run sortImports source action. On auto save (window or focus change), run organizeImports source action.
"editor.codeActionsOnSave": {
    "source.organizeImports": "always",
    "source.sortImports": "explicit",
},
```

The following values are supported for each Code Action:

* explicit (default): Triggers Code Actions when explicitly saved
* always: Triggers Code Actions when explicitly saved and on Auto Saves from window or focus changes
* never: Never triggers Code Actions on save

> [!NOTE]
> Although true and false are still valid configuration values at the moment, they will be deprecated in favor of explicit, always, and never.
