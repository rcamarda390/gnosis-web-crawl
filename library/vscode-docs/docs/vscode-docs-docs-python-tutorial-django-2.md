---
title: "Django Tutorial in Visual Studio Code: Create a project environment for the Django tutorial"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-django.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Django Tutorial in Visual Studio Code: Create a project environment for the Django tutorial."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-3.md
---

# Django Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-django.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Django Tutorial in Visual Studio Code: Create a project environment for the Django tutorial.

## Create a project environment for the Django tutorial

In this section, you create a virtual environment in which Django is installed. Using a virtual environment avoids installing Django into a global Python environment and gives you exact control over the libraries used in an application. A virtual environment also makes it easy to Create a requirements.txt file for the environment.

The [Python Environments extension](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) supports multiple environment types including venv, conda, poetry, and others. This tutorial uses venv because it's built into Python and requires no additional tools. The steps for other environment types are similar — see [Create environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) for details.

1. On your file system, create a project folder for this tutorial, such as hello_django.

1. Open the project folder in VS Code by running code ., or by running VS Code and using the File > Open Folder command.

1. Create a virtual environment using the Python: Create Environment command:

    1. Open the Command Palette (kb(workbench.action.showCommands))
    2. Search for and select Python: Create Environment
    3. Select Venv to create a venv environment
    4. Select a Python interpreter to use for the environment

    VS Code creates a .venv folder in your workspace and automatically selects the new environment.

    > [!TIP]
    > You can also create environments by using the Python sidebar. Expand Environment Managers and select the + button for Quick Create, which uses sensible defaults.

Django tutorial: opening the Command Palette in VS Code

1. The selected environment appears on the right side of the VS Code status bar, with the ('.venv': venv) indicator showing that you're using a virtual environment:

Django tutorial: selected environment showing in the VS Code status bar

1. Install Django in the virtual environment using one of these methods:

    Using the Package Management UI:

## Create a project environment for the Django tutorial (cont. 1)

    1. In the Python sidebar, expand Environment Managers
    2. Right-click on your .venv environment and select Manage Packages
    3. Search for django and select Install

    Using the terminal:

    Run [Terminal: Create New Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) (kb(workbench.action.terminal.new)) from the Command Palette, which creates a terminal and automatically activates the virtual environment. Then run:

    ```bash
    python -m pip install django
    ```

You now have a self-contained environment ready for writing Django code. VS Code activates the environment automatically when you open a new terminal. If you open a separate command prompt or terminal outside VS Code, activate the environment by running source .venv/bin/activate (Linux/macOS) or .venv\Scripts\Activate.ps1 (Windows). You know the environment is activated when the command prompt shows (.venv) at the beginning.

## Create and run a minimal Django app

In Django terminology, a "Django project" is composed of several site-level configuration files, along with one or more "apps" that you deploy to a web host to create a full web application. A Django project can contain multiple apps, each of which typically has an independent function in the project, and the same app can be in multiple Django projects. An app, for its part, is just a Python package that follows certain conventions that Django expects.

To create a minimal Django app, then, it's necessary to first create the Django project to serve as the container for the app, then create the app itself. For both purposes, you use the Django administrative utility, django-admin, which is installed when you install the Django package.
