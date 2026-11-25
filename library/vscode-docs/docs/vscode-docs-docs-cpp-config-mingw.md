---
title: "Using GCC with MinGW"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/config-mingw.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using GCC with MinGW."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw-2.md
---

# Using GCC with MinGW

> Source: https://code.visualstudio.com/docs/cpp/config-mingw.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using GCC with MinGW.

In this tutorial, you configure Visual Studio Code to use the GCC C++ compiler (g++) and GDB debugger from [mingw-w64](https://www.mingw-w64.org) to create programs that run on Windows. After configuring VS Code, you will compile, run, and debug a Hello World program.

This tutorial does not teach you about GCC, GDB, minGW-w64, or the C++ language. For those subjects, there are many good resources available on the Web.

If you have any problems, feel free to file an issue for this tutorial in the [VS Code documentation repository](https://github.com/microsoft/vscode-docs/issues/new).

## Prerequisites

To successfully complete this tutorial, you must do the following steps:

1. Install [Visual Studio Code](https://code.visualstudio.com/download).

1. Install the [C/C++ extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools). You can install the C/C++ extension by searching for 'C++' in the Extensions view (kb(workbench.view.extensions)).

C/C++ extension

## Installing the MinGW-w64 toolchain

Get the latest version of MinGW-w64 via [MSYS2](https://www.msys2.org/), which provides up-to-date native builds of GCC, MinGW-w64, and other helpful C++ tools and libraries. This will provide you with the necessary tools to compile your code, debug it, and configure it to work with [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md).

To install the MinGW-w64 toolchain, check out this video or follow the steps below:

Watch Installing MinGW to build C++ code on Windows on YouTube (opens in new tab).

1. You can download the latest installer from the MSYS2 page or use this [direct link to the installer](https://github.com/msys2/msys2-installer/releases/download/2025-08-30/msys2-x86_64-20250830.exe).

1. Run the installer and follow the steps of the installation wizard. Note that MSYS2 requires 64-bit Windows 10 (version 1809 or later).

1. In the wizard, choose your desired Installation Folder. Record this directory for later. In most cases, the recommended directory is acceptable. The same applies when you get to setting the start menu shortcuts step. When complete, ensure the Run MSYS2 now box is checked and select Finish. This will open a MSYS2 terminal window for you.

1. In this terminal, install the MinGW-w64 toolchain by running the following command:

    ```sh
   pacman -S --needed base-devel mingw-w64-ucrt-x86_64-toolchain
    ```

1. Accept the default number of packages in the toolchain group by pressing kbstyle(Enter).

MYSS2 Installer

1. Enter Y when prompted whether to proceed with the installation.

## Installing the MinGW-w64 toolchain (cont. 1)

1. Add the path of your ucrt64 bin folder to the Windows PATH environment variable by using the following steps:
   1. In the Windows search bar, type Settings to open your Windows Settings.
   1. Search for Edit environment variables for your account.
   1. In your User variables, select the Path variable and then select Edit.
   1. Select New and add the MinGW-w64 destination folder you recorded during the installation process to the list. If you used the default settings above, then this will be the path: C:\msys64\ucrt64\bin.
   1. Select OK, and then select OK again in the Environment Variables window to update the PATH environment variable.
      You have to reopen any console windows for the updated PATH environment variable to be available.

## Check your MinGW installation

To check that your MinGW-w64 tools are correctly installed and available, open a new Command Prompt and type:

```bash
gcc --version
g++ --version
gdb --version
```

You should see output that states which versions of GCC, g++ and GDB you have installed. If this is not the case:

1. Make sure your PATH variable entry matches the MinGW-w64 binary location where the toolchain was installed. If the compilers do not exist at that PATH entry, make sure you followed the previous instructions.
2. If gcc has the correct output but not gdb, then you need to install the packages you are missing from the MinGW-w64 toolset.
   - If on compilation you are getting the "The value of miDebuggerPath is invalid." message, one cause can be you are missing the mingw-w64-gdb package.
