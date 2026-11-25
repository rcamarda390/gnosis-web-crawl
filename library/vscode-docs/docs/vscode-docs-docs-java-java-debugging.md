---
title: "Running and debugging Java"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Running and debugging Java."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-2.md
---

# Running and debugging Java

> Source: https://code.visualstudio.com/docs/java/java-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running and debugging Java.

Visual Studio Code allows you to debug Java applications through the [Debugger for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-debug) extension. It's a lightweight Java debugger based on [Java Debug Server](https://github.com/microsoft/java-debug), which extends the [Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java).

Here's a list of supported debugging features:

- Launch/Attach
- Breakpoints
- Exceptions
- Pause & Continue
- Step In/Out/Over
- Variables
- Call Stacks
- Threads
- Debug Console
- Evaluation
- Hot Code Replace

The Java debugger is an open-source project, which welcomes contributors to collaborate through GitHub repositories:

- [Debugger for Java](https://github.com/microsoft/vscode-java-debug)
- [Java Debug Server for Visual Studio Code](https://github.com/microsoft/java-debug)

If you run into any issues when using the features below, you can contact us by entering an [issue](https://github.com/microsoft/vscode-java-pack/issues).

## Install

To get the complete Java language support in Visual Studio Code, you can install the [Extension Pack for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-pack), which includes the Debugger for Java extension.

<a class="install-extension-btn" href="vscode:extension/vscjava.vscode-java-pack">Install the Extension Pack for Java</a>

>For details on how to get started with the extension pack, you can review the [Getting Started with Java](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-tutorial.md) tutorial.

## Configure

By default, the debugger will run out-of-box by automatically finding the main class and generating a default launch configuration in memory to launch your application.

If you would like to customize and persist your launch configuration, you can select the create a launch.json file link in the Run and Debug view.

Debug Menu

The launch.json file is located in a .vscode folder in your workspace (project root folder).

For more details on how to create the launch.json, read [Launch configurations](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md); for more details on configuration options for Java, you can read [Configuration options](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md).

## Run and Debug

The debugger extension provides multiple ways to run and debug your Java application.

### Run from CodeLens

You will find Run|Debug on the [CodeLens](https://code.visualstudio.com/blogs/2017/02/12/code-lens-roundup.md) of your main() function.

CodeLens

### Run from Editor menu

Another way to start debugging is to select Run Java or Debug Java menu from the top editor title bar.

EditorMenu

### Run from pressing F5

Pressing kb(workbench.action.debug.start), the debugger will automatically find the entry point of your project and start debugging. You can also start a debugging session from the Run and Debug view from the side bar of VS Code. See more at [Debugging in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

## Debugging single files

In addition to support for debugging Java projects managed by build tools, VS Code also supports for debugging single Java files without any project.

<video src="images/java-debugging/single-file-debugging.mp4" autoplay loop muted playsinline controls title="Debugging a single Main.java file">
</video>

## Debug session inputs

The default Debug Console in VS Code doesn't support inputs. If your program needs inputs from a terminal, you can use the Integrated Terminal (kb(workbench.action.terminal.toggleTerminal)) within VS Code or an external terminal to launch it. You can also use the user setting java.debug.settings.console to configure a global console for all Java debug sessions.

<video src="images/java-debugging/launch-in-terminal.mp4" autoplay loop muted playsinline controls title="Debugging a Java app that takes input via the Integrated Terminal">
</video>
