---
title: "Configure C/C++ IntelliSense: Option 2. Edit your IntelliSense configurations through the UI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/configure-intellisense.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Configure C/C++ IntelliSense: Option 2. Edit your IntelliSense configurations through the UI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense-3.md
---

# Configure C/C++ IntelliSense

> Source: https://code.visualstudio.com/docs/cpp/configure-intellisense.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Configure C/C++ IntelliSense: Option 2. Edit your IntelliSense configurations through the UI.

## Option 2. Edit your IntelliSense configurations through the UI

Open your IntelliSense configuration by selecting C/C++: Edit Configurations (UI) from the Command Palette (kb(workbench.action.showCommands)). This view is a user interface for the c_cpp_properties.json file.

C/C++ IntelliSense Configurations user interface

Set the Compiler path field to the full path of the compiler you're using to build your project. For example, when using the default install path for GCC on Linux, the compiler path is /usr/bin/gcc. Set the IntelliSense mode to the architecture-specific variant of the compiler you're using.

## Option 3. Edit the c_cpp_properties.json file directly

You can edit the c_cpp_properties.json file directly to customize your configuration. Use the C/C++ Edit Configurations (JSON) command from the Command Palette (kb(workbench.action.showCommands)), then the c_cpp_properties.json file is created in the .vscode folder of your workspace.

Command Palette filtered on C/C++ Edit Configurations (JSON) command

Use the compilerPath variable to add a compiler. This variable is the full path of the compiler you're using to build your project. For example, when using the default install path for GCC on Linux, the compiler path is /usr/bin/gcc.

For more information about the c_cpp_properties.json file, review the [schema reference](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings.md).

Select the sample below based on your operating system for a c_cpp_properties.json file:

<details>
<summary><b>> Sample c_cpp_properties.json on Windows</b></summary>
<br>

Using the default install path for MinGW:

```json
{
    "configurations": [
        {
            "name": "Win32",
            "includePath": [
                "${workspaceFolder}/**"
            ],
            "defines": [
                "_DEBUG",
                "UNICODE",
                "_UNICODE"
            ],
            "windowsSdkVersion": "10.0.22621.0",
            "cStandard": "c17",
            "cppStandard": "c++17",
            "intelliSenseMode": "${default}",
            "compilerPath": "C:/msys64/mingw64/bin/gcc.exe"
        }
    ],
    "version": 4
}
```

</details>
<br>
<details>
<summary><b>> Sample c_cpp_properties.json on macOS</b></summary>
<br>
Using the default install path for Clang:

## Option 3. Edit the c_cpp_properties.json file directly (cont. 1)

```json
{
    "configurations": [
        {
            "name": "Mac",
            "includePath": [
                "${workspaceFolder}/**"
            ],
            "defines": [],
            "macFrameworkPath": [
                "/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk/System/Library/Frameworks"
            ],
            "compilerPath": "/usr/bin/clang",
            "cStandard": "c17",
            "cppStandard": "c++17",
            "intelliSenseMode": "macos-clang-arm64"
        }
    ],
    "version": 4
}
```

</details>
<br>
<details>
<summary><b>> Sample c_cpp_properties.json on Linux</b></summary>
<br>
Using the default install path for GCC:

```json
{
  "configurations": [
        {
          "name": "Linux-GCC",
          "includePath": [
            "${workspaceFolder}/**"
          ],
          "defines": [],
          "compilerPath": "/usr/bin/g++",
          "cStandard": "c17",
          "cppStandard": "c++17",
          "intelliSenseMode": "gcc-x64",
          "browse": {
            "path": [
              "${workspaceFolder}"
            ],
            "limitSymbolsToIncludedHeaders": true,
            "databaseFilename": ""
          }
        }
  ],
  "version": 4
}
```

</details>
