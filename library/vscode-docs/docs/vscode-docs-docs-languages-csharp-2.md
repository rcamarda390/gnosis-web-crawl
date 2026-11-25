---
title: "Working with C&#35;: CodeLens"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/csharp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Working with C&#35;: CodeLens."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-csharp.md
---

# Working with C&#35;

> Source: https://code.visualstudio.com/docs/languages/csharp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Working with C&#35;: CodeLens.

## CodeLens

Another cool feature is the ability to see the number of references to a method directly above the method. Click on the reference info to see the references in the Peek view. This reference information updates as you type.

>Note: Methods defined in object, such as equals and hashCode do not get reference information due to performance reasons.

CodeLens

>Tip: You can turn off references information displayed in CodeLens with the setting(editor.codeLens) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Find References/Peek Definition

You can click on the references of an object to find the locations of its use in place without losing context. This same experience works in reverse where you can Peek the definition of an object and see it inline without leaving your location. For information on Peek Definition in C# Dev Kit, go to the [Navigate and Edit documentation](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-navigate-edit.md).

Peek

## Quick Fixes / Suggestions

There are some basic quick fixes supported in VS Code. You will see a lightbulb and clicking on it, or pressing kb(editor.action.quickFix) provides you with a simple list of fixes/suggestions.

Quick fix

## Testing

The extension supports the following test frameworks:

* [XUnit](https://learn.microsoft.com/dotnet/core/testing/unit-testing-with-dotnet-test)
* [NUnit](https://learn.microsoft.com/dotnet/core/testing/unit-testing-with-nunit)
* [MSTest](https://learn.microsoft.com/dotnet/core/testing/unit-testing-with-mstest)

The C# Dev Kit extension provides the following features:

* Run/Debug tests cases
* View test report
* View tests in Testing Explorer

For more information, go to our [Testing documentation for C# Dev Kit](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-testing.md).

## Next steps

Read on to find out about:

* [C# Dev Kit documentation](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-get-started.md)
* [.NET Development](by-subject/vscode-docs/docs/vscode-docs-docs-languages-dotnet.md) - get up and running with cross-platform .NET
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
* [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - Use tasks to build your project and more.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Find out how to use the debugger with your project.
* [Unity development](https://code.visualstudio.com/docs/other/unity.md) - Learn about using VS Code with your Unity projects.
