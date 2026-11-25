---
title: "Working with C&#35;"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/csharp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Working with C&#35;."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-csharp-2.md
---

# Working with C&#35;

> Source: https://code.visualstudio.com/docs/languages/csharp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Working with C&#35;.

The C# support in Visual Studio Code is optimized for cross-platform .NET development (see [working with .NET and VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-languages-dotnet.md) for another relevant article). Our focus with VS Code is to be a great editor for cross-platform C# development by providing a rich C# editing experience, AI-powered development, solution management, and integrated testing experiences

C# language within VS Code

For instructions on debugging .NET applications, see the [C# Dev Kit debugging documentation](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging.md).

## Installing C&#35; support

C# language support is provided with the [C# Dev Kit extension](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit). You can install it from within VS Code by searching for 'C# Dev Kit' in the Extensions view (kb(workbench.view.extensions)) or if you already have a project with C# files, VS Code will prompt you to install the extension as soon as you open a C# file.

For more information about the C# Dev Kit extension, see the [C# documentation](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-get-started.md).

## C&#35; Dev Kit

Visual Studio Code uses the power of [Roslyn](https://github.com/dotnet/roslyn) and [C# Dev Kit](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit) to offer an enhanced C# experience. We offer support for:

* .NET projects
* MSBuild projects
* C# scripts (CSX)

Supported .NET project types include:

* ASP.NET Core App
* ASP.NET Core Web API
* ASP.NET Core MVC Web App
* Blazor Web App
* Blazor Server App
* Blazor WebAssembly App
* Console App

And more.

To find a full list of supported project types within VS Code, open the Command Palette and search for .NET: New Project... This will display a full list of supported project types.

Supported Projects

When you open a Workspace that contains .NET solution files or project files, the Solution Explorer will automatically appear. If you have a single solution file (.sln file) in the workspace, the Solution Explorer will detect that file and automatically load it after the workspace is loaded. For more information on managing your C# projects in VS Code, look at the documentation on [Project Management](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-project-management.md).

## Editing Evolved

There is a lot to discover with C# and the editor, such as format on type, IntelliSense, the rename-refactoring, etc.

Right-click Menu

For more information on the C# Dev Kit editing features, go to the [Navigate and Edit documentation](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-navigate-edit.md). For a full description of VS Code editing features, go to the [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) and [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) documentation.

Here are a few highlights...

## IntelliSense

IntelliSense just works: hit kb(editor.action.triggerSuggest) at any time to get context specific suggestions.

IntelliSense

## Enhance completions with AI

GitHub Copilot provides coding suggestions as you type in your editor. You can also ask Copilot coding-related questions, such as how best to code something, how to fix a bug, or how someone else's code works.

Learn how to get started with [AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Snippets for C&#35;

For information on snippets in C# Dev Kit, go to the [Navigate and Edit documentation](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-navigate-edit.md). There are also several built-in snippets included in VS Code that will come up as you type or you can press kb(editor.action.triggerSuggest) (Trigger Suggest) and we will give you a context specific list of suggestions.

Snippets

>Tip: You can add in your own User Defined Snippets for C#. Take a look at [User Defined Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) to find out how.

## Search for Symbols

There are also features outside the editor. One is the ability to search for symbols from wherever you are. Hit kb(workbench.action.showAllSymbols), start typing, and see a list of matching C# symbols. Select one and you'll be taken straight to its code location.

Symbols
