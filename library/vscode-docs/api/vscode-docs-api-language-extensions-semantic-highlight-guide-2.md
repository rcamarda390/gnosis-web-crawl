---
title: "Semantic Highlight Guide: Standard token types and modifiers"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/semantic-highlight-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Semantic Highlight Guide: Standard token types and modifiers."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide-3.md
---

# Semantic Highlight Guide

> Source: https://code.visualstudio.com/api/language-extensions/semantic-highlight-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Semantic Highlight Guide: Standard token types and modifiers.

## Standard token types and modifiers

The standard types and modifiers cover common concepts used by many languages. While each language might use a different terminology for some types and modifiers, by adhering to the standard classifications, it will be possible for theme authors to define theming rules that work across languages.

These are the standard semantic token types and semantic token modifiers predefined by VS Code:

Standard token types:

## Standard token types and modifiers (cont. 1)

| ID      | Description                   |
| ----------------------------- | -------------------------------- |
| namespace| For identifiers that declare or reference a namespace, module, or package. |
| class| For identifiers that declare or reference a class type. |
| enum| For identifiers that declare or reference an enumeration type. |
| interface| For identifiers that declare or reference an interface type. |
| struct| For identifiers that declare or reference a struct type. |
| typeParameter| For identifiers that declare or reference a type parameter. |
| type| For identifiers that declare or reference a type that is not covered above. |
| parameter | For identifiers that declare or reference a function or method parameters. |
| variable | For identifiers that declare or reference a local or global variable. |
| property | For identifiers that declare or reference a member property, member field, or member variable. |
| enumMember | For identifiers that declare or reference an enumeration property, constant, or member. |
| decorator | For identifiers that declare or reference decorators and annotations. |
| event| For identifiers that declare an event property. |
| function| For identifiers that declare a function. |
| method| For identifiers that declare a member function or method. |
| macro| For identifiers that declare a macro. |
| label| For identifiers that declare a label. |
| comment| For tokens that represent a comment. |
| string| For tokens that represent a string literal. |
| keyword| For tokens that represent a language keyword. |
| number| For tokens that represent a number literal. |
| regexp| For tokens that represent a regular expression literal. |
| operator| For tokens that represent an operator. |

Standard token modifiers:

## Standard token types and modifiers (cont. 2)

| ID      | Description                   |
| ----------------------------- | -------------------------------- |
| declaration| For declarations of symbols.  |
| definition| For definitions of symbols, for example, in header files.  |
| readonly| For readonly variables and member fields (constants).  |
| static| For class members (static members). |
| deprecated| For symbols that should no longer be used.  |
| abstract| For types and member functions that are abstract.  |
| async| For functions that are marked async.  |
| modification| For variable references where the variable is assigned to.  |
| documentation| For occurrences of symbols in documentation.  |
| defaultLibrary| For symbols that are part of the standard library.  |

Along with the standard types and modifiers, VS Code defines a mapping of types and modifiers to similar TextMate scopes. That's covered in the section Semantic Token Scope Map.
