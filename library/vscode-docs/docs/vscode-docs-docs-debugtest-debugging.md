---
title: "Debug code with Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug code with Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-2.md
---

# Debug code with Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug code with Visual Studio Code.

Use the debugger in Visual Studio Code to pause your application, inspect its state, and step through code to find the cause of a problem. This article explains how to start a session in your project and use the debugging tools to investigate it.

Choose a starting point:

* New to debugging in VS Code: follow the [debugging quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-quickstart.md) to find and fix a bug in a practice project.

* Debug an existing project: check the prerequisites, then start a debugging session.

* Customize how your application starts: [create a debug configuration](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md) for arguments, environment variables, startup tasks, or attaching to a process.

* Debugging isn't working: use the troubleshooting checks.

## Prerequisites

Install the runtime or SDK needed to run your application, and confirm that the application builds or runs outside the debugger. VS Code includes a debugger for JavaScript, TypeScript, and Node.js, but it doesn't install their runtimes or build tools.

For other languages, install a debugger extension. Use the guide for your language or runtime to complete setup:

* [Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md) or [browser JavaScript](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md).
* [Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md).
* [Java](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md).
* [C#](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging.md).
* [C++](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug.md).

## Start a debugging session

Running code normally executes it without pausing for inspection. Starting it with the debugger lets you pause at breakpoints and inspect the state before the next line runs.

To run your code until it reaches a breakpoint:

1. Open your project folder, and then open the source file that you want to debug.

1. Set a breakpoint by selecting the editor margin next to a line of executable code or by pressing kb(editor.debug.action.toggleBreakpoint).

    A red circle indicates a breakpoint.

1. Start debugging with kb(workbench.action.debug.start), or open the Run and Debug view (kb(workbench.view.debug)) and select Run and Debug.

1. If prompted, select the debugger for your language or runtime.

    For a simple application, VS Code tries to run the active file. If your application requires a specific entry point, command-line arguments, environment variables, or another custom setup, [create a launch.json configuration](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md).

1. When execution pauses at the breakpoint, inspect values in the VARIABLES section and review the function calls in the CALL STACK section. The highlighted execution line is the line that runs next.

1. Use Step Over (kb(workbench.action.debug.stepOver)) to run the current line, and inspect how values change. Use Continue (kb(workbench.action.debug.continue)) to run until the next breakpoint or the end of the program.

Keep the application paused while you inspect variables or evaluate expressions. If execution doesn't pause, see Troubleshoot debugging.

## Debugger user interface

Screenshot showing a paused debug session with the Run and Debug view, editor breakpoint, Debug toolbar, and Debug Console.

During a debugging session, use these areas of the interface:

* Run and Debug view: inspect variables and expressions, manage breakpoints, and navigate the call stack.
* Editor: see the current execution line, set breakpoints, and inspect values inline or by hovering over code.
* Debug toolbar: control the flow of the application.
* Debug Console: view debugger output and evaluate expressions.
* Debug status: select the active debug configuration from the Status Bar.

## Data inspection

When execution pauses, inspect the current application state in the Run and Debug view or evaluate expressions in the Debug Console.
