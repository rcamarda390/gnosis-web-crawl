---
title: "Python environments in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-2.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code.

The Python Environments extension brings environment and package management into Visual Studio Code's UI. The extension provides a unified interface for creating environments, installing packages, and switching interpreters, regardless whether you're using venv, uv, conda, pyenv, poetry, or pipenv.

Core features:

* Creating, deleting, and switching between environments
* Installing and managing packages
* Activated Python in terminals
* Assigning environments to specific files or folders (called "Python projects")

The extension works alongside the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) and requires no setup to get started.

## Quick start

Most users don't need to configure anything. The extension automatically discovers your Python environments and uses them when running code.

If you have a basic setup, such as one environment for your whole workspace:

1. Open a Python file
2. Check the Status Bar to see which environment is active
3. To switch environments, select the environment control in the Status Bar

Need to create an environment? Open the Python sidebar, expand Environment Managers, and select the + button. The extension walks you through the different steps.

## Environment discovery

The following environment managers are discovered automatically:

| Manager       | Search locations                                                                     |
| ------------- | ------------------------------------------------------------------------------------ |
| venv          | Workspace folders (configurable via workspaceSearchPaths)                          |
| System Python | PATH, /usr/bin, /usr/local/bin, Windows Registry, python.org installs            |
| Conda         | Runs conda info --envs to find configured environment directories                  |
| Pyenv         | $PYENV_ROOT/versions or ~/.pyenv/versions                                        |
| Poetry        | Project .venv folders and ~/.cache/pypoetry/virtualenvs                          |
| Pipenv        | ~/.local/share/virtualenvs (Linux/macOS) or %USERPROFILE%\.virtualenvs (Windows) |

Discovery runs automatically when the extension activates. The extension uses the Python Environment Tool (PET) Rust binary that scans your system for Python environments. PET finds environment managers by checking your PATH (for example, by looking for conda, pyenv, and poetry executables) and known installation locations, and then searches for environments managed by each of these environment managers.

To manually trigger a refresh:

1. Open the Command Palette (Cmd+Shift+P or Ctrl+Shift+P)
2. Run Python Environments: Refresh All Environment Managers

You can also click the refresh icon in the Environment Managers view header.

Screenshot showing the Environment Managers panel in the Python sidebar with the refresh button highlighted in the view header.

_Select the refresh icon to rescan for environments._

## View discovered environments

Discovered environments appear in two places:

* Environment Managers view: in the Python sidebar, environments are grouped by manager type (for example, venv, Conda, and more)
* Environment selection: when selecting an interpreter for a project, all discovered environments appear in a unified list

Screenshot showing the Environment Managers tree view with Global, venv, and Conda sections expanded, displaying discovered Python environments grouped by manager type.

_The Environment Managers view groups environments by type._

> [!TIP]
> Don't have an environment yet? See the Python Projects section for information on how to create one with the extension.
