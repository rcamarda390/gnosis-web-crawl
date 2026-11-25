---
title: "Python environments in VS Code: When settings are written"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: When settings are written."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-8.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: When settings are written.

## When settings are written

The extension only writes to settings when you make an explicit change:

| Action | Writes to settings? |
|--------|---------------------|
| Open workspace (first time) | ❌ No |
| Extension auto-selects an environment | ❌ No |
| You manually select an environment | ✅ Yes, updates pythonProjects |
| You create a new environment | ✅ Yes, may update pythonProjects |
| You change settings in UI | ✅ Yes |

This ensures that opening a workspace does not add auto-generated entries to your settings.json.

## Python Environments settings

| Setting | Default | Description |
|---------|---------|-------------|
| python-envs.defaultEnvManager | ms-python.python:venv | Default environment manager for creating environments. Options: ms-python.python:venv, ms-python.python:conda |
| python-envs.defaultPackageManager | ms-python.python:pip | Default package manager. Usually determined by the environment manager. |
| python-envs.pythonProjects | [] | Array of project configurations. Managed via UI, rarely edited manually. |
| python-envs.workspaceSearchPaths | ["./**/.venv"] | Glob patterns to search for environments in your workspace. Must be set at workspace level. |
| python-envs.globalSearchPaths | [] | Absolute paths to search for environments globally (for example, ~/envs). |
| python-envs.alwaysUseUv | true | Use uv for venv creation and package installation when available. |

## Terminal settings

When you open a terminal in VS Code, the extension automatically activates your selected Python environment so that python, pip, and related commands use the correct interpreter.

| Setting | Default | Description |
|---------|---------|-------------|
| python-envs.terminal.autoActivationType | command | Determines how environments are activated in terminals. See below. |
| python-envs.terminal.showActivateButton | false | (Experimental) Show activate/deactivate button in terminal. |
| python.terminal.useEnvFile | false | When true, injects variables from .env files into terminals. |
| python.envFile | ${workspaceFolder}/.env | Path to the .env file to use when useEnvFile is enabled. |

Terminal activation types:

| Value | Behavior | Best for |
|-------|----------|----------|
| shellStartup | Activates via shell startup scripts. The environment is active immediately when the terminal opens | Copilot terminal commands, cleaner experience |
| command | Runs the activation command visibly in the terminal after it opens | Compatibility with all shells |
| off | No automatic activation | Manual control |

> [!TIP]
> Use shellStartup if you use Copilot to run terminal commands. It ensures that the environment is active before the first command executes. This will become the default in a future release.

> [!NOTE]
> After changing autoActivationType, restart your terminals for the change to take effect. To undo shellStartup changes, run Python Envs: Revert Shell Startup Script Changes.

Opening a terminal for a specific environment:

You can open a new terminal with any environment activated:

1. In the Environment Managers view, find the environment
2. Right-click and select Open in Terminal

Screenshot showing the Environment Managers tree view with a venv environment selected and the Create Python Terminal tooltip visible on the terminal icon button.

_Open a terminal with any environment activated._

## Terminal settings (cont. 1)

For detailed troubleshooting and how activation works under the hood, see [Terminal Auto-Activation Explained](https://github.com/microsoft/vscode-python-environments/wiki/Terminal-Auto%E2%80%90Activation-Explained).

## .env file support

To inject environment variables from a .env file into your terminals:

1. Create a .env file in your workspace root or specify a custom path with python.envFile
2. Set python.terminal.useEnvFile to true

```
# .env
API_KEY=your-secret-key
DATABASE_URL=postgres://localhost/mydb
```

Variables are injected when terminals are created. This is useful for development credentials that shouldn't be committed to source control.
