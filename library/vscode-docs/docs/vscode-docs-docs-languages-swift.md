---
title: "Swift in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/swift.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Swift in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-swift-2.md
---

# Swift in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/swift.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Swift in Visual Studio Code.

[Swift](https://www.swift.org) is a general-purpose programming language that's approachable for newcomers and powerful for experts.
It is fast, modern, safe, and a joy to write. This topic goes into detail about setting up and using Swift within Visual Studio Code, with the [swiftlang.swift-vscode](https://marketplace.visualstudio.com/items?itemName=swiftlang.swift-vscode) extension.

The Swift extension includes:

- Syntax highlighting and code completion
- Code navigation features such as Go to Definition and Find All References
- Refactoring and quick fixes to code
- Package management and tasks with support for Swift Package Manager
- Rich support for debugging
- Testing with XCTest or Swift Testing frameworks

The Swift extension is designed to support the following projects:

- Swift Package Manager projects (e.g. using a Package.swift)
- Projects that can generate a compile_commands.json (e.g. using CMake)

## Install the extension

1. First, install Swift. If you do not already have Swift installed on your system, see the
   [Getting Started Guide on Swift.org](https://www.swift.org/getting-started/).
2. Download and install [Visual Studio Code](https://code.visualstudio.com/Download).
3. Install the Swift extension from the
   [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=swiftlang.swift-vscode)
   or directly from within the VS Code extensions pane.

Installing the swift-vscode extension from the extensions pane

## Create a new Swift project

To create a new Swift project, you can use the Swift: Create New Project... command in
the Swift extension to guide you through the process. You can find this command by opening
the Command Palette and following the instructions below.

- For macOS: kbstyle(CMD+Shift+P)
- Other platforms: kbstyle(Ctrl+Shift+P)

Create New Project command showing available project templates

1. Choose the type of project you'd like to create from the list of templates.
2. Choose the directory where the project will be stored.
3. Give your project a name.
4. Open the newly created project. You will be prompted to open the project in
   the current window, a new window, or add it to the current workspace. The
   default behavior can be configured by using the
   swift.openAfterCreateNewProject setting.

## Language features

The Swift extension uses [SourceKit LSP](https://github.com/apple/sourcekit-lsp)
to power language features. SourceKit LSP provides the following features in the
editor. Use these links to see the VS Code documentation for each topic:

- [Code completion](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md)
- [Go to definition](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md)
- [Find all references](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md)
- [Rename refactoring](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md)
- [Diagnostics](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md)
- [Quick Fixes](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md)

SourceKit LSP also provides code actions to automate common tasks. Code actions in VS Code
appear as a light bulb near the editor margin (see the below screenshot for an
example of this). Clicking on the light bulb will show you the available actions
which can include:

- Adding targets to your Package.swift
- Converting JSON to protocols
- Adding documentation to your functions

Package swift actions

> [!IMPORTANT]
> Prior to Swift 6.1 you must perform a swift build command on your project either
> on the command line or using a task in VS Code before language features can be used.
> This populates the index in SourceKit-LSP.
