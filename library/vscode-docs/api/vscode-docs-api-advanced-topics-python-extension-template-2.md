---
title: "Authoring Python Extensions: Integrating your tool"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/python-extension-template.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Authoring Python Extensions: Integrating your tool."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-python-extension-template.md
---

# Authoring Python Extensions

> Source: https://code.visualstudio.com/api/advanced-topics/python-extension-template.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Authoring Python Extensions: Integrating your tool.

## Integrating your tool

The generated bundled/tool/server.py file is where you will make most of your changes. TODO comments in the file point out the various customization points. Also search for TODO comments in other locations in the template, such as other Python and Markdown files. You will want to review the LICENSE file, even if you want to keep it MIT License.

## Examples

There are several example implementations created from the template:

* [Pylint](https://github.com/microsoft/vscode-pylint/tree/main/bundled/tool) - implements linting and Code Actions on file open, save, and close.
* [Flake8](https://github.com/microsoft/vscode-flake8/tree/main/bundled/tool) - implements linting and Code Actions.
* [Black Formatter](https://github.com/microsoft/vscode-black-formatter/tree/main/bundled/tool) - integrates the [*Black*](https://github.com/python/black) formatter.
* [autopep8](https://github.com/microsoft/vscode-autopep8/tree/main/bundled/tool) - integrates the [autopep8](https://pypi.org/project/autopep8) formatter.
* [isort](https://github.com/microsoft/vscode-isort/blob/main/bundled/tool) - adds Code Actions to sort imports.

You can also review the [Language Server Protocol specification](https://microsoft.github.io/language-server-protocol/specifications/specification-3-16) to better understand the pygls language server integration.

## Extension development

The template README goes into detail on the [development cycle support](https://github.com/microsoft/vscode-python-tools-extension-template#debugging) included with the template. The template has commands and configurations so you can build, run, debug, and test your extension.

If you run into problems during development, there is a [Troubleshooting](https://github.com/microsoft/vscode-python-tools-extension-template#troubleshooting) section to help with common issues.

## Packaging and publishing

Before publishing your extension, you'll need to update the extension package.json fields (such as publisher and license) for your specific extension. You also want to update the auxiliary Markdown files (CODE_OF_CONDUCT.md, CHANGELOG.md, etc.).

Once your extension is ready to publish, there is a nox build-package task to create a .vsix file, which you can then upload to your extension [management page](https://marketplace.visualstudio.com/manage).

If you are new to creating and publishing VS Code extensions, we recommend you follow best practices outlined in the main VS Code [extension authoring](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) topics. Here you'll find guidance to help make your extension look great on the Marketplace and how to become a verified publisher so that the users feel confident installing your extension.
