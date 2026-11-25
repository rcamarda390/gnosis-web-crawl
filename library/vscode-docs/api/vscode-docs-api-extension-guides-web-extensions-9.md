---
title: "Web Extensions: Migrate extension with code (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/web-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Web Extensions: Migrate extension with code (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-8.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-10.md
---

# Web Extensions

> Source: https://code.visualstudio.com/api/extension-guides/web-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Web Extensions: Migrate extension with code (cont. 1).

## Migrate extension with code (cont. 1)

* To polyfill a Node.js core module such as path, add an entry to [resolve.fallback](https://webpack.js.org/configuration/resolve/#resolvefallback).
* To provide a Node.js global such as process use the [DefinePlugin plugin](https://webpack.js.org/plugins/define-plugin).
* Use node modules that work in both browser and node runtime. Node modules can do that by defining both browser and main entry points. Webpack will automatically use the one matching its target. Examples of node modules that do this are [request-light](https://github.com/microsoft/node-request-light) and [@vscode/l10n](https://github.com/microsoft/vscode-l10n).
* To provide an alternate implementation for a node module or source file, use [resolve.alias](https://webpack.js.org/configuration/resolve/#resolvealias).
* Separate your code in a browser part, Node.js part, and common part. In common, only use code that works in both the browser and Node.js runtime. Create abstractions for functionality that has different implementations in Node.js and the browser.
* Look out for usages of path, URI.file, context.extensionPath, rootPath. uri.fsPath. These will not work with virtual workspaces (non-file system) as they are used in VS Code for the Web. Instead use URIs with URI.parse, context.extensionUri. The [vscode-uri](https://www.npmjs.com/package/vscode-uri) node module provides joinPath, dirName, baseName, extName, resolvePath.
* Look out for usages of fs. Replace by using vscode workspace.fs.

It is fine to provide less functionality when your extension is running in the web. Use [when clause contexts](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) to control which commands, views, and tasks are available or hidden with running in a virtual workspace on the web.

## Migrate extension with code (cont. 2)

* Use the virtualWorkspace context variable to find out if the current workspace is a non-file system workspace.
* Use resourceScheme to check if the current resource is a file resource.
* Use shellExecutionSupported if there is a platform shell present.
* Implement alternative command handlers that show a dialog to explain why the command is not applicable.

WebWorkers can be used as an alternative to forking processes. We have updated several language servers to run as web extensions, including the built-in [JSON](https://github.com/microsoft/vscode/tree/main/extensions/json-language-features), [CSS](https://github.com/microsoft/vscode/tree/main/extensions/css-language-features), and [HTML](https://github.com/microsoft/vscode/tree/main/extensions/html-language-features) language servers. The Language Server Protocol section below gives more details.

The browser runtime environment only supports the execution of JavaScript and [WebAssembly](https://webassembly.org/). Libraries written in other programming languages need to be cross-compiled, for instance there is tooling to compile [C/C++](https://developer.mozilla.org/en-US/docs/WebAssembly/C_to_wasm) and [Rust](https://developer.mozilla.org/en-US/docs/WebAssembly/Rust_to_wasm) to WebAssembly. The [vscode-anycode](https://github.com/microsoft/vscode-anycode) extension, for example, uses [tree-sitter](https://www.npmjs.com/package/tree-sitter), which is C/C++ code compiled to WebAssembly.
