---
title: "Getting Started with Python in VS Code: Create a Python source code file"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Python in VS Code: Create a Python source code file."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-4.md
---

# Getting Started with Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Python in VS Code: Create a Python source code file.

## Create a Python source code file

From the File Explorer toolbar, select the New File button on the hello folder:

File Explorer New File

Name the file hello.py, and VS Code will automatically open it in the editor:

File Explorer hello.py

By using the .py file extension, you tell VS Code to interpret this file as a Python program, so that it evaluates the contents with the Python extension and the selected interpreter.

>Note: The File Explorer toolbar also allows you to create folders within your workspace to better organize your code. You can use the New folder button to quickly create a folder.

Now that you have a code file in your Workspace, enter the following source code in hello.py:

```python
msg = "Roll a dice!"
print(msg)
```

When you start typing print, notice how [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) presents auto-completion options.

IntelliSense appearing for Python code

IntelliSense and auto-completions work for standard Python modules as well as other packages you've installed into the environment of the selected Python interpreter. It also provides completions for methods available on object types. For example, because the msg variable contains a string, IntelliSense provides string methods when you type msg.:

IntelliSense appearing for a variable whose type provides methods

Finally, save the file (kb(workbench.action.files.save)). At this point, you're ready to run your first Python file in VS Code.

For full details on editing, formatting, and refactoring, see [Editing code](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md). The Python extension also has full support for [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md).

## Run Python code

Click the Run Python File play button in the top-right side of the editor.

Using the Run Python File button

The button opens a terminal panel in which your Python interpreter is automatically activated, then runs python3 hello.py (macOS/Linux) or python hello.py (Windows):

Program output in a Python terminal

There are three other ways you can run Python code within VS Code:

1. Right-click anywhere in the editor window and select Run Python > Run Python File in Terminal (which saves the file automatically):

Run Python File in Terminal command in the Python editor

2. Select one or more lines, then press kbstyle(Shift+Enter) or right-click and select Run Python > Run Selection/Line in Python Terminal. Alternatively, you can activate Smart Send using kbstyle(Shift+Enter) without a selection and the Python extension will send the smallest runnable block of code near where your cursor is placed to the terminal. This command is convenient for testing just a part of a file.

   > Note: If you prefer to send code at the particular line your cursor is placed, you can turn off Smart Send by setting python.REPL.enableREPLSmartSend : "false" in your User settings.

3. From the Command Palette (kb(workbench.action.showCommands)), select the Python: Start Terminal REPL command to open a REPL terminal (notated by >>>) for the currently selected Python interpreter. In the REPL, you can then enter and run lines of code one at a time.

Congrats, you just ran your first Python code in Visual Studio Code!
