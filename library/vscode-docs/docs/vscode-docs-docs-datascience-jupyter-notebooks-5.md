---
title: "Jupyter Notebooks in VS Code: Debug Cell"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Jupyter Notebooks in VS Code: Debug Cell."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks-4.md
---

# Jupyter Notebooks in VS Code

> Source: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jupyter Notebooks in VS Code: Debug Cell.

## Debug Cell

If you want to use the full set of debugging features supported in VS Code, such as breakpoints and the ability to step in to other cells and modules, you can use the full VS Code debugger.

1. Start by setting any breakpoints you need by clicking in the left margin of a notebook cell.
2. Then select the Debug Cell button in the menu next to the Run button. This will run the cell in a debug session, and will pause on your breakpoints in any code that runs, even if it is in a different cell or a .py file.
3. You can use the Debug view, Debug Console, and all the buttons in the Debug Toolbar as you normally would in VS Code.

Note that debugging cells in a jupyter notebook does not use any of the debug configurations in launch.json.  It can be customized instead via settings such as jupyter.debugJustMyCode.

Debug cell button

## Search through notebook

You can search through a notebook (or parts of it by filtering the search options) by using the keyboard shortcut kbstyle(Ctrl/Cmd + F). Click the Filter option (funnel icon) to search across:

- Markdown cell input (Markdown Source)
- Markdown cell output (Rendered Markdown)
- Code cell input (Code Cell Source)
- Code cell output (Cell Output)

Notebook searches are filtered cell inputs only by default.

Search options

## Connect to a remote Jupyter server

You can offload intensive computation in a Jupyter Notebook to other computers by connecting to a remote Jupyter server. Once connected, code cells run on the remote server rather than the local computer.

To connect to a remote Jupyter server:

1. Open the Kernel Picker button on the top right-hand side of the notebook (or run the Notebook: Select Notebook Kernel command from the Command Palette).

Notebook kernel picker

2. Select the Existing Jupyter Server option to connect to an existing Jupyter server.

Select existing Jupyter server

3. To connect to an existing server for the first time, select Enter the URL of the running Jupyter server.

Choose to connect to an existing server

4. When prompted to Enter the URL of the running Jupyter server, provide the server's URI (hostname) with the authentication token included with a ?token= URL parameter. (If you start the server in the VS Code terminal with an authentication token enabled, the URL with the token typically appears in the terminal output from where you can copy it.) Alternatively, you can specify a username and password after providing the URI.

Prompt to supply a Jupyter server URI

> Note: For added security, Microsoft recommends configuring your Jupyter server with security precautions such as SSL and token support. This helps ensure that requests sent to the Jupyter server are authenticated and connections to the remote server are encrypted. For guidance about securing a notebook server, refer to the [Jupyter documentation](https://jupyter-server.readthedocs.io/en/latest/operators/public-server.html).

## Data Science profile template

[Profiles](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) let you quickly switch your extensions, settings, and UI layout depending on your current project or task. To help you get started with Jupyter Notebooks, you can use the [Data Science profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md), which is a curated profile with useful extensions, settings, and snippets. You can use a profile template as is or use it as a starting point to customize further for you own workflows.

You select a profile template through the Profiles > Create Profile... dropdown:

Create Profile dropdown with profile templates

Once you select a profile template, you can review the settings and extensions, and remove individual items if you don't want to include them in your new profile. After creating the new profile based on the template, changes made to settings, extensions, or UI are persisted in your profile.
