---
title: "Get started with CMake Tools on Linux: Debug hello world"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cmake-linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Get started with CMake Tools on Linux: Debug hello world."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cmake-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cmake-linux-2.md
---

# Get started with CMake Tools on Linux

> Source: https://code.visualstudio.com/docs/cpp/cmake-linux.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Get started with CMake Tools on Linux: Debug hello world.

## Debug hello world

To run and debug your project, open main.cpp and put a breakpoint on the std::cout line.
Then open the Command Palette (kb(workbench.action.showCommands)) and run CMake: Debug. The debugger will stop on the std::cout line:

Debug

Go ahead and press kb(workbench.action.debug.start) to continue.

You've now used the VS Code CMake Tools extension to use CMake to build and debug a C++ app on Ubuntu. The steps are the same for other platforms; the difference being how you install CMake and the compiler/debugger for the platform of your choice. For instructions on setting up compilers/debuggers for other platforms, see the following:

* [Microsoft C++ on Windows](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-msvc.md)
* [Clang on macOS](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac.md)
* [GCC on Windows Subsystem for Linux](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-wsl.md)

## Next steps

* Explore the [CMake Tools](https://aka.ms/cmaketoolsdocumentation) documentation
* Review the [Overview of the C++ extension](by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp.md)
