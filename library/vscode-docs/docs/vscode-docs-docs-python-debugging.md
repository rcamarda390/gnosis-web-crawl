---
title: "Python debugging in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-2.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code.

The Python extension supports debugging through the [Python Debugger extension](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy) for several types of Python applications. For a short walkthrough of basic debugging, see [Tutorial - Configure and run the debugger](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md). Also see the [Flask tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md). Both tutorials demonstrate core skills like setting breakpoints and stepping through code.

For general debugging features such as inspecting variables, setting breakpoints, and other activities that aren't language-dependent, review [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

This article mainly addresses Python-specific debugging *configurations*, including the necessary steps for specific app types and remote debugging.

## Python Debugger Extension

The [Python Debugger extension](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy) is automatically installed along with the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) for VS Code. It offers debugging features with [debugpy](https://pypi.org/project/debugpy/) for several types of Python applications, including scripts, web apps, remote processes and more.

To verify it's installed, open the Extensions view (kb(workbench.view.extensions)) and search for @installed python debugger. You should see the Python Debugger extension listed in the results.

Python Debugger extension shown in installed extensions view in VS Code.

You can refer to the extension's [README](https://github.com/microsoft/vscode-python-debugger/blob/main/README.md) page for information on supported Python versions.

## Initialize configurations

A configuration drives VS Code's behavior during a debugging session. Configurations are defined in a launch.json file that's stored in a .vscode folder in your workspace.

> Note: To change debugging configuration, your code must be stored in a folder.

To initialize debug configurations, first select the Run view in the sidebar:

Run icon

If you don't yet have any configurations defined, you'll see a button to Run and Debug and a link to create a configuration (launch.json) file:

Debug toolbar settings command

To generate a launch.json file with Python configurations, do the following steps:

1. Select the create a launch.json file link (outlined in the image above) or use the Run > Open configurations menu command.

1. Select Python Debugger from the debugger options list.

1. A configuration menu will open from the Command Palette allowing you to choose the type of debug configuration you want to use for our Python project file. If you want to debug a single Python script, select Python File in the Select a debug configuration menu that appears.

List of Python debugger configuration options

    > Note: Starting a debugging session through the Debug Panel, kbstyle(F5), or  Run > Start Debugging when no configuration exists will also bring up the debug configuration menu, but will not create a launch.json file.

1. The Python Debugger extension then creates and opens a launch.json file that contains a pre-defined configuration based on what you previously selected, in this case, Python File. You can modify configurations (to add arguments, for example), and also add custom configurations.

Configuration json

The details of configuration properties are covered later in this article under Standard configuration and options. Other configurations are also described in this article under Debugging specific app types.
