---
title: "Code Navigation: Breadcrumb keyboard navigation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/editingevolved.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Code Navigation: Breadcrumb keyboard navigation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved-3.md
---

# Code Navigation

> Source: https://code.visualstudio.com/docs/editing/editingevolved.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Code Navigation: Breadcrumb keyboard navigation.

## Breadcrumb keyboard navigation

To interact with breadcrumbs, use the Focus Breadcrumbs command or press kb(breadcrumbs.focusAndSelect). It will select that last element and open a dropdown that allows you to navigate to a sibling file or symbol. Use the kb(breadcrumbs.focusPrevious) and kb(breadcrumbs.focusNext) keyboard shortcuts to go to elements before or after the current element. When the dropdown appears, start typing - all matching elements will be highlighted and the best match will be selected for quick navigation.

You can also interact with breadcrumbs without the dropdown. Press kb(breadcrumbs.focus) to focus the last element, use kb(breadcrumbs.focusPrevious) and kb(breadcrumbs.focusNext) to navigate, and use kb(breadcrumbs.revealFocused) to reveal the element in the editor.

## Go to Definition

If a [language](https://code.visualstudio.com/docs/languages/overview.md) supports it, you can go to the definition of a symbol by pressing kb(editor.action.revealDefinition).

If you press kbstyle(Ctrl) and hover over a symbol, a preview of the declaration will appear:

Ctrl Hover

> Tip: You can jump to the definition with kbstyle(Ctrl+Click) or open the definition to the side with kbstyle(Ctrl+Alt+Click).

## Go to Type Definition

Some [languages](https://code.visualstudio.com/docs/languages/overview.md) also support jumping to the type definition of a symbol by running the Go to Type Definition command from either the editor context menu or the Command Palette. This will take you to the definition of the type of a symbol. The command editor.action.goToTypeDefinition is not bound to a keyboard shortcut by default but you can add your own custom [keybinding](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md).

## Go to Implementation

[Languages](https://code.visualstudio.com/docs/languages/overview.md) can also support jumping to the implementation of a symbol by pressing kb(editor.action.goToImplementation). For an interface, this shows all the implementors of that interface and for abstract methods, this shows all concrete implementations of that method.

## Go to Symbol

You can navigate symbols inside a file with kb(workbench.action.gotoSymbol). By typing kbstyle(:) the symbols will be grouped by category. Press kbstyle(Up) or kbstyle(Down) and navigate to the place you want.

Go to Symbol

## Open symbol by name

Some languages support jumping to a symbol across files with kb(workbench.action.showAllSymbols). Type the first letter of a type you want to navigate to, regardless of which file contains it, and press kbstyle(Enter).

Open symbol by name

## Peek

We think there's nothing worse than a big context switch when all you want is to quickly check something. That's why we support peeked editors. When you execute a Go to References search (via kb(editor.action.goToReferences)), or a Peek Definition (via kb(editor.action.peekDefinition)), we embed the result inline:

Peek References

You can navigate between different references in the peeked editor and make quick edits right there. Clicking on the peeked editor filename or double-clicking in the result list will open the reference in the outer editor.

> Tip: Additionally, the peek window is closed if you press kbstyle(Escape) or double-click in the peek editor region. You can disable this behavior with the setting(editor.stablePeek) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Bracket matching

Matching brackets will be highlighted as soon as the cursor is near one of them.

Bracket Matching

> Tip: You can jump to the matching bracket with kb(editor.action.jumpToBracket)

### Bracket Pair Colorization

Matching bracket pairs can also be colorized by setting setting(editor.bracketPairColorization.enabled) to true.

Bracket Pair Colorization

All colors are themeable and up to six colors can be configured.

You can use setting(workbench.colorCustomizations) to override these theme-contributed colors in your settings:

```json
"workbench.colorCustomizations": {
    "editorBracketHighlight.foreground1": "#FFD700",
    "editorBracketHighlight.foreground2": "#DA70D6",
    "editorBracketHighlight.foreground3": "#179fff",
},
```
