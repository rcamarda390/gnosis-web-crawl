---
title: "Python environments in VS Code: Create environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: Create environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-5.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: Create environments.

## Create environments

The extension provides two ways to create environments: Quick Create for speed, and Custom Create for control.

Quick Create

Select the + button in the Environment Managers view. The extension performs the following steps:

* Uses your default manager (venv by default, configurable via python-envs.defaultEnvManager)
* Picks the latest Python version available
* Names the environment .venv (or .venv-1, .venv-2 if one already exists)
* Installs dependencies from requirements.txt or pyproject.toml if found
* Selects the new environment for your workspace

This is the fastest way to get a working environment.

Screenshot showing the Quick Create flow with the plus button in the Environment Managers view header, a prompt to select projects, and a status bar notification indicating the environment is being created.

_Quick Create builds an environment with sensible defaults._

Custom Create

For more control, run Python: Create Environment from the Command Palette and walk through the prompts:

1. Choose manager: venv or conda
2. Select Python version: pick from discovered interpreters (venv) or available Python versions (conda)
3. Name your environment: enter a custom name or accept the default
4. Install dependencies: choose to install from requirements.txt, pyproject.toml, or environment.yml

Screenshot showing the Custom Create flow with the Select packages to install dialog, listing available packages with checkboxes and an install count indicator.

_Custom Create lets you configure each step._

Using uv for faster creation

If [uv](https://github.com/astral-sh/uv) is installed, the extension uses it automatically for venv creation and package installation, which is significantly faster than standard tools. Configure this with:

```json
{
  "python-envs.alwaysUseUv": true
}
```

When alwaysUseUv is enabled (the default), uv manages all virtual environments. Set it to false to only use uv for environments explicitly created by uv.

Supported managers

## Create environments (cont. 1)

| Manager | Quick Create | Custom Create |
|---------|--------------|---------------|
| venv    | ✅           | ✅            |
| conda   | ✅           | ✅            |
| pyenv   | —            | —             |
| poetry  | —            | —             |
| pipenv  | —            | —             |

> [!NOTE]
> Only venv and conda support creating environments from VS Code. Other managers (pyenv, poetry, pipenv) discover existing environments but don't create new ones through the extension. Use their respective CLI tools to create environments, and then the extension will discover them automatically.

## Delete environments

To delete an environment:

1. In the Environment Managers view, find the environment
2. Right-click and select Delete

Deleting an environment removes the environment folder from disk. Any projects that use this environment will require that you select a new one.

## Python projects

A Python project is any file or folder you want to associate with a specific environment. By default, your entire workspace uses one environment. Projects let you assign different environments to different folders. This is essential for mono-repos, microservices, or testing across Python versions.
