---
title: "C/C++ for Visual Studio Code: Run helloworld.cpp"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/cpp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C/C++ for Visual Studio Code: Run helloworld.cpp."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp-2.md
---

# C/C++ for Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/cpp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C/C++ for Visual Studio Code: Run helloworld.cpp.

## Run helloworld.cpp

1. Make sure you have helloworld.cpp open so it is the active file in your editor.
2. Press the play button in the top right corner of the editor.

Screenshot of helloworld.cpp and play button

3. Choose C/C++: g++.exe build and debug active file from the list of detected compilers on your system.

C++ debug configuration dropdown

    You are only prompted to choose a compiler the first time you run helloworld.cpp. This compiler becomes "default" compiler set in your tasks.json file.

4. After the build succeeds, you should see "Hello World" appear in the integrated Terminal.

screenshot of program output

Congratulations! You've just run your first C++ program in VS Code! The next step is to learn more about the Microsoft C/C++ extension's language features such as IntelliSense, code navigation, build configuration, and debugging using one of the Tutorials in the next section.

## Tutorials

Get started with C++ and VS Code with tutorials for your environment:

- [GCC on Windows via MinGW](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw.md)
- [Microsoft C++ on Windows](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-msvc.md)
- [GCC on Linux](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-linux.md)
- [GCC on Windows Subsystem For Linux](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-wsl.md)
- [Clang/LLVM on macOS](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac.md)
- [CMake Tools on Linux](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cmake-linux.md)

## Documentation

You can find more documentation on using the Microsoft C/C++ extension under the [C++ section](https://code.visualstudio.com/docs/cpp) of the VS Code website, where you can find articles on:

- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-debug.md)
- [Editing](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cpp-ide.md)
- [Settings](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings.md)
- [FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-faq-cpp.md)

C++ TOC on code.visualstudio.com

## Remote Development

VS Code and the C++ extension support [Remote Development](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) allowing you to work over SSH on a remote machine or VM, inside a Docker container, or in the [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl) (WSL).

To install support for Remote Development:

1. Install the VS Code [Remote Development Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.vscode-remote-extensionpack).
1. If the remote source files are hosted in WSL, use the WSL extension.
1. If you are connecting to a remote machine with SSH, use the Remote - SSH extension.
1. If the remote source files are hosted in a container (for example, Docker), use the Dev Containers extension.

## Enhance completions with AI

GitHub Copilot provides coding suggestions as you type in your editor. You can also ask Copilot coding-related questions, such as how best to code something, how to fix a bug, or how someone else's code works.

Learn how to get started with [AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Feedback

If you run into any issues or have suggestions for the Microsoft C/C++ extension, please file [issues and suggestions on GitHub](https://github.com/microsoft/vscode-cpptools/issues). If you haven't already provided feedback, you can take this [quick survey](https://www.research.net/r/VBVV6C6).
