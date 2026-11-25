---
title: "Integrate with External Tools via Tasks: Custom tasks (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate with External Tools via Tasks: Custom tasks (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-4.md
---

# Integrate with External Tools via Tasks

> Source: https://code.visualstudio.com/docs/debugtest/tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate with External Tools via Tasks: Custom tasks (cont. 1).

## Custom tasks (cont. 1)

* label: The task's label used in the user interface.
* type: The task's type. For a custom task, this can either be shell or process. If shell is specified, the command is interpreted as a shell command (for example: bash, cmd, or PowerShell). If process is specified, the command is interpreted as a process to execute.
* command: The actual command to execute.
* windows: Any Windows specific properties. Will be used instead of the default properties when the command is executed on the Windows operating system.
* group: Defines to which group the task belongs. In the example, it belongs to the test group. Tasks that belong to the test group can be executed by running Run Test Task from the Command Palette.
* presentation: Defines how the task output is handled in the user interface. In this example, the Integrated Terminal showing the output is always revealed and a new terminal is created on every task run.
* options: Override the defaults for cwd (current working directory), env (environment variables), or shell (default shell). Options can be set per task but also globally or per platform. Environment variables configured here can only be referenced from within your task script or process and will not be resolved if they are part of your args, command, or other task attributes.
* runOptions: Defines when and how a task is run.
* hide: Hides the task from the Run Task Quick Pick, which can be useful for elements of a compound task that are not independently runnable.

You can see the full set of task properties and values with IntelliSense in your tasks.json file. Bring up suggestions with Trigger Suggest (kb(editor.action.triggerSuggest)) and read the descriptions on hover or with the Read More... ('i') flyout.

tasks.json IntelliSense

You can also review the [tasks.json schema](by-subject/vscode-docs/docs/vscode-docs-docs-reference-tasks-appendix.md).

## Custom tasks (cont. 2)

Shell commands need special treatment when it comes to commands and arguments that contain spaces or other special characters like $. By default, the task system supports the following behavior:

* If a single command is provided, the task system passes the command as is to the underlying shell. If the command needs quoting or escaping to function properly, the command needs to contain the proper quotes or escape characters. For example, to list the directory of a folder containing spaces in its name, the command executed in bash should look like this: ls 'folder with spaces'.

```json
{
  "label": "dir",
  "type": "shell",
  "command": "dir 'folder with spaces'"
}
```

* If a command and arguments are provided, the task system will use single quotes if the command or arguments contain spaces. For cmd.exe, double quotes are used. A shell command like below will be executed in PowerShell as dir 'folder with spaces'.

```json
{
  "label": "dir",
  "type": "shell",
  "command": "dir",
  "args": [
    "folder with spaces"
  ]
}
```

* If you want to control how the argument is quoted, the argument can be a literal specifying the value and a quoting style. The example below uses escaping instead of quoting for an argument with spaces.

```json
{
  "label": "dir",
  "type": "shell",
  "command": "dir",
  "args": [
    {
      "value": "folder with spaces",
      "quoting": "escape"
    }
  ]
}
```

Besides escaping, the following values are supported:

* strong: Uses the shell's strong quoting mechanism, which suppresses all evaluations inside the string. Under PowerShell and for shells under Linux and macOS, single quotes are used ('). For cmd.exe, " is used.
* weak: Uses the shell's weak quoting mechanism, which still evaluates expression inside the string (for example, environment variables). Under PowerShell and for shells under Linux and macOS, double quotes are used ("). cmd.exe doesn't support weak quoting so VS Code uses " as well.
