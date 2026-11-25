---
title: "JavaScript in Visual Studio Code: JSDoc support"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use JavaScript in Visual Studio Code: JSDoc support."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-3.md
---

# JavaScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/javascript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JavaScript in Visual Studio Code: JSDoc support.

## JSDoc support

VS Code understands many standard [JSDoc](https://jsdoc.app) annotations, and uses these annotations to provide rich IntelliSense. You can optionally even use the type information from JSDoc comments to type check your JavaScript.

<video src="images/javascript/jsdoc-autofill.mp4" placeholder="images/javascript/jsdoc-autofill-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

Quickly create JSDoc comments for functions by typing / before the function declaration, and select the JSDoc comment** snippet suggestion:

To disable JSDoc comment suggestions, disable the setting(js/ts.suggest.jsdoc.enabled) setting.

## Hover Information

Hover over a JavaScript symbol to quickly see its type information and relevant documentation.

Hovering over a JavaScript variable to see its type information

The kb(editor.action.showHover) keyboard shortcut shows this hover information at the current cursor position.

## Signature Help

As you write JavaScript function calls, VS Code shows information about the function signature and highlights the parameter that you are currently completing:

Signature help for some DOM methods

Signature help is shown automatically when you type a ( or , within a function call. Press kb(editor.action.triggerParameterHints)  to manually trigger signature help.

## Auto imports

Automatic imports speed up coding by suggesting available variables throughout your project and its dependencies. When you select one of these suggestions, VS Code automatically adds an import for it to the top of the file.

Just start typing to see suggestions for all available JavaScript symbols in your current project. Auto import suggestions show where they will be imported from:

Global symbols are shown in the suggestion list

If you choose one of these auto import suggestions, VS Code adds an import for it.

In this example, VS Code adds an import for Button from [material-ui](https://material-ui.com) to the top of the file:

After selecting a symbol from a different file, an import is added for it automatically

To disable auto imports, set "js/ts.suggest.autoImports" to false.

> [!TIP]
> VS Code tries to infer the best import style to use. You can explicitly configure the preferred quote style and path style for imports added to your code with the setting(js/ts.preferences.quoteStyle) and setting(js/ts.preferences.importModuleSpecifier) settings.

### Add imports on paste

When you copy and paste code between editors, VS Code can automatically add imports when the code is pasted. When you paste code that contains an undefined symbol, a paste control is shown that lets you choose between pasting as plain text or to add imports.

<video src="images/javascript/jsts-update-imports-paste.mp4" title="Copy code from one editor to another shows the paste widget and results in adding imports when pasting. " autoplay loop controls muted></video>

This feature is enabled by default, but you can disable it by toggling the setting(js/ts.updateImportsOnPaste.enabled) setting.

You can make paste with imports the default behavior, without showing the paste control, by configuring the setting(editor.pasteAs.preferences) setting. Include text.updateImports.jsts or text.updateImports to always add imports when pasting.

## Organize Imports

The Organize Imports Source Action sorts the imports in a JavaScript file and removes any unused imports:

<video src="images/javascript/organize-imports.mp4" placeholder="images/javascript/organize-imports-placeholder.png" autoplay loop controls muted>
    Sorry, your browser doesn't support HTML 5 video.
</video>

You can run Organize Imports from the Source Action context menu or with the kb(editor.action.organizeImports) keyboard shortcut.

Organize imports can also be done automatically when you save a JavaScript file by setting:

```json
"editor.codeActionsOnSave": {
    "source.organizeImports": "explicit"
}
```
