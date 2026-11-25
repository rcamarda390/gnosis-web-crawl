---
title: "Using C++ Development Tools with GitHub Copilot Chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-devtools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Using C++ Development Tools with GitHub Copilot Chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-devtools-2.md
---

# Using C++ Development Tools with GitHub Copilot Chat

> Source: https://code.visualstudio.com/docs/cpp/cpp-devtools.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Using C++ Development Tools with GitHub Copilot Chat.

Refactoring and making updates in C++ code often requires tracking down edits across multiple files and having knowledge of your build configuration.

GitHub Copilot Chat can use the C++ tools built into VS Code to provide context-aware assistance for your C++ projects. By using code understanding and CMake tools, Copilot can understand your codebase structure, dependencies, and build configurations to give you more accurate, helpful, and fast responses.

This guide covers the available tools and how to use them effectively with AI agents to accomplish tasks such as:

- Navigate and understand complex C++ codebases
- Refactor code with full context awareness
- Configure and build projects efficiently

## Prerequisites

- [C/C++ DevTools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpp-devtools) extension
- [C/C++](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools) extension
- [CMake Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cmake-tools) extension

These extensions are available as part of the [C/C++ Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools-extension-pack).

You can enable/disable any of these tools at any point by navigating to the Tools option in chat and selecting the respective tool you'd like to enable/disable.

Screenshot showing the list of cpp tools in the chat tools Quick Pick.

> [!NOTE]
> Only enable relevant tools to your development workflow to avoid context bloat. You can disable other tools, such as tools installed through MCP, via the same dialog.

## C++ code understanding tools

The C++ extension provides tools that use language services to give Copilot Chat deep understanding of your code structure, symbols, and relationships. Ensure you have [configured with IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense.md) to take advantage of these tools.

To enable these tools, select the Enable Cpp Code Editing Tools setting in your VS Code user settings.

Screenshot of the Settings editor, showing the Enable Cpp Code Editing Tools setting.

## Get Symbol Information (GetSymbolInfo_CppTools)

What it does: Retrieves detailed information about symbols (functions, classes, variables, etc.) in your codebase, including their definitions, types, and documentation.

Example Use Case:
*Optimize memory performance and ensure non-breaking changes*

Screenshot of the Chat view, showing a prompt to refactor a symbol to be memory-safe, which invokes the get symbol info tool.

## Get Symbol References (GetSymbolReferences_CppTools)

What it does: Finds all references to a specific symbol throughout your codebase, showing where functions, classes, or variables are used.

Example Use Case:
*Add additional functionality to existing functions*

Screenshot of the Chat view, showing a prompt to update an existing function and add a parameter for logging, which invokes the get symbol references tool.

> [!NOTE]
> You can control the maximum number of symbol references returned by the tool by adjusting the symbol references limit setting in VS Code.
>
> Screenshot of the Settings editor, showing the symbol references limit setting.

## Get Symbol Call Hierarchy (GetSymbolCallHierarchy_CppTools)

What it does: Shows the call hierarchy for functions, revealing both incoming calls (who calls this function) and outgoing calls (what this function calls).

Example Use Case:
*Dependency analysis for module migration*

Screenshot of the Chat view, showing a prompt to migrate a module into a separate library and thus requesting a dependency analysis, which invokes the get symbol call hierarchy tool.

## CMake Tools Integration

CMake tools allow Copilot Chat to understand your build configuration, targets, and dependencies, enabling build-aware assistance.

## CMake Build (Build_CMakeTools)

What it does: Builds your CMake project using the current configuration and selected target.

Example Use Case:
*Resolving build errors*

Screenshot of the Chat view, showing a prompt to resolve build errors, which invokes the CMake build tool.
