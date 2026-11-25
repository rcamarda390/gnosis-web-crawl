---
title: "FastAPI Tutorial in Visual Studio Code: Replace the database"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Replace the database."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-10.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Replace the database.

## Replace the database

We have a dictionary that stores the grocery list items, but we want to replace it with a Redis database. In this tutorial, we will use Redis hashes to store our data, which is a data structure that can store multiple key-value pairs.

Unlike a traditional database where you can retrieve an item without knowing its ID, you need to know the Redis hash key in order to retrieve a value from it. In this tutorial, we will create a hash called item_name_to_id to retrieve items by name, and map them to their IDs. In addition, we'll create other hashes to retrieve items by ID, mapping them to their names and quantities. Each item hash is named item_id:{item_id} and has two fields: item_name and quantity.

First, let's start by replacing the dictionary with a Redis client object that connects to a Redis server.

1. In the main.py file, replace the grocery_list: dict[int, ItemPayload] = {} in the beginning of the file with the lines below:

    ```python
    redis_client = redis.StrictRedis(host='0.0.0.0', port=6379, db=0, decode_responses=True)
    ```

    Pylance will display an error message because Redis hasn't been imported yet.

2. Put the cursor on "redis" in the editor, and click on the displayed light bulb (or kb(editor.action.quickFix)). Then select Add 'import redis'.

Light bulb displayed next to the Redis variable, with the option to add the import statement

    >Tip: You can set up Pylance to automatically add imports by looking for the Auto Import Completions setting in the Settings editor (kb(workbench.action.openSettings)) and enabling it.

    We now have a Redis client object that connects to a Redis server running on the local host (host="0.0.0.0") and listening on port 6379 (port=6379). The db parameter specifies the Redis database to use. Redis supports multiple databases, and in this code we're going to use database 0, which is the default database. We're also passing decode_responses=True for the responses to be decoded as strings (instead of bytes).

## Replace the database (cont. 1)

    Let's do some more replacements in the first route add_item. Instead of looking at all the keys from the dictionary to find the item name that has been provided, we can fetch that information directly from a Redis hash.

    We'll assume that the item_name_to_id hash already exists, mapping item names to their IDs (don't worry, we'll add this code shortly!). We can then get the ID of the item name we're receiving in the request by invoking the hget method from Redis, which will return the item ID if the requested name already exists in the hash, or None if it doesn't.

3. Delete the line with the content below:

    ```python
    items_ids = {item.item_name: item.item_id if item.item_id is not None else 0 for item in grocery_list.values()}
    ```

    And replace it with:

    ```python
      item_id = redis_client.hget("item_name_to_id", item_name)
     ```

    Notice that Pylance raises a problem with this change. This is because the hget method returns either str, or None (if the item doesn't exist). However, the lines below the code that we haven't replaced yet expect item_id to be of type int. Let's address this warning by renaming the item_id symbol.

4. Rename item_id to item_id_str.

5. If you have inlay hints enabled, Pylance should show a variable type hint next to item_id_str. You can optionally double-click to accept it:

Variable type hint displayed next to the item_id_str variable

6. If the item doesn't exist, then item_id_str is None. So now we can delete the line with the following content:

    ```python
    if item_name in items_ids.keys():
    ```

    And replace it with:

    ```python
    if item_id_str is not None:
    ```
