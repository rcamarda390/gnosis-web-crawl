---
title: "Editing and Navigating C++ Code: Go to definition"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-ide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Editing and Navigating C++ Code: Go to definition."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-ide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-ide-2.md
---

# Editing and Navigating C++ Code

> Source: https://code.visualstudio.com/docs/cpp/cpp-ide.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Editing and Navigating C++ Code: Go to definition.

## Go to definition

Use the Go to Definition feature to quickly navigate to where a symbol is defined in your source code. Select a symbol in your source code and then press kb(editor.action.revealDefinition), or right-click and choose Go to Definition from the context menu. When there's only one definition of the symbol, you are navigated directly to its location, otherwise the competing definitions are displayed in a peek window as described in the previous section.

If no definitions can be found for the symbol you selected, the C/C++ extension automatically searches for a declaration of the symbol.

## Go to declaration

Use the Go to Declaration feature to navigate to the location where a symbol is declared in your source code. This feature functions the same as Go to Definition, but for declarations. Select a symbol in your source code, right-click, and choose Go to Declaration from the context menu. This navigates you to the location of the symbol's declaration.

## Go to references

Use the Go to References feature to understand how often and where a symbol is referenced in your source code. Select a symbol in your source code and press kb(editor.action.goToReferences) or right-click and choose Go to References from the context menu. If any references are found, they are displayed in a peek window.

## Go to type definition

Use the Go to Type Definition feature to jump to where a type is defined in your source code. Select a type in your source code, right-click to open the context menu, and choose Go to Type Definition.

## Next steps

Read on to find out about:

* [Debugging C++ Code](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug.md)
* [Configure IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense.md)
* [Configure VS Code for MSVC](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-msvc.md)
* [Configure VS Code for Mingw-w64 and GCC](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw.md)
* [Configure VS Code for macOS](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac.md)
* [Basic Editing in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md)
* [Code Navigation in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md)
* [Tasks in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md)

If you have any other questions or run into any issues, please file an issue on [GitHub](https://github.com/microsoft/vscode-cpptools/issues). You might be asked to provide logging information from the extension to help diagnose the issue. See [C/C++ extension logging](https://code.visualstudio.com/docs/cpp/enable-logging-cpp.md) for help on providing extension logs.
