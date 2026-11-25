---
title: "Python environments in VS Code: Configure search paths"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: Configure search paths."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-3.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: Configure search paths.

## Configure search paths

By default, the extension searches your entire workspace for virtual environments using the glob pattern ./**/.venv. This finds any folder named .venv anywhere in your workspace.

To discover environments in custom locations, update the python-envs.workspaceSearchPaths setting:

> [!NOTE]
> This setting must be configured at the workspace or folder level, not user level.

```json
{
  "python-envs.workspaceSearchPaths": [
    "./**/.venv",
    "./envs/**",
    "./my-custom-env"
  ]
}
```

Tips:

* Use  for recursive searches (for example, .//env finds any folder named env` at any depth)
* Relative paths resolve from your workspace folder root

To quickly open search path settings:

1. Open the Command Palette
2. Run Python Environments: Configure Search Settings

Screenshot showing the VS Code Settings editor filtered to the Python Environments extension, displaying the python-envs Workspace Search Paths setting with a glob pattern entry.

_Add custom glob patterns to search additional locations._

Global search paths: For environments outside your workspace (like a shared ~/envs folder), use python-envs.globalSearchPaths:

```json
{
  "python-envs.globalSearchPaths": [
    "/Users/yourname/envs",
    "/opt/shared-envs"
  ]
}
```

This setting requires absolute paths and is configured at the user (global) level.

Legacy settings: If you previously used python.venvPath or python.venvFolders, these are automatically merged with the new search paths. Consider migrating to python-envs.globalSearchPaths for future compatibility.

## Select an environment

To use a discovered environment:

* Status Bar: select the Python version shown at the bottom of the window
* Command Palette: run Python: Select Interpreter and choose from the list

The selected environment is used for running code, debugging, and language features like IntelliSense.

> [!TIP]
> By default, the debugger uses your selected environment. To use a different interpreter for debugging, set the python property in your launch.json debug configuration.

Screenshot showing the Select Interpreter quick pick with the currently selected interpreter at the top, and a list of discovered environments labeled by type such as Conda, Global, and Workspace.

_Select the Python version in the Status Bar to switch environments._
How the extension auto-selects: When you open a workspace without explicitly selecting an environment, the extension chooses one automatically in the following order:

1. Workspace-local virtual environments (.venv, venv)
2. Global/system interpreters

To override this priority order, set python-envs.defaultEnvManager to prefer a specific manager (for example, ms-python.python:conda), or configure Python Projects for per-folder control. The legacy setting is still supported as well.
