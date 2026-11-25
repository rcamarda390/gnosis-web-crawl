---
title: "Language Extensions Overview"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Extensions Overview."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-overview-2.md
---

# Language Extensions Overview

> Source: https://code.visualstudio.com/api/language-extensions/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Extensions Overview.

Visual Studio Code provides smart editing features for different programming languages through Language Extensions. VS Code doesn't provide built-in language support in the core editor but offers a set of APIs that enable rich language features.

For example, the [HTML](https://github.com/microsoft/vscode/tree/main/extensions/html) extension uses these APIs to show syntax highlighting for HTML files. Similarly, when you type console. and log shows up in IntelliSense, it is the [Typescript Language Features](https://github.com/microsoft/vscode/tree/main/extensions/typescript-language-features) extension at work.

VS Code bundles some of these extensions with the editor to provide you with rich language support from the start.

Language features can be roughly put into two categories:

## Declarative language features

Declarative language features are defined in configuration files. Examples include [html](https://github.com/microsoft/vscode/tree/main/extensions/html), [css](https://github.com/microsoft/vscode/tree/main/extensions/css) and [typescript-basic](https://github.com/microsoft/vscode/tree/main/extensions/typescript-basics) extensions bundled with VS Code, which offer a subset of the following Declarative Language Features:

- Syntax highlighting
- Snippet completion
- Bracket matching
- Bracket autoclosing
- Bracket autosurrounding
- Comment toggling
- Auto indentation
- Folding (by markers)
- File icon

We have three guides for writing Language Extensions that provide Declarative Language Features.

- [Syntax Highlight guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-syntax-highlight-guide.md): VS Code uses TextMate grammar for syntax highlighting. This guide will walk you through writing a simple TextMate grammar and converting it into a VS Code extension.
- [Snippet Completion guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-snippet-guide.md): This guide explains how to bundle a set of snippets into an extension.
- [Language Configuration guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-configuration-guide.md): VS Code allows extensions to define a language configuration for any programming language. This file controls basic editing features such as comment toggling, bracket matching/surrounding and region folding (legacy).

## File icon

You can define a default file icon for a contributed language under contributes.languages in package.json. File icon themes can use this icon as a fallback when they do not define their own icon for the language. Whether it is displayed depends on the theme's mappings and showLanguageModeIcons configuration.

```json
{
  "contributes": {
    "languages": [
      {
        "id": "myLanguage",
        "extensions": [".mylang"],
        "icon": {
          "light": "./icons/mylang-light.png",
          "dark": "./icons/mylang-dark.png"
        }
      }
    ]
  }
}
```

Learn more about file icon themes and how they consume language default icons in the [File Icon Theme guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme.md).

## Programmatic language features

Programmatic Language Features include autocompletion, error checking, and jump to definition. These features are often powered by a Language Server, a program that analyzes your project to provide the dynamic features.
One example is the [typescript-language-features](https://github.com/microsoft/vscode/tree/main/extensions/typescript-language-features) extension bundled in VS Code. It utilizes the [TypeScript Language Service](https://github.com/microsoft/TypeScript/wiki/Using-the-Language-Service-API) to offer Programmatic Language Features such as:

- Hover information ([vscode.languages.registerHoverProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md))
- Auto completion ([vscode.languages.registerCompletionItemProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md))
- Jump to definition ([vscode.languages.registerDefinitionProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md))
- Error checking
- Formatting
- Refactoring
- Folding

Here is a complete list of [Programmatic Language Features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md).

multi-ls
