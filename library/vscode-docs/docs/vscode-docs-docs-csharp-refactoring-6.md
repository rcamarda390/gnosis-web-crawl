---
title: "C# Quick Actions and Refactorings: Generate default constructors"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Generate default constructors."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-7.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Generate default constructors.

## Generate default constructors

What: Lets you immediately generate the code for a new default constructor on a class.

When: You introduce a new default constructor and want to properly declare it automatically.

Why: You could declare the constructor before using it, however this feature generates it automatically.

How-to:

1. Place your cursor on the class name.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Generate constructor &lt;classname&gt;().

Generate default constructor example

## Generate parameter

What: Automatically generates a method parameter.

When: You reference a variable in a method that doesn't exist in the current context and receive an error; you can generate a parameter as a code fix.

Why: You can quickly modify a method signature without losing context.

How-to:

1. Place your cursor in the variable name.
2. Press kb(editor.action.quickFix) to trigger the Quick Actions and Refactorings menu.
3. Select Generate parameter.

Generate parameter example

## Implement all members explicitly

What: Define your interface's methods explicitly in a class.  An explicit interface implementation is a class member that is only called through the specified interface.

When: Use when:

* You don't want the same implementation to be called for multiple interfaces.
* You want to resolve cases where two interfaces each declare different members of the same name such as a property and a method.

How-to:

1. Place your cursor on an interface being implemented in a class.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Implement all members explicitly:

Implement all members explicitly example

## Implement all members implicitly

What: Define your interface's methods implicitly in a class.  An implicit interface implementation is when an interface's methods and properties are directly added to the class as public methods.

How-to:

1. Place your cursor on an interface being implemented in a class.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Implement interface:

Implement all members implicitly

## Inline method

What: Inline method refactoring.

When: You want to replace usages of a static, instance, and extension method within a single statement body with an option to remove the original method declaration.

Why: This refactoring provides a clearer syntax.

How-to:

1. Place your caret on the usage of the method.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from one of the following options:

Select Inline &lt;QualifiedMethodName&gt; to remove the inline method declaration:

Inline method example

Select Inline and keep &lt;QualifiedMethodName&gt; to preserve the original method declaration:

Inline and keep method example

## Inline temporary variable

What: Lets you remove a temporary variable and replace it with its value instead.

When: The use of the temporary variable makes the code harder to understand.

Why: Removing a temporary variable may make the code easier to read.

How-to:

1. Place your cursor inside the temporary variable to be inlined.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Inline temporary variable.

Inline temporary variable example
