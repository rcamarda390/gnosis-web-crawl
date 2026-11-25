---
title: "Linting Python in Visual Studio Code: General Settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/linting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Linting Python in Visual Studio Code: General Settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-linting-3.md
---

# Linting Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/linting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Linting Python in Visual Studio Code: General Settings.

## General Settings

You can refer to each linter extension's README for more details on the supported settings. The following settings are supported by most linter extensions:

| Setting        | Default      | Description                                                                                                                                                                                            |
| -------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| args           | []         | Arguments to be passed to the linter. Note: The officially supported linters run on individual open files. Make sure your configuration applies in that scenario. |
| importStrategy | useBundled | When set to useBundled, the extension uses the version of the tool that it ships with. When set to fromEnvironment, it attempts to load from your selected Python environment first, otherwise it falls back to the bundled version. |
| path | "" | Path to the linter binary to be used for linting. Note: Using this option may slow down formatting. |
| interpreter | [] | When set to a path to a Python executable, the extension will use that to launch the linting server and its subprocesses. |
| showNotifications | off| Controls when notifications are displayed by the extension. Supported values are off, always, onError, and onWarning. |

## Disable linting

Linters, if installed, are enabled by default. You can disable them by [disabling the extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) per workspace.

## Run linting

Linting will automatically run when a Python file is opened or saved.

Errors and warnings are shown in the Problems panel (kb(workbench.actions.view.problems)) for open files, and are also highlighted in the code editor. Hovering over an underlined issue displays the details:

Linting messages in the editor and the Problems panel

## Code Actions

Some linters may offer [Code Actions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md) that can help address reported problems. You can refer to the [Feature Contributions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) section under your preferred linter extension to find out what Code Actions it offers.

## Logging

Logs for linters are available in the Output panel (kb(workbench.action.output.toggleOutput)) when you select <linter name> from the drop down menu.

You can change the log level for a linter extension by running the Developer: Set Log Level command from the Command Palette (kb(workbench.action.showCommands)). Select the extension from the Extension Logs group, and then select the desired log level.

## Severity

Linters report issues with some predefined severity. This can be changed using severity setting for the linter. Refer to each linter extension's README for more details on the supported values and severity levels.
