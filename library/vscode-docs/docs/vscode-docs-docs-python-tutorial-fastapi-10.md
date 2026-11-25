---
title: "FastAPI Tutorial in Visual Studio Code: Replace the database (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Replace the database (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-11.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Replace the database (cont. 2).

## Replace the database (cont. 2)

    Now that we have the item ID as a string, we need to convert it to an int and update the quantity for the item. Currently, our Redis hash only maps item names to their IDs. To also map item IDs to their names and quantities, we will create a separate Redis hash for each item, using "item_id:{item_id}" as our hash name to make retrieval by ID easier. We'll also add  item_name and quantity fields for each of these hashes.

7. Delete the code within the if block:

    ```python
    item_id: int = items_ids[item_name]
    grocery_list[item_id].quantity += quantity
    ```

    And add the following, to convert the item_id to an int, and then to increment the quantity of the item by calling the hincrby method from Redis. This method increments the value of the "quantity" field by the given amount in the request (quantity):

    ```python
    item_id = int(item_id_str)
    redis_client.hincrby(f"item_id:{item_id}", "quantity", quantity)
    ```

    We now only need to replace the code for when the item does not exist, when item_id_str is None. In this case, we generate a new item_id, create a new Redis hash for the item, and then add the provided item name and quantity.

    To generate a new item_id, let's use the incr method from Redis, passing a new hash called "item_ids". This hash is used to store the last generated ID, so we can increment it each time we create a new item, ensuring that they all have a unique ID.

8. Delete the line with the following content:

    ```python
    item_id: int = max(grocery_list.keys()) + 1 if grocery_list else 0
    ```

    And add the following:

    ```python
    item_id: int = redis_client.incr("item_ids")
    ```

    When this incr call is run for the first time with the item_ids key, Redis creates the key and maps it to the value 1.  Then, each subsequent time it's run, it increments the stored value by 1.

## Replace the database (cont. 3)

    Now we will add the item to the Redis hash, using the hset method and by providing a mapping for the fields (item_id, item_name, and quantity), and the values (the item's newly created ID, and its provided name and quantity).

9. Delete the line with the following content:

    ```python
    grocery_list[item_id] = ItemPayload(
            item_id=item_id, item_name=item_name, quantity=quantity
        )
    ```

    And replace it with the following:

    ```python
    redis_client.hset(
                f"item_id:{item_id}",
                mapping={
                    "item_id": item_id,
                    "item_name": item_name,
                    "quantity": quantity,
                })
    ```

    Now we only need to map the newly created ID to the item name by setting the hash we referenced in the beginning, item_name_to_id.

10. Add this line to the end of the route, inside the else block:

    ```python
    redis_client.hset("item_name_to_id", item_name, item_id)
    ```

11. Delete the line with the following content:

    ```python
    return {"item": grocery_list[item_id]}
    ```

    And replace it with:

    ```python
    return {"item": ItemPayload(item_id=item_id, item_name=item_name, quantity=quantity)}
    ```

12. If you would like, you can try to do a similar replacement for the other routes. Otherwise, you can just replace the entire content of the file with the lines below:
