---
title: "C# Quick Actions and Refactorings: Move declaration near reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Move declaration near reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-9.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Move declaration near reference.

## Move declaration near reference

What: Lets you move variable declarations closer to their usage.

When: You have variable declarations that can be in a narrower scope.

Why: You could leave it as it is, but that may cause readability issues or information hiding. This is a chance to refactor to improve readability.

How-to:

1. Place your cursor in the variable declaration.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Move declaration near reference.

Move declaration near reference example

## Move type to matching file

What: Lets you move the selected type to a separate file with the same name.

When: You have multiple classes, structs, interfaces, etc. in the same file that you want to separate.

Why: Placing multiple types in the same file can make it difficult to find these types. By moving types to files with the same name, code becomes more readable and easier to navigate.

How-to:

1. Place the cursor inside the name of the type where it is defined.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Move type to &lt;typename&gt;.cs.

Move type to matching file example

## Reverse for statement

What: Lets you invert a for statement.

When: Use when you want to reverse the meaning of a for statement and how it iterates.

Why: Inverting a for statement by hand can take much longer and possibly introduce errors. This code fix helps you do this refactoring automatically.

How-to:

1. Place your cursor in the for statement.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Reverse for statement.

Reverse for statements example

## Split or merge if statements

What: Split or merge if statements.

When: You want to split an if statement that uses the && or || operators into a nested if statement, or merge an if statement with an outer if statement.

Why: It's a matter of style preference.

How-to:

If you want to split the if statement:

1. Place your cursor in the if statement by the && or || operator.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Split into nested if statements.

Split into nested if statements example

If you want to merge the inner if statement with the outer if statement:

1. Place your cursor in the inner if keyword.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Merge with nested if statement.

Merge with nested if statements example

## Use explicit type

What: Use this refactoring to replace var in a local variable declaration with an explicit type.

Why: To improve the code's readability or when you don't want to initialize the variable in the declaration.

However, [var](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/var) must be used when a variable is initialized with an anonymous type and the properties of the object are accessed at a later point. For more information, see [Implicitly typed local variables (C#)](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/implicitly-typed-local-variables).

How-to:

1. Place the caret on the var keyword.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Use explicit type instead of var.

Use explicit type instead of var example

## Use implicit type

What: Use this refactoring to replace an explicit type in a local variable declaration with var.

Why: To fit your personal coding conventions and to have less code displayed. [Var](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/var) must be used when a variable is initialized with an anonymous type and the properties of the object are accessed at a later point. For more information, see [Implicitly typed local variables (C#)](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/implicitly-typed-local-variables).

How-to:

1. Place the caret on the explicit type keyword.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Use implicit type.

Use implicit type example
