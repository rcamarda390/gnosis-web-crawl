---
title: "C# Quick Actions and Refactorings: Convert numeric literal to hex, decimal, or binary number"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Convert numeric literal to hex, decimal, or binary number."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-6.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Convert numeric literal to hex, decimal, or binary number.

## Convert numeric literal to hex, decimal, or binary number

What: Convert a number between a hexadecimal, binary, or decimal number.

When: Use when you want to automatically convert a number to the desired base without having to manually calculate the conversion.

How-to:

1. Place your cursor on the numeric literal.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select one of the following options:

Select Convert to decimal.

Convert to decimal example

Select Convert to hex.

Convert to hex example

Select Convert to binary.

Convert to binary example

## Convert placeholder to interpolated string

What: Convert a String.Format formatted result string (or placeholder) to an interpolated string.

When: Use when you want to an interpolated string quickly.

Why: Interpolated strings can give you a more readable version of String.Format and can let you access your variable name directly.

How-to:

1. Place your cursor on the String.Format placeholder.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Convert to interpolated string.

Convert placeholder to interpolated string example

## Convert regular string to interpolated string

What: Change a regular string to an interpolated string.

When: Use when you want to clean up your code and make it more readable.

How-to:

1. Place your cursor on the string you want to convert.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Convert to interpolated string.

Convert to interpolated string before example

Convert to interpolated string after example

## Convert tuple to struct

What: Convert your tuple to a struct

When: Use when want to quickly change your tuple to a struct and want to have fixed data you want to access multiple times.

How-to:

1. Place your cursor on the tuple.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select one of the following options:

    * Select Convert to struct -> updating usages in containing member
    * Select Convert to struct -> updating usages in containing type
    * Select Convert to struct -> updating usages in containing project
    * Select Convert to struct -> updating usages in dependent projects

Convert tuple to struct options

Convert tuple to struct example

## Encapsulate field

What: Lets you turn a field into a property, and update all usages of that field to use the newly created property.

When: You want to move a field into a property, and update all references to that field.

Why: You want to give other classes access to a field, but don't want those classes to have direct access. By wrapping the field in a property, you could write code to verify the value being assigned, for example.

How-to:

1. Place your cursor inside the name of the field to encapsulate.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select one of the following:

Select Encapsulate field: &lt;fieldname&gt; (and use property).

Encapsulate field and use property example

Select Encapsulate field: &lt;fieldname&gt; (but still use field).

Encapsulate field but still use field example

## Generate comparison operators

What: Lets you generate Comparison operators for types that implement IComparable.

When: You have a type that implements IComparable we will automatically add the comparison operators.

Why: If you are implementing a value type, you should consider overriding the Equals method to gain increased performance over the default implementation of the Equals method on ValueType.

How-to:

1. Place your cursor either inside the class or on the IComparable keyword.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Generate comparison operators from the drop-down menu.
