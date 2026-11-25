---
title: "Running and debugging Java: Attach"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Running and debugging Java: Attach."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-6.md
---

# Running and debugging Java

> Source: https://code.visualstudio.com/docs/java/java-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running and debugging Java: Attach.

## Attach

- hostName (required) - The host name or IP address of remote debuggee.
- port (required) - The debug port of remote debuggee.
- processId - Use process picker to select a process to attach, or Process ID as integer.
  - ${command:PickJavaProcess} - Use process picker to select a process to attach.
  - An integer PID - Attach to the specified local process.
- timeout - Time out value before reconnecting, in milliseconds (default to 30000 ms).
- sourcePaths - The extra source directories of the program. The debugger looks for source code from project settings by default. This option allows the debugger to look for source code in extra directories.
- projectName - The preferred project in which the debugger searches for classes. There could be duplicated class names in different projects. It is required when the workspace has multiple Java projects, otherwise the expression evaluation and conditional breakpoint may not work.
- stepFilters - Skip specified classes or methods when stepping.
  - classNameFilters - [Deprecated - replaced by skipClasses] Skip the specified classes when stepping. Class names should be fully qualified. Wildcard is supported.
  - skipClasses - Skip the specified classes when stepping. You could use the built-in variables such as '$JDK' and '$Libraries' to skip a group of classes, or add a specific class name expression, for example java.*, *.Foo.
  - skipSynthetics - Skip synthetic methods when stepping.
  - skipStaticInitializers - Skip static initializer methods when stepping.
  - skipConstructors - Skip constructor methods when stepping.

## User settings

- java.debug.logLevel: Minimum level of debugger logs that are sent to VS Code, defaults to warn.
- java.debug.settings.showHex: Show numbers in hex format in Variables, defaults to false.
- java.debug.settings.showStaticVariables: Show static variables in Variables, defaults to false.
- java.debug.settings.showQualifiedNames: Show fully qualified class names in Variables, defaults to false.
- java.debug.settings.showLogicalStructure: Show the logical structure for the Collection and Map classes in Variables, defaults to true.
- java.debug.settings.showToString: Show 'toString()' value for all classes that override 'toString' method in Variables, defaults to true.
- java.debug.settings.maxStringLength: The maximum length of strings displayed in Variables or Debug Console. Strings longer than this limit will be trimmed. The default is 0, which means no trim is performed.
- java.debug.settings.hotCodeReplace: Reload the changed Java classes during debugging, defaults to manual. Make sure java.autobuild.enabled is not disabled for the [Java Language Support extension](https://github.com/redhat-developer/vscode-java). See the [Hot Code Replace wiki page](https://github.com/microsoft/vscode-java-debug/wiki/Hot-Code-Replace) for more information about usages and limitations.
  - manual - Click the toolbar to apply the changes.
  - auto - Automatically apply the changes after compilation.
  - never - Never apply the changes.
- java.debug.settings.enableHotCodeReplace: Enable Hot Code Replace for Java code. Make sure the auto build is not disabled for [VS Code Java](https://github.com/redhat-developer/vscode-java). See the [Hot Code Replace wiki page](https://github.com/microsoft/vscode-java-debug/wiki/Hot-Code-Replace) for more information about usages and limitations.
- java.debug.settings.enableRunDebugCodeLens: Enable the CodeLens provider for the run and debug buttons over main entry points, defaults to true.
