---
title: "Web Extensions: Language Server Protocol in web extensions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/web-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Web Extensions: Language Server Protocol in web extensions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-9.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-11.md
---

# Web Extensions

> Source: https://code.visualstudio.com/api/extension-guides/web-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Web Extensions: Language Server Protocol in web extensions.

## Language Server Protocol in web extensions

[vscode-languageserver-node](https://github.com/Microsoft/vscode-languageserver-node) is an implementation of the [Language Server Protocol](https://microsoft.github.io/language-server-protocol) (LSP) that is used as a foundation to language server implementations such as [JSON](https://github.com/microsoft/vscode/tree/main/extensions/json-language-features), [CSS](https://github.com/microsoft/vscode/tree/main/extensions/css-language-features), and [HTML](https://github.com/microsoft/vscode/tree/main/extensions/html-language-features).

Since 3.16.0, the client and server now also provide a browser implementation. The server can run in a web worker and the connection is based on the webworkers postMessage protocol.

The client for the browser can be found at 'vscode-languageclient/browser':

```typescript
import { LanguageClient } from `vscode-languageclient/browser`
```

The server at vscode-languageserver/browser.

The [lsp-web-extension-sample](https://github.com/microsoft/vscode-extension-samples/tree/main/lsp-web-extension-sample) shows how this works.

## Web extension enablement

VS Code automatically treats an extension as a web extension if:

* The extension manifest (package.json) has browser entry point.
* The extension manifest has no main entry point and none of the following contribution points: localizations, debuggers, terminal, typescriptServerPlugins.

If an extension wants to provide a debugger or terminal that also work in the web extension host, a browser entry point needs to be defined.

## Using ESBuild

If you want to use esbuild instead of webpack, do the following:
