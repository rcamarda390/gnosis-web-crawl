---
title: "FastAPI Tutorial in Visual Studio Code: Replace the database (cont. 5)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Replace the database (cont. 5)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-11.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Replace the database (cont. 5).

## Replace the database (cont. 5)

13. Re-run the debugger to test this application by interacting with the /docs route. You can stop the debugger once you're done.

Congrats! You now have a working FastAPI application with routes to add, list, and delete items from a grocery list, and the data is persisted in a Redis database.

## Optional: Set up database deletion

With the data now persisted by Redis, you might want to create a script to erase all testing data. To do so, create a new file called flushdb.py with the following content:

```python
import redis

redis_client = redis.StrictRedis(host='0.0.0.0', port=6379, db=0, decode_responses=True)
redis_client.flushdb()

```

Then when you want to reset the database, you can open the flushdb.py file in VS Code and select the Run button on the top-right corner of the editor, or run the Python: Run Python File in Terminal command from the Command Palette.

Note that this should be done with caution because it will delete all the keys in the current database, which could lead to data loss if done in production.

## Optional: Create a GPT Action

With GitHub Codespaces, you can host your application for testing purposes when using [GPT Actions](https://platform.openai.com/docs/actions/introduction). GPT Actions are tools that enable [ChatGPT](https://chatgpt.com/) to interact with existing APIs to enhance ChatGPT's abilities, allowing it to perform a wide range of actions. You can follow along the live stream recording below to create your own grocery list plugin for ChatGPT:

Watch Build a GPT Action with VS Code and Codespaces on YouTube (opens in new tab).

>Note: All personal GitHub.com accounts have a monthly quota of free use of GitHub Codespaces included in the Free or Pro plan. For more information, go to [About billing for GitHub Codespaces](https://docs.github.com/billing/managing-billing-for-github-codespaces/about-billing-for-github-codespaces).

## Next Steps

Thank you for following along this tutorial! We hope you learned something new about FastAPI and how to use it with VS Code.

The completed code project from this tutorial can be found on GitHub: [python-sample-vscode-fastapi-tutorial](https://github.com/microsoft/python-sample-vscode-fastapi-tutorial).

Learn more about FastAPI at the [official documentation](https://fastapi.tiangolo.com/).

To try the app on a production website, check out the tutorial [Deploy Python apps to Azure App Service using Docker Containers](https://learn.microsoft.com/azure/developer/python/tutorial-deploy-containers-01).

You can also review these other VS Code Python articles:

* [Editing Python code](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md)
* [Managing Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md)
* [Debugging Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md)
* [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md)
