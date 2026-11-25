---
title: "Java in Visual Studio Code: Working with Java source files"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/java.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java in Visual Studio Code: Working with Java source files."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java-4.md
---

# Java in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/java.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java in Visual Studio Code: Working with Java source files.

## Working with Java source files

You can use VS Code to read, write, run, and debug Java source file(s) without creating a project. VS Code for Java supports two modes, lightweight and standard. Lightweight mode is ideal for scenarios that only deal with source file(s). If you want to work with a full-scale project, standard mode will be required. You can easily switch from lightweight mode to standard mode, when needed. To learn more, see [Lightweight Mode](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md).

## Working with Java projects

There are three things you must understand to work with Java in VS Code:

1. How does VS Code handle Workspaces?
2. How does VS Code handle Java?
3. How does VS Code handle Workspaces that contain Java?

## VS Code Workspaces

In Visual Studio Code, a "Workspace" means a collection of one or more filesystem folders (and their children) and all of the VS Code configurations that take effect when that "Workspace" is open in VS Code.  There are two kinds of "Workspaces" in VS Code, "folder workspaces" and "multi-root workspaces".

A "folder workspace" is presented by VS Code when you open a filesystem folder (directory) in VS Code.

A "multi-root workspace" can refer to multiple folders (directories) from disparate parts of the file system and VS Code displays the contents of the folder(s) of the workspace together in the [File Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md). To learn more, see [Multi-root Workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md).

## Java projects in VS Code

In contrast to IDEs such as IntelliJ IDEA, NetBeans, or Eclipse, the concept of a "Java project" is provided entirely by extensions, and is not a core concept in the base VS Code. When working with "Java projects" in VS Code, you must have the necessary extensions installed to work with those project files.

For example, Maven, Eclipse, and Gradle Java projects are supported through [Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java), by utilizing [M2Eclipse](https://www.eclipse.org/m2e/), which provides Maven support, and [Buildship](https://github.com/eclipse/buildship), which provides Gradle support through the [Eclipse JDT Language Server](https://github.com/eclipse/eclipse.jdt.ls).

With [Maven for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-maven), you can generate projects from [Maven Archetypes](https://maven.apache.org/guides/introduction/introduction-to-archetypes.html), browse through all the Maven projects within your workspace, and execute Maven goals easily from an embedded explorer. Projects can also be created and managed with the [Project Manager for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-dependency) extension.

<video autoplay loop muted playsinline controls title="Using the Java Projects view from the Project Manager for Java extension">
  <source src="images/java/package-viewer.mp4" type="video/mp4">
</video>

Visual Studio Code also supports working with standalone Java files outside of a Java project, described in the [Getting Started with Java](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-tutorial.md) tutorial.

## VS Code Workspaces that contain Java projects

Assuming the necessary Java extensions are installed, opening a VS Code workspace that contains Java artifacts will cause those extensions to understand those artifacts and present options for working with them.

More details about Java project support can be found in [Java Project Management in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md) and [Java Build Tools](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-build.md).
