---
title: "Variables reference: Predefined variables example"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/reference/variables-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Variables reference: Predefined variables example."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference-3.md
---

# Variables reference

> Source: https://code.visualstudio.com/docs/reference/variables-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Variables reference: Predefined variables example.

## Predefined variables example

Suppose that you have the following conditions:

1. A file located at /home/your-username/your-project/folder/file.ext opened in your editor;
1. The directory /home/your-username/your-project opened as your root workspace.

This leads to the following values for each of the variables:

- ${userHome}: /home/your-username
- ${workspaceFolder}: /home/your-username/your-project
- ${workspaceFolderBasename}: your-project
- ${file}: /home/your-username/your-project/folder/file.ext
- ${fileWorkspaceFolder}: /home/your-username/your-project
- ${relativeFile}: folder/file.ext
- ${relativeFileDirname}: folder
- ${fileBasename}: file.ext
- ${fileBasenameNoExtension}: file
- ${fileExtname}: .ext
- ${fileDirname}: /home/your-username/your-project/folder
- ${fileDirnameBasename}: folder
- ${lineNumber}: line number of the cursor
- ${columnNumber}: column number of the cursor
- ${selectedText}: text selected in your code editor
- ${execPath}: location of Code.exe
- ${pathSeparator}: / on macOS or linux, \ on Windows

> [!TIP]
> Use IntelliSense inside string values for tasks.json and launch.json to get a full list of predefined variables.

## Platform and workspace considerations

### Platform-specific behavior

Some predefined variables may resolve differently depending on the operating system:

- On Windows, file paths use backslashes (\). When composing paths in JSON files such as tasks.json or launch.json, ensure backslashes are properly escaped (for example: "${workspaceFolder}\\subdir").
- On macOS and Linux, file paths use forward slashes (/).

It's recommended to use ${pathSeparator} or ${/} to make configurations portable across platforms.

### Variables that contain spaces

Variable substitution replaces a variable with its string value. It doesn't add quotes or split the result on spaces. The configuration property that contains the variable determines how the resolved value is interpreted.

For an array property such as args in many launch.json configurations, define each argument as a separate array element. A variable-based path that contains spaces remains one string in its array element:

```json
{
    "type": "node",
    "request": "launch",
    "name": "Launch Program",
    "program": "${workspaceFolder}/app.js",
    "args": [
        "--input",
        "${workspaceFolder}/data folder/input.txt"
    ]
}
```

For shell tasks in tasks.json, shell-specific quoting rules also apply. Learn more about [handling spaces and special characters in custom tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md).

### Variables scoped per workspace folder

By appending the root folder's name to a variable (separated by a colon), it is possible to reach into sibling root folders of a workspace. Without the root folder name, the variable is scoped to the same folder where it is used.

For example, in a multi root workspace with folders Server and Client, a ${workspaceFolder:Client} refers to the path of the Client root.

## Environment variables

You can reference environment variables with the ${env:Name} syntax. For example, ${env:USERNAME} references the USERNAME environment variable.

```json
{
    "type": "node",
    "request": "launch",
    "name": "Launch Program",
    "program": "${workspaceFolder}/app.js",
    "cwd": "${workspaceFolder}",
    "args": [ "${env:USERNAME}" ]
}
```

## Configuration variables

To reference VS Code settings (_configurations_), use the ${config:Name} syntax. For example, ${config:editor.fontSize} references the editor.fontSize setting.
