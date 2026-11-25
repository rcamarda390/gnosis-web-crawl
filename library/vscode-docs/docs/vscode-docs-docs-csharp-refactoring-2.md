---
title: "C# Quick Actions and Refactorings: Add constructor parameters from members"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C# Quick Actions and Refactorings: Add constructor parameters from members."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-refactoring-3.md
---

# C# Quick Actions and Refactorings

> Source: https://code.visualstudio.com/docs/csharp/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C# Quick Actions and Refactorings: Add constructor parameters from members.

## Add constructor parameters from members

What: Generate a new constructor with parameters based on selected class members.

When: You introduce a new constructor and want to properly declare it automatically with all the correct parameters.

Why: You could declare the constructor before using it, however this feature generates it automatically.

How-to:

1. Highlight the class members you want to add as parameters in the constructor.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Generate constructor &lt;classname&gt;(&lt;membertype&gt;, &lt;membertype&gt;, &lt;etc.&gt;).

Add constructor parameters from members example

## Add DebuggerDisplay attribute

What: The [DebuggerDisplay Attribute](https://learn.microsoft.com/visualstudio/debugger/using-the-debuggerdisplay-attribute?view=vs-2022) controls how an object, property, or field is displayed in the debugger variable windows.

When: You want to [pin properties](https://learn.microsoft.com/visualstudio/debugger/view-data-values-in-data-tips-in-the-code-editor?view=vs-2022#pin-properties-in-data-tips) within the debugger programmatically in your code.

Why: Pinning properties allows you to quickly inspect objects by their properties by bubbling up that property to the top of the object's property list within the debugger.

How-to:

1. Place your cursor on either a type, delegate, property, or field.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu and select Add DebuggerDisplay attribute.
3. The DebuggerDisplay attribute is added along with an auto method that returns the default ToString().

Add DebuggerDisplay attribute example

## Add explicit cast

What: Lets you automatically add an explicit cast to an expression, based on usage.

When: You need to add an explicit cast to an expression and want to properly assign it automatically.

Why: You could add an explicit cast to an expression manually, however this feature adds it automatically based on the code context.

How-to:

1. Place your caret on the error.
2. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
3. Select Add explicit cast.

## Add file header

What: Add file headers to existing files, projects, and solutions using an [EditorConfig](https://marketplace.visualstudio.com/items?itemName=EditorConfig.EditorConfig).

When: You want to easily add a file header to files, projects, and solutions.

Why: Your team requires you to include a file header for copyright purposes.

How-to:

1. Add an [EditorConfig](https://marketplace.visualstudio.com/items?itemName=EditorConfig.EditorConfig) to a project or solution if you do not already have one.
2. Add the following rule to your EditorConfig file: file_header_template.
3. Set the value of the rule to equal the header text you would like applied. You can use {fileName} as a placeholder for the file name.
4. Place your caret on the first line of any C# file.
5. Press kb(editor.action.quickFix)to trigger the Quick Actions and Refactorings menu.
6. Select Add file header.

## Add missing usings / imports

What: Lets you immediately add the necessary imports or using directives for copy-and-pasted code.

When: It's common practice to copy code from different places in your project or other sources and paste it into new code. This Quick Action finds missing imports directives for copy-and-pasted code and then prompts you to add them. This code fix can also add references from project to project.

Why: Because the Quick Action automatically adds necessary imports, you don't need to manually copy the using directives that your code needs.

How-to:

1. Copy code from a file and paste it into a new one without including the necessary using directives. The resulting error is accompanied by a code fix that adds the missing using directives.
2. Select kb(editor.action.quickFix)to open the Quick Actions and Refactorings menu.
3. Select Using &lt;your reference&gt; to add the missing reference.

Add missing usings / imports example
