---
title: "Running and debugging Java: Breakpoints"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Running and debugging Java: Breakpoints."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-3.md
---

# Running and debugging Java

> Source: https://code.visualstudio.com/docs/java/java-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running and debugging Java: Breakpoints.

## Breakpoints

The Debugger for Java supports various breakpoints, such as line breakpoints, conditional breakpoints, data breakpoints, and logpoints.

### Breakpoint - Conditional breakpoint

With the help of expression evaluation, the debugger also supports conditional breakpoints. You can set your breakpoint to break when the expression evaluates to true.

<video src="images/java-debugging/conditional-bp.mp4" autoplay loop muted playsinline controls title="Setting a conditional breakpoint when i==1000">
</video>

### Breakpoint - Data breakpoint

You can have the debugger break when a variable changes its value. Note that the data breakpoint can only be set inside a debug session. This means you need to launch your application and break on a regular breakpoint first. You can then pick a field in the VARIABLES view and set a data breakpoint.

Data Breakpoint

### Breakpoint - Logpoints

[Logpoints](https://code.visualstudio.com/blogs/2018/07/12/introducing-logpoints-and-auto-attach.md#introducing-logpoints) are also supported by the Java Debugger. Logpoints allow you to send output to the Debug Console without editing code. They're different from breakpoints because they don't stop the execution flow of your application.

<video src="images/java-debugging/logpoints.mp4" autoplay loop muted playsinline controls title="Adding a Logpoint that outputs the value of result.size to the Debug Console">
</video>

### Breakpoint - Triggered breakpoints

A triggered breakpoint is a breakpoint that is automatically enabled once another breakpoint is hit. They can be very useful when diagnosing failure cases in code that happen only after a certain precondition.

Triggered breakpoints can be set by right-clicking on the glyph margin, selecting Add Triggered Breakpoint, and then choosing which other breakpoint enables the breakpoint.

<video src="../debugtest/images/debugging/debug-triggered-breakpoint.mp4" autoplay loop controls muted></video>

## Expression evaluation

The debugger also lets you evaluate expressions in the WATCH window as well as the Debug Console.

<video src="images/java-debugging/expression-evaluation.mp4" autoplay loop muted playsinline controls title="Add an expression to the WATCH window to display the owner object">
</video>

## Hot Code Replace

Another advanced feature the debugger supports is 'Hot Code' replacement. Hot Code Replace (HCR) is a debugging technique whereby the Debugger for Java transmits the class changes over the debugging channel to another Java Virtual Machine (JVM). HCR facilitates experimental development and fosters iterative trial-and-error coding. With this new feature, you can start a debugging session and change a Java file in your development environment, and the debugger will replace the code in the running JVM. No restart is required, which is why it's called "hot". Below is an illustration of how you can use HCR with Debugger for Java in VS Code.

<video src="images/java-debugging/hcr.mp4" autoplay loop muted playsinline controls title="Using Hot Code replacement to change string output during a debug session">
</video>

You may use the debug setting java.debug.settings.hotCodeReplace to control how to trigger Hot Code Replace. The possible setting values are:

- manual - Click the toolbar to apply the changes (default).
- auto - Automatically apply the changes after compilation.
- never - Disable Hot Code Replace.

## Step filtering

Step filtering is supported by the extension to filter out types that you do not want to see or step through while debugging. With this feature, you can configure the packages to filter within your launch.json so they can be skipped when you step through.

<video src="images/java-debugging/step-filter.mp4" autoplay loop muted playsinline controls title="Adding a step filter to avoid stepping into java.lang.ClassLoader">
</video>
