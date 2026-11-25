---
title: "Python settings reference: Python Language Server settings (cont. 5)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Python Language Server settings (cont. 5)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-7.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Python Language Server settings (cont. 5).

## Python Language Server settings (cont. 5)

| Setting (python.analysis.) | Default | Description |
| --- | --- | --- |
| nodeExecutable | "" | Specifies the Node.js executable to use, which allows Pylance to allocate more memory. Accepted values are strings with executable paths, an empty string or "auto". When set to an empty string, Pylance will use VS Code's node executable. When set to "auto", it will automatically download [Node.js](https://nodejs.org/dist/). |
| packageIndexDepths | [] | Used to override how many levels under installed packages to index on a per package basis. By default, only top-level modules are indexed (depth = 1). To index submodules, increase depth by 1 for each level of submodule you want to index. Accepted values are tuples of objects like {"name": "package name (str)", "depth": "depth to scan (int)", "includeAllSymbols": "whether to include all symbols (bool)"}. If includeAllSymbols is set to false, only symbols in each package's __all__ are included. When it's set to true, Pylance will index every module/top level symbol declarations in the file. Usage example: [{"name": "sklearn", "depth": 2, "includeAllSymbols": true}, {"name": "matplotlib", "depth": 3, "includeAllSymbols": false}] |
| stubPath | ./typings | Specifies a path to a directory that contains custom type stubs. Each package's type stub file(s) are expected to be in its own subdirectory. |
| typeCheckingMode | off | Specifies the level of type checking analysis to perform. Available values are off, basic, and strict. When set to off no type checking analysis is conducted; unresolved imports/variables diagnostics are produced. When set to basic non-type checking-related rules (all rules in off), as well as basic type checking rules are used. When set to strict all type checking rules at the highest severity of error (including all rules in off and basic categories) are used. |
| useLibraryCodeForTypes | true | Parses the source code for a package when a type stub is not found. Available values are true and false. |

## Python Language Server settings (cont. 6)

| Setting (python.analysis.) | Default | Description |
| --- | --- | --- |
| userFileIndexingLimit | 2000 | Sets the maximum number of user files for Pylance to index in the workspace. When set to -1, Pylance will index all files. Note that indexing files is a performance-intensive task. |

Diagnostic severity rules

This section details all the available rules that can be customized using the python.analysis.diagnosticSeverityOverrides setting as shown in the following example.

```json
{
    "python.analysis.diagnosticSeverityOverrides": {
        "reportUnboundVariable": "information",
        "reportImplicitStringConcatenation": "warning"
    }
}
```
