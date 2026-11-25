---
title: "C# Quick Actions and Refactorings: Add named argument"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Add named argument."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-4.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Add named argument.

## Add named argument

What: Append a named argument to the specified parameter value in a function call.

When: If you have a method with a lot of parameters, you can add named arguments to make your code more readable.

How-to:

1. Place your cursor in a parameter within your function call.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Add argument name &lt;parameter name&gt;.

Add named argument example

## Convert anonymous type to class

What: Convert an anonymous type to class.

When: You have an anonymous type that you want to continue to build on in a class.

Why: Anonymous types are useful if you're only using them locally. As your code grows, it's nice to have an easy way to promote them to a class.

How-to:

1. Place your cursor in an anonymous (var) type.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Convert to class.

Convert anonymous type to class example

## Convert between auto property and full property

What: Convert between an auto-implemented property to a full property.

When: The logic of the property has changed.

Why: You can convert between an auto-implemented property to a full property manually, however this feature will automatically do the work for you.

How-to:

1. Place your cursor on the property name.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from the following two options:

Select Convert to full property.

Convert to full property example

Select Use auto property.

Use auto property example

## Convert between direct cast and 'as' expression

What: Convert a variable between a regular cast and a try cast using the as keyword.

When: When you expect the cast to fail under certain scenarios (as) or if you never expect the cast to fail (direct cast).

How-to:

1. Place your cursor on the variable.
2. Press kb(editor.action.quickFix) to trigger the Quick Actions and Refactorings menu.
3. Select from the following two options:

Select Change to cast.

Change to cast example

Select Change to as expression.

Change to as expression example

## Convert between for loop and foreach statement

What: If you have a [for](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/for) loop in your code, you can use this refactoring to convert it to a [foreach](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/foreach-in) statement.

Why: Reasons you might want to convert a for loop to a foreach statement include:

* You don't use the local loop variable inside the loop except as an index to access items.
* You want to simplify your code and reduce the likelihood of logic errors in the initializer, condition, and iterator sections.

Reasons you might want to convert a foreach statement to a for loop include:

* You want to use the local loop variable inside the loop for more than just accessing the item.
* You are iterating through a multi-dimensional array and you want more control over the array elements.

How-to:

1. Place your caret in the foreach or for keyword.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select from the following two options:

Select Convert to for.

Convert to for example

Select Convert to foreach.

Convert to foreach
