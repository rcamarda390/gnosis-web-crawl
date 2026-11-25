---
title: "Flask Tutorial in Visual Studio Code: Refactor the project to support further development (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-flask.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Flask Tutorial in Visual Studio Code: Refactor the project to support further development (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-11.md
---

# Flask Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-flask.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Flask Tutorial in Visual Studio Code: Refactor the project to support further development (cont. 1).

## Refactor the project to support further development (cont. 1)

    ```json
    "env": {
        "FLASK_APP": "hello_app.webapp"
    },
    ```

1. Delete the original app.py file in the project root, as its contents have been moved into other app files.

1. Your project's structure should now be similar to the following:

Flask tutorial: modified project structure with separate files and folders for parts of the app

1. Run the app in the debugger again to make sure everything works. To run the app outside of the VS Code debugger, use the following steps from a terminal:
    1. Set an environment variable for FLASK_APP. On Linux and macOS, use export set FLASK_APP=webapp; on Windows use $env:FLASK_APP=webapp if you're using PowerShell, or set FLASK_APP=webapp if you're using Command Prompt.
    1. Navigate into the hello_app folder, then launch the program using python -m flask run.

## Create a container for a Flask app using the Container Tools extension

The [Container Tools extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) makes it easy to build, manage, and deploy containerized applications from Visual Studio Code. If you're interested in learning how to create a Python container for the Flask app developed in this tutorial, check out the [Python in a container](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python.md) tutorial, which will walk you through how to:

- Create a Dockerfile file describing a simple Python container.
- Build, run, and verify the functionality of a [Flask](https://flask.palletsprojects.com) app.
- Debug the app running in a container.

If you have any problems, you can search for answers or ask a question on the [Python extension Discussions Q&A](https://github.com/microsoft/vscode-python/discussions/categories/q-a).

## Next steps

Congratulations on completing this walkthrough of working with Flask in Visual Studio Code!

The completed code project from this tutorial can be found on GitHub: [python-sample-vscode-flask-tutorial](https://github.com/microsoft/python-sample-vscode-flask-tutorial).

Because this tutorial has only scratched the surface of page templates, refer to the [Jinja2 documentation](https://jinja.palletsprojects.com) for more information about templates. The [Template Designer Documentation](https://jinja.palletsprojects.com/templates/#synopsis) contains all the details on the template language. You might also want to review the [official Flask tutorial](https://flask.palletsprojects.com/tutorial) as well as the documentation for Flask [extensions](https://flask.palletsprojects.com/extensions/).

To try your app on a production website, check out the tutorial [Deploy Python apps to Azure App Service using Docker Containers](https://learn.microsoft.com/azure/developer/python/tutorial-deploy-containers-01). Azure also offers a standard container, [App Service on Linux](https://learn.microsoft.com/azure/developer/python/configure-python-web-app-local-environment), to which you deploy web apps from within VS Code.

You may also want to review the following articles in the VS Code docs that are relevant to Python:

- [Editing Python code](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md)
- [Linting](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md)
- [Managing Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md)
- [Debugging Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md)
- [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md)
