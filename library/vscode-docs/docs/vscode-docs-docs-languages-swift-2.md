---
title: "Swift in Visual Studio Code: Swift tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/swift.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Swift in Visual Studio Code: Swift tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-swift.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-swift-3.md
---

# Swift in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/swift.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Swift in Visual Studio Code: Swift tasks.

## Swift tasks

Visual Studio Code provides tasks as a way to run external tools. See the
[Integrate with External Tools via Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md)
documentation to learn more.

The Swift extension provides some built-in tasks that you can use to build via
Swift Package Manager. You can also configure custom tasks by creating a
tasks.json file in the root folder of your project. For example, this
tasks.json builds of your Swift targets in release mode:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "type": "swift",
      "label": "Swift Build All - Release",
      "detail": "swift build --build-tests",
      "args": ["build", "--build-tests", "-c", "release"],
      "env": {},
      "cwd": "${workspaceFolder}",
      "group": "build"
    }
  ]
}
```

The above task is configured to be in the build group. This means it will
appear in the run build tasks menu that can be opened with kbstyle(CMD+Shift+B)
on macOS or kbstyle(Ctrl+Shift+B) on other platforms:

Run build task menu

Any errors that occur during a build appear in the editor as diagnostics
alongside those provided by SourceKit-LSP. Running another build task clears the
diagnostics from the previous build task.

## Debugging

Visual Studio Code provides a rich debugging experience. See the
[Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) documentation for
more information.

The Swift extension relies on the
[LLDB DAP extension](https://marketplace.visualstudio.com/items?itemName=llvm-vs-code-extensions.lldb-dap) to enable
debugging support.

By default, the extension creates a launch configuration for each executable
target in your Swift package. You may configure these yourself by adding a
launch.json file to the root folder of your project. For example, this
launch.json launches a Swift executable with custom arguments:

```json
{
  "configurations": [
    {
      "type": "swift",
      "name": "Debug swift-executable",
      "request": "launch",
      "args": ["--hello", "world"],
      "cwd": "${workspaceFolder}",
      "program": "${workspaceFolder}/.build/debug/swift-executable",
      "preLaunchTask": "swift: Build Debug swift-executable"
    }
  ]
}
```

You can launch a debugging session via the Debug view in VS Code.

1. Select the launch configuration you wish to debug.
2. Click on the green play button to launch a debugging session.

The executable will be launched and you can set breakpoints in
your Swift code that will be hit as code executes.

The screenshot below shows an example of debugging a Hello World program. It
is paused on a breakpoint and you can see that the Debug View shows the values
of variables in scope. You can also hover over identifiers in the editor to see
their variable values:

Debugging
