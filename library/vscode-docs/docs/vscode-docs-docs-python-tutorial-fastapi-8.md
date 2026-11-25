---
title: "FastAPI Tutorial in Visual Studio Code: Setting up a Docker Container on Windows (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Setting up a Docker Container on Windows (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-9.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Setting up a Docker Container on Windows (cont. 1).

## Setting up a Docker Container on Windows (cont. 1)

    Next, we will add the necessary dependency installation commands to the postCreateCommand property in the devcontainer.json file, so our application is ready to run once the container is set up.

7. Locate the content below and remove the comment (//) from that line, so the dependencies can be installed once the container is created:

    ```json
    "postCreateCommand": "pip3 install --user -r requirements.txt",
    ```

    You can learn about postCreateCommand and more lifecycle scripts in the [Development Containers Specification](https://containers.dev/implementors/json_reference/#lifecycle-scripts).

    Now we will use the customizations property to add the VS Code extensions we want installed in the container.

8. Add the following setting to devcontainer.json:

    ```jsonc
        // Use 'postCreateCommand' to run commands after the container is created.
        "postCreateCommand": "pip3 install --user -r requirements.txt",

        // Configure tool-specific properties.
        "customizations": {
            "vscode": {
                "extensions": [
                    "ms-python.python", //Python extension ID
                    "ms-python.vscode-pylance" //Pylance extension ID
                ]
            }
        }
    ```

9. Save the file.

10. Select Reopen in Container from the notification displayed in the bottom right corner, or run the Dev Containers: Reopen in Container command from the Command Palette.

    >Note: It may take several minutes to build the container, depending on internet speed and machine performance.

    You can learn more about dev container configuration in the [Dev Containers documentation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md).

Once it's done, you will have a fully configured Linux-based workspace with Python 3 and Redis Server installed.

Once the container is set up, you will notice an indicator on the bottom left corner of VS Code:

## Setting up a Docker Container on Windows (cont. 2)

Dev Containers indicator displayed on the bottom left corner of VS Code

>Note: Double check that the Python and Pylance extensions have been successfully installed in the container by opening the Extensions view (kb(workbench.view.extensions)) and searching for them. If not, you can install them by running Install in Dev Container.

The selected Python interpreter information is available on the Status bar at the bottom right corner, matching the version specified in the devcontainer.json file:

Python interpreter selection

>Note: If you don't find the Python interpreter information on the Status bar, you can click on the Python interpreter indicator (or run the Python: Select Interpreter command from the Command Palette) and manually select the Python interpreter in the container.

We are now ready to move on to the next section, where we will replace the data storage.
