---
title: "FastAPI Tutorial in Visual Studio Code: Locally in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Locally in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-3.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Locally in VS Code.

## Locally in VS Code

To successfully complete this tutorial in [VS Code](https://code.visualstudio.com/), you first need to set up your Python development environment. Specifically, this tutorial requires:

* Python 3 (check the [installation guide](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md) if you don't have it installed)
* [Python extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-python.python) (For additional details on installing extensions, you can read [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md)).

In this section, we will create a folder to open as a workspace in VS Code, set up a Python virtual environment, and install the project's dependencies.

1. In your file system, create a project folder for this tutorial, such as groceries-plugin.

2. Open this new folder in VS Code (File > Open Folder…).

3. When the [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) prompt shows up, select Yes, I trust the authors to allow the workspace to access necessary resources and extensions. You can learn more about Workspace Trust in the [documentation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md).

Now, let's create a requirements.txt file that lists the dependencies we wish to install for the application. The requirements.txt file is a common practice in Python development, used to specify the libraries that your project relies on and their versions. This file helps ensure that anyone working on the project can recreate a similar development environment, making it a convenient component for maintaining consistency.

We will install FastAPI for creating the app, [uvicorn](https://uvicorn.dev) to work as the server, and [Redis](https://redis.io) and type-redis for handling data storage and interacting with a Redis database.

4. Create a new file in VS Code (File > New Text File or kb(workbench.action.files.newUntitledFile)).

5. Add the following content to it:

## Locally in VS Code (cont. 1)

    ```text
    fastapi
    redis
    types-redis
    uvicorn
    ```

6. Save the file (kb(workbench.action.files.save)) and name it requirements.txt.

7. Create a virtual environment by opening the Command Palette (kb(workbench.action.showCommands)) and running the Python: Create Environment command.

    >Note: This step may take a couple of minutes to complete.

8. When asked for the environment type, select Venv.

9. Then select the latest version of Python available on your machine:

List of available global environments that can be used to create a virtual environment

10. Select the requirements.txt file from the dropdown list, so the dependencies are automatically installed, and then select OK:

Check box selected to install dependencies from requirements.txt file

The virtual environment will be created, the dependencies automatically installed, and the environment selected for your workspace to be used by the Python extension. You can confirm it's been selected by checking the bottom right corner of VS Code:

Environment in the Status bar

>Note: If you don't find the newly created environment information on the Status bar, you can click on the Python interpreter indicator (or run the Python: Select Interpreter command from the Command Palette) and manually select the virtual environment.
