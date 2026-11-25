---
title: "Python settings reference: Predefined variables"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Predefined variables."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-8.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Predefined variables.

## Predefined variables

The Python extension settings support predefined variables. Similar to the general VS Code settings, variables use the ${variableName} syntax. Specifically, the extension supports the following variables:

- ${cwd} - the task runner's current working directory on startup
- ${workspaceFolder} - the path of the folder opened in VS Code
- ${workspaceRootFolderName} - the name of the folder opened in VS Code without any slashes (/)
- ${workspaceFolderBasename} - the name of the folder opened in VS Code without any slashes (/)
- ${file} - the current opened file
- ${relativeFile} - the current opened file relative to workspaceFolder
- ${relativeFileDirname} - the current opened file's dirname relative to workspaceFolder
- ${fileBasename} - the current opened file's basename
- ${fileBasenameNoExtension} - the current opened file's basename with no file extension
- ${fileDirname} - the current opened file's dirname
- ${fileExtname} - the current opened file's extension

- ${lineNumber} - the current selected line number in the active file
- ${selectedText} - the current selected text in the active file
- ${execPath} - the path to the running VS Code executable

For additional information about predefined variables and example usages, see the [Variables reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) in the general VS Code docs.

## Next steps

- [Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) - Control which Python interpreter is used for editing and debugging.
- [Editing code](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md) - Learn about autocomplete, IntelliSense, formatting, and refactoring for Python.
- [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md) - Enable, configure, and apply a variety of Python linters.
- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) - Learn to debug Python both locally and remotely.
- [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) - Configure test environments and discover, run, and debug tests.
