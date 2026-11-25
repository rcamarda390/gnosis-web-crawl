---
title: "Running and debugging Java: Configuration options"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Running and debugging Java: Configuration options."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-debugging-4.md
---

# Running and debugging Java

> Source: https://code.visualstudio.com/docs/java/java-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running and debugging Java: Configuration options.

## Configuration options

There are many options and settings available to configure the debugger. For example, configuring the JVM arguments and environment variables is easily done with launch options.

<video src="images/java-debugging/launch-configuration.mp4" autoplay loop muted playsinline controls title="Adding various configuration options to the workspace launch.json file">
</video>

Consult the documentation for the [Language Support for Java™ by Red Hat](https://marketplace.visualstudio.com/items?itemName=redhat.java) extension for help with setting up your project.

For many commonly used setups, there are samples available in [VS Code Java Debugger Configuration](https://github.com/microsoft/vscode-java-debug/blob/main/Configuration.md). The document explains how the Java debugger automatically generates configurations for you, and if you need to modify them, how to do so with the main class, different arguments, environment, attaching to other Java processes, and usage of more advanced features.

Below are all the configurations available for Launch and Attach. For more information about how to write the launch.json file, refer to [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

## Launch

- mainClass (required) - The fully qualified class name (for example [java module name/]com.xyz.MainApp) or the java file path of the program entry.
- args - The command-line arguments passed to the program. Use "${command:SpecifyProgramArgs}" to prompt for program arguments. It accepts a string or an array of strings.
- sourcePaths - The extra source directories of the program. The debugger looks for source code from project settings by default. This option allows the debugger to look for source code in extra directories.
- modulePaths - The modulepaths for launching the JVM. If not specified, the debugger will automatically resolve from current project.
  - $Auto - Automatically resolve the modulepaths of current project.
  - $Runtime - The modulepaths within 'runtime' scope of current project.
  - $Test - The modulepaths within 'test' scope of current project.
  - !/path/to/exclude - Exclude the specified path from modulepaths.
  - /path/to/append - Append the specified path to the modulepaths.
- classPaths - The classpaths for launching the JVM. If not specified, the debugger will automatically resolve from current project.
  - $Auto - Automatically resolve the classpaths of current project.
  - $Runtime - The classpaths within 'runtime' scope of current project.
  - $Test - The classpaths within 'test' scope of current project.
  - !/path/to/exclude - Exclude the specified path from classpaths.
  - /path/to/append - Append the specified path to the classpaths.
- encoding - The file.encoding setting for the JVM. If not specified, 'UTF-8' will be used. Possible values can be found in [Supported Encodings](https://docs.oracle.com/javase/8/docs/technotes/guides/intl/encoding.doc.html).
- vmArgs - The extra options and system properties for the JVM (for example -Xms\<size\> -Xmx\<size\> -D\<name\>=\<value\>), it accepts a string or an array of string.
