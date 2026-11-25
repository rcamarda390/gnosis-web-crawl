---
title: "Python Interactive window: Connect to a remote Jupyter server"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/jupyter-support-py.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python Interactive window: Connect to a remote Jupyter server."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py-4.md
---

# Python Interactive window

> Source: https://code.visualstudio.com/docs/python/jupyter-support-py.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python Interactive window: Connect to a remote Jupyter server.

## Connect to a remote Jupyter server

You can offload intensive computation in a Jupyter notebook to other computers by connecting to a remote Jupyter server. Once connected, code cells run on the remote server rather than the local computer.

To connect to a remote Jupyter server:

1. Run the Jupyter: Specify local or remote Jupyter server for connections command from the Command Palette (kb(workbench.action.showCommands)).
2. Select how you would like to connect to a Jupyter server.
Prompt to supply a Jupyter server URI
3. If working remotely, provide the server's URI (hostname) with the authentication token included with a ?token= URL parameter when prompted. (If you start the server in the VS Code terminal with an authentication token enabled, the URL with the token typically appears in the terminal output from where you can copy it.) Alternatively, you can specify a username and password after providing the URI.

Prompt to supply a Jupyter server URI

4. The Python Interactive window indicates where code is run by displaying the URI (which is blurred out in the image below):

The Python Interactive window showing that code is running on a remote Jupyter server

> Note: For added security, Microsoft recommends configuring your Jupyter server with security precautions such as SSL and token support. This helps ensure that requests sent to the Jupyter server are authenticated and connections to the remote server are encrypted. For guidance about securing a notebook server, see the [Jupyter docs](https://jupyter-server.readthedocs.io/en/latest/operators/public-server.html).

## Convert Jupyter notebooks to Python code file

When you've activated an environment with Jupyter installed, you can open a Jupyter notebook file (.ipynb) in VS Code and then convert it to Python code. Once you've converted the file, you can run the code as you would with any other Python file and also use the VS Code debugger. Opening and debugging notebooks in VS Code is a convenient way to find and resolve code bugs, which is difficult to do directly in a Jupyter notebook.

When you open a notebook file, Visual Studio Code will open it in the Notebook Editor automatically. Use the convert icon on the toolbar to convert the Notebook (.ipynb) file to a Python file (.py).

Icon to convert a Jupyter notebook file

Select the convert icon followed by "Python Script", wait a few seconds, and then VS Code opens the converted notebook in an untitled file. The notebook's cells are delimited in the Python file with # %% comments; Markdown cells are converted wholly to comments preceded with # %% [markdown], and render as HTML in the interactive window alongside code and output such as graphs:

Jupyter notebook running in VS Code and the Python Interactive window

> Note: The first time you run code cells in a Python file, the Python extension starts a Jupyter server. It may take some time for the server to start up and for the Python Interactive window to appear with the results of the code.
