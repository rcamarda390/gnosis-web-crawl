---
title: "Getting Started with Python in VS Code: Other options"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Python in VS Code: Other options."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-3.md
---

# Getting Started with Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Python in VS Code: Other options.

## Other options

- Data Science: If your primary purpose for using Python is Data Science, then you might consider a download from [Anaconda](https://www.anaconda.com/download/). Anaconda provides not just a Python interpreter, but many useful libraries and tools for data science.

- Windows Subsystem for Linux: If you are working on Windows and want a Linux environment for working with Python, the [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/about) (WSL) is an option for you. If you choose this option, you'll also want to install the [WSL extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl). For more information about using WSL with VS Code, see [VS Code Remote Development](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) or try the [Working in WSL tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial.md), which will walk you through setting up WSL, installing Python, and creating a Hello World application running in WSL.

>Note: To verify that you've installed Python successfully on your machine, run one of the following commands (depending on your operating system):
>
>Linux/macOS: open a Terminal Window and type the following command:
> ```bash
>python3 --version
>```
>Windows: open a command prompt and run the following command:
>```bat
>py -3 --version
>```
>If the installation was successful, the output window should show the version of Python that you installed.
>Alternatively, you can use the py -0 command in the VS Code integrated terminal to view the versions of python installed on your machine. The default interpreter is identified by an asterisk (*).

## Other options (cont. 1)

> [!NOTE]
> You run these commands in a terminal, also called a shell, which is the panel that lets you type and run commands. If you install Python while VS Code or a terminal is already open, close and reopen the terminal (or restart VS Code) so it detects the newly installed interpreter. A terminal reads your system configuration when it starts, so a fresh terminal is needed to find Python on your PATH.

## Start VS Code in a workspace folder

By starting VS Code in a folder, that folder becomes your "workspace".

Using a command prompt or terminal, create an empty folder called "hello", navigate into it, and open VS Code (code) in that folder (.) by entering the following commands:

```bash
mkdir hello
cd hello
code .
```

>Note: If you're using an Anaconda distribution, be sure to use an Anaconda command prompt.

Alternately, you can create a folder through the operating system UI, then use VS Code's File > Open Folder to open the project folder.

## Create a virtual environment

A best practice among Python developers is to use a project-specific virtual environment. Once you activate that environment, any packages you then install are isolated from other environments, including the global interpreter environment, reducing many complications that can arise from conflicting package versions. You can create non-global environments in VS Code using Venv or Anaconda with Python: Create Environment.

Create a virtual environment by using the Python: Create Environment command:

1. Open the Command Palette (kb(workbench.action.showCommands)).
2. Search for and select Python: Create Environment.
3. Select Venv to create a venv environment.
4. Select a Python interpreter to use for the environment.

After selecting the interpreter, a notification will show the progress of the environment creation and the environment folder (/.venv) will appear in your workspace.

> [!TIP]
> You can also create environments using the Python sidebar. Expand Environment Managers and select the + button for Quick Create, which uses sensible defaults.

Ensure your new environment is selected by using the Python: Select Interpreter command from the Command Palette.

Select an Interpreter

> Note: For additional information about virtual environments, or if you run into an error in the environment creation process, see [Environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).
