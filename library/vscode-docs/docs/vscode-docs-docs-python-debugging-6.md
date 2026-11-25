---
title: "Python debugging in VS Code: Set configuration options"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: Set configuration options."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-7.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: Set configuration options.

## Set configuration options

When you first create launch.json, there are two standard configurations that run the active file in the editor in either the integrated terminal (inside VS Code) or the external terminal (outside of VS Code):

```json
{
    "configurations": [
        {
            "name": "Python Debugger: Current File (Integrated Terminal)",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal"
        },
        {
            "name": "Python Debugger: Current File (External Terminal)",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "externalTerminal"
        }
    ]
}
```

The specific settings are described in the following sections. You can also add other settings, such as args, that aren't included in the standard configurations.

> Tip: It's often helpful in a project to create a configuration that runs a specific startup file. For example, if you want to always launch startup.py with the arguments --port 1593 when you start the debugger, create a configuration entry as follows:

```json
 {
     "name": "Python Debugger: startup.py",
     "type": "debugpy",
     "request": "launch",
     "program": "${workspaceFolder}/startup.py",
     "args" : ["--port", "1593"]
 },
```

## name

Provides the name for the debug configuration that appears in the VS Code dropdown list.

## type

Identifies the type of debugger to use; leave this set to debugpy for debugging Python code.

## request

Specifies the mode in which to start debugging:

- launch: start the debugger on the file specified in program
- attach: attach the debugger to an already running process. See Remote debugging for an example.

## program

Provides the fully qualified path to the python program's entry module (startup file). The value ${file}, often used in default configurations, uses the currently active file in the editor. By specifying a specific startup file, you can always be sure of launching your program with the same entry point regardless of which files are open. For example:

```json
"program": "/Users/Me/Projects/MyProject/src/event_handlers/__init__.py",
```

You can also rely on a relative path from the workspace root. For example, if the root is /Users/Me/Projects/MyProject then you can use the following example:

```json
"program": "${workspaceFolder}/src/event_handlers/__init__.py",
```

## module

Provides the ability to specify the name of a module to be debugged, similarly to the -m argument when run at the command line. For more information, see [Python.org](by-subject/python/3/python-3-using-cmdline.md)

## python

The full path that points to the Python interpreter to be used for debugging.

If not specified, this setting defaults to the interpreter selected for your workspace, which is equivalent to using the value ${command:python.interpreterPath}. To use a different interpreter, specify its path instead in the python property of a debug configuration.

Alternately, you can use a custom environment variable that's defined on each platform to contain the full path to the Python interpreter to use, so that no other folder paths are needed.

If you need to pass arguments to the Python interpreter, you can use the pythonArgs property.

## pythonArgs

Specifies arguments to pass to the Python interpreter using the syntax "pythonArgs": ["<arg 1>", "<arg 2>",...].
