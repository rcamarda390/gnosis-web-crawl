---
title: "Django Tutorial in Visual Studio Code: Create the Django project"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-django.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Django Tutorial in Visual Studio Code: Create the Django project."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-4.md
---

# Django Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-django.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Django Tutorial in Visual Studio Code: Create the Django project.

## Create the Django project

1. In the VS Code Terminal where your virtual environment is activated, run the following command:

    ```bash
    django-admin startproject web_project .
    ```

    This startproject command assumes (by use of . at the end) that the current folder is your project folder, and creates the following within it:

    - manage.py: The Django command-line administrative utility for the project. You run administrative commands for the project using python manage.py <command> [options].

    - A subfolder named web_project, which contains the following files:
        - __init__.py: an empty file that tells Python that this folder is a Python package.
        - asgi.py: an entry point for [ASGI-compatible](https://asgi.readthedocs.io/en/latest/) web servers to serve your project. You typically leave this file as-is as it provides the hooks for production web servers.
        - settings.py: contains settings for Django project, which you modify in the course of developing a web app.
        - urls.py: contains a table of contents for the Django project, which you also modify in the course of development.
        - wsgi.py: an entry point for WSGI-compatible web servers to serve your project. You typically leave this file as-is as it provides the hooks for production web servers.

1. Create an empty development database by running the following command:

    ```bash
    python manage.py migrate
    ```

    When you run the server the first time, it creates a default SQLite database in the file db.sqlite3 that is intended for development purposes, but can be used in production for low-volume web apps. For additional information about databases, see the Types of databases section.

## Create the Django project (cont. 1)

1. To verify the Django project, make sure your virtual environment is activated, then start Django's development server using the command python manage.py runserver. The server runs on the default port 8000, and you see output like the following output in the terminal window:

    ```bash
    Watching for file changes with StatReloader
    Performing system checks...

    System check identified no issues (0 silenced).
    June 13, 2023 - 18:38:07
    Django version 4.2.2, using settings 'web_project.settings'
    Starting development server at http://127.0.0.1:8000/
    Quit the server with CTRL-BREAK.
    ```

    Django's built-in web server is intended *only* for local development purposes. When you deploy to a web host, however, Django uses the host's web server instead. The wsgi.py and asgi.py modules in the Django project take care of hooking into the production servers.

    If you want to use a different port than the default 8000, specify the port number on the command line, such as python manage.py runserver 5000.

1. kbstyle(Ctrl+click) the http://127.0.0.1:8000/ URL in the terminal output window to open your default browser to that address. If Django is installed correctly and the project is valid, you see the default page shown below. The VS Code terminal output window also shows the server log.

Django tutorial: default view of empty Django project

1. When you're done, close the browser window and stop the server in VS Code using kbstyle(Ctrl+C) as indicated in the terminal output window.
