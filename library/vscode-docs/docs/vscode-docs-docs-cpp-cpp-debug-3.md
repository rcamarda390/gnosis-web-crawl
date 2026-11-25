---
title: "Debug C++ in Visual Studio Code: Debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cpp-debug.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Debug C++ in Visual Studio Code: Debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug-2.md
---

# Debug C++ in Visual Studio Code

> Source: https://code.visualstudio.com/docs/cpp/cpp-debug.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Debug C++ in Visual Studio Code: Debugging.

## Debugging

Windows:

* GDB on Cygwin and MinGW cannot break a running process. To set a breakpoint when the application is running (not stopped under the debugger), or to pause the application being debugged, press kbstyle(Ctrl-C) in the application's terminal.
* GDB on Cygwin cannot open core dumps.

Linux:

* You may see an error saying: ptrace: Operation not permitted. This is due to GDB needing elevated permissions in order to attach to a process. This can be solved using the solutions below:
    1. When using *attach to process*, you need to provide your password before the debugging session can begin.
    1. To disable this error temporarily, use the following command:

        echo 0 | sudo tee /proc/sys/kernel/yama/ptrace_scope

    1. To remove the error permanently, add a file called 10-ptrace.conf to /etc/sysctl.d/ and add the following kernel.yama.ptrace_scope = 0.

macOS:

* LLDB:
    * When debugging with LLDB, if the Terminal window is closed while in break mode, debugging does not stop. Debugging can be stopped by pressing the Stop button.
    * When debugging is stopped the Terminal window is not closed.
* GDB:
    * Additional manual install steps are required to use GDB on macOS. See _Manual Installation of GDB for OS X_ in the [README](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools).
    * When attaching to a process with GDB, the application being debugged cannot be interrupted. GDB will only bind breakpoints set while the application is not running (either before attaching to the application, or while the application is in a stopped state). This is due to [a bug in GDB](https://sourceware.org/bugzilla/show_bug.cgi?id=20035).
    * Core dumps cannot be loaded when debugging with GDB because GDB [does not support the core dump format used in macOS](https://www.sourceware.org/ml/gdb/2014-01/msg00036.html).
    * When attached to a process with GDB, break-all will end the process.

## Next steps

Read on to find out about:

* [Configure VS Code for Windows Subsystem for Linux](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-wsl.md)
* [Configure VS Code for Mingw-w64 and GCC](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw.md)
* [Configure VS Code for macOS](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac.md)
* [Configure C/C++ debugging](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-launch-json-reference.md) - Learn about additional debugger configuration options.
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful Visual Studio Code editor.
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
* [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - use tasks to build your project and more.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - find out about the Visual Studio Code debugger.

If you have any other questions or run into any issues, please file an issue on [GitHub](https://github.com/microsoft/vscode-cpptools/issues).
