---
title: "Python settings reference: General Python settings (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference: General Python settings (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-3.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference: General Python settings (cont. 2).

## General Python settings (cont. 2)

| Setting (python.) | Default | Description |
| --- | --- | --- |
| terminal.focusAfterLaunch | false | Whether to switch the cursor focus to the terminal when launching a Python terminal. |
| terminal.launchArgs | [] | Launch arguments that are given to the Python interpreter when you run a file using commands such as Python: Run Python File in Terminal. In the launchArgs list, each item is a top-level command-line element that's separated by a space (quoted values that contain spaces are a single top-level element and are thus one item in the list). For example, for the arguments --a --b --c {"value1" : 1, "value2" : 2}, the list items should be ["--a", "--b", "--c", "{\"value1\" : 1, \"value2\" : 2}\""]. Note that VS Code ignores this setting when debugging because it instead uses arguments from your selected debugging configuration in launch.json. |
| terminal.useEnvFile | false | Controls whether environment variables from env files and python.envFile setting are injected into terminals. |
| venvFolders | [] | Paths to folders where virtual environments are created. Depending on the virtualization tool used, it can be the project itself: ${workspaceFolder}, or separate folders for all virtual environments located side by side: .\envs, ~/.virtualenvs, and so on. Note: This setting is automatically merged with python-envs.globalSearchPaths. Consider migrating to the new setting for additional features. |

## Python Environments extension settings

The Python Environments extension provides environment and package management within the VS Code UI. These settings control environment discovery, creation, and terminal activation.

For more information about environment management, see [Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).

## Environment management settings

| Setting (python-envs.) | Default | Description |
| --- | --- | --- |
| defaultEnvManager | "ms-python.python:venv" | The default environment manager for creating and managing environments. |
| defaultPackageManager | "ms-python.python:pip" | The default package manager for installing packages in environments. |
| pythonProjects | [] | The list of Python projects. Each item is an object with properties: path (string), envManager (string), packageManager (string). Use this to configure per-folder environments in multi-root workspaces. |
| workspaceSearchPaths | [".//.venv"] | Glob patterns to search for environments in this workspace. By default, searches for any folder named .venv anywhere in your workspace. Note: This setting must be configured at the workspace or folder level, not user level. |
| globalSearchPaths | [] | Absolute paths to search for Python environments across all workspaces. Use for shared environment folders like ~/envs. Note**: Legacy settings python.venvPath and python.venvFolders are automatically merged with this setting. |
| alwaysUseUv | true | When set to true, [uv](https://github.com/astral-sh/uv) will be used to manage all virtual environments if available. When set to false, uv will only manage virtual environments explicitly created by uv. |

## Terminal settings

| Setting (python-envs.terminal.) | Default | Description |
| --- | --- | --- |
| autoActivationType | "command" | Specifies how the extension activates an environment in a terminal. Available values: command (activation by executing a command in terminal), shellStartup (activation using shell integration or by modifying terminal shell startup script, supported for zsh, fish, pwsh, bash, cmd), off (no automatic activation). Note: This setting takes precedence over python.terminal.activateEnvironment. |
| showActivateButton | false | (Experimental) Whether to show the 'Activate' button in the terminal menu. |
