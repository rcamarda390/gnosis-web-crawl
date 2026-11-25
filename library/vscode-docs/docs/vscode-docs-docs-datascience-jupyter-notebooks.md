---
title: "Jupyter Notebooks in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Jupyter Notebooks in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks-2.md
---

# Jupyter Notebooks in VS Code

> Source: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jupyter Notebooks in VS Code.

[Jupyter](https://jupyter-notebook.readthedocs.io/en/latest/) (formerly IPython Notebook) is an open-source project that lets you easily combine Markdown text and executable Python source code on one canvas called a notebook. Visual Studio Code supports working with Jupyter Notebooks natively (through the [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter)), and through [Python code files](by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py.md). This topic covers the native support available for Jupyter Notebooks and demonstrates how to:

- Create, open, and save Jupyter Notebooks
- Work with Jupyter code cells
- View, inspect, and filter variables using the Variable Explorer and Data Viewer
- Connect to a remote Jupyter server
- Debug a Jupyter Notebook

Watch Get started with Jupyter Notebooks in VS Code on YouTube (opens in new tab).

## Setting up your environment

To run Python code locally in a Jupyter Notebook, use a Python environment with [IPyKernel](https://ipython.readthedocs.io/en/stable/install/kernel_install.html) installed. In VS Code, select the environment with the kernel picker in the upper right of the notebook. For details, see [Manage Jupyter Kernels](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-kernel-management.md).

Once the appropriate environment is activated, you can create and open a Jupyter Notebook, connect to a remote Jupyter server for running code cells, and export a Jupyter Notebook as a Python file.

### Environment variables

Environment variables are loaded from a .env file. See [.env file support in the Python environments documentation](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).

## Workspace Trust

When getting started with Jupyter Notebooks, you'll want to make sure that you are working in a trusted workspace. Harmful code can be embedded in notebooks and the [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) feature allows you to indicate which folders and their contents should allow or restrict automatic code execution.

If you attempt to open a notebook when VS Code is in an untrusted workspace running [Restricted Mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md), you will not be able to execute cells and rich outputs will be hidden.

## Create or open a Jupyter Notebook

You can create a Jupyter Notebook by running the Create: New Jupyter Notebook command from the Command Palette (kb(workbench.action.showCommands)) or by creating a new .ipynb file in your workspace.

Blank Jupyter Notebook

Next, select a kernel using the kernel picker in the top right.

Kernel Picker

After selecting a kernel, the language picker located in the bottom right of each code cell will automatically update to the language supported by the kernel.

Language Picker

If you have an existing Jupyter Notebook, you can open it by right-clicking on the file and opening with VS Code, or through the VS Code File Explorer.
