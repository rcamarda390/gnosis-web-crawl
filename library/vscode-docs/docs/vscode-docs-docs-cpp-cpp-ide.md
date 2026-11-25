---
title: "Editing and Navigating C++ Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-ide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Editing and Navigating C++ Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-ide-2.md
---

# Editing and Navigating C++ Code

> Source: https://code.visualstudio.com/docs/cpp/cpp-ide.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Editing and Navigating C++ Code.

This article provides an overview of code editing and navigating features specific to the C/C++ extension. For more information about general editing and navigating in Visual Studio Code, see [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) and [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md).

## Editing C++ code

The source code editing features provided by the C/C++ extension are powerful tools for editing, formatting, and understanding your codebase.

## Identifying header files

To provide the best editing experience, the C++ extension needs to know where to find each header file that is referenced in your code. By default, the extension searches the current source directory, its subdirectories, and some platform-specific locations. If a referenced header file can't be found, a red squiggle is displayed underneath the #include directive.

To specify additional include directories,

1. Select an #include path that has no reference.
2. Select the light bulb that appears and choose Edit "includePath" setting, which opens the C/C++ extension's Settings editor.
3. Under the Include Path section, you can specify the paths for any additional include directories.

Process of adding a new header to the include path

## List members

When you type a member access symbol (. or ->), the editor displays a list of members. As you type more letters, the list is filtered in real time:

List members

## Code formatting

The C/C++ extension for Visual Studio Code supports source code formatting using [clang-format](https://clang.llvm.org/docs/ClangFormat.html) and vc_format. Both of these formatting options are included in the extension, with clang-format being the default.

You can format an entire file with Format Document (kb(editor.action.formatDocument)) or just the current selection with Format Selection (kb(editor.action.formatSelection)) in right-click context menu. You can also trigger formatting based on user gestures such as typing, saving, and pasting with the following [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md):

* editor.formatOnSave - to format when you save your file.
* editor.formatOnType - to format as you type (triggered on the kbstyle(;) character).

To learn more about formatting, see [Formatting](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md).

## Clang-format

By default, the clang-format style is set to file. This means that if a .clang-format file is found in your workspace, the settings specified in the file are used as the formatting reference. Otherwise formatting is based on the default style specified in the C_Cpp.clang_format_fallbackStyle [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

Currently, the default formatting style is Visual Studio, an approximation of the default code formatter in Visual Studio. It implies the following settings:

```json
UseTab: (VS Code current setting)
IndentWidth: (VS Code current setting)
BreakBeforeBraces: Allman
AllowShortIfStatementsOnASingleLine: false
IndentCaseLabels: false
ColumnLimit: 0
```

To use a different version of clang-format than the one that ships with the extension, change the C_Cpp.clang_format_path [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) to the path where the clang-format binary is installed.

For example, on the Windows platform, use:

```json
  "C_Cpp.clang_format_path": "C:\\Program Files (x86)\\LLVM\\bin\\clang-format.exe"
```

## vc_format

By default, if an .editorconfig file with relevant settings is identified near the code being formatted, the Visual C++ formatting engine is used instead of clang-format. Otherwise, navigate to the C_Cpp.formatting [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) and set it to vc_format to use the Visual C++ formatting engine.

## Enhanced semantic colorization

When IntelliSense is enabled, the Visual Studio Code C/C++ extension supports semantic colorization. For more information about setting colors for classes, functions, variables, and more, see [Enhanced colorization](https://code.visualstudio.com/docs/cpp/colorization-cpp.md). For more information on configuring IntelliSense, see [IntelliSense configuration](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense.md).

## Quick Info

You can hover over a symbol to see an inline view of its definition:

Quick info
