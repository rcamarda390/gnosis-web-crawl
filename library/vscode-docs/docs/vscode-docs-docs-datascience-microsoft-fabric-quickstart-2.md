---
title: "Data science in Microsoft Fabric using Visual Studio Code: Getting started"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/microsoft-fabric-quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Data science in Microsoft Fabric using Visual Studio Code: Getting started."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-microsoft-fabric-quickstart.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-microsoft-fabric-quickstart-3.md
---

# Data science in Microsoft Fabric using Visual Studio Code

> Source: https://code.visualstudio.com/docs/datascience/microsoft-fabric-quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Data science in Microsoft Fabric using Visual Studio Code: Getting started.

## Getting started

Once you have the extensions installed and signed in, you can start working with Fabric workspaces and items. In the Command Palette (kb(workbench.action.showCommands)), type Fabric to list the commands that are specific to Microsoft Fabric.

Diagram that shows all microsoft Fabric commands

## Fabric Workspace and items explorer

The Fabric extensions provide a seamless way to work with both remote and local Fabric items.

* In the Fabric extension, the Fabric Workspaces section lists all items from your remote workspace, organized by type (Lakehouses, Notebooks, Pipelines, and more).
* In the Fabric extension, the Local folder section shows a Fabric item(s) folder opened in VS Code. It reflects the structure of your fabric item definition for each type that is opened in VS Code. This enables you to develop locally and publish your changes to current or new workspace.

Screenshot that shows how to view your workspaces and items?

## Use user data functions for data science

1. In the Command Palette (kb(workbench.action.showCommands)), type Fabric: Create Item.
1. Select your workspace and select User data function. Provide a name and select Python language.
1. You are notified to set up the Python virtual environment and continue to set this up locally.
1. Install the libraries using pip install or select the user data function item in the Fabric extension to add libraries. Update the requirements.txt file to specify the dependencies:

    ```txt
    fabric-user-data-functions ~= 1.0
    pandas == 2.3.1
    numpy == 2.3.2
    requests == 2.32.5
    scikit-learn=1.2.0
    joblib=1.2.0
    ```

1. Open functions_app.py. Here's an example of developing a User Data Function for data science using scikit-learn:
