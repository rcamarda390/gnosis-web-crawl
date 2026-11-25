---
title: "Python in a container: Add Docker files to the project (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python in a container: Add Docker files to the project (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python-3.md
---

# Python in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-python.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python in a container: Add Docker files to the project (cont. 1).

## Add Docker files to the project (cont. 1)

    - A .dockerignore file to reduce the image size by excluding files and folders that aren't needed such as .git, .vscode, and __pycache__.

    - If you're using Docker Compose, a docker-compose.yml  and docker-compose.debug.yml file.

    - If one does not already exist, a requirements.txt file for capturing all app dependencies.
    > Important Note: To use our setup, the Python framework (Django/Flask) and Gunicorn must be included in the requirements.txt file. If the virtual environment/host machine already has these prerequisites installed and is supposed to be identical to the container environment, ensure app dependencies are ported over by running pip freeze > requirements.txt in the terminal. This will overwrite your current requirements.txt file.

## (Optional) Add an environment variable to the image

This step is not required, but it is included to help you understand how to add environment variables that need to be set in the container's environment.

The Container Tools extension helps you author Dockerfiles by using [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) to provide auto-completions and contextual help. To see this feature in action:

1. Open the Dockerfile.
2. Underneath the EXPOSE statement, type kb(editor.action.triggerSuggest) to trigger IntelliSense and scroll to ENV.

Adding environment variable to Dockerfile

3. Press kbstyle(Tab) or kbstyle(Enter) to complete the statement, then set the key to the name of the variable, and set the value.

For more information about setting and using environment variables in the Dockerfile, see the [ENV](https://docs.docker.com/engine/reference/builder/#env) instruction and [Environment replacement](https://docs.docker.com/engine/reference/builder/#environment-replacement) section in the Docker documentation.

## Gunicorn modifications for Django and Flask apps

To give Python web developers a great starting point, we chose to use [Gunicorn](https://gunicorn.org/#docs) as the default web server. Since it is referenced in the default Dockerfile, it is included as a dependency in the requirements.txt file. If you don't see it in requirements.txt, run pip install gunicorn and then run pip freeze > requirements.txt to regenerate the requirements.txt file.

- Django: To use Gunicorn, it must bind to an application callable (what the application server uses to communicate with your code) as an entry point. This callable is declared in the wsgi.py file of a Django application. To accomplish this binding, the final line in the Dockerfile says:

   ```docker
   CMD ["gunicorn", "--bind", "0.0.0.0:8000", "{workspace_folder_name}.wsgi"]
   ```

   If your project does not follow Django's default project structure (that is, a workspace folder and a wsgi.py file >within a subfolder named the same as the workspace) you must overwrite the Gunicorn entry point in the Dockerfile to locate the correct wsgi.py file.

   If your wsgi.py file is in the root folder, the final argument in the command above will be "wsgi". Within subfolders, the argument would be "subfolder1_name.subfolder2_name.wsgi".

- Flask: To use Gunicorn, it must bind to an application callable (what the application server uses to communicate with your code) as an entry point. This callable corresponds with the file location and variable name of your created Flask instance. According to [official Flask Documentation](https://flask.palletsprojects.com/en/1.1.x/api/), users generally create a Flask instance in the main module or in the __init__.py file of their package in this manner:

   ```python
   from flask import Flask
   app = Flask(__name__) # Flask instance named app
   ```

   To accomplish this binding, the final line in the Dockerfile says:

   ```docker
   CMD ["gunicorn", "--bind", "0.0.0.0:5000", "{subfolder}.{module_file}:app"]
   ```
