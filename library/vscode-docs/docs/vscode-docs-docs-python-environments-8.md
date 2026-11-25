---
title: "Python environments in VS Code: Legacy settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: Legacy settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-7.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: Legacy settings.

## Legacy settings

These settings from the Python extension are still supported but have newer equivalents:

| Legacy setting | New equivalent | Notes |
|----------------|----------------|-------|
| python.venvPath | python-envs.globalSearchPaths | Automatically merged. Consider migrating. |
| python.venvFolders | python-envs.globalSearchPaths | Automatically merged. Consider migrating. |
| python.terminal.activateEnvironment | python-envs.terminal.autoActivationType | Set to off to disable. New setting takes precedence. |
| python.defaultInterpreterPath | — | Still supported. Used as fallback in priority chain. |
| python.condaPath | — | Still supported. Specifies custom conda executable location. |

## Settings scope reference

Settings behave differently depending on where they're configured:

| Setting | User | Workspace | Folder |
|---------|------|-----------|--------|
| defaultEnvManager | ✅ | ✅ | ❌ |
| defaultPackageManager | ✅ | ✅ | ❌ |
| pythonProjects | ❌ | ✅ | ✅ |
| workspaceSearchPaths | ❌ | ✅ | ✅ |
| globalSearchPaths | ✅ | ❌ | ❌ |
| alwaysUseUv | ✅ | ❌ | ❌ |
| terminal.autoActivationType | ✅ | ❌ | ❌ |

Key insight: workspaceSearchPaths must be set at workspace or folder level (not user level) because it's relative to workspace folders.

## Extensibility

The Python Environments extension is designed to be extensible. Any environment or package manager can build an extension that plugs into the Python sidebar, appearing alongside the built-in managers. This means the ecosystem can grow to support new tools without waiting for updates to this extension.

Community members are building extensions for additional environment managers like the [Pixi Extension](https://marketplace.visualstudio.com/items?itemName=renan-r-santos.pixi-code).

## Known limitations

### Pylance and multi-project workspaces

Pylance does not support multiple Python projects with different interpreters in the same workspace. Even if you configure separate environments for different folders using Python Projects, Pylance uses a single interpreter for the entire workspace—typically the one associated with the workspace root. To use different interpreters for different folders, add them as workspace folders in a [multi-root workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) (File > Add Folder to Workspace), since Pylance runs independently per workspace folder.

### Jupyter notebooks

Jupyter notebooks do not use the Python Environments API for environment discovery. Instead, they rely on the older Python extension API. This means notebook kernel selection may show a different set of environments than the Environment Managers view.

## Next steps

* [Python tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md) - Get started with Python in VS Code.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) - Learn to debug your Python code.
* [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) - Configure and run tests for your Python projects.
* [Settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md) - Explore all Python extension settings.
