---
title: "FastAPI Tutorial in Visual Studio Code: Create a model for grocery list items (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Create a model for grocery list items (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-5.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Create a model for grocery list items (cont. 1).

## Create a model for grocery list items (cont. 1)

2. Search for "python type checking mode" and set it to basic for basic type checking. Pylance will now show diagnostics and warnings to catch simple type-related errors. Alternatively, you can set it to strict to enforce more advanced [type checking rules](https://microsoft.github.io/pyright/#/configuration?id=diagnostic-rule-defaults).

Python Analysis Type Checking Mode options (off, basic and strict) in Settings editor

3. Next, search for "Python inlay type hints", and enable inlay hints for Variable Types and Function Return Types:

Two Python Analysis Type Hints settings being enabled in the Settings editor: for Function Return Types and for Variable Types

## Create routes

Now we need a place to store the grocery list items. For simplicity, let's start with an empty dictionary.

1. First, let's import all the packages we need for the sample. Open the main.py file and replace the first import line with the following ones:

    ```python
    from fastapi import FastAPI, HTTPException

    from models import ItemPayload
    ```

2. Now add the following line right below app = FastAPI():

    ```python
    grocery_list: dict[int, ItemPayload] = {}
    ```

    This creates a new empty dictionary that receives keys of type int (as item IDs) and values of the ItemPayload type.

    We'll now define routes in our FastAPI application. In the context of web applications, routes are like pathways that map specific URLs to the code that handles them. These routes serve as the entry points for the different functionality within our application. When a client, such as a web browser or another program, sends a request to our application with a particular URL, FastAPI routes that request to the appropriate function (also known as route handler or view function) based on the URL, and that function processes the request and generates a response.

    Let's proceed with defining routes to add and retrieve individual items, as well as return all items in the grocery list.

3. Add the following route at the end of the main.py file:

## Create routes (cont. 1)

    ```python
    # Route to add an item
    @app.post("/items/{item_name}/{quantity}")
    def add_item(item_name: str, quantity: int):
        if quantity <= 0:
            raise HTTPException(status_code=400, detail="Quantity must be greater than 0.")
        # if item already exists, we'll just add the quantity.
        # get all item names
        items_ids = {item.item_name: item.item_id if item.item_id is not None else 0 for item in grocery_list.values()}
        if item_name in items_ids.keys():
            # get index of item_name in item_ids, which is the item_id
            item_id = items_ids[item_name]
            grocery_list[item_id].quantity += quantity
    # otherwise, create a new item
        else:
            # generate an ID for the item based on the highest ID in the grocery_list
            item_id = max(grocery_list.keys()) + 1 if grocery_list else 0
            grocery_list[item_id] = ItemPayload(
                item_id=item_id, item_name=item_name, quantity=quantity
            )

        return {"item": grocery_list[item_id]}
    ```

    If you have enabled type hints in the previous section, you might notice Pylance adds inlay hints with the function return type, as well as the types for item_ids and item_id. You can optionally double-click on each suggestion to insert them into the code:

Inlay function return and variable type hints being displayed by Pylance throughout the sample code

    Now let's check if this route is working as expected. The fastest way to do so is to use both VS Code's debugger and FastAPI's /docs endpoint, which provides information about all the available API routes and lets you interact with the API to explore their parameters and responses. This documentation is generated dynamically based on the metadata and type hints defined in the FastAPI application.
