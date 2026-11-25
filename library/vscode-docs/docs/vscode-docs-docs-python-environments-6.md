---
title: "Python environments in VS Code: Create a project from a template"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: Create a project from a template."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-7.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: Create a project from a template.

## Create a project from a template

To scaffold a new project with the right structure, run Python Envs: Create New Project from Template from the Command Palette. Choose between:

* Package: creates a folder with pyproject.toml, package directory, and tests
* Script: creates a single .py file with inline dependency metadata (PEP 723)

See the full [Python Projects guide](https://github.com/microsoft/vscode-python-environments/wiki/Python-Projects-Explained) for details on template structure.

## Learn more

For detailed guidance on templates, multi-root workspaces, common scenarios, and troubleshooting, see the full [Python Projects guide](https://github.com/microsoft/vscode-python-environments/wiki/Python-Projects-Explained).

## Package management

Install and uninstall Python packages directly from VS Code without opening a terminal.

### Install packages

1. In the Environment Managers view, find an environment
2. Right-click and select Manage Packages
3. Search for packages and select the ones you want to install

Or run Python Envs: Manage Packages from the Command Palette.

Screenshot showing the Manage Packages dialog with a search box at the top and a scrollable list of packages with checkboxes, indicating installed packages and the total number selected for installation.

_Search and install packages directly from VS Code._

Installing from a requirements file: You can also install packages from requirements.txt, pyproject.toml, or environment.yml. When prompted, select the file, and the extension installs all listed dependencies.

### Uninstall packages

1. Expand an environment in the Environment Managers view to see installed packages
2. Right-click a package and select Uninstall Package

### Package managers by environment

The extension automatically uses the appropriate package manager based on your environment:

| Environment | Package Manager |
|-------------|-----------------|
| venv        | pip             |
| conda       | conda           |
| pyenv       | pip             |
| poetry      | pip             |
| pipenv      | pip             |
| system      | pip             |

To override the default, set python-envs.defaultPackageManager.

### Faster installation with uv

If [uv](https://github.com/astral-sh/uv) is installed and python-envs.alwaysUseUv is enabled (the default), package installation in venv environments uses uv pip instead of regular pip, which is significantly faster for large dependency trees.

## Settings and configuration

This section covers all extension settings, how interpreter selection works, and legacy settings migration.

## Interpreter selection priority

When you open a workspace, the extension determines which environment to use by checking these sources in order:

| Priority | Source | When it applies |
|----------|--------|-----------------|
| 1 | pythonProjects[] | If you've configured a project for this path |
| 2 | defaultEnvManager | Only if you've explicitly set this (not the default value) |
| 3 | python.defaultInterpreterPath | Legacy setting, if configured |
| 4 | Auto-discovery | Finds workspace-local .venv, then global interpreters |

Key principle: User-configured settings always win over defaults. If you haven't explicitly set defaultEnvManager (it has the built-in default), the extension skips it and checks the next priority.

Caching: The extension caches resolved environments for performance, but your explicit settings always take precedence over cached values. You never need to worry about stale cache overriding your choices.

For more details on interpreter selection behavior, see the [Interpreter Selection Quick Reference](https://github.com/microsoft/vscode-python-environments/wiki/Python-Interpreter-Selection:-Quick-Reference).
