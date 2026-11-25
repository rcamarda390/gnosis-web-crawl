---
title: "C# Quick Actions and Refactorings: Introduce local variable for expression"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Introduce local variable for expression."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-8.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Introduce local variable for expression.

## Introduce local variable for expression

What: Lets you immediately generate a local variable to replace an existing expression.

When: You have code that could be easily reused later if it were in a local variable.

Why: You could copy and paste the code multiple times to use it in various locations, however it would be better to perform the operation once, store the result in a local variable, and use the local variable throughout.

How-to:

1. Place your caret on the expression that you want to assign to a new local variable.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from the following options:

Select Introduce local -> Introduce local for &lt;expression&gt;

Introduce local for expression example

Select Introduce local -> Introduce local for all occurrences of &lt;expression&gt;

## Introduce parameter

What: Lets you immediately generate a new parameter to replace an existing expression.

When: You have code that could be easily reused later if it were in a parameter.

Why: You could copy and paste the code multiple times to use it in various locations, however it would be better to perform the operation once, store the result in a parameter, and use the parameter throughout.

How-to:

1. Place your caret on the expression that you want to assign to a new parameter.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from the following options:

Select Introduce parameter for &lt;expression&gt; -> and update call sites directly

Update call sites directly example

Select Introduce parameter for &lt;expression&gt; -> into extracted method

Introduce parameter into extracted method example

Select Introduce parameter for &lt;expression&gt; -> into new overload

Introduce parameter into new overload example

## Introduce using statement

What: Add a using statement / code block to your IDisposable instance.

When: You have an IDisposable instance that you want to ensure is acquired, used, and disposed correctly.

How-to:

1. Place your caret on the expression that you want to assign to a new parameter.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Introduce using statement.

Introduce using statement example

## Invert conditional expressions and logical operations

What: Lets you invert a conditional expression or a conditional and \ or operator.

When: You have a conditional expression or conditional and \ or operator that would be better understood if inverted.

Why: Inverting an expression or conditional and \ or operator by hand can take much longer and possibly introduce errors. This code fix helps you do this refactoring automatically.

How-to:

1. Place your cursor in a conditional expression or a conditional and \ or operator.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Invert conditional or Replace && with ||

Invert conditional example

Replace && with || example

## Invert if

What: Lets you invert an if or if else statement without changing the meaning of the code.

When: When you have an if or if else statement that would be better understood when inverted.

Why: Inverting an if or if else statement by hand can take much longer and possibly introduce errors. This code fix helps you do this refactoring automatically.

How-to:

1. Place your cursor in an if or if else statement.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Invert if.

Invert if example

## Make member static

What: Make a member static.

When: You want a non-static member to be static.

Why: Static members improve readability: knowing that specific code is isolated makes it easier to understand, reread, and reuse.

How-to:

1. Place your caret on the member name.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Make static.

Make member static example
