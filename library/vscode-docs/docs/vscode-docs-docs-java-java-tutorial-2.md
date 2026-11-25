---
title: "Getting Started with Java in VS Code: Installing and setting up a Java Development Kit (JDK)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Getting Started with Java in VS Code: Installing and setting up a Java Development Kit (JDK)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-tutorial-3.md
---

# Getting Started with Java in VS Code

> Source: https://code.visualstudio.com/docs/java/java-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Java in VS Code: Installing and setting up a Java Development Kit (JDK).

## Installing and setting up a Java Development Kit (JDK)

To use Java within Visual Studio Code, you need to install a Java Development Kit (JDK) on your local environment. JDK is a software development environment used for developing Java applications.

### Supported Java versions

The [Extension Pack for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-pack) supports Java version 1.8 or above.

> Note: To configure JDKs for your projects, see [Configure Runtime for Projects](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md). To enable Java preview features, see [How can I use VS Code with new Java versions](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-faq.md).

### Installing a Java Development Kit (JDK)

If you have never installed a JDK before and need to install one, we recommend you to choose from one of these sources:

* [Amazon Corretto](https://aws.amazon.com/corretto)
* [Azul Zulu](https://www.azul.com/downloads/?package=jdk)
* [Eclipse Adoptium's Temurin](https://adoptium.net/)
* [IBM Semeru Runtimes](https://developer.ibm.com/languages/java/semeru-runtimes)
* [Microsoft Build of OpenJDK](https://www.microsoft.com/openjdk)
* [Oracle Java SE](https://www.oracle.com/java/technologies/javase-downloads.html)
* [Red Hat build of OpenJDK](https://developers.redhat.com/products/openjdk/download)
* [SapMachine](https://sapmachine.io)

## Creating a source code file

Create a folder for your Java program and open the folder with VS Code. Then in VS Code, create a new file and save it with the name Hello.java. When you open that file, the Java Language Server automatically starts loading, and you should see a language status item with a loading icon on the right side of the Status Bar showing the language status is busy. After it finishes loading, you can hover on the language status item and find the loading process has been finished successfully. You can also choose to pin the status item in the status bar.

<video src="images/java-tutorial/JavaHelloWorld.Standalone.mp4" autoplay loop muted playsinline controls title="Creating a source code file">
</video>

>Note: If you open a Java file in VS Code without opening its folder, the Java Language Server might not work properly.

VS Code will also try to figure out the correct package for the new type and fill the new file from a template. See [Create new file](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing.md).

You can also create a Java project using the Java: Create Java Project command. Bring up the Command Palette  (kb(workbench.action.showCommands)) and then type java to search for this command. After selecting the command, you will be prompted for the location and name of the project. You can also choose your build tool from this command.

<video src="images/java-tutorial/JavaHelloWorld.Project.mp4" autoplay loop muted playsinline controls title="Create Java Project">
</video>

Visual Studio Code also supports more complex Java projects — see [Project Management](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md).

## Editing source code

You can use code snippets to scaffold your classes and methods. VS Code also provides IntelliSense for code completion, and various refactor methods.

<video src="images/java-tutorial/edit-code.mp4" autoplay loop muted playsinline controls title="Editing source code">
</video>

To learn more about editing Java, see [Java Editing](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing.md).

## Running and debugging your program

To run and debug Java code, set a breakpoint, then either press kb(workbench.action.debug.start) on your keyboard or use the Run > Start Debugging menu item. You can also use the Run|Debug CodeLens option in the editor. After the code compiles, you can see all your variables and threads in the Run and Debug view.

<video src="images/java-tutorial/run-debug.mp4" autoplay loop muted playsinline controls title="Running and debugging your program">
</video>

The debugger also supports advanced features such as [Hot Code Replace](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md) and conditional breakpoints.

For more information, see [Java Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md).
