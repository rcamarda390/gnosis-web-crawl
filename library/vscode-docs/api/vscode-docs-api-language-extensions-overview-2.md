---
title: "Language Extensions Overview: Language Server Protocol"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Extensions Overview: Language Server Protocol."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-overview.md
---

# Language Extensions Overview

> Source: https://code.visualstudio.com/api/language-extensions/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Extensions Overview: Language Server Protocol.

## Language Server Protocol

By standardizing the communication between a Language Server (a static code analysis tool) and a Language Client (usually a source code editor), the [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) allows extension authors to write one code analysis program and reuse it in multiple editors.

In the [Programmatic Language Features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md) listing, you can find a listing of all VS Code language features and how they map to the [Language Server Protocol Specification](https://microsoft.github.io/language-server-protocol/specification).

We offer an in-depth guide that explains how to implement a Language Server extension in VS Code:

- [Language Server Extension Guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md)

multi-editor

## Special cases

### Multi-root workspace support

When the user opens a [multi-root workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md), you might need to adapt your Language Server extensions accordingly. This topic discusses multiple approaches to supporting multi-root workspaces.

### Embedded languages

Embedded languages are common in web development. For example, CSS/JavaScript inside HTML, and GraphQL inside JavaScript/TypeScript. The [Embedded languages](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-embedded-languages.md) topic discusses how you can make language features available to embedded languages.
