---
title: "Python settings reference: Python Language Server settings (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Python Language Server settings (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-5.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Python Language Server settings (cont. 1).

## Python Language Server settings (cont. 1)

| Setting (python.analysis.) | Default | Description |
| --- | --- | --- |
| aiCodeActions | true | Whether to enable specific AI-assisted code actions. Requires the [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) extension to be enabled. Accepted value is an object with a code action as key and a boolean as value. Available code actions: implementAbstractClasses (enables code action to implement methods of classes inherited from an abstract class, using AI suggestions from GitHub Copilot to populate the method body). Usage example: {"implementAbstractClasses": true} |
| autoFormatStrings | false | When typing "{" inside a string, whether to automatically prefix it with an "f". |
| autoImportCompletions | false | Controls the offering of auto imports in completions. Available values are true and false. |
| autoIndent | true | Whether to automatically adjust indentation based on language semantics when typing Python code. Accepted values are true or false. |
| autoSearchPaths | true | Indicates whether to automatically add search paths based on some predefined names (like src). Available values are true and false. |
| completeFunctionParens | false | Adds parentheses to function completions. Accepted values are true and false. |
| diagnosticMode | openFilesOnly | Specifies what code files the language server analyzes for problems. Available values are workspace and openFilesOnly. |
| diagnosticSeverityOverrides | {} | Allows a user to override the severity levels for individual diagnostics. For each rule, the available severity levels are error (red squiggle), warning (yellow squiggle), information (blue squiggle), and none (rule disabled). For information about the keys to use for the diagnostic severity rules, see the Diagnostic severity rules section below. |

## Python Language Server settings (cont. 2)

| Setting (python.analysis.) | Default | Description |
| --- | --- | --- |
| enableEditableInstalls | false | Enables improved IntelliSense support by resolving import paths for packages installed in editable mode (pip install -e .) as defined by [PEP 660](https://peps.python.org/pep-0660/). |
| exclude | [] | Paths of directories or files that should not be included in analysis. These override the directories listed under the python.analysis.include setting, allowing specific subdirectories to be excluded. Note that files listed in this exclude setting may still be included in the analysis if they are referenced/imported by source files that are not in the excluded list. Paths may contain wildcard characters such as  (a directory or multiple levels of directories), * (a sequence of zero or more characters), or ? (a single character). If no exclude paths are specified, Pylance automatically excludes the following: /node_modules, /__pycache__, .git` and any virtual environment directories. |
| extraPaths | [] | Specifies extra search paths for import resolution. Accepts paths specified as strings and separated by commas if there are multiple paths. For example: ["path 1","path 2"]. |
| importFormat | absolute | Defines the default format when auto importing modules. Accepted values are absolute or relative. |
| include | [] | Paths of directories or files that should be included in analysis. If no paths are specified, Pylance defaults to the directory that contains the workspace root. Paths may contain wildcard characters such as  (a directory or multiple levels of directories), * (a sequence of zero or more characters), or ?` (a single character). |
| fixAll | [] | A list of code actions to run when running the Fix All command or the source.fixAll code action. Accepted values: source.unusedImports (removes all unused imports in the open file), source.convertImportFormat (converts the imports according to the python.analysis.importFormat setting). |
