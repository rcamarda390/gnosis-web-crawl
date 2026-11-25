---
title: "Rust in Visual Studio Code: Semantic syntax highlighting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/rust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Rust in Visual Studio Code: Semantic syntax highlighting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust-4.md
---

# Rust in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/rust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rust in Visual Studio Code: Semantic syntax highlighting.

## Semantic syntax highlighting

rust-analyzer is able to use [semantic syntax highlighting](https://github.com/microsoft/vscode/wiki/Semantic-Highlighting-Overview) and styling due to its rich understanding of a project source code. For example, you may have noticed that mutable variables are underlined in the editor.

Mutable variable underline in the editor

Being able to quickly tell which Rust variables are mutable or not can help your understanding of source code, but you can also change the styling with VS Code setting(editor.semanticTokenColorCustomizations) setting in your user [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

In settings.json, you would add:

```jsonc
{
  "editor.semanticTokenColorCustomizations": {
    "rules": {
      "*.mutable": {
        "fontStyle": "", // set to empty string to disable underline, which is the default
      },
    }
  },
}
```

You can learn more about rust-analyzer's semantic syntax customizations in the [Editor features](https://rust-analyzer.github.io/manual.html#editor-features) section of the rust-analyzer documentation.

## Code navigation

Code navigation features are available in the context menu in the editor.

* Go to Definition kb(editor.action.revealDefinition) - Go to the source code of the type definition.
* Peek Definition kb(editor.action.peekDefinition) - Bring up a Peek window with the type definition.
* Go to References kb(editor.action.goToReferences) - Show all references for the type.
* Show Call Hierarchy kb(editor.showCallHierarchy) - Show all calls from or to a function.

You can navigate via symbol search using the Go to Symbol commands from the Command Palette (kb(workbench.action.showCommands)).

* Go to Symbol in File - kb(workbench.action.gotoSymbol)
* Go to Symbol in Workspace - kb(workbench.action.showAllSymbols)

## Linting

The Rust toolset includes linting, provided by rustc and clippy, to detect issues with your source code.

linter warning about an unused variable

The rustc linter, enabled by default, detects basic Rust errors, but you can use [clippy](https://github.com/rust-lang/rust-clippy) to get more lints. To enable clippy integration in rust-analyzer, change the Rust-analyzer > Check: Command (rust-analyzer.check.command) setting to clippy instead of the default check. The rust-analyzer extension will now run cargo clippy when you save a file and display clippy warnings and errors directly in the editor and Problems view.

## Quick Fixes

When the linter finds errors and warnings in your source code, rust-analyzer can often provide suggested Quick Fixes (also called Code Actions), which are available via a light bulb hover in the editor. You can quickly open available Quick Fixes via the kb(editor.action.quickFix).

Additionally, Code Action Widget: Include Nearby Quick Fixes (setting(editor.codeActionWidget.includeNearbyQuickFixes)) is a setting that is enabled on default, which will activate the nearest Quick Fix in a line from kb(editor.action.quickFix) (command ID editor.action.quickFix), no matter where your cursor is in that line.

The command highlights the source code that will be refactored or fixed with Quick Fixes. Normal Code Actions and non-fix refactorings can still be activated at the cursor location.

Quick Fixes for greeting unused boolean variable

## Refactoring

Due to rust-analyzer's semantic understanding of your source code, it can also provide smart renames, across your Rust files. With your cursor on a variable, select Rename Symbol from the context menu, Command Palette, or via kb(editor.action.rename).

The rust-analyzer extension also supports other code refactorings and code generation, which the extension calls [Assists](https://rust-analyzer.github.io/manual.html#assists-code-actions).

Here are just a few of the refactorings available:

* Convert if statement to guarded return
* Inline variable
* Extract function
* Add return type
* Add import
