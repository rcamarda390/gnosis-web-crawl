---
title: "C# Quick Actions and Refactorings: Convert between Get method and property"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Convert between Get method and property."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-5.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Convert between Get method and property.

## Convert between Get method and property

### Convert Get method to property

What: Lets you convert a Get method into a property (and optionally your Set method).

When: You have a Get method that does not contain any logic.

How-to:

1. Place your cursor in your Get method name.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. (Optional) If you have a Set method, you can also convert your Set method at this time. Select Replace &lt;Get method or Set method name&gt; with property.

Replace Get method with property example

### Convert property to Get method

What: Lets you convert a property to a Get method

When: You have a property that involves more than immediately setting and getting a value

How-to:

1. Place your cursor in your Get method name.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Replace &lt;property name&gt; with method.

Replace property name with method example

## Convert between if and switch statements

What: Convert an if statement to a [switch statement](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/switch) or to the C# 8.0 [switch expression](https://learn.microsoft.com/dotnet/csharp/whats-new/csharp-8#switch-expressions).

When: You want to convert an if statement to a switch statement or a switch expression and vice versa.

Why: If you are using an if statement, this refactoring enables an easy transition to switch statements or switch expressions.

How-to:

1. Place your cursor in the if keyword.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from the following options:

Select Convert to switch statement.

Convert to switch statement example

Select Convert to switch expression.

Convert to switch expression example

Select Convert to if statement.

Convert to if statement example

## Convert between regular string and verbatim string

What: Lets you convert between regular string and verbatim string literals.

When: You either want to save space or provide more clarity in your code.

Why: Converting a verbatim string literal to a regular string literal can help save space. Converting a regular string literal to a verbatim string literal can provide more clarity.

How-to:

1. Place your caret on either the regular string or verbatim string literal:
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from one of the following options:

Select Convert to regular string.

Select Convert to verbatim string.

## Convert class to record

What: Convert your class to a C# record.

When: When you want to quickly change your class to a record, which is tailored for storing data and immutability.

How-to:

1. Place your cursor on the class name.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Convert to positional record.

Convert class to record before example

Convert class to record after example

## Convert local function to method

What: Convert a local function to a method.

When: You have a local function that you want to define outside your current local context.

Why: You want to convert a local function into a method so that you can call it outside your local context. You might want to convert to a method when your local function is getting too long. When you define the function in a separate method, your code is easier to read.

How-to:

1. Place your cursor in the local function.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Convert to method.

Convert local function to method example
