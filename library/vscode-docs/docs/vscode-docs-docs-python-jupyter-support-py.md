---
title: "Python Interactive window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/jupyter-support-py.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python Interactive window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py-2.md
---

# Python Interactive window

> Source: https://code.visualstudio.com/docs/python/jupyter-support-py.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python Interactive window.

[Jupyter](https://jupyter-notebook.readthedocs.io/en/latest/) (formerly IPython Notebook) is an open-source project that lets you easily combine Markdown text and executable Python source code on one canvas called a notebook. Visual Studio Code supports working with [Jupyter Notebooks natively](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md), as well as through Python code files. This topic covers the support offered through Python code files and demonstrates how to:

- Work with Jupyter-like code cells
- Run code in the Python Interactive Window
- View, inspect, and filter variables using the Variables Explorer and Data Viewer
- Connect to a remote Jupyter server
- Debug a Jupyter notebook
- Export a Jupyter notebook

To run Python code locally in the Python Interactive window, use a Python environment with [IPyKernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) installed. To select an environment in VS Code, use the Python: Select Interpreter command from the Command Palette (kb(workbench.action.showCommands)). For details, see [Manage Jupyter Kernels](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-kernel-management.md).

Once the appropriate environment is activated, you can create and run Jupyter-like code cells, connect to a remote Jupyter server for running code cells, and export Python files as Jupyter notebooks.

## Jupyter code cells

You define Jupyter-like code cells within Python code using a # %% comment:

```python
# %%
msg = "Hello World"
print(msg)

# %%
msg = "Hello again"
print(msg)
```

> Note: Make sure to save the code shown above in a file with a .py extension.

When the Python extension detects a code cell, it adds Run Cell and Debug Cell CodeLens adornments. The first cell also includes Run Below and all subsequent cells include Run Above:

Jupyter adornments for code cells in the VS Code editor

> Note: By default, Debug Cell just steps into user code. If you want to step into non-user code, you need to uncheck Debug Just My Code in the Jupyter extension settings (kb(workbench.action.openSettings)).

Run Cell applies to only the one code cell. Run Below, which appears on the first cell, runs all the code in the file. Run Above applies to all the code cells up to, but not including, the cell with the adornment. You would use Run Above, for example, to initialize the state of the runtime environment before running that specific cell.

Selecting a command starts Jupyter (if necessary, which might take a minute), then runs the appropriate cell(s) in the Python Interactive window:

Code cells running in a Python Interactive window

You can also run code cells using (kbstyle(Ctrl+Enter)) or the Python: Run Selection/Line in Python Terminal command (kbstyle(Shift+Enter)). After using this command, the Python extension automatically moves the cursor to the next cell. If you're in the last cell in the file, the extension automatically inserts another # %% delimiter for a new cell, mimicking the behavior of a Jupyter notebook.

You can also click in the margin to the left of line numbers to set breakpoints. Then you can use Debug Cell to start a debugging session for that code cell. The debugger stops execution at breakpoints and allows you to step through code one line at a time and inspect variables (see [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) for details).
