---
title: "Python in a container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python in a container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python-2.md
---

# Python in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-python.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python in a container.

In this tutorial, you will learn how to:

- Create a Dockerfile file describing a simple Python container.
- Build, run, and verify the functionality of a [Django](https://www.djangoproject.com/), [Flask](https://flask.palletsprojects.com/en/stable/), or General Python app.
- Debug the app running in a container.

## Prerequisites

- [Install Docker](https://docs.docker.com/install/) on your machine and add it to the system path.
- On Linux, you should also [enable Docker CLI for the non-root user account](https://docs.docker.com/install/linux/linux-postinstall/#manage-docker-as-a-non-root-user) that will be used to run VS Code.
- The Container Tools extension. To install the extension, open the Extensions view (kb(workbench.view.extensions)), search for container tools to filter results and select the Container Tools extension authored by Microsoft.

  Select Container Tools extension <!-- TODO: image needs updating -->

### Create a Python project

If you don't have a Python project already, follow the tutorial [Getting started with Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md).

> Note: If you want to containerize a complete Django or Flask web app, you can start with one of the following samples:
>
>- [python-sample-vscode-django-tutorial](https://github.com/microsoft/python-sample-vscode-django-tutorial/), which is the result of following the [Django Tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md)
>
>- [python-sample-vscode-flask-tutorial](https://github.com/microsoft/python-sample-vscode-flask-tutorial/), which is the result of following the [Flask Tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md)

> Note: For this tutorial, be sure to use the tutorial branch of the sample repos.

After verifying your app runs properly, you can now containerize your application.

## Add Docker files to the project

1. Open the project folder in VS Code.
1. Open the Command Palette (kb(workbench.action.showCommands)) and choose Containers: Add Docker Files to Workspace...:

Add Dockerfile to a Python project

1. When prompted for the app type, select Python: Django, Python: Flask, or Python: General as the app type. For this tutorial, we'll focus on the Python: General case, but will also include notes for Django and Flask.

1. Enter the relative path to the app's entry point. This excludes the workspace folder you start from. If you created a python app with hello.py according to the [Getting Started with Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md) tutorial, choose that.

   Django: Choose manage.py (root folder) or subfolder_name/manage.py. See the [official Django documentation](https://docs.djangoproject.com/en/stable/intro/tutorial01/#creating-a-project).

   Flask: Choose the path to where you create your Flask instance. See the [official Flask documentation](https://flask.palletsprojects.com/en/1.1.x/api/).

    >Tip: You may also enter the path to a folder name as long as this folder includes a __main__.py file.

1. Select the port number. We recommend selecting port 1024 or above to mitigate security concerns from [running as a root user](by-subject/vscode-docs/docs/vscode-docs-docs-containers-troubleshooting.md). Any unused will port, but Django and Flask use standard default ports.

   Django: The default port 8000.

   Flask: The default port is 5000.

1. When prompted to include Docker Compose, select No if you do not want a Docker Compose file. If you select Yes, you will need to verify the path to your wsgi.py file in the Dockerfile to run the Compose Up command successfully. Compose is typically used when running multiple containers at once.

1. With all this information, the Container Tools extension creates the following files:

    - A Dockerfile. To learn more about IntelliSense in this file, refer to the [overview](by-subject/vscode-docs/docs/vscode-docs-docs-containers-overview.md).
