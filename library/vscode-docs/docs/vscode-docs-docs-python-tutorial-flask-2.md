---
title: "Flask Tutorial in Visual Studio Code: Create a project environment for the Flask tutorial"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-flask.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Flask Tutorial in Visual Studio Code: Create a project environment for the Flask tutorial."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-3.md
---

# Flask Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-flask.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Flask Tutorial in Visual Studio Code: Create a project environment for the Flask tutorial.

## Create a project environment for the Flask tutorial

In this section, you create a virtual environment in which Flask is installed. Using a virtual environment avoids installing Flask into a global Python environment and gives you exact control over the libraries used in an application.

The [Python Environments extension](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) supports multiple environment types including venv, conda, poetry, and others. This tutorial uses venv because it's built into Python and requires no additional tools. The steps for other environment types are similar — see [Create environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) for details.

1. On your file system, create a folder for this tutorial, such as hello_flask.

1. Open this folder in VS Code by navigating to the folder in a terminal and running code ., or by running VS Code and using the  File > Open Folder command.

1. Create a virtual environment by using the Python: Create Environment command:

    1. Open the Command Palette (kb(workbench.action.showCommands))
    2. Search for and select Python: Create Environment
    3. Select Venv to create a venv environment
    4. Select a Python interpreter to use for the environment

    VS Code creates a .venv folder in your workspace and automatically selects the new environment.

    > [!TIP]
    > You can also create environments using the Python sidebar. Expand Environment Managers and select the + button for Quick Create, which uses sensible defaults.

Flask tutorial: opening the Command Palette in VS Code

1. Install Flask in the virtual environment using one of these methods:

    Using the Package Management UI:

    1. In the Python sidebar, expand Environment Managers
    2. Right-click on your .venv environment and select Manage Packages
    3. Search for flask and select Install

    Using the terminal:

## Create a project environment for the Flask tutorial (cont. 1)

    Run [Terminal: Create New Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) (kb(workbench.action.terminal.new)) from the Command Palette, which creates a terminal and automatically activates the virtual environment. Then run:

    ```bash
    python -m pip install flask
    ```

You now have a self-contained environment ready for writing Flask code. VS Code activates the environment automatically when you open a new terminal. If you open a separate command prompt or terminal outside VS Code, activate the environment by running source .venv/bin/activate (Linux/macOS) or .venv\Scripts\Activate.ps1 (Windows). You know the environment is activated when the command prompt shows (.venv) at the beginning.
