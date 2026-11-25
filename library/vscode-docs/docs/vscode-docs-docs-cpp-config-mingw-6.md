---
title: "Using GCC with MinGW: Adding additional C/C++ settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/config-mingw.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using GCC with MinGW: Adding additional C/C++ settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw-5.md
---

# Using GCC with MinGW

> Source: https://code.visualstudio.com/docs/cpp/config-mingw.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using GCC with MinGW: Adding additional C/C++ settings.

## Adding additional C/C++ settings

If you want more control over the C/C++ extension, you can create a c_cpp_properties.json file, which will allow you to change settings such as the path to the compiler, include paths, C++ standard (default is C++17), and more.

You can view the C/C++ configuration UI by running the command C/C++: Edit Configurations (UI) from the Command Palette (kb(workbench.action.showCommands)).

Command Palette

This opens the C/C++ Configurations page. When you make changes here, VS Code writes them to a file called c_cpp_properties.json in the .vscode folder.

Here, we've changed the Configuration name to GCC, set the Compiler  path dropdown to the g++ compiler, and the IntelliSense mode to match the compiler (gcc-x64).

Command Palette

Visual Studio Code places these settings in .vscode\c_cpp_properties.json. If you open that file directly, it should look something like this:

```json
{
    "configurations": [
        {
            "name": "GCC",
            "includePath": [
                "${workspaceFolder}/**"
            ],
            "defines": [
                "_DEBUG",
                "UNICODE",
                "_UNICODE"
            ],
            "windowsSdkVersion": "10.0.22000.0",
            "compilerPath": "C:/msys64/ucrt64/bin/g++.exe",
            "cStandard": "c17",
            "cppStandard": "c++17",
            "intelliSenseMode": "windows-gcc-x64"
        }
    ],
    "version": 4
}
```

You only need to add to the Include path array setting if your program includes header files that are not in your workspace or in the standard library path. It is strongly recommended not to add the system include path to the includePath setting for compilers that we support.

## Compiler path

The extension uses the compilerPath setting to infer the path to the C++ standard library header files. When the extension knows where to find those files, it can provide features like smart completions and Go to Definition navigation.

The C/C++ extension attempts to populate compilerPath with a default compiler based on what it finds on your system. The extension looks in several common compiler locations but will only automatically select one that is in either one of the "Program Files" folders or whose path is listed in the PATH environment variable. If the Microsoft Visual C++ compiler can be found it will be selected, otherwise it will select a version of gcc, g++, or clang.

If you have more than one compiler installed, you might need to change compilerPath to match the preferred compiler for your project. You may also use the C/C++: Select IntelliSense Configuration... command in the Command Palette to select one of the compilers that the extension detected.

## Troubleshooting

### MSYS2 is installed, but g++ and gdb are still not found

You must follow the steps on the [MSYS2 website](https://www.msys2.org/) to use the MSYS CLI to install the full MinGW-w64 toolchain(pacman -S --needed base-devel mingw-w64-ucrt-x86_64-toolchain), as well as all required prerequisites. The toolchain includes g++ and gdb.

### As a Windows user, running the pacman command gives me an error

UCRT on Windows machines is only included in Windows 10 or later. If you are using another version of Windows, run the following command that does not use UCRT:

```bash
pacman -S --needed base-devel mingw-w64-x86_64-toolchain
```

When adding the MinGW-w64 destination folder to your list of environment variables, the default path will then be: C:\msys64\mingw64\bin.

## Next steps

- Explore the [VS Code User Guide](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md).
- Review the [Overview of the C++ extension](by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp.md).
- Create a new workspace, copy your .vscode JSON files to it, adjust the necessary settings for the new workspace path, program name, etc. and start coding!
