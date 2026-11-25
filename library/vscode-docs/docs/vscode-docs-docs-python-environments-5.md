---
title: "Python environments in VS Code: Why use projects?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: Why use projects?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-6.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: Why use projects?.

## Why use projects?

| Scenario | Without projects | With projects |
|----------|------------------|---------------|
| Mono-repo with backend + ML service | Both share one interpreter | Each gets its own environment |
| Testing Python 3.10 vs 3.12 | Manually switch interpreters | Assign different versions to different folders |
| Shared workspace with teammates | Everyone configures manually | Settings sync via .vscode/settings.json |

If you only have one environment for your whole workspace, you don't need to set up projects explicitly. Select an interpreter and you're done.

```text
Workspace
├── Python Project: backend/
│     └── Environment: .venv (Python 3.12)
│            └── Manager: venv
│
├── Python Project: frontend-utils/
│     └── Environment: .venv (Python 3.10)
│            └── Manager: venv
│
└── Python Project: ml-pipeline/
       └── Environment: ml-env (Python 3.11)
              └── Manager: conda
```

What uses project assignments?

* Running and debugging: uses the project's environment
* Terminals: activated with the project's environment
* Test Explorer: each project gets its own test tree with its own interpreter (see [Multi-Project Testing](https://github.com/microsoft/vscode-python/wiki/Multi%E2%80%90Project-Testing-in-VS-Code))

> [!NOTE]
> Pylance and Jupyter currently use a single interpreter per workspace, not per-project environments. See Known Limitations.

## Add a project

To treat a folder or file as a separate project:

1. Right-click it in the Explorer
2. Select Add as Python Project

Alternatively, select + in the Python Projects view and choose either of these options:
* Add Existing: select files/folders manually
* Auto Find: discover folders with pyproject.toml or setup.py

> [!TIP]
> When you add a project, its folder is automatically added to the environment search path. Environments inside project folders (for example, my-project/.venv) are discovered automatically without the need to update workspaceSearchPaths.

Screenshot showing the Python Projects panel with the Add Python Project dropdown menu displaying Add Existing and Auto Find options.

_Add existing folders or auto-discover projects._

## Assign an environment

Once a folder is a project, assign its environment:

1. In the Python Projects view, click the environment shown under your project (or "No environment")
2. Select from discovered environments

The selected environment is used whenever you run or debug files in that project.

Screenshot showing the Python Projects view with two projects listed, each assigned a Python environment, and the Environment Managers section below with available interpreters and installed packages.

_Click the environment to change it._

## How settings are stored

When you assign an environment to a project, the extension writes to your workspace settings (.vscode/settings.json):

```json
{
  "python-envs.pythonProjects": [
    {
      "path": "backend",
      "envManager": "ms-python.python:venv"
    },
    {
      "path": "ml-service",
      "envManager": "ms-python.python:conda"
    }
  ]
}
```

Notice that settings store the environment manager, not hardcoded interpreter paths. The extension remembers which specific environment you selected separately, and resolves it at runtime. This design makes settings shareable:

* No machine-specific paths: teammates don't need /Users/yourname/.venv
* Portable across systems: works on macOS, Windows, and Linux
* Survives environment recreation: if you delete and recreate .venv, it still works

Sharing with teammates:
1. Commit .vscode/settings.json to your repo
2. Teammates clone and open the workspace
3. They create their own environments (Quick Create works great here)
4. The extension automatically uses each project's configured manager

> [!NOTE]
> The environment *folders* (like .venv) still need to be created on each machine. Only the configuration is shared, not the environment itself.

## Remove a project

Right-click a project in the Python Projects view and select Remove Python Project. This removes the mapping. It does not delete any files.
