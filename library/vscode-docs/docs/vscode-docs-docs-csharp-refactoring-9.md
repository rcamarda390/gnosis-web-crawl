---
title: "C# Quick Actions and Refactorings: Use lambda expression or block body"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Use lambda expression or block body."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-8.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Use lambda expression or block body.

## Use lambda expression or block body

What: Lets you refactor a lambda expression to use an expression body or a block body.

When: You prefer lambda expressions to use either an expression body or a block body.

Why: Lambda expressions can be refactored to improve readability according to your user preference.

How-to:

1. Place your cursor on the right of a lambda operator.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select one of the following:

Select Use block body for lambda expressions.

Use block body for lambda expressions example

Select Use expression body for lambda expressions.

Use expression body for lambda expressions

## Use recursive patterns

What: Converts a code block to using a recursive pattern.  This refactoring works with switch statements, property pattern matching, tuple pattern matching, and positional pattern matching.

When: Using recursive patterns can make your code more readable / cleaner.

How-to:

1. Place your cursor on the expression you want to convert to a recursive pattern.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select one of the following:

Select Convert switch statement to expression.

Convert switch statement to expression example

Select Use recursive patterns.

Use recursive patterns before example

Use recursive patterns after example

## Wrap, indent, and align refactorings

### Wrap and align call chains

What: Lets you wrap and align chains of method calls.

When: You have a long chain consisting of several method calls in one statement.

Why: Reading a long list is easier when they're wrapped or indented according to user preference.

How-to:

1. Place your cursor in any of the call chains.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Wrap call chain or Wrap and align call chain to accept the refactoring.

Wrap and align call chain example

### Wrap, indent, and align parameters or arguments

What: Lets you wrap, indent, and align parameters or arguments.

When: You have a method declaration or call that has multiple parameters or arguments.

Why: Reading a long list of parameters or arguments is easier when they're wrapped or indented according to user preference.

How-to:

1. Place your cursor in a parameter list.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from the following options:

Select Wrap every parameter -> Align wrapped parameters

Align wrapped parameters example

Select Wrap every parameter -> Indent all parameters

Indent all parameters example

Select Wrap every parameter -> Indent wrapped parameters

Indent wrapped parameters example

### Wrap binary expressions

What: Lets you wrap binary expressions.

When: You have a binary expression.

Why: Reading a binary expression is easier when it is wrapped to user preference.

How-to:

1. Place your cursor in the binary expression.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Wrap expression to accept the refactoring.

Wrap expression example
