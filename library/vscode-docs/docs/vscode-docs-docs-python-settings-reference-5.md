---
title: "Python settings reference: Python Language Server settings (cont. 3)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Python Language Server settings (cont. 3)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-6.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Python Language Server settings (cont. 3).

## Python Language Server settings (cont. 3)

| Setting (python.analysis.) | Default | Description |
| --- | --- | --- |
| includeAliasesFromUserFiles | false | Whether to include alias symbols from user files in auto-import suggestions and in the add import Quick Fix. When disabled, Pylance will offer the import suggestion from where the symbol is defined. When enabled, it'll also offer import suggestions from files where the symbol is imported (i.e. aliased). Available values are true and false. |
| ignore | [] | Paths of directories or files whose diagnostic output (errors and warnings) should be suppressed, even if they are an included file or within the transitive closure of an included file. Paths may contain wildcard characters such as  (a directory or multiple levels of directories), * (a sequence of zero or more characters), or ? (a single character). If no value is provided, the value of python.linting.ignorePatterns` (if set) will be used. |
| indexing | true | Used to specify whether Pylance should index user files as well as installed third party libraries at start up, to provide a more complete set of symbols in features such as auto imports, Quick Fixes, auto completions, etc. Accepted values are true or false. When set to true, by default Pylance indexes top-level symbols of installed packages (i.e., symbols in __all__ under package/__init__.py), as well as all symbols from up to 2000 user files. When set to false, Pylance will only display symbols already referenced or used in files that were previously opened in or loaded by the editor. |
| inlayHints.callArgumentNames | off | Controls the display of inlay hints for call argument names. Available values are off, partial, and all. When set to off, no inlay hints are shown. When set to partial, hints are disabled for positional-only and keyword-only parameters. When set to all, hints are shown for all parameters. |

## Python Language Server settings (cont. 4)

| Setting (python.analysis.) | Default | Description |
| --- | --- | --- |
| inlayHints.functionReturnTypes | false |  Whether to display inlay hints for function return types.  Accepted values are true or false. |
| inlayHints.pytestParameters | false | Whether to display inlay hints for pytest fixture argument types. Accepted values are true or false. |
| inlayHints.variableTypes | false | Whether to display inlay hints for variable types. Accepted values are true or false. |
| languageServerMode | default | Offers predefined configurations to optimize Pylance's performance based on the development needs. Available values are default and light. When set to default, the language server delivers sufficient functionality for most machines without overloading the system. When set to light, it enables a lightweight, memory-efficient setup. This mode disables various features to make Pylance function more like a streamlined text editor, and it's ideal for those who do not require the full breadth of IntelliSense capabilities and prefer Pylance to be as resource-friendly as possible. In light mode, the following settings are overridden: python.analysis.exclude is set to [""], python.analysis.useLibraryCodeForTypes is set to false, python.analysis.enablePytestSupport is set to false, and python.analysis.indexing is set to false. |
| logLevel | Error | Specifies the level of logging to be performed by the language server. The possible levels of logging, in increasing level of information provided, are Error, Warning, Information, and Trace. |
| nodeArguments | "--max-old-space-size=8192" | Specifies custom arguments directly the custom Node.js executable defined by python.analysis.nodeExecutable. This can be used to allocate more memory or configure Node.js behavior. Accepts a list of arguments supported by Node.js. Each "arg=value" should be separated by commas in the list. Usage example: "python.analysis.nodeArguments": ["--max-old-space-size=8192"] |
