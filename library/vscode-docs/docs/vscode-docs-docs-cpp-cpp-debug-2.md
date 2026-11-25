---
title: "Debug C++ in Visual Studio Code: Locate source files"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-debug.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Debug C++ in Visual Studio Code: Locate source files."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug-3.md
---

# Debug C++ in Visual Studio Code

> Source: https://code.visualstudio.com/docs/cpp/cpp-debug.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Debug C++ in Visual Studio Code: Locate source files.

## Locate source files

The source file location can be changed if the source files are not located in the compilation location. This is done by simple replacement pairs added in the sourceFileMap section. The first match in this list will be used.

For example:

```json
"sourceFileMap": {
    "/build/gcc-4.8-fNUjSI/gcc-4.8-4.8.4/build/i686-linux-gnu/libstdc++-v3/include/i686-linux-gnu": "/usr/include/i686-linux-gnu/c++/4.8",
    "/build/gcc-4.8-fNUjSI/gcc-4.8-4.8.4/build/i686-linux-gnu/libstdc++-v3/include": "/usr/include/c++/4.8"
}
```

## GDB, LLDB, and LLDB-MI Commands (GDB/LLDB)

For the C++ (GDB/LLDB) debugging environment, you can execute GDB, LLDB and LLDB-MI commands directly through the debug console with the -exec command, but be careful, executing commands directly in the debug console is untested and might crash VS Code in some cases.

## Other debugging features

* Unconditional breakpoints
* Watch window
* Call stack
* Stepping

For more information on debugging with VS Code, see this introduction to [debugging in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

For additional ways to configure the launch.json file so that you can debug your C/C++ app, see [Configure C/C++ debugging](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-launch-json-reference.md).

### Natvis framework

You create custom views of C++ object in the debugger with the [Natvis](https://learn.microsoft.com/visualstudio/debugger/create-custom-views-of-native-objects) framework. You can read the [Custom views for native objects](https://code.visualstudio.com/docs/cpp/natvis.md) topic for details on using Natvis with the C/C++ extension.

### Debug remotely

For information about attaching to a remote process, such as debugging a process in a Docker container, see [Pipe transport](https://code.visualstudio.com/docs/cpp/pipe-transport.md).

### Debug the debugger

If you are experiencing a debugging problem with the extension that we can't diagnose based on information in your issue report, we might ask you to enable logging and send us your logs. See [Enable logging for the debug adapter](https://code.visualstudio.com/docs/cpp/enable-logging-cpp.md#enable-logging-for-the-debug-adapter) to learn how to get C/C++ extension logs.

## Symbols and code navigation

All platforms:

* Because the extension doesn't parse function bodies, Peek Definition and Go to Definition don't work for symbols defined inside the body of a function.
