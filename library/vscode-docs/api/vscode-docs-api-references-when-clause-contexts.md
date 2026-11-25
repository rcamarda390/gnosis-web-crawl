---
title: "when clause contexts"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/when-clause-contexts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use when clause contexts."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-2.md
---

# when clause contexts

> Source: https://code.visualstudio.com/api/references/when-clause-contexts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use when clause contexts.

Visual Studio Code sets various context keys and specific values depending on what elements are visible and active in the VS Code UI. These contexts can be used to selectively enable or disable extension commands and UI elements, such as menus and views.

For example, VS Code uses when clauses to enable or disable command keybindings, which you can see in the Default Keybindings JSON (Preferences: Open Default Keyboard Shortcuts (JSON)):

```json
{ "key": "f5",  "command": "workbench.action.debug.start",
                   "when": "debuggersAvailable && !inDebugMode" },
```

Above, the built-in Start Debugging command has the keyboard shortcut kb(workbench.action.debug.start), which is only enabled when there is an appropriate debugger available (context key debuggersAvailable is true) and the editor isn't in debug mode (context key inDebugMode is false).

## Conditional operators

A when clause can consist of a context key (for example, inDebugMode) or can use various operators to express more nuanced editor state.

## Logical operators

Logical operators allow combining simple context keys or when-clause expressions that include other logical, equality, comparison, match, in/not in operators or parenthesized expressions.

Operator | Symbol | Example
-------- | ------ | -----
Not | ! | "!editorReadonly" or <code>"!(editorReadonly \|\| inDebugMode)"</code>
And | && | "textInputFocus && !editorReadonly"
Or | <code>\|\|</code> | "isLinux<code> \|\| </code>isWindows"

Note on logical operator precedence: the above table lists operators in order of highest to lowest precedence. Examples:

Written as                             | Interpreted as
---------------------------------------|-----------------------------------------
!foo && bar                          | (!foo) && bar
<code>!foo \|\| bar </code>            | (!foo) \|\| bar
<code>foo \|\| bar && baz </code>      | <code>foo \|\| (bar && baz)</code>
<code>!foo && bar \|\| baz </code>     | <code>(!foo && bar) \|\| baz</code>
<code>!(foo \|\| bar) && baz </code>   | <code>(remains same) !(foo \|\| bar) && baz</code>

## Equality operators

You can check for equality of a context key's value against a specified value. Note that the right-hand side is a value and not interpreted as a context key, meaning it is not looked up in the context.

Operator   | Symbol | Example
--------   | ------ | -----
Equality   | ==   | "editorLangId == typescript" or "editorLangId == 'typescript'"
Inequality | !=   | "resourceExtname != .js" or "resourceExtname != '.js'"

Notes:

* If the value on the right-hand side is a string containing whitespace, it must be wrapped in single-quotes - "resourceFilename == 'My New File.md'".
* === has the same behavior as ==, and !== has the same behavior as !=

## Comparison operators

You can compare a context key's value against a number. Note that left- and right-hand side of the operator must be separated by whitespace - foo < 1, but not foo<1.

Operator | Symbols | Example
-------- | ------ | -----
Greater than | >, >= | "gitOpenRepositoryCount >= 1" but not "gitOpenRepositoryCount>=1"
Less than | <, <= | "workspaceFolderCount < 2" but not "workspaceFolderCount<2"
