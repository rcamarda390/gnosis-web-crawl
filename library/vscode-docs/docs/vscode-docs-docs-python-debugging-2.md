---
title: "Python debugging in VS Code: Additional configurations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: Additional configurations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-3.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: Additional configurations.

## Additional configurations

By default, VS Code shows only the most common configurations provided by the Python Debugger extension. You can select other configurations to include in launch.json by using the Add Configuration command shown in the list and the launch.json editor. When you use the command, VS Code prompts you with a list of all available configurations (be sure to select the Python option):

Adding a new Python debugging configuration

Selecting the Attach using Process ID one yields the following result:
Added a configuration

See Debugging specific app types for details on all of these configurations.

During debugging, the Status Bar shows the current configuration and the current debugging interpreter. Selecting the configuration brings up a list from which you can choose a different configuration:

Debugging Status Bar

By default, the debugger uses the same interpreter selected for your workspace, just like other features of Python extension for VS Code. To use a different interpreter for debugging specifically, set the value for python in launch.json for the applicable debugger configuration. Alternately, use the Python interpreter indicator on the Status Bar to select a different one.

## Basic debugging

If you're only interested in debugging a Python script, the simplest way is to select the down-arrow next to the run button on the editor and select Python Debugger: Debug Python File.

Debug button on the top-right of the editor

If you're looking to debug a web application using Flask, Django or FastAPI, the Python Debugger extension provides dynamically created debug configurations based on your project structure under the Show all automatic debug configurations option, through the Run and Debug view.

Show all automatic debug configurations option on the run view

But if you're looking to debug other kinds of applications, you can start the debugger through the Run view by clicking on the Run and Debug button.

Run the debugger

When no configuration has been set, you'll be given a list of debugging options. Here, you can select the appropriate option to quickly debug your code.

Two common options are to use the Python File configuration to run the currently open Python file or to use the Attach using Process ID configuration to attach the debugger to a process that is already running.

For information about creating and using debugging configurations, see the Initialize configurations and Additional configurations sections. Once a configuration is added, it can be selected from the dropdown list and started using the Start Debugging button (kbstyle(F5)).

Start debugging button in the Run and Debug view

## Command line debugging

The debugger can also be run from the command line, if debugpy is installed in your Python environment.

## Install debugpy

You can install [debugpy](https://pypi.org/project/debugpy/) using python -m pip install --upgrade debugpy into your Python environment.

> [!TIP]
> While using a virtual environment is not required, it is a recommended best practice. You can create a virtual environment in VS Code by opening the Command Palette (kb(workbench.action.showCommands)) and running the Python: Create Environment command, or by selecting the + button in the Environment Managers view.

## Command line syntax

The debugger command line syntax is as follows:

```bash
python -m debugpy
    --listen | --connect
    [<host>:]<port>
    [--wait-for-client]
    [--configure-<name> <value>]...
    [--log-to <path>] [--log-to-stderr]
    <filename> | -m <module> | -c <code> | --pid <pid>
    [<arg>]...
```
