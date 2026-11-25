---
title: "Quick Start Guide for Python in VS Code: Run"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-quick-start.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quick Start Guide for Python in VS Code: Run."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-quick-start.md
---

# Quick Start Guide for Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-quick-start.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start Guide for Python in VS Code: Run.

## Run

There are a few ways to run Python code in VS Code.

To run the Python script you have open in the editor, select the Run Python File in Terminal play button in the top-right of the editor.

Image showing the Run Python File in Terminal play button.

There are also additional ways you can iteratively run snippets of your Python code within VS Code:

- Select one or more lines, then press kbstyle(Shift+Enter) or right-click and select Run Selection/Line in Python Terminal. This command is convenient for testing just a part of a file.
- From the Command Palette (kb(workbench.action.showCommands)), select the Python: Start REPL command to open a REPL terminal for the currently selected Python interpreter. In the REPL, you can then enter and run lines of code one at a time.

## Debug

The debugger is a helpful tool that allows you to inspect the flow of your code execution and more easily identify errors, as well as explore how your variables and data change as your program is run. You can start debugging by setting a breakpoint in your Python project by clicking in the gutter next to the line you wish to inspect.

Screenshot showing a debugger breakpoint in a Python program.

To start debugging, initialize the debugger by pressing kbstyle(F5). Since this is your first time debugging this file, a configuration menu will open allowing you to select the type of application you want to debug. If it's a Python script, you can select Python File.

Once your program reaches the breakpoint, it will stop and allow you to track data in the Python Debug console, and progress through your program using the debug toolbar.

<video src="images/quick-start/qs-debug-v2.mp4" title="Video showing Gif showing how to configure the Python debugger for the first time." autoplay loop controls muted></video>

For a deeper dive into Python debugging functionality, see [Python debugging in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md).

## Test

The Python extension provides robust testing support for [Unittest](https://docs.python.org/3.3/library/unittest.html) and [pytest](https://pytest.org/en/7.4.x/).

You can configure Python tests through the Testing view on the Activity Bar by selecting Configure Python Tests and selecting your test framework of choice.

You can also create tests for your Python project, which the Python extension will attempt to discover once your framework of choice is configured. The Python extension also allows you to run and debug your tests in the Testing view and inspect the test run output in the Test Results panel.

<video src="images/quick-start/qs-testing.mp4" title="Video showing Gif demonstrating test configuration, discovery, and run in the Python extension." autoplay loop controls muted></video>

For a comprehensive look at testing functionality, see [Python testing in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md).

## Next steps

To learn how to build web apps with popular Python web frameworks, see the following tutorials:

- [Use Django in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md)
- [Use Flask in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md)
- [Use FastAPI in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md)

There is much more to explore with Python in Visual Studio Code:

- [Python profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) - Create a new [profile](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) with a curated set of extensions, settings, and snippets
- [Editing code](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md) - Learn about autocomplete, IntelliSense, formatting, and refactoring for Python.
- [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md) - Enable, configure, and apply a variety of Python linters.
- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) - Learn to debug Python both locally and remotely.
- [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) - Configure test environments and discover, run, and debug tests.
- [Settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md) - Explore the full range of Python-related settings in VS Code.
