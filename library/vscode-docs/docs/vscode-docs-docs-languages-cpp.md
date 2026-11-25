---
title: "C/C++ for Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/cpp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C/C++ for Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp-2.md
---

# C/C++ for Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/cpp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C/C++ for Visual Studio Code.

C/C++ support for Visual Studio Code is provided by a [Microsoft C/C++ extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools) to enable cross-platform C and C++ development on Windows, Linux, and macOS. When you create a *.cpp file, the extension adds features such as syntax highlighting (colorization), smart completions and hovers (IntelliSense), and error checking.

C++ language features

## Install the extension

1. Open VS Code.
1. Select the Extensions view icon on the Activity Bar or use the keyboard shortcut (kb(workbench.view.extensions)).
1. Search for 'C++'.
1. Select Install.

C/C++ extension

## Set up your C++ Environment

C++ is a compiled language meaning your program's source code must be translated (compiled) before it can be run on your computer. The C/C++ extension doesn't include a C++ compiler or debugger, since VS Code as an editor relies on command-line tools for the development workflow. You need to install these tools or use the tools already installed on your computer.

## Check if you have a compiler installed

> Note: There may already be a C++ compiler and debugger provided by your academic or work development environment. Check with your instructors or colleagues for guidance on installing the recommended C++ toolset (compiler, debugger, project system, linter).

Common compilers that already come preinstalled on some platforms are the [GNU Compiler Collection](https://wikipedia.org/wiki/GNU_Compiler_Collection) (GCC) on Linux and the [Clang](https://wikipedia.org/wiki/Clang) tools with [Xcode](https://developer.apple.com/xcode/) on macOS.

To check if you already have them installed:

1. Open a new VS Code terminal window using (kb(workbench.action.terminal.new))
2. Use the following command to check for the GCC compiler g++:

    ```bash
    g++ --version
    ```

    Or this command for the Clang compiler clang:

    ```bash
    clang --version
    ```

The output should show you the compiler version and details. If neither are found, make sure your compiler executable is in your platform path (%PATH on Windows, $PATH on Linux and macOS) so that the C/C++ extension can find it. Otherwise, use the instructions in the section below to install a compiler.

## Install a compiler

If you don't have a compiler installed, you can follow one of our installation tutorials:

Windows:

<a class="next-topic-btn" href="/docs/cpp/config-msvc.md#prerequisites">Go to the MSVC tutorial</a>

<a class="next-topic-btn" href="/docs/cpp/config-mingw.md#prerequisites">Go to the MinGW tutorial</a>

Linux:

<a class="next-topic-btn" href="/docs/cpp/config-linux.md#prerequisites">Go to the GCC tutorial</a>

macOS:

<a class="next-topic-btn" href="/docs/cpp/config-clang-mac.md#prerequisites">Go to the Clang tutorial</a>

> Note: If you would prefer a full Integrated Development Environment (IDE), with built-in compilation, debugging, and project templates (File > New Project), there are many options available, such as the [Visual Studio Community](https://visualstudio.microsoft.com/vs/community) edition.
