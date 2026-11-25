---
title: "Python settings reference: Python Language Server settings (cont. 7)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: Python Language Server settings (cont. 7)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-8.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: Python Language Server settings (cont. 7).

## Python Language Server settings (cont. 7)

| Value | Description |
| --- | ---|
| reportAssertAlwaysTrue | Diagnostics for 'assert' statement that will probably always assert. This can be indicative of a programming error.  |
| reportCallInDefaultInitializer | Diagnostics for function calls within a default value initialization expression. Such calls can mask expensive operations that are performed at module initialization time. |
| reportConstantRedefinition | Diagnostics for attempts to redefine variables whose names are all-caps with underscores and numerals. |
| reportDuplicateImport | Diagnostics for an imported symbol or module that is imported more than once. |
| reportFunctionMemberAccess | Diagnostics for member accesses on functions.  |
| reportGeneralTypeIssues | Diagnostics for general type inconsistencies, unsupported operations, argument/parameter mismatches, etc. This covers all of the basic type-checking rules not covered by other rules. It does not include syntax errors.  |
| reportImportCycles | Diagnostics for cyclical import chains. These are not errors in Python, but they do slow down type analysis and often hint at architectural layering issues. Generally, they should be avoided. |
| reportImplicitStringConcatenation | Diagnostics for two or more string literals that follow each other, indicating an implicit concatenation. This is considered a bad practice and often masks bugs such as missing commas. |
| reportIncompatibleMethodOverride | Diagnostics for methods that override a method of the same name in a base class in an incompatible manner (wrong number of parameters, incompatible parameter types, or incompatible return type). |
| reportIncompatibleVariableOverride | Diagnostics for class variable declarations that override a symbol of the same name in a base class with a type that is incompatible with the base class symbol type.  |

## Python Language Server settings (cont. 8)

| Value | Description |
| --- | ---|
| reportInvalidStringEscapeSequence | Diagnostics for invalid escape sequences used within string literals. The Python specification indicates that such sequences will generate a syntax error in future versions. |
| reportInvalidStubStatement | Diagnostics for statements that should not appear within a stub file. |
| reportInvalidTypeVarUse | Diagnostics for improper use of type variables in a function signature. |
| reportMissingImports | Diagnostics for imports that have no corresponding imported python file or type stub file.  |
| reportMissingModuleSource | Diagnostics for imports that have no corresponding source file. This happens when a type stub is found, but the module source file was not found, indicating that the code may fail at runtime when using this execution environment. Type checking will be done using the type stub. |
| reportMissingTypeArgument | Diagnostics for when a generic class is used without providing explicit or implicit type arguments. |
| reportMissingTypeStubs | Diagnostics for imports that have no corresponding type stub file (either a typeshed file or a custom type stub). The type checker requires type stubs to do its best job at analysis. |
| reportOptionalCall | Diagnostics for an attempt to call a variable with an Optional type. |
| reportOptionalContextManager | Diagnostics for an attempt to use an Optional type as a context manager (as a parameter to a with statement). |
| reportOptionalIterable | Diagnostics for an attempt to use an Optional type as an iterable value (e.g. within a for statement). |
| reportOptionalMemberAccess | Diagnostics for an attempt to access a member of a variable with an Optional type. |
| reportOptionalOperand | Diagnostics for an attempt to use an Optional type as an operand to a binary or unary operator (like '+', '==', 'or', 'not'). |
| reportOptionalSubscript | Diagnostics for an attempt to subscript (index) a variable with an Optional type. |
