---
title: "Getting Started with Python in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Python in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-2.md
---

# Getting Started with Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Python in VS Code.

In this tutorial, you will learn how to use Python 3 in Visual Studio Code to create, run, and debug a Python "Roll a dice!" application, work with virtual environments, use packages, and more! By using the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python), you turn VS Code into a great, lightweight Python editor.

If you are new to programming, check out the [Visual Studio Code for Education - Introduction to Python](https://vscodeedu.com/courses/intro-to-python) course. This course offers a comprehensive introduction to Python, featuring structured modules in a ready-to-code browser-based development environment.

To gain a deeper understanding of the Python language, you can explore any of the [programming tutorials](https://wiki.python.org/moin/BeginnersGuide/Programmers) listed on python.org within the context of VS Code.

For a Data Science focused tutorial with Python, check out our [Data Science section](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-science-tutorial.md).

## Prerequisites

To successfully complete this tutorial, you need to first set up your Python development environment. Specifically, this tutorial requires:

- [Python 3](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md)
- [VS Code](https://code.visualstudio.com/)
- [VS Code Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) (For additional details on installing extensions, see [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md))

## Understand the Python setup

If you're new to programming tools, it helps to know that three separate pieces work together to run Python in VS Code:

* VS Code: the editor where you write and organize your code.

* Python extension: adds Python language support to VS Code, such as IntelliSense, running, and debugging. The extension doesn't include Python itself.

* Python interpreter: the program that actually runs your Python code. You install it separately from VS Code.

You install all three in this tutorial. VS Code is the workspace, the Python extension connects VS Code to Python, and the interpreter does the work of running your script.

## Install a Python interpreter

Along with the Python extension, you need to install a Python interpreter. Which interpreter you use is dependent on your specific needs, but some guidance is provided below.

## Windows

Install [Python from python.org](https://www.python.org/downloads/). Use the Download Python button that appears first on the page to download the latest version.

>Note: If you don't have admin access, an additional option for installing Python on Windows is to use the Microsoft Store. The Microsoft Store provides installs of [supported Python versions](https://apps.microsoft.com/store/search?publisher=Python%20Software%20Foundation).

For additional information about using Python on Windows, see [Using Python on Windows at Python.org](https://docs.python.org/3.9/using/windows.html)

## macOS

The system install of Python on macOS is not supported. Instead, a package management system like  [Homebrew](https://brew.sh/) is recommended. To install Python using Homebrew on macOS use brew install python3 at the Terminal prompt.

> Note: On macOS, make sure the location of your VS Code installation is included in your PATH environment variable.  See [these setup instructions](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md) for more information.

## Linux

The built-in Python 3 installation on Linux works well, but to install other Python packages you must install pip with [get-pip.py](https://pip.pypa.io/en/stable/installation/#get-pip-py).
