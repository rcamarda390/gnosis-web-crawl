---
title: "Refactoring C++ code: Quick Fixes/Code Actions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Refactoring C++ code: Quick Fixes/Code Actions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-refactoring.md
---

# Refactoring C++ code

> Source: https://code.visualstudio.com/docs/cpp/cpp-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Refactoring C++ code: Quick Fixes/Code Actions.

## Quick Fixes/Code Actions

The C/C++ extension provides C/C++ specific suggestions for how to fix and improve your C++ code based on your code context. View these suggestions either by hovering over a symbol and selecting the QuickFix link, or by selecting a code action (light bulb) as it appears next to your code. For example, if a section of code can be extracted to a method, selecting the light bulb icon shows Extract to method. Other than the features mentioned above, the C/C++ extension provides quick fixes/code actions in the following situations:

### Add missing header files

If there is an unknown symbol in your C++ code and the C/C++ Extension identifies the correct header file in your workspace, there is now a quick fix available. Select the quick fix and the necessary header file include will be added to the top of your current C++ file.

Add Missing Include in code using a code action

## Next steps

Read on to find out about:

* [C++ Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-ide.md)
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
* [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - use tasks to build your project and more
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - find out how to use the debugger with your project

If you have any other questions or run into any issues, please file an issue on [GitHub](https://github.com/microsoft/vscode-cpptools/issues). You might be asked to provide logging information from the extension to help diagnose the issue. See [C/C++ extension logging](https://code.visualstudio.com/docs/cpp/enable-logging-cpp.md) for help on providing extension logs.
