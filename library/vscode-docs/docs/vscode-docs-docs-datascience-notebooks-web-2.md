---
title: "Jupyter Notebooks on the web: Connect to a remote Jupyter server"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/notebooks-web.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Jupyter Notebooks on the web: Connect to a remote Jupyter server."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-notebooks-web.md
---

# Jupyter Notebooks on the web

> Source: https://code.visualstudio.com/docs/datascience/notebooks-web.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Jupyter Notebooks on the web: Connect to a remote Jupyter server.

## Connect to a remote Jupyter server

You can also connect to any remote Jupyter server by pasting the URL with the format:<br>http://<ip-address>:<port>/?token=<token>.

To do so, select the Jupyter: Specify Jupyter Server for Connections command and then paste the URL for your remote Jupyter server.

Enter Jupyter server

To enter your remote Jupyter server URL with older versions of VS Code and Jupyter extension:

1. Click Jupyter Server: on the Status bar.

Jupyter Server Status bar item

2. Select Existing.

Select Existing option from the Jupyter Server drop down

When you're starting your remote server, be sure to:

1. Allow all origins (for example --NotebookApp.allow_origin='*') to allow your servers to be accessed externally.
2. Set the notebook to listen on all IPs (--NotebookApp.ip='0.0.0.0').

### Limitations

Since VS Code for the Web runs entirely in your web browser, there are some limitations compared to the desktop and Codespaces experiences.

- No access the VS Code terminal (though you can run [magic commands](https://ipython.readthedocs.io/en/stable/interactive/magics.html) from your notebook cells)
- Limited debugging
- Partial Python IntelliSense support
- No [isort](https://marketplace.visualstudio.com/items?itemName=ms-python.isort) extension support

## Continue working on Codespaces

As with VS Code Desktop, you can easily continue your work from VS Code for the Web ([https://vscode.dev](https://vscode.dev) or [https://github.dev](https://github.dev)) on Codespaces. When you choose to Continue Working On in a new codespace, your uncommitted changes will travel with you. To do so:

1. Open the Command Palette (kb(workbench.action.showCommands)) and select Continue Working On....
2. Select Create New Codespace.

Continue working on

3. Follow the prompts to store your working changes in the cloud and to sign into Codespaces.
4. Select the instance type for your codespace (number of cores, RAM, and storage).

You can also manually commit your changes and create a codespace through the Remote Explorer:

1. Sign into Codespaces by opening the Command Palette (kb(workbench.action.showCommands)) and selecting Codespaces: Sign in.
2. Navigate to the Remote Explorer view from the Activity bar.

Remote explorer tab

From the Remote Explorer view, you can either connect to an existing codespace or create a new one. This will open up a new window for you to continue working on your project on Codespaces.

## Questions or feedback

You can add a [feature request](https://github.com/microsoft/vscode-jupyter/issues/new?assignees=&labels=feature-request&template=3_feature_request.md) or [report a problem](https://github.com/microsoft/vscode-jupyter/issues/new?assignees=&labels=bug&template=1_bug_report.md) by creating an issue in our repository, which is actively being monitored and managed by our engineering team.
