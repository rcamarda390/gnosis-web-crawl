---
title: "Virtual Workspaces: What are the expectations for language support with virtual workspaces?"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/virtual-workspaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Virtual Workspaces: What are the expectations for language support with virtual workspaces?."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-virtual-workspaces.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-virtual-workspaces-2.md
---

# Virtual Workspaces

> Source: https://code.visualstudio.com/api/extension-guides/virtual-workspaces.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Virtual Workspaces: What are the expectations for language support with virtual workspaces?.

## What are the expectations for language support with virtual workspaces?

It's not realistic that all extensions be able to fully work with virtual resources. Many extensions use external tools that require synchronous file access and files on disk. It's therefore fine to only provide limited functionality, such as the Basic and the Single-file support as listed below.

A. Basic language support:

* TextMate tokenization and colorization
* Language-specific editing support: bracket pairs, comments, on enter rules, folding markers
* Code snippets

B. Single-file language support:

* Document symbols (outline), folding, selection ranges
* Document highlights, semantic highlighting, document colors
* Completions, hovers, signature help, find references/declarations based on symbols on the current file and on static language libraries
* Formatting, linked editing
* Syntax validation and same-file semantic validation and Code Actions

C. Cross-file, workspace-aware language support:

* References across files
* Workspace symbols
* Validation of all files in the workspace/project

The rich language extensions that ship with VS Code (TypeScript, JSON, CSS, HTML, Markdown) are limited to single-file language support when working on virtual resources.

## Disabling a language extension

If working on a single file is not option, language extensions can also decide to disable the extension when in a virtual workspace.

If your extension provides both grammars and rich language support that needs to be disabled, the grammars will also be disabled. To avoid this, you can create a basic language extension (grammars, language configuration, snippets) separate from the rich language support and have two extensions.

* The basic language extension has "virtualWorkspaces": true and provides the language ID, configuration, grammar, and snippets.
* The rich language extension has "virtualWorkspaces": false and contains the main file. It contributes language support, commands, and has an extension dependency (extensionDependencies) on the basic language extension. The rich language extension should keep the extension ID of the established extension, so the user can continue to have the full functionality by installing a single extension.

You can see this approach with the built-in language extensions, such as JSON, which consists of a JSON extension and a JSON language feature extension.

This separation also helps with [Untrusted Workspaces](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md) running in [Restricted Mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md). Rich language extensions often require trust while basic language features can run in any setup.

## Language selectors

When registering a provider for a language feature (for example, completions, hovers, Code Actions, etc.) make sure to specify the schemes the provider supports:

```ts
return vscode.languages.registerCompletionItemProvider({ language: 'typescript', scheme: 'file' }, {
  provideCompletionItems(document, position, token) {
    // ...
  }
});
```

## What about support in the Language Server Protocol (LSP) for accessing virtual resources?

Work is under way that will add file system provider support to LSP. Tracked in Language Server Protocol [issue #1264](https://github.com/microsoft/language-server-protocol/issues/1264).
