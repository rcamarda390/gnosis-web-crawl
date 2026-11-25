---
title: "C++ extension settings reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/customize-cpp-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use C++ extension settings reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings-2.md
---

# C++ extension settings reference

> Source: https://code.visualstudio.com/docs/cpp/customize-cpp-settings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use C++ extension settings reference.

The C++ extension settings are highly configurable. This article explains the schema for the c_cpp_properties.json file. For general information about settings in VS Code, refer to [Configure settings](https://code.visualstudio.com/docs/getstarted/personalize-vscode.md#configure-settings), as well as the [Variables reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) and [Default VS Code Settings](by-subject/vscode-docs/docs/vscode-docs-docs-reference-default-settings.md).

Looking to get started with configuring your C++ project? Begin with [configure Intellisense](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense.md).

## Example of variables

The following JSON snippet is an example configuration for c_cpp_properties.json. You only need to include relevant variables in your JSON file, and any missing fields are filled in with their default values by the C++ extension.

```json
{
    "env": {
        "myIncludePath": [
            "${workspaceFolder}/include",
            "${workspaceFolder}/src"
        ],
        "myDefines": [
            "DEBUG",
            "MY_FEATURE=1"
        ]
    },
    "configurations": [
        {
            "name": "Mac",
            "compilerPath": "/usr/bin/clang++",
            "intelliSenseMode": "macos-clang-x64",
            "includePath": [
                "${myIncludePath}",
                "${workspaceFolder}/**"
            ],
            "defines": [
                "${myDefines}"
            ],
            "cStandard": "c17",
            "cppStandard": "c++20",
            "macFrameworkPath": [
                "/System/Library/Frameworks",
                "/Library/Frameworks"
            ],
            "browse": {
                "path": [
                    "${myIncludePath}",
                    "${workspaceFolder}"
                ]
            }
        }
    ],
    "version": 4,
    "enableConfigurationSquiggles": true
}
```

## Top-level properties

- env:
  An array of user-defined variables that are available for substitution in the configurations via the standard environment variable syntax: ${<var>} or ${env:<var>}. Strings and arrays of strings are accepted.

- configurations:
  An array of configuration objects that provide the IntelliSense engine with information about your project and your preferences. By default, the extension creates a configuration for you based on your operating system. You can also add more configurations.

- version:
  We recommend that you don't edit this field. It tracks the current version of the c_cpp_properties.json file, so that the extension knows what properties and settings should be present and how to upgrade this file to the latest version.

- enableConfigurationSquiggles:
  Set to true to report errors detected in the c_cpp_properties.json file to the C++ extension.
