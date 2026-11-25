---
title: "Navigate and edit Java source code: Type Hierarchy"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Navigate and edit Java source code: Type Hierarchy."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing-3.md
---

# Navigate and edit Java source code

> Source: https://code.visualstudio.com/docs/java/java-editing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Navigate and edit Java source code: Type Hierarchy.

## Type Hierarchy

A Type Hierarchy view shows the inheritance relationships between Java Objects. You can right-click on a type and pick Show Type Hierarchy.

<video src="images/java-editing/type-hierarchy.mp4" autoplay loop muted playsinline controls title="Type hierarchy">
</video>

## Folding regions

Folding regions allows you to fold or unfold code snippet to better view the source code.

<video src="images/java-editing/folding-range.mp4" autoplay loop muted playsinline controls title="Folding regions">
</video>

## Smart Selection

With [Smart Selection](https://code.visualstudio.com/updates/v1_33.md#smart-select-api) (semantic selection), you can expand or shrink the selection range based on the semantic information of the caret position in your source code.

* To expand the selection, use kb(editor.action.smartSelect.expand).
* To shrink the selection, use kb(editor.action.smartSelect.shrink).

<video src="images/java-editing/smart-selection.mp4" autoplay loop muted playsinline controls title="Smart selections">
</video>

## Semantic Highlighting

Syntax highlighting is an important feature that allows you to read code more efficiently. With the help of [Semantic Highlighting](https://github.com/microsoft/vscode/wiki/Semantic-Highlighting-Overview), VS Code can provide more accurate source code coloring based on symbol information from the Java language service.

Below is just one example, left is the behavior after enabling semantic highlighting and right is the one with only syntax highlighting.

Semantic Highlighting

You can learn more about the details of Java semantic highlighting on the [Java Language Support extension wiki](https://github.com/redhat-developer/vscode-java/wiki/Semantic-Highlighting).

## Navigating code with Spring Boot

The [Spring Boot Tools](https://marketplace.visualstudio.com/items?itemName=vmware.vscode-spring-boot) extension provides enhanced navigation and code completion support for Spring Boot projects.

* @/ shows all defined request mappings (mapped path, request method, source location)
* @+ shows all defined beans (bean name, bean type, source location)
* @> shows all functions (prototype implementation)
* @ shows all Spring annotations in the code

Spring Navigation

To learn more about Spring Boot support with Visual Studio Code, read [Spring Boot in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-spring-boot.md).

## Code editing

Editing code is also easy with IntelliSense for smart code completions and signature details. You can use code snippets as well as various code actions such as generating Getters/Setters and organizing imports to further boost your productivity.

<video src="images/java-editing/code-editing.mp4" autoplay loop muted playsinline controls title="Code editing">
</video>

Java support in Visual Studio Code detects issues within your code automatically, and provides you with Quick Fix suggestions.

<video src="images/java-editing/quick-fix.mp4" autoplay loop muted playsinline controls title="Quick fix suggestions">
</video>

For more details about refactoring and code actions, see [Refactoring and Source Actions](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring.md).
