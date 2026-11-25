---
title: "Python settings reference: Python Language Server settings (cont. 9)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Python Language Server settings (cont. 9)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-9.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Python Language Server settings (cont. 9).

## Python Language Server settings (cont. 9)

| Value | Description |
| --- | ---|
| reportPrivateUsage | Diagnostics for incorrect usage of private or protected variables or functions. Protected class members begin with a single underscore _ and can be accessed only by subclasses. Private class members begin with a double underscore but do not end in a double underscore and can be accessed only within the declaring class. Variables and functions declared outside of a class are considered private if their names start with either a single or double underscore, and they cannot be accessed outside of the declaring module. |
| reportPropertyTypeMismatch | Diagnostics for properties where the type of the value passed to the setter is not assignable to the value returned by the getter. Such mismatches violate the intended use of properties, which are meant to act like variables. |
| reportSelfClsParameterName | Diagnostics for a missing or misnamed “self” parameter in instance methods and “cls” parameter in class methods. Instance methods in metaclasses (classes that derive from “type”) are allowed to use “cls” for instance methods. |
| reportUndefinedVariable | Diagnostics for undefined variables. |
| reportUnboundVariable | Diagnostics for unbound and possibly unbound variables.  |
| reportUnknownArgumentType | Diagnostics for call arguments for functions or methods that have an unknown type. |
| reportUnknownLambdaType | Diagnostics for input or return parameters for lambdas that have an unknown type. |
| reportUnknownMemberType | Diagnostics for class or instance variables that have an unknown type. |
| reportUnknownParameterType | Diagnostics for input or return parameters for functions or methods that have an unknown type. |
| reportUnknownVariableType | Diagnostics for variables that have an unknown type. |
| reportUnnecessaryCast | Diagnostics for 'cast' calls that are statically determined to be unnecessary. Such calls are sometimes indicative of a programming error. |

## Python Language Server settings (cont. 10)

| Value | Description |
| --- | ---|
| reportUnnecessaryIsInstance | Diagnostics for 'isinstance' or 'issubclass' calls where the result is statically determined to be always true or always false. Such calls are often indicative of a programming error.  |
| reportUnusedCallResult | Diagnostics for call expressions whose results are not consumed and are not None. |
| reportUnusedClass | Diagnostics for a class with a private name (starting with an underscore) that is not accessed. |
| reportUnusedCoroutine | Diagnostics for call expressions that return a Coroutine and whose results are not consumed. |
| reportUnusedFunction | Diagnostics for a function or method with a private name (starting with an underscore) that is not accessed. |
| reportUnusedImport | Diagnostics for an imported symbol that is not referenced within that file. |
| reportUnusedVariable | Diagnostics for a variable that is not accessed. |
| reportUnsupportedDunderAll | Diagnostics for unsupported operations performed on __all__. |
| reportWildcardImportFromLibrary | Diagnostics for a wildcard import from an external library. |

## AutoComplete settings

| Setting (python.autoComplete.) | Default | Description | See also |
| --- | --- | --- | --- |
| extraPaths | [] | Specifies locations of additional packages for which to load autocomplete data. | [Editing](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md) |
