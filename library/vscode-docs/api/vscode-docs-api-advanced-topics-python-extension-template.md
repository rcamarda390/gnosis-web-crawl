---
title: "Authoring Python Extensions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/python-extension-template.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Authoring Python Extensions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-python-extension-template-2.md
---

# Authoring Python Extensions

> Source: https://code.visualstudio.com/api/advanced-topics/python-extension-template.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Authoring Python Extensions.

>Note: If you are new to VS Code extension authoring, you may want to read the [Your First Extension](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md) tutorial first and try creating a simple Hello World extension.

The [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) extension provides APIs for other extensions to work with Python environments available on the user's machine. Check out [@vscode/python-extension](https://www.npmjs.com/package/@vscode/python-extension) npm module that includes types and helper utilities to access these APIs from your extension.

## Python extension template

The [Python extension template](https://github.com/microsoft/vscode-python-tools-extension-template) helps get you started building a Visual Studio Code extension for your favorite Python tool. It could be a linter, formatter, or code analysis, or all of those together. The template will give you the basic building blocks you need to build an extension that integrates your tool into VS Code, and it already has access to the Python APIs mentioned above.

## Programming languages and frameworks

The extension template has two parts, the extension part and language server part. The extension part is written in TypeScript, and language server part is written in Python over the pygls (Python language server) library.

You will mostly be working on the Python part of the code when using this template. You will be integrating your tool with the extension part using the [Language Server Protocol](https://microsoft.github.io/language-server-protocol). pygls currently works on the [version 3.16 of LSP](https://microsoft.github.io/language-server-protocol/specifications/specification-3-16).

The TypeScript part handles working with VS Code and its UI. The extension template comes with a few settings built-in that can be used by your tool. If you need to add new settings to support your tool, you will have to work with a bit of TypeScript. The extension template has examples for a few settings and you can also look at extensions developed by our team for some of the popular tools.

## Requirements

1. VS Code 1.64.0 or greater
1. Python 3.7 or greater
1. node >= 14.19.0
1. npm >= 8.3.0 (npm is installed with node, check npm version, use npm install -g npm@8.3.0 to update)
1. [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) extension for VS Code

You should know how to create and work with Python virtual environments.

## Getting started

To get started, follow the instructions in the template [README](https://github.com/microsoft/vscode-python-tools-extension-template#readme). There you will learn how to use the [template to create your repository](https://docs.github.com/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) and how to install the necessary tools (for example, the [nox](https://nox.thea.codes) task runner) and optional dependencies (testing support).

The [README](https://github.com/microsoft/vscode-python-tools-extension-template#readme) has the most up-to-date instructions and also goes into details on how to customize the extension's package.json placeholders (<pythontool-module>, <pythontool-display-name>, etc.).

## Features of the template

After creating your extension via the template, it will include the following extension contributions. Assume <pytool-module> was replaced with mytool, and <pytool-display-name> withMy Tool:

1. A command My Tool: Restart Server (command ID: mytool.restart).
1. Following settings:
    * mytool.logLevel
    * mytool.args
    * mytool.path
    * mytool.importStrategy
    * mytool.interpreter
    * mytool.showNotification
1. Following triggers for extension activation:
    * On Language python.
    * On File with .py extension found in the opened workspace.
    * On Command mytool.restart.
1. Output channel for logging Output > My Tool.
