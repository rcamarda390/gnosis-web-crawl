---
title: "Editing Python in Visual Studio Code: Pylance Diagnostics"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Editing Python in Visual Studio Code: Pylance Diagnostics."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing-4.md
---

# Editing Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/editing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Editing Python in Visual Studio Code: Pylance Diagnostics.

## Pylance Diagnostics

Pylance by default provides diagnostics for Python files in the Problems panel.

The list below are some of the most common diagnostics provided by Pylance and how to fix them.

#### importResolveSourceFailure

This error occurs when Pylance is able to find type stubs for the imported package, but is unable to find the package itself. This can happen when the package you are trying to import is not installed in the selected Python environment.

How to fix it

- If the package is already installed in a different interpreter or kernel, [select the correct interpreter](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).
- If the package is not installed, you can install it by running the following command in an activated terminal: python -m pip install {package_name}.

#### importResolveFailure

This error happens when Pylance is unable to find the package or module you're importing, nor its type stubs.

How to fix it

- If you are importing a module, make sure it exists in your workspace or in a location that is included in the python.autoComplete.extraPaths setting.
- If you are importing a package that is not installed, you can install it by running the following command in an activated terminal: python -m pip install {package_name}.
- If you are importing a package that is already installed in a different interpreter or kernel, [select the correct interpreter](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).
- If you are working with an editable install and it is currently set up to use import hooks, consider switching to using .pth files that only contain file paths instead, to enhance compatibility and ensure smoother import behavior. Learn more in the [Pyright documentation](https://microsoft.github.io/pyright/#/import-resolution?id=editable-installs).

#### importCycleDetected

This error occurs when Pylance detects a circular dependency between two or more modules.

How to fix it

Try to reorder your import statements to break the circular dependency.

## Pylance Diagnostics (cont. 1)

The severity of Pylance's diagnostics can be customized through the python.analysis.diagnosticSeverityOverrides setting. Check the [settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md) for more information.

## Next steps

- [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md) - Enable, configure, and apply various Python linters.
- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) - Learn to debug Python both locally and remotely.
- [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) - Configure test environments and discover, run, and debug tests.
- [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
- [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
- [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) - Learn about IntelliSense features.
- [Jupyter Support](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md) - Learn how to get started with Jupyter Notebooks.
- [Python Extension Template](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-python-extension-template.md) - Create an extension to integrate your favorite Python tools.
