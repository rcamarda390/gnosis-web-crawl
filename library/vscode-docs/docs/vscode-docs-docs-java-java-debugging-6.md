---
title: "Running and debugging Java: User settings (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Running and debugging Java: User settings (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-5.md
---

# Running and debugging Java

> Source: https://code.visualstudio.com/docs/java/java-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running and debugging Java: User settings (cont. 1).

## User settings (cont. 1)

- java.debug.settings.forceBuildBeforeLaunch: Force building the workspace before launching java program, defaults to true.
- java.debug.settings.console: The specified console to launch a Java program, defaults to integratedTerminal. If you want to customize the console for a specific debug session, please modify the console configuration in launch.json.
  - internalConsole - VS Code Debug Console (input stream not supported).
  - integratedTerminal - VS Code Integrated Terminal.
  - externalTerminal - External terminal that can be configured in user settings.
- java.debug.settings.exceptionBreakpoint.skipClasses: Skip the specified classes when breaking on exception. You could use the built-in variables such as '$JDK' and '$Libraries' to skip a group of classes, or add a specific class name expression, for example java.*, *.Foo.
- java.debug.settings.stepping.skipClasses: Skip the specified classes when stepping. You could use the built-in variables such as '$JDK' and '$Libraries' to skip a group of classes, or add a specific class name expression, for example java.*, *.Foo.
- java.debug.settings.stepping.skipSynthetics: Skip synthetic methods when stepping.
- java.debug.settings.stepping.skipStaticInitializers: Skip static initializer methods when stepping.
- java.debug.settings.stepping.skipConstructors: Skip constructor methods when stepping.
- java.debug.settings.jdwp.limitOfVariablesPerJdwpRequest: The maximum number of variables or fields that can be requested in one JDWP request. The higher the value, the less frequently debuggee will be requested when expanding the variable view. Also a large number can cause JDWP request timeout. Defaults to 100.
- java.debug.settings.jdwp.requestTimeout: The timeout (ms) of JDWP request when the debugger communicates with the target JVM. Defaults to 3000.

## User settings (cont. 2)

- java.debug.settings.vmArgs: The default VM arguments to launch the Java program. For example, use '-Xmx1G -ea' to increase the heap size to 1 GB and enable assertions. If you want to customize the VM arguments for a specific debug session, you can modify the 'vmArgs' config in launch.json.
- java.silentNotification: Controls whether notifications can be used to report progress. If true, use status bar to report progress instead. Defaults to false.

## Troubleshooting

If you encounter issues when using the debugger, a detailed troubleshooting guide can be found in the [vscode-java-debug GitHub repository](https://github.com/microsoft/vscode-java-debug/blob/main/Troubleshooting.md).

Common issues explained include:

- Java Language Support extension fails to start.
- Build failed, do you want to continue?
- *.java isn't on the classpath. Only syntax errors will be reported.
- Program Error: Could not find or load main class X.
- Program throws ClassNotFoundException.
- Failed to complete Hot Code Replace.
- Please specify the host name and the port of the remote debuggee in the launch.json.
- Failed to evaluate. Reason: Cannot evaluate because the thread is resumed.
- Cannot find a class with the main method.
- No delegateCommandHandler for vscode.java.startDebugSession when starting Debugger.
- Failed to resolve classpath.
- Request type "X" is not supported. Only "launch" and "attach" are supported.

## Feedback and questions

You can find the full list of issues at the [vscode-java-debug](https://github.com/microsoft/vscode-java-debug/issues) repository. You can submit a [bug or feature suggestion](https://github.com/microsoft/vscode-java-debug/issues/new) and participate in the community driven [vscode-java-debug Gitter channel](https://gitter.im/Microsoft/vscode-java-debug).

## Next steps

Read on to find out about:

- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Find out how to use the debugger in VS Code with your project for any language.

And for Java:

- [Java testing](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing.md) - Test Java within VS Code with the Java Test Runner extension.
- [Java extensions](by-subject/vscode-docs/docs/vscode-docs-docs-java-extensions.md) - Learn about more useful Java extensions for VS Code.
