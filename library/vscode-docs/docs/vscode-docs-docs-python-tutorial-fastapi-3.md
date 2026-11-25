---
title: "FastAPI Tutorial in Visual Studio Code: Start Coding"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Start Coding."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-4.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Start Coding.

## Start Coding

Let's create the application!

1. Create a new Python file by using File > New File… and then select Python File.

2. Save it as main.py (kb(workbench.action.files.saveAs)) in the groceries-plugin folder.

3. Add the following code to main.py and save the file:

    ```python
    from fastapi import FastAPI

    app = FastAPI()

    @app.get("/")
    def root():
        return {"message": "Hello World"}
    ```

4. Run the code by starting up the debugger (kb(workbench.action.debug.start)).

5. From the dropdown menu, select the FastAPI configuration option from the list:

Dropdown with debugger configuration options, with FastAPI being highlighted

    This automatically creates a debug configuration that invokes uvicorn to start the application server through the debugger and allows you to step through the source code to inspect its behavior. You should see something like the following in the terminal:

Screenshot showing the Uvicorn server running message in the terminal, with a URL to access the app.

   >Tip: In the case where your default port is already in use, stop the debugger and open the Command Palette (kb(workbench.action.showCommands)), search for Debug: Add Configuration, select Python Debugger, and then FastAPI. This will create a custom config file in .vscode/launch.json that you can edit. Add the following to "args":[] to set a custom port: "--port=5000". Save the file, and restart the debugger using (kb(workbench.action.debug.start)).

7. kbstyle(Ctrl+Click) the http://127.0.0.1:8000/ URL in the terminal to open your default browser to that address:

Hello World message displayed in the browser

    Congratulations! Your FastAPI app is up and running!

8. Stop the debugger by using the Stop button in the debug toolbar, or through kb(workbench.action.debug.stop).

## Create a model for grocery list items

Now that we have the FastAPI app working, we can define our grocery list items by using [Pydantic](https://docs.pydantic.dev/latest/), a data validation and parsing library that integrates seamlessly with FastAPI. Pydantic lets you define data models using Python classes with [type hints](by-subject/python/3/python-3-library-typing.md) for automatic validation and parsing of incoming data (called "payloads") in API requests.

Let's create a model for our grocery list items. We will use the ItemPayload model to define the data structure of the items to add to the grocery list. This model will have three fields: item_id, item_name, and quantity.

1. Create a new Python file with File > New File… and then select Python File.

2. Add the following lines to the file, and then save it in the groceries-plugin folder as models.py (kb(workbench.action.files.saveAs)):

    ```python
    from typing import Optional
    from pydantic import BaseModel

    class ItemPayload(BaseModel):
        item_id: Optional[int]
        item_name: str
        quantity: int
    ```

[Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance), the default language server for Python in VS Code, supports type hinting features that can be helpful for working with Pydantic models and FastAPI. This is because Pylance is built on top of [Pyright](https://github.com/microsoft/pyright), a static type checker for Python that can detect type errors in your code to prevent bugs and improve code quality.

The three steps below are optional, but given that FastAPI uses type hints extensively to improve code readability and validation, we can take advantage of Pylance's type checking features to catch errors early on:

1. Open the Settings editor (kb(workbench.action.openSettings)).
