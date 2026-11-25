---
title: "Integrate with External Tools via Tasks: Customizing auto-detected tasks (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate with External Tools via Tasks: Customizing auto-detected tasks (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-8.md
---

# Integrate with External Tools via Tasks

> Source: https://code.visualstudio.com/docs/debugtest/tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate with External Tools via Tasks: Customizing auto-detected tasks (cont. 1).

## Customizing auto-detected tasks (cont. 1)

```json
{
    // See https://go.microsoft.com/fwlink/?LinkId=733558
    // for the documentation about the tasks.json format
    "version": "2.0.0",
    "tasks": [
        {
            "type": "gulp",
            "task": "default",
            "problemMatcher": []
        }
    ]
}
```

Usually you would now add a problem matcher (in this case $eslint-stylish) or modify the presentation settings.

## Processing task output with problem matchers

VS Code can process the output from a task with a problem matcher. Problem matchers scan the task output text for known warning or error strings, and report these inline in the editor and in the Problems panel. VS Code ships with several problem matchers 'in-the-box':

* TypeScript: $tsc assumes that file names in the output are relative to the opened folder.
* TypeScript Watch: $tsc-watch matches problems reported from the tsc compiler when executed in watch mode.
* JSHint: $jshint assumes that file names are reported as an absolute path.
* JSHint Stylish: $jshint-stylish assumes that file names are reported as an absolute path.
* ESLint Compact: $eslint-compact assumes that file names in the output are relative to the opened folder.
* ESLint Stylish: $eslint-stylish assumes that file names in the output are relative to the opened folder.
* Go: $go matches problems reported from the go compiler. Assumes that file names are relative to the opened folder.
* CSharp and VB Compiler: $mscompile assumes that file names are reported as an absolute path.
* Lessc compiler: $lessc assumes that file names are reported as absolute path.
* Node Sass compiler: $node-sass assumes that file names are reported as an absolute path.

You can also create your own problem matcher, which we'll discuss [in a later section](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md).

## Binding keyboard shortcuts to tasks

If you need to run a task frequently, you can define a keyboard shortcut for the task.

For example, to bind Ctrl+H to the Run tests task from above, add the following to your keybindings.json file:

```json
{
    "key": "ctrl+h",
    "command": "workbench.action.tasks.runTask",
    "args": "Run tests"
}
```

## Variable substitution

When authoring tasks configurations, it is useful to have a set of predefined common variables such as the active file (${file}) or workspace root folder (${workspaceFolder}). VS Code supports variable substitution inside strings in the tasks.json file and you can see a full list of predefined variables in the [Variables Reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md).

>Note: Not all properties will accept variable substitution. Specifically, only command, args, and options support variable substitution.

Below is an example of a custom task configuration that passes the current opened file to the TypeScript compiler.

```json
{
    "label": "TypeScript compile",
    "type": "shell",
    "command": "tsc ${file}",
    "problemMatcher": [
        "$tsc"
    ]
}
```

Similarly, you can reference configuration settings by prefixing the name with ${config:. For example, ${config:editor.wordWrap} returns the value of the editor.wordWrap setting.

The following custom task prints the current value of the word wrap setting:

```json
{
    "label": "Show word wrap setting",
    "type": "shell",
    "command": "echo",
    "args": [
        "Word wrap: ${config:editor.wordWrap}"
    ]
}
```

If you want to specify the selected Python interpreter used by the Python extension for tasks.json or launch.json, you can use the ${command:python.interpreterPath} command.

If simple variable substitution isn't enough, you can also get input from the user of your task by adding an inputs section to your tasks.json file.

Inputs Example

For more information about inputs, see the [Variables Reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md).
