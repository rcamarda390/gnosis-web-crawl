---
title: "Running and debugging Java: Launch (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Running and debugging Java: Launch (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-5.md
---

# Running and debugging Java

> Source: https://code.visualstudio.com/docs/java/java-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running and debugging Java: Launch (cont. 1).

## Launch (cont. 1)

- projectName - The preferred project in which the debugger searches for classes. There could be duplicated class names in different projects. This setting also works when the debugger looks for the specified main class when launching a program. It is required when the workspace has multiple Java projects, otherwise the expression evaluation and conditional breakpoint may not work.
- cwd - The working directory of the program. Defaults to ${workspaceFolder}.
- env - The extra environment variables for the program.
- envFile - Absolute path to a file containing environment variable definitions.
- stopOnEntry - Automatically pause the program after launching.
- console - The specified console to launch the program. If not specified, use the console specified by the java.debug.settings.console user setting.
  - internalConsole - VS Code Debug Console (input stream not supported).
  - integratedTerminal - VS Code Integrated Terminal.
  - externalTerminal - External terminal that can be configured in user settings.
- shortenCommandLine - When the project has long classpath or big VM arguments, the command line to launch the program may exceed the maximum command-line string limitation allowed by the OS. This configuration item provides multiple approaches to shorten the command line. Defaults to auto.
  - none - Launch the program with the standard command line 'java {options} classname {args}'.
  - jarmanifest - Generate the classpath parameters to a temporary classpath.jar file, and launch the program with the command line 'java -cp classpath.jar classname {args}'.
  - argfile - Generate the classpath parameters to a temporary argument file, and launch the program with the command line 'java @argfile {args}'. This value only applies to Java 9 and higher.
  - auto - Automatically detect the command-line length and determine whether to shorten the command line via an appropriate approach.
- stepFilters - Skip specified classes or methods when stepping.

## Launch (cont. 2)

  - classNameFilters - [Deprecated - replaced by skipClasses] Skip the specified classes when stepping. Class names should be fully qualified. Wildcard is supported.
  - skipClasses - Skip the specified classes when stepping. You could use the built-in variables such as '$JDK' and '$Libraries' to skip a group of classes, or add a specific class name expression, for example java.*, *.Foo.
  - skipSynthetics - Skip synthetic methods when stepping.
  - skipStaticInitializers - Skip static initializer methods when stepping.
  - skipConstructors - Skip constructor methods when stepping.
