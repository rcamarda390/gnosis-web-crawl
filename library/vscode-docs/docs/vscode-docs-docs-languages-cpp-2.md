---
title: "C/C++ for Visual Studio Code: Example: Install MinGW-x64 on Windows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/cpp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use C/C++ for Visual Studio Code: Example: Install MinGW-x64 on Windows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp-3.md
---

# C/C++ for Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/cpp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use C/C++ for Visual Studio Code: Example: Install MinGW-x64 on Windows.

## Example: Install MinGW-x64 on Windows

To understand the process, let's install Mingw-w64 via [MSYS2](https://www.msys2.org/). Mingw-w64 is a popular, free toolset on Windows. It provides up-to-date native builds of GCC, Mingw-w64, and other helpful C++ tools and libraries.

1. Download using [this direct link to the MinGW installer](https://github.com/msys2/msys2-installer/releases/download/2024-12-08/msys2-x86_64-20241208.exe).

1. Run the installer and follow the steps of the installation wizard. Note, MSYS2 requires 64-bit Windows 8.1 or newer.

1. In the wizard, choose your desired Installation Folder. Record this directory for later. In most cases, the recommended directory is acceptable. The same applies when you get to setting the start menu shortcuts step. When complete, ensure the Run MSYS2 now box is checked and select Finish. A MSYS2 terminal window  will then automatically open.

1. In this terminal, install the MinGW-w64 toolchain by running the following command:

    ```sh
    pacman -S --needed base-devel mingw-w64-ucrt-x86_64-toolchain
    ```

1. A list of available packages will be displayed

MYSS2 Installer

1. Accept the default number of packages in the toolchain group by pressing kbstyle(Enter).

1. Enter Y when prompted whether to proceed with the installation.

## Example: Install MinGW-x64 on Windows (cont. 1)

1. Add the path of your MinGW-w64 bin folder to the Windows PATH environment variable by using the following steps:
    1. In the Windows search bar, type Settings to open your Windows Settings.
    1. Search for Edit environment variables for your account.
    1. In your User variables, select the Path variable and then select Edit.
    1. Select New and add the MinGW-w64 destination folder you recorded during the installation process to the list. If you selected the default installation steps, the path is: C:\msys64\ucrt64\bin.
    1. Select OK, and then select OK again in the Environment Variables window to update the PATH environment variable.
        You have to reopen any console windows for the updated PATH environment variable to be available.
1. Check that your MinGW-w64 tools are correctly installed and available, open a new Command Prompt and type:

    ```bash
    gcc --version
    g++ --version
    gdb --version
    ```

    You should see output that states which versions of GCC, g++ and GDB you have installed. If this is not the case, make sure your PATH entry matches the Mingw-w64 binary location where the compiler tools are located or reference the [troubleshooting section](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw.md).

## Create a Hello World App

To make sure the compiler is installed and configured correctly, let's create a Hello World C++ program.

### Create a C++ file

1. On Windows, launch a Windows command prompt (Enter Windows command prompt in the Windows search bar). On macOS and Linux, you can enter these commands in the terminal.
1. Run the following commands. They are creating an empty folder called projects where you can place all your VS Code projects. The next commands create and navigate you to a subfolder called helloworld. From there, you are opening helloworld directly in VS Code using the code command.

    ```bat
    mkdir projects
    cd projects
    mkdir helloworld
    cd helloworld
    code .
    ```

    The "code ." command opens VS Code in the current working folder, which becomes your "workspace". Accept the [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) dialog by selecting Yes, I trust the authors since this is a folder you created.

1. Now, create a new file called helloworld.cpp with the New File button in the File Explorer or File > New File command.

File Explorer New File button

### Add Hello World source code

Paste in the following source code:

```cpp
#include <iostream>

int main()
{
    std::cout << "Hello World" << std::endl;
}
```

Now press kb(workbench.action.files.save) to save the file. You can also enable [AutoSave](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) to automatically save your file changes, by checking Auto Save in the main File menu.
