---
title: "Python in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-python-2.md
---

# Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/python.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python in Visual Studio Code.

Working with Python in Visual Studio Code, using the [Microsoft Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python), is simple, fun, and productive. The extension makes VS Code an excellent Python editor, and works on any operating system with a variety of Python interpreters. It leverages all of VS Code's power to provide auto complete and IntelliSense, linting, debugging, and unit testing, along with the ability to easily switch between Python environments, including virtual and conda environments.

This article provides only an overview of the different capabilities of the Python extension for VS Code. For a walkthrough of editing, running, and debugging code, use the button below.

<a class="next-topic-btn" href="/docs/python/python-tutorial">Python Tutorial</a>

## Install Python and the Python extension

The [tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md) guides you through installing Python and using the extension. You must install a Python interpreter yourself separately from the extension. For a quick install, use [Python from python.org](https://www.python.org/downloads/) and [install the extension from the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-python.python).

>Note: To help get you started with Python development, you can use the [Python profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) that includes useful extensions,  settings, and Python code snippets.

Once you have a version of Python installed, select it using the Python: Select Interpreter command. If VS Code doesn't automatically locate the interpreter you're looking for, refer to [select an environment](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).

You can configure the Python extension through settings. Learn more in the [Python Settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md).

>Windows Subsystem for Linux: If you are on Windows, WSL is a great way to do Python development. You can run Linux distributions on Windows and Python is often already installed. When coupled with the [WSL](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) extension, you get full VS Code editing and debugging support while running in the context of WSL. To learn more, go to [Developing in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md) or try the [Working in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial.md) tutorial.
