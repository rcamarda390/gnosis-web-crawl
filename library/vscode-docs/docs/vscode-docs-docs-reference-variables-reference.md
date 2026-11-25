---
title: "Variables reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/reference/variables-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Variables reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference-2.md
---

# Variables reference

> Source: https://code.visualstudio.com/docs/reference/variables-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Variables reference.

Visual Studio Code supports variable substitution in [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) and [Task](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) configuration files, and for some select settings. Variable substitution is supported inside some key and value strings in launch.json and tasks.json files by using the ${variableName} syntax.

## Predefined variables

The following predefined variables are supported:

## Predefined variables (cont. 1)

| Variable                       | Description                                                                 |
|--------------------------------|-----------------------------------------------------------------------------|
| ${userHome}                | Path of the user's home folder                                              |
| ${workspaceFolder}         | Path of the folder opened in VS Code                                        |
| ${workspaceFolderBasename} | Name of the folder opened in VS Code without any slashes (/)                |
| ${file}                    | Currently opened file                                                       |
| ${fileWorkspaceFolder}     | Currently opened file's workspace folder                                    |
| ${relativeFile}            | Currently opened file relative to workspaceFolder                         |
| ${relativeFileDirname}     | Currently opened file's dirname relative to workspaceFolder               |
| ${fileBasename}            | Currently opened file's basename                                            |
| ${fileBasenameNoExtension} | Currently opened file's basename with no file extension                     |
| ${fileExtname}             | Currently opened file's extension                                           |
| ${fileDirname}             | Currently opened file's folder path                                         |
| ${fileDirnameBasename}     | Currently opened file's folder name                                         |
| ${cwd}                     | Task runner's current working directory upon the startup of VS Code         |
| ${lineNumber}              | Currently selected line number in the active file                           |
| ${columnNumber}            | Currently selected column number in the active file                         |
| ${selectedText}            | Currently selected text in the active file                                  |

## Predefined variables (cont. 2)

| Variable                       | Description                                                                 |
|--------------------------------|-----------------------------------------------------------------------------|
| ${execPath}                | Path to the running VS Code executable                                      |
| ${defaultBuildTask}        | Name of the default build task                                              |
| ${pathSeparator}           | Character used by the operating system to separate components in file paths |
| ${/}                       | Shorthand for ${pathSeparator}                                          |
