---
title: "Java in Visual Studio Code: Editing"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/java.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java in Visual Studio Code: Editing."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java-5.md
---

# Java in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/java.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java in Visual Studio Code: Editing.

## Editing

### Code Navigation

Java in Visual Studio Code also supports source code navigation features such as search for symbol, Peek Definition, and Go to Definition. The [Spring Boot Tools](https://marketplace.visualstudio.com/items?itemName=vmware.vscode-spring-boot) extension provides enhanced navigation and code completion support for [Spring Boot](https://projects.spring.io/spring-boot/) projects.

One of the key advantages of VS Code is speed. When you open your Java source file or folder, within a few seconds, with the help of [Lightweight Mode](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md), you will be able to navigate your code base with the Outline view, as well as commands such as Go to Definition and Go to Reference. This is especially useful when you open a project for the first time.

### Code Completion

[IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) is a general term for language features, including intelligent code completion (in-context method and variable suggestions) across all your files and for both built-in and third-party modules. VS Code supports code completion and IntelliSense for Java through [Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java). It also provides AI-assisted IntelliSense called [IntelliCode](https://visualstudio.microsoft.com/services/intellicode/) by putting what you're most likely to use at the top of your completion list.

<video autoplay loop muted playsinline controls title="Java inline code completions and hovers">
  <source src="images/java/Intellisense.mp4" type="video/mp4">
</video>

## Enhance completions with AI

GitHub Copilot provides coding suggestions as you type in your editor. You can also ask Copilot coding-related questions, such as how best to code something, how to fix a bug, or how someone else's code works.

Learn how to get started with [AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Code snippets

Visual Studio Code supports a wide range of popular Java code snippets to make you more productive, such as class/interface, syserr, sysout, if/else, try/catch, static main method. Using information from Java language server, it also provides a preview of the code snippet during the selection.

For example, typing "sout" or "sysout" will produce a code snippet for System.out.println().<br>
Similarly, typing "main" or "psvm" will generate a code snippet for public static void main(String[] args) {}.

We support a wide range of code snippet shortcuts and postfix completion features. To see the complete list, see [Code Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing.md). VS Code also supports a range of [Refactoring](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring.md) and [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-linting.md) features.

Code Snippet

## Debugging

[Debugger for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-debug) is a lightweight Java Debugger based on [Java Debug Server](https://github.com/microsoft/java-debug). It works with [Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java) to allow users to debug Java code within Visual Studio Code.

Starting a debugging session is easy: click the Run|Debug button available at the CodeLens of your main() function, or press kb(workbench.action.debug.start). The debugger will automatically generate the proper configuration for you.

<video autoplay loop muted playsinline controls title="Setting a breakpoint, launching the debugging, and using Hot Code Replace">
  <source src="images/java/resolve-main.mp4" type="video/mp4">
</video>

Although it's lightweight, the Java debugger supports advanced features such as expression evaluation, conditional breakpoints, and [Hot Code Replace](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md). For more debugging-related information, visit [Java Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md).
