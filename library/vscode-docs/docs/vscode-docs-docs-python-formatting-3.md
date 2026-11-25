---
title: "Formatting Python in VS Code: Troubleshoot formatting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/formatting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Formatting Python in VS Code: Troubleshoot formatting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-formatting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-formatting-2.md
---

# Formatting Python in VS Code

> Source: https://code.visualstudio.com/docs/python/formatting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Formatting Python in VS Code: Troubleshoot formatting.

## Troubleshoot formatting

If formatting fails, check the following possible causes:

| Problem | Solution |
| --- | --- |
| There are multiple formatters available for Python files. | Set the default formatter by following the instructions in the section above. |
| No "Format Document With..." option is available.       | If you don't see this option in the context menu, it's likely you don't have a formatter extension installed or enabled in VS Code. Reference the Choose a Formatter section to see how you can install a Python formatter extension. |
| Custom arguments for the formatter are incorrect. | Check that the appropriate <formatter>.path setting does not contain arguments, and that <formatter>.args contains a list of individual top-level argument elements. |
| The "You have deprecated linting or formatting settings" notification is displayed.  | If you are seeing this notification, it means you have settings such as python.linting or python.formatting in VS Code. These settings are no longer supported by the Python extension, as [linting and formatting support has been migrated to tool extensions](https://github.com/microsoft/vscode-python/wiki/Migration-to-Python-Tools-Extensions). <br><br> Find where these settings are defined in VS Code by opening the Command Palette (kb(workbench.action.showCommands)) and running the Preferences: Open User Settings (JSON) command. If they're not in your User settings, then run the Preferences: Open Workspace Settings (JSON) command. Then delete the deprecated settings. <br><br> Note: If you're using any of the extensions in the [Remote Development extension pack](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md), you can also check the remote settings by running the Preferences: Open Remote Settings (JSON) command. |

## Troubleshoot formatting (cont. 1)

| Problem | Solution |
| --- | --- |
| The Format Selection command fails when using Black Formatter. | black does not support formatting sections of code. To work around this limitation, you can disable format on paste and set formatOnSave to format the whole file with the following settings: "[python]": {"editor.formatOnPaste": false, "editor.formatOnSaveMode": "file"}.|
| Formatting doesn't work even though I have a formatter extension installed.  | Formatting can fail for various reasons, such as syntax issues in your code, an unsupported version of Python is used, or the formatter isn't configured correctly. Check the formatter extension's Output channel to understand why the formatter has failed (run the Output: Focus on Output command in the Command Palette, and then select the formatter extension channel).|

> Note: If you don't find your preferred formatter listed above, you can add support via an extension. The [Python Extension Template](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-python-extension-template.md) makes it easy to integrate new Python tools into VS Code.

## Next steps

- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) - Learn to debug Python both locally and remotely.
- [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md) - Configure test environments and discover, run, and debug tests.
- [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
- [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
- [Python Extension Template](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-python-extension-template.md) - Create an extension to integrate your favorite linter into VS Code.
