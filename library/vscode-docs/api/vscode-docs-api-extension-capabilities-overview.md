---
title: "Extension Capabilities Overview"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-capabilities/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Capabilities Overview."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-overview-2.md
---

# Extension Capabilities Overview

> Source: https://code.visualstudio.com/api/extension-capabilities/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Capabilities Overview.

Visual Studio Code offers many ways for extensions to extend its capabilities. It can sometimes be hard to find the right [Contribution Points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) and [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) to use. This topic splits extension capabilities into a few categories. Each category describes:

- Some functionalities your extension could use
- Links to more detailed topics for using these functionalities
- A few extension ideas

However, we also impose restrictions upon extensions to ensure the stability and performance of VS Code. For example, extensions cannot access the DOM of VS Code UI.

## Common Capabilities

[Common Capabilities](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-common-capabilities.md) are core pieces of functionality that you can use in any extension.

Some of these capabilities include:

- Registering commands, configurations, keybindings, or context menu items.
- Storing workspace or global data.
- Displaying notification messages.
- Using Quick Pick to collect user input.
- Open the system file picker to let users select files or folders.
- Use the Progress API to indicate long-running operations.

## Theming

[Theming](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-theming.md) controls the look of VS Code, both the colors of source code in the editor and the colors of the VS Code UI. If you've ever wanted to make it look like you're coding the Matrix by making VS Code different shades of green, or just wanted to create the ultimate, minimalist grayscale workspace, then themes are for you.

Extension Ideas

- Change colors of your source code.
- Change colors of the VS Code UI.
- Port an existing TextMate theme to VS Code.
- Add custom file icons.

## Declarative Language Features

[Declarative Language Features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-overview.md) adds basic text editing support for a programming language such as bracket matching, auto-indentation and syntax highlighting. This is done declaratively, without writing any code. For more advanced language features, like IntelliSense or debugging, see Programmatic Language Features.

Extension Ideas

- Bundle common JavaScript snippets into an extension.
- Tell VS Code about a new programming language.
- Add or replace the grammar for a programming language.
- Extend an existing grammar with grammar injections.
- Port an existing TextMate grammar to VS Code.

## Programmatic Language Features

[Programmatic Language Features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-overview.md) add rich programming language support such as Hovers, Go to Definition, diagnostic errors, IntelliSense and CodeLens. These language features are exposed through the [vscode.languages.*](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API. An extension can either use these APIs directly, or write a Language Server and adapt it to VS Code using the VS Code [Language Server library](https://github.com/microsoft/vscode-languageserver-node).

Although we provide a listing of [language features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md) and their intended usage, nothing prevents you from using these APIs creatively. For example, CodeLens and Hovers are a great way to present additional information inline, while diagnostic errors can be used to highlight spelling or code style errors.

Extension Ideas

- Add hovers that show sample usage of an API.
- Report spelling or linter errors in source code using diagnostics.
- Register a new code formatter for HTML.
- Provide rich, context-aware IntelliSense.
- Add folding, breadcrumbs and outline support for a language.
