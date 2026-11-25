---
title: "Integrate with External Tools via Tasks: Output behavior (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate with External Tools via Tasks: Output behavior (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-6.md
---

# Integrate with External Tools via Tasks

> Source: https://code.visualstudio.com/docs/debugtest/tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate with External Tools via Tasks: Output behavior (cont. 1).

## Output behavior (cont. 1)

* reveal: Controls whether the Integrated Terminal panel is brought to front. Valid values are:
  * always - The panel is always brought to front. This is the default.
  * never - The user must explicitly bring the terminal panel to the front using the  View > Terminal command (kb(workbench.action.terminal.toggleTerminal)).
  * silent - The terminal panel is brought to front only if the output is not scanned for errors and warnings.
* revealProblems: Controls whether the Problems panel is revealed when running this task or not. Takes precedence over option reveal. Default is never.
  * always - Always reveals the Problems panel when this task is executed.
  * onProblem - Only reveals the Problems panel if a problem is found.
  * never - Never reveals the Problems panel when this task is executed.
* focus: Controls whether the terminal is taking input focus or not. Default is false.
* echo: Controls whether the executed command is echoed in the terminal. Default is true.
* showReuseMessage: Controls whether to show the "Terminal will be reused by tasks, press any key to close it" message.
* panel: Controls whether the terminal instance is shared between task runs. Possible values are:
  * shared - The terminal is shared and the output of other task runs are added to the same terminal.
  * dedicated - The terminal is dedicated to a specific task. If that task is executed again, the terminal is reused. However, the output of a different task is presented in a different terminal.
  * new - Every execution of that task is using a new clean terminal.
* clear: Controls whether the terminal is cleared before this task is run. Default is false.
* close: Controls whether the terminal the task runs in is closed when the task exits. Default is false.
* group: Controls whether the task is executed in a specific terminal group using split panes. Tasks in the same group (specified by a string value) will use split terminals to present instead of a new terminal panel.

## Output behavior (cont. 2)

You can modify the terminal panel behavior for auto-detected tasks as well. For example, if you want to change the output behavior for the npm: run lint from the ESLint example from above, add the presentation property to it:

```json
{
    // See https://go.microsoft.com/fwlink/?LinkId=733558
    // for the documentation about the tasks.json format
    "version": "2.0.0",
    "tasks": [
        {
            "type": "npm",
            "script": "lint",
            "problemMatcher": [
                "$eslint-stylish"
            ],
            "presentation": {
                "reveal": "never"
            }
        }
    ]
}

```

You can also mix custom tasks with configurations for detected tasks. A tasks.json that configures the npm: run lint task and adds a custom Run Test tasks looks like this:

```json
{
    // See https://go.microsoft.com/fwlink/?LinkId=733558
    // for the documentation about the tasks.json format
    "version": "2.0.0",
    "tasks": [
        {
            "type": "npm",
            "script": "lint",
            "problemMatcher": [
                "$eslint-stylish"
            ],
            "presentation": {
                "reveal": "never"
            }
        },
        {
            "label": "Run tests",
            "type": "shell",
            "command": "./scripts/test.sh",
            "windows": {
                "command": ".\\scripts\\test.cmd"
            },
            "group": "test",
            "presentation": {
                "reveal": "always",
                "panel": "new"
            }
        }
    ]
}

```
