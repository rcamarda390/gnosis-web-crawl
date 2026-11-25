---
title: "Python Interactive window: Debug a Jupyter notebook"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/jupyter-support-py.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python Interactive window: Debug a Jupyter notebook."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py-3.md
---

# Python Interactive window

> Source: https://code.visualstudio.com/docs/python/jupyter-support-py.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python Interactive window: Debug a Jupyter notebook.

## Debug a Jupyter notebook

The Visual Studio Code debugger lets you step through your code, set breakpoints, examine state, and analyze problems. Using the debugger is a helpful way to find and correct issues in notebook code.

1. In VS Code, activate a Python environment in which Jupyter is installed, as described at the beginning of this article.

1. Import the notebook's .ipynb file into VS Code as described in the previous section. (Download the file first if you're using a cloud-based Jupyter environment such as [Azure Notebooks](https://learn.microsoft.com/azure/notebooks).)

1. To start the debugger, use one of the following options:

    - For the whole notebook, open the Command Palette (kb(workbench.action.showCommands)) and run the Jupyter: Debug Current File in Python Interactive Window command.
    - For an individual cell, use the Debug Cell adornment that appears above the cell. The debugger specifically starts on the code in that cell. By default, Debug Cell just steps into user code. If you want to step into non-user code, you need to uncheck Debug Just My Code in the Jupyter extension settings (kb(workbench.action.openSettings)).

1. To familiarize yourself with the general debugging features of VS Code, such as inspecting variables, setting breakpoints, and other activities, review [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

1. As you find issues, stop the debugger, correct your code, save the file, and start the debugger again.

1. When you're satisfied that all your code is correct. Save the file, then export the notebook as described in the following section. You can then upload the notebook to your normal Jupyter environment.

## Export a Jupyter notebook

In addition to opening a Jupyter notebook, you can also use one of the following commands from the Command Palette (kb(workbench.action.showCommands)) to export content from a Python file in VS Code to a Jupyter notebook (with the .ipynb extension).

- Jupyter: Export Current Python File as Jupyter Notebook: creates a Jupyter notebook from the contents of the current file, using the # %% and # %% [markdown] delimiters to specify their respective cell types.
- Jupyter: Export Current Python File and Output as Jupyter Notebook: creates a Jupyter notebook from the contents of the current file and includes output from code cells.
- Jupyter: Export Interactive Window as Jupyter Notebook: creates a Jupyter notebook from the contents of the Python Interactive window.

After exporting the contents, VS Code displays a prompt through which you can open the notebook in a browser.
