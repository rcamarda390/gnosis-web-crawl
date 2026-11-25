---
title: "Quick Start Guide for Python in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-quick-start.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quick Start Guide for Python in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-quick-start-2.md
---

# Quick Start Guide for Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-quick-start.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start Guide for Python in VS Code.

The Python extension makes Visual Studio Code an excellent Python editor, works on any operating system, and is usable with a variety of Python interpreters.

Get started by installing:

- [VS Code](https://code.visualstudio.com/)
- [A Python Interpreter](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md) (any [actively supported Python version](https://devguide.python.org/versions/))
- [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) from the Visual Studio Marketplace

> [!TIP]
> These are three separate pieces that work together: VS Code is the editor, the Python extension adds Python support to VS Code, and the Python interpreter runs your code. For a plain-language explanation, see [Understand the Python setup](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md).

<video src="images/quick-start/qs-python-ext-install.mp4" title="Video showing Gif installing the Python extension in a fresh install of VS Code." autoplay loop controls muted></video>

To further customize VS Code for Python, you can leverage the [Python profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md), automatically installing recommended extensions and settings. For Data Science projects, consider using the [Data Science profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md).

<video src="images/quick-start/python-profile-create.mp4" title="Video showing Gif showing the Python profile template being installing into VS Code." autoplay loop controls muted></video>

## How to create and open a Python project or file

If you have an existing Python project you wish to work on in VS Code, you can begin by opening your folder or file from the VS Code Welcome page or File Explorer view, or by selecting File > Open Folder (kb(workbench.action.files.openFolder)) or File > Open File (kb(workbench.action.files.openFile)).

You can create a new Python file by selecting New File on the VS Code Welcome page and then selecting Python file, or by navigating to File > New File (kb(workbench.action.files.newFile)).

> Tip: If you already have a workspace folder open in VS Code, you can add new files or folders directly into your existing project. You can create new folders and files by using the corresponding New Folder or New File icons on the top level folder in the File Explorer view.

## UI tour

When you launch VS Code for the very first time, you will need to install the Python extension to get Python-specific features and UI. Let’s look at the UI after installing the Python extension:

Image of the Python UI highlights in VS Code.

## Code Actions

Code Actions (also known as Quick Fixes) are provided to help fix issues when there are warnings in your code. These helpful hints are displayed in the editor left margin as a lightbulb (💡). Select the light bulb to display Code Action options. These Code Action can come from extensions such as Python, Pylance, or VS Code itself. For more information about Code Actions, see [Python Quick Fixes](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md).

Screenshot showing Code Actions in a Python project.

## Python commands

Python commands can be accessed through the [Command Palette](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) (kb(workbench.action.showCommands)). From the Command Palette, you have access to various features from VS Code and installed extensions. Enter “Python: “ in the Command Palette to find the commands available through the Python extension.

<video src="images/quick-start/cmd-plt-v2.mp4" title="Video showing Gif demonstrating how to access Python commands in the Command Palette." autoplay loop controls muted></video>

## Run, debug, and test

Now that you are more familiar with Python in VS Code, let’s learn how to run, debug, and test your code.
