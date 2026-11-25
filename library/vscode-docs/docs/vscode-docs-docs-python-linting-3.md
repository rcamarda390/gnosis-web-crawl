---
title: "Linting Python in Visual Studio Code: Troubleshooting linting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/linting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Linting Python in Visual Studio Code: Troubleshooting linting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-linting-2.md
---

# Linting Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/linting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Linting Python in Visual Studio Code: Troubleshooting linting.

## Troubleshooting linting

| Issue | Cause | Solution |
| --- | --- | --- |
| Linter extension is not reporting any problems. | No Python has been selected for your workspace. | Look at the logs for the linter you are using and check the path to the Python environment it's using. If there is no Python selected, run the Python: Select Interpreter command from the Command Palette and select an existing interpreter for your workspace. You can also select the Python version in the Status Bar to select an interpreter.  |
| The "You have deprecated linting or formatting settings" notification is displayed  | If you are seeing this notification, it means you have settings such as python.linting or python.formatting in VS Code. These settings are no longer supported by the Python extension, as [linting and formatting support has been migrated to tool extensions](https://github.com/microsoft/vscode-python/wiki/Migration-to-Python-Tools-Extensions). | Find where these settings are defined in VS Code by opening the Command Palette (kb(workbench.action.showCommands)) and running the Preferences: Open User Settings (JSON) command. If they're not in your User settings, then run the Preferences: Open Workspace Settings (JSON) command. Then delete the deprecated settings. <br> Note: If you're using any of the extensions in the [Remote Development extension pack](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md), you can also check the remote settings by running the Preferences: Open Remote Settings (JSON) command. |
| Linting doesn't work even though I have a linter extension installed.  | Linting can fail for different reasons, such as an unsupported version of Python being used, or the linter isn't configured correctly. Check the linter extension's Output channel to understand why the linter has failed (run the Output: Focus on Output command in the Command Palette, and then select the linter extension channel).|

## Next steps

- [Formatting](by-subject/vscode-docs/docs/vscode-docs-docs-python-formatting.md) - Learn about how to format your Python code.
- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) - Learn to debug Python both locally and remotely.
- [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) - Configure test environments and discover, run, and debug tests.
- [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
- [Python Extension Template](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-python-extension-template.md) - Create an extension to integrate your favorite linter into VS Code.
