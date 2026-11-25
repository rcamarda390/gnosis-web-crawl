---
title: "Using C++ on Linux in VS Code: Reusing your C++ configuration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/config-linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using C++ on Linux in VS Code: Reusing your C++ configuration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-linux-4.md
---

# Using C++ on Linux in VS Code

> Source: https://code.visualstudio.com/docs/cpp/config-linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using C++ on Linux in VS Code: Reusing your C++ configuration.

## Reusing your C++ configuration

VS Code is now configured to use gcc on Linux. The configuration applies to the current workspace. To reuse the configuration, just copy the JSON files to a .vscode folder in a new project folder (workspace) and change the names of the source file(s) and executable as needed.

## Troubleshooting

### Compiler and linking errors

The most common cause of errors (such as undefined _main, or attempting to link with file built for unknown-unsupported file format, and so on) occurs when helloworld.cpp is not the active file when you start a build or start debugging. This is because the compiler is trying to compile something that isn't source code, like your launch.json, tasks.json, or c_cpp_properties.json file.

## Next steps

- Explore the [VS Code User Guide](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md).
- Review the [Overview of the C++ extension](by-subject/vscode-docs/docs/vscode-docs-docs-languages-cpp.md).
- Create a new workspace, copy your .json files to it, adjust the necessary settings for the new workspace path, program name, and so on, and start coding!
