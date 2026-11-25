---
title: "Keyboard shortcuts for Visual Studio Code: Keyboard layout-independent bindings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/keybindings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Keyboard shortcuts for Visual Studio Code: Keyboard layout-independent bindings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-7.md
---

# Keyboard shortcuts for Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/keybindings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Keyboard shortcuts for Visual Studio Code: Keyboard layout-independent bindings.

## Keyboard layout-independent bindings

Using scan codes, it is possible to define keyboard shortcuts that do not change with the change of the keyboard layout. For example:

```json
{ "key": "cmd+[Slash]", "command": "editor.action.commentLine",
                           "when": "editorTextFocus" }
```

Accepted scan codes:

* kbstyle([F1]-[F19]), kbstyle([KeyA]-[KeyZ]), kbstyle([Digit0]-[Digit9])
* kbstyle([Backquote]), kbstyle([Minus]), kbstyle([Equal]), kbstyle([BracketLeft]), kbstyle([BracketRight]), kbstyle([Backslash]), kbstyle([Semicolon]), kbstyle([Quote]), kbstyle([Comma]), kbstyle([Period]), kbstyle([Slash])
* kbstyle([ArrowLeft]), kbstyle([ArrowUp]), kbstyle([ArrowRight]), kbstyle([ArrowDown]), kbstyle([PageUp]), kbstyle([PageDown]), kbstyle([End]), kbstyle([Home])
* kbstyle([Tab]), kbstyle([Enter]), kbstyle([Escape]), kbstyle([Space]), kbstyle([Backspace]), kbstyle([Delete])
* kbstyle([Pause]), kbstyle([CapsLock]), kbstyle([Insert])
* kbstyle([Numpad0]-[Numpad9]), kbstyle([NumpadMultiply]), kbstyle([NumpadAdd]), kbstyle([NumpadComma])
* kbstyle([NumpadSubtract]), kbstyle([NumpadDecimal]), kbstyle([NumpadDivide])

## when clause contexts

VS Code gives you precise control over when your keyboard shortcuts are enabled through the optional when clause.  If your keyboard shortcut doesn't have a when clause, the keyboard shortcut is globally available at all times. A when clause evaluates to either true or false for enabling keyboard shortcuts.

VS Code sets various context keys and specific values depending on what elements are visible and active in the VS Code UI. For example, the built-in Start Debugging command has the keyboard shortcut kb(workbench.action.debug.start), which is only enabled when there is an appropriate debugger available (context debuggersAvailable is true) and the editor isn't in debug mode (context inDebugMode is false):

Start Debugging when clause in the Keyboard Shorts editor

You can also view a keyboard shortcut's when clause directly in the default keybinding.json (Preferences: Open Default Keyboard Shortcuts (JSON)):

```json
{ "key": "f5",  "command": "workbench.action.debug.start",
                   "when": "debuggersAvailable && !inDebugMode" },
```

## Conditional operators

For when clause conditional expressions, the following conditional operators are useful for keyboard shortcuts:

| Operator | Symbol | Example |
| -------- | ------ | ------- |
| Equality | == | "editorLangId == typescript" |
| Inequality | != | "resourceExtname != .js" |
| Or | <code>\|\|</code> | "isLinux<code>\|\|</code>isWindows" |
| And | && | "textInputFocus && !editorReadonly" |
| Matches | =~ | "resourceScheme =~ /^untitled$\|^file$/" |

You can find the full list of when clause conditional operators in the [when clause contexts](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) reference.

## Available contexts

You can find some of the available when clause contexts in the [when clause context reference](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md).

The list there isn't exhaustive and you can find other when clause contexts by searching and filtering in the Keyboard Shortcuts editor (Preferences: Open Keyboard Shortcuts ) or reviewing the default keybindings.json file (Preferences: Open Default Keyboard Shortcuts (JSON)).

## Custom keyboard shortcuts for refactorings

The editor.action.codeAction command lets you configure keyboard shortcuts for specific [Refactorings](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md) (Code Actions). For example, the keyboard shortcut below triggers the Extract function refactoring Code Action:

```json
{
  "key": "ctrl+shift+r ctrl+e",
  "command": "editor.action.codeAction",
  "args": {
    "kind": "refactor.extract.function"
  }
}
```

This is covered in depth in the [Refactoring](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md) article, where you can learn about different kinds of Code Actions and how to prioritize them in the case of multiple possible refactorings.

## Related resources

* [VS Code default keyboard shortcuts reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-default-keybindings.md)
