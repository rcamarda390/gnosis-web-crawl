---
title: "Python in Visual Studio Code: Debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python in Visual Studio Code: Debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-python.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-python-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-python-4.md
---

# Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/python.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python in Visual Studio Code: Debugging.

## Debugging

No more print statement debugging! VS Code comes with great debugging support for Python via the [Python Debugger extension](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy), allowing you to set breakpoints, inspect variables, and use the debug console for an in-depth look at how your program is executing step by step. Debug a number of different types of Python applications, including multi-threaded, web, and remote applications.

For more specific information on debugging in Python, such as configuring your launch.json settings and implementing remote debugging, see [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md). General VS Code debugging information is found in the [debugging document](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

Additionally, the [Django](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md) and [Flask](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md) tutorials provide examples of how to implement debugging in the context of web applications, including debugging Django templates.

<video autoplay loop muted playsinline controls title="Python debugging video">
  <source src="images/python/python-debugging.mp4" type="video/mp4">
</video>

## Environments

The Python extension automatically detects Python interpreters that are installed in standard locations. It also detects conda environments as well as virtual environments in the workspace folder. See [Configuring Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).

The current environment is shown on the right side of the VS Code Status Bar:

Status Bar showing a selected interpreter

The Status Bar also indicates if no interpreter is selected:

Status bar showing no selected Python interpreter

The selected environment is used for IntelliSense, auto-completions, linting, formatting, and any other language-related feature. It is also activated when you run or debug Python in a terminal, or when you create a new terminal with the Terminal: Create New Terminal command.

To change the current interpreter, which includes switching to conda or virtual environments, select the interpreter name on the Status Bar or use the Python: Select Interpreter command.

Python: Select Interpreter command

VS Code prompts you with a list of detected environments as well as any you've added manually to your user settings (see [Configuring Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md)).

## Jupyter notebooks

To enable Python support for [Jupyter notebook](https://jupyter.org/) files (.ipynb) in VS Code, you can install the [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter). The Python and Jupyter extensions work together to give you a great Notebook experience in VS Code, providing you the ability to directly view and modify code cells with IntelliSense support, as well as run and debug them.

Jupyter notebook running in VS code in the Notebook Editor

You can also convert and open the notebook as a Python code file through the Jupyter: Export to Python Script command. The notebook's cells are delimited in the Python file with #%% comments, and the Jupyter extension shows Run Cell or Run Below CodeLens. Selecting either CodeLens starts the Jupyter server and runs the cell(s) in the Python interactive window:

Jupyter notebook running in VS Code and the Python interactive window

You can also connect to a remote Jupyter server to run your notebooks. For more information, see [Jupyter support](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md).

## Testing

The Python extension supports [testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) with Python's built-in unittest framework and pytest.

In order to run tests, you must enable one of the supported testing frameworks in the settings of your project. Each framework has its own specific settings, such as arguments for identifying the paths and patterns for test discovery.

Once the tests have been discovered, VS Code provides a variety of commands (on the Status Bar, the Command Palette, and elsewhere) to run and debug tests. These commands also allow you to run individual test files and methods
