---
title: "Python settings reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/settings-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python settings reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference-2.md
---

# Python settings reference

> Source: https://code.visualstudio.com/docs/python/settings-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python settings reference.

The Python Extension for Visual Studio Code is highly configurable. This page describes the key settings you can work with.

For general information about working with settings in VS Code, refer to [User and workspace settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md), as well as the [Variables reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) for information about predefined variable support.

## General Python settings

| Setting (python.) | Default | Description |
| --- | --- | --- |
| condaPath | "conda" | Path to the conda executable. |
| defaultInterpreterPath | "python" | Path to the default Python interpreter to be used by the Python extension on the first time it loads for a workspace, or the path to a folder containing the Python interpreter. Can use variables like ${workspaceFolder} and ${workspaceFolder}/.venv. Using a path to a folder allows anyone working with a project to create an environment in the .venv folder as appropriate to their operating system, rather than having to specify an exact platform-dependent path. The settings.json file can then be included in a source code repository. Note: Changes to this setting made after an interpreter has been selected for a workspace will not be applied or considered by the Python extension. The Python extension doesn't automatically add or change this setting. |
| envFile | "${workspaceFolder}/.env" | Absolute path to a file containing environment variable definitions. See [.env file support](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md). |
| experiments.enabled | true |  Enables [A/B experiments in the Python extension](https://aka.ms/AAjvt9q). If enabled, you may be provided with proposed enhancements and/or features. |
| globalModuleInstallation | false | Specifies whether to install packages for the current user only using the --user command-line argument (the default), or to install for all users in the global environment (when set to true). Ignored when using a virtual environment. For more information on the --user argument, see [pip - User Installs](https://pip.pypa.io/en/stable/user_guide/#user-installs). |

## General Python settings (cont. 1)

| Setting (python.) | Default | Description |
| --- | --- | --- |
| interpreter.infoVisibility | "onPythonRelated" | Controls when to display the selected interpreter information on the status bar. By default, it only shows when there are Python related files open in the editor. You can set it to "always" if you'd like it to always show on the status bar, or "never" to hide it entirely. |
| pipenvPath | "pipenv" | Path to the pipenv executable to use for activation. |
| poetryPath | "poetry" | Specifies the location of the [Poetry dependency manager](https://poetry.eustace.io/) executable, if installed. The default value "poetry" assumes the executable is in the current path. The Python extension uses this setting to install packages when Poetry is available and there's a poetry.lock file in the workspace folder. |
| REPL.enableREPLSmartSend | true| Specifies whether Shift+Enter leverage Smart Send. Smart Send looks at the code where the cursor is placed, sends the smallest runnable chunk of code to the Python REPL, and then places your cursor at the next line of code. |
| terminal.activateEnvInCurrentTerminal | false | Specifies whether to activate the currently open terminal when the Python extension is activated, using the virtual environment selected. |
| terminal.activateEnvironment | true | Indicates whether to automatically activate the environment you select using the Python: Select Interpreter command when a new terminal is created. For example, when this setting is true and you select a virtual environment, the extension automatically runs the environment's *activate* command when creating a new terminal (source env/bin/activate on macOS/Linux; env\scripts\activate on Windows). Note: This setting is superseded by python-envs.terminal.autoActivationType when that setting is configured. |
| terminal.executeInFileDir | false | Indicates whether to run a file in the file's directory instead of the current folder. |
