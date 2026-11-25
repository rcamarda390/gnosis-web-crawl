---
title: "Variables reference: Command variables"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/reference/variables-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Variables reference: Command variables."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference-4.md
---

# Variables reference

> Source: https://code.visualstudio.com/docs/reference/variables-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Variables reference: Command variables.

## Command variables

You can use any VS Code command as a variable with the ${command:commandID} syntax.

A command variable is replaced with the (string) result from the command evaluation. The implementation of a command can range from a simple calculation with no UI, to some sophisticated functionality based on the UI features available via VS Code's extension API. If the command returns anything other than a string, then the variable replacement will not complete. Command variables must return a string.

An example of this functionality is in VS Code's Node.js debugger extension, which provides an interactive command extension.pickNodeProcess for selecting a single process from the list of all running Node.js processes. The command returns the process ID of the selected process. This makes it possible to use the extension.pickNodeProcess command in an Attach by Process ID launch configuration in the following way:

```json
{
    "configurations": [
        {
            "type": "node",
            "request": "attach",
            "name": "Attach by Process ID",
            "processId": "${command:extension.pickNodeProcess}"
        }
    ]
}
```

When using a command variable in a launch.json configuration, the enclosing launch.json configuration is passed as an object to the command via an argument. This enables commands to know the context and parameters of the specific launch.json configuration when they are called.

## Input variables

Command variables are already powerful but they lack a mechanism to configure the command being run for a specific use case. For example, it is not possible to pass a prompt message or a default value to a generic "user input prompt".

This limitation is solved with input variables, which have the syntax ${input:variableID}. The variableID refers to entries in the inputs section of launch.json and tasks.json, where additional configuration attributes are specified. Nesting of input variables is not supported.

The following example shows the overall structure of a tasks.json that makes use of input variables:

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "task name",
            "command": "${input:variableID}",
            // ...
        }
    ],
    "inputs": [
        {
            "id": "variableID",
            "type": "type of input variable",
            // type specific configuration attributes
        }
    ]
}
```

Currently VS Code supports three types of input variables:

- promptString: shows an input box to get a string from the user.
- pickString: shows a Quick Pick dropdown to let the user select from several options.
- command: runs an arbitrary command.

Each type requires additional configuration attributes:

promptString:

- description: shown in the quick input, provides context for the input.
- default: default value that will be used if the user doesn't enter something else.
- password: set to true to input with a password prompt that will not show the typed value.

pickString:

- description: shown in the quick pick, provides context for the input.
- options:  an array of options for the user to pick from.
- default: default value that will be used if the user doesn't enter something else. It must be one of the option values.

An option can be a string value or an object with both a label and value. The dropdown will display label: value.

command:
