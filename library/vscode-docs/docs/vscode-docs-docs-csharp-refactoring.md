---
title: "C# Quick Actions and Refactorings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-2.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings.

Visual Studio Code gives you many ways to refactor your source code as well as Quick Fixes to generate code and fix issues while you're coding. To access them, click on the 'light bulb' icon that appears or use the command Quick Fix command kb(editor.action.quickFix) to display a list of Quick Fixes and refactoring options.  You can also right-click the editor and select Refactor kb(editor.action.refactor) to only display refactoring options.

## Supported refactorings and Quick Fixes

* Add await
* Add constructor parameters from members
* Add DebuggerDisplay attribute
* Add explicit cast
* Add file header
* Add missing usings / imports
* Add named argument
* Convert anonymous type to class
* Convert between auto property and full property
* Convert between direct cast and as expression
* Convert between for loop and foreach statement
* Convert between Get method and property
  * Convert Get method to property
  * Convert property to Get method
* Convert between if and switch statements
* Convert between regular string and verbatim string
* Convert class to record
* Convert local function to method
* Convert numeric literal to hex, decimal, or binary number
* Convert placeholder to interpolated string
* Convert regular string to interpolated string
* Convert tuple to struct
* Encapsulate field
* Generate comparison operators
* Generate default constructors
* Generate parameter
* Implement all members explicitly

## Supported refactorings and Quick Fixes (cont. 1)

* Implement all members implicitly
* Inline method
* Inline temporary variable
* Introduce local variable for expression
* Introduce parameter
* Introduce using statement
* Invert conditional expressions and logical operations
* Invert if
* Make member static
* Move declaration near reference
* Move type to matching file
* Reverse for statement
* Split or merge if statements
* Use explicit type
* Use implicit type
* Use lambda expression or block body
* Use recursive patterns
* Wrap, indent, and align refactorings
  * Wrap and align call chains
  * Wrap, indent, and align parameters or arguments
  * Wrap binary expressions

## Add await

What: Adds await keyword to a function call.

When: When you're calling a function within an asynchronous method.

How-to:

1. Place carat by the function call (will most likely be underlined in red).
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Add await.

Add await example
