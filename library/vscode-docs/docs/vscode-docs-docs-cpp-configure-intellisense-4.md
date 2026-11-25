---
title: "Configure C/C++ IntelliSense: compile_commands.json file (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/configure-intellisense.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Configure C/C++ IntelliSense: compile_commands.json file (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-configure-intellisense-3.md
---

# Configure C/C++ IntelliSense

> Source: https://code.visualstudio.com/docs/cpp/configure-intellisense.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Configure C/C++ IntelliSense: compile_commands.json file (cont. 1).

## compile_commands.json file (cont. 1)

If your program includes header files that aren't in your workspace or that aren't in the standard library path, you can modify the Include Path. The C/C++ extension populates the include path by querying the compiler specified by Compiler path. If the extension can't find the path for the target system libraries, you can enter the include path manually.

## Check IntelliSense activity using the language status bar

You can determine if IntelliSense is actively working on your file using the language status bar. To invoke the language status bar, open a C++ file. The status bar shows the text {} C++. Hover over the {} symbol to open the language status bar flyout. The top item in the flyout indicates the IntelliSense status. Here are the different statuses and their meanings:

* IntelliSense: Ready = IntelliSense is configured for the C/C++ extension and automatically activates if you interact with the editor, for example, by writing code.
* IntelliSense: Updating = IntelliSense is actively working to determine any code completions, syntax highlighting, etc. based on changes you're making to your code.

C++ extension language status bar flyout

You can select the pin icon on the right of any item in the language status bar flyout to permanently pin it to your status bar.

## Next steps

* For more information about IntelliSense configuration, see [Customizing default settings](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings.md).
* If you have trouble configuring the settings, please start a discussion at [GitHub discussions](https://github.com/microsoft/vscode-cpptools/discussions), or if you find an issue that needs to be fixed, file an issue at [GitHub issues](https://github.com/microsoft/vscode-cpptools/issues).
* Explore the [c_cpp_properties schema](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings.md).
* Review the [Overview of the C++ extension](by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp.md).
