---
title: "Python in Visual Studio Code: Run Python code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python in Visual Studio Code: Run Python code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-python.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-python-3.md
---

# Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/python.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python in Visual Studio Code: Run Python code.

## Run Python code

To experience Python, create a file (using the [File Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md)) named hello.py and paste in the following code:

```python
print("Hello World")
```

The Python extension then provides shortcuts to run Python code using the currently selected interpreter (Python: Select Interpreter in the Command Palette). To run the active Python file, click the Run Python File play button in the top-right side of the editor.

Using the run python file in terminal button

You can also run individual lines or a selection of code with the Python: Run Selection/Line in Python Terminal command (kbstyle(Shift+Enter)). If there isn't a selection, Smart Send will send the smallest runnable block of code around the line where your cursor is placed to the Python Terminal on (kbstyle(Shift+Enter)). An identical Run Python > Run Selection/Line in Python Terminal command is available on the context menu for a selection in the editor. The same terminal will be used every time you run a selection or a line in the terminal/REPL, until that terminal is closed. The same terminal is also used for Run Python File in Terminal. If that terminal is still running the REPL, you should exit the REPL (exit()) or switch to a different terminal before running a Python file.

The Python extension automatically removes indents based on the first non-empty line of the selection, shifting all other lines left as needed.

The command opens the Python Terminal if necessary; you can also open the interactive REPL environment directly using the Python: Start Terminal REPL command that activates a terminal with the currently selected interpreter and then runs the Python REPL.

For a more specific walkthrough and other ways of running code, see the [run code tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md).

## Autocomplete and IntelliSense

The Python extension supports code completion and IntelliSense using the currently selected interpreter. [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) is a general term for a number of features, including intelligent code completion (in-context method and variable suggestions) across all your files and for built-in and third-party modules.

IntelliSense quickly shows methods, class members, and documentation as you type. You can also trigger completions at any time with kb(editor.action.triggerSuggest). Hovering over identifiers will show more information about them.

<video src="images/python/python-editing.mp4" title="Video showing IntelliSense and autocomplete for Python code." autoplay loop controls muted></video>

## Enhance completions with AI

GitHub Copilot provides coding suggestions as you type in your editor. You can also ask Copilot coding-related questions, such as how best to code something, how to fix a bug, or how someone else's code works.

Learn how to get started with [AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Linting

Linting analyzes your Python code for potential errors, making it easy to navigate to and correct different problems.

The Python extension can apply a number of different linters including Pylint, pycodestyle, Flake8, mypy, pydocstyle, prospector, and pylama. See [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md).

<video autoplay loop muted playsinline controls title="Python linting video">
  <source src="images/python/python-linting.mp4" type="video/mp4">
</video>
