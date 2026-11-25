---
title: "Navigate and edit Java source code: IntelliSense"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Navigate and edit Java source code: IntelliSense."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing-2.md
---

# Navigate and edit Java source code

> Source: https://code.visualstudio.com/docs/java/java-editing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Navigate and edit Java source code: IntelliSense.

## IntelliSense

Code completion in Visual Studio Code for Java is provided by [Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java). The extension is powered by the same [Java development tools (JDT)](https://www.eclipse.org/jdt/) behind Eclipse, so you can expect the same level of support.

In addition, there's also AI-assisted IntelliSense called [IntelliCode](https://visualstudio.microsoft.com/services/intellicode/). It saves you time by putting what you're most likely to use at the top of your completion list. IntelliCode recommendations are based on thousands of open-source projects on GitHub each with over 100 stars, so it's trained on the most common usages from high-quality projects. When combined with the context of your code, the completion list is tailored to promote those practices. Here's IntelliCode for Java in action.

<video src="images/java-editing/intellicode.mp4" autoplay loop muted playsinline controls title="IntelliSense code completion suggestions">
</video>

IntelliCode works well with popular Java libraries and frameworks like Java SE and Spring. It will help you whether you are doing monolithic web apps or modern microservices.

## Create new file

VS Code supports applying templates when you create a Java source file. When you create a .java file in the File Explorer, the language server will automatically generate the class body, and fill the package info for you:

<video src="images/java-editing/create-new-file.mp4" autoplay loop muted playsinline controls title="Create new file">
</video>

## Code snippets

Visual Studio Code supports a wide range of popular Java code snippets to make you more productive, such as class/interface, syserr, sysout, if/else, try/catch, static main method. Using information from Java language server, it also provides a preview of the code snippet during the selection.

For example, typing "sout" or "sysout" will produce a code snippet for System.out.println().<br>
Similarly, typing "main" or "psvm" will generate a code snippet for public static void main(String[] args) {}.

Code Snippet

The complete list of shortcuts is listed below:

## Code snippet shortcuts

| shortcut key | description |
|---|---|
| ctor | Public constructor |
| dowhile | Do-while statement |
| foreach, iter | Iterate over an array or Iterable |
| fori | Iterate over array |
| if | If statement |
| ifelse | If-else statement |
| ifnull | If statement checking for null |
| ifnotnull | If statement checking for not null |
| main, psvm | Public static main method |
| new | Create new Object |
| private_method | Private method |
| private_static_method | Private static method |
| prf | Private field |
| protected_method | Protected method |
| public_method | Public method |
| public_static_method | Public static method |
| switch | Switch statement |
| syserr, serr | Print to standard err |
| sysout, sout | Print to standard out |
| systrace, soutm | Print current method to standard out |
| try_catch | Try/catch block |
| try_resources | Try-with-resources statement |
| while | While statement |

## Postfix snippet shortcuts

| shortcut key | template content | description |
|---|---|---|
| cast | ((SomeType) expr) | Casts the expression to a new type |
| else | if (!expr) | Creates a negated if statement |
| for | for (T item : expr) | Creates a for statement |
| fori | for (int i = 0; i < expr.length; i++) | Creates a for statement which iterates over an array |
| forr | for (int i = expr.length-1; i >= 0; i--) | Creates a for statement which iterates over an array in reverse order |
| if | if (expr) | Creates an if statement |
| nnull | if (expr != null) | Creates an if statement and checks if the expression does not resolve to null |
| null | if (expr == null) | Creates an if statement which checks if expression resolves to null |
| sysout | System.out.println(expr) | Sends the affected string to a System.out.println(..) call |
| throw | throw expr | Throws the given Exception |
| var | T name = expr | Creates a new variable |
| while | while (expr) {} | Creates a while loop |
