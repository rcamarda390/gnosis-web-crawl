---
title: "Formatting Python in VS Code: Set a default formatter"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/formatting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Formatting Python in VS Code: Set a default formatter."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-formatting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-formatting-3.md
---

# Formatting Python in VS Code

> Source: https://code.visualstudio.com/docs/python/formatting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Formatting Python in VS Code: Set a default formatter.

## Set a default formatter

Once you install a formatter extension, you can select it as the default formatter for Python files in VS Code by following the steps below:

1. Open a Python file in VS Code.
1. Right-click on the editor to display the context menu.
1. Select Format Document With....
1. Select Configure Default Formatter... from the drop-down menu.
1. Select your preferred formatter extension from the list.

Alternatively, you can set it as the default formatter for all Python files by setting "editor.defaultFormatter" in your User settings.json file, under a [python] scope. You can open settings.json with the Preferences: Open User Settings (JSON) command.

For example, to set Black Formatter as the default formatter, add the following setting to your User settings.json file:

```json
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter"
  }
```

In order to set a formatter extension as an import sorter, you can set your preference under "editor.codeActionsOnSave" in your User settings.json file or your Workspace settings.json file, under a [python] scope. You can open these settings.json files using the Preferences: Open User Settings (JSON) and Preferences: Open Workspace Settings (JSON) commands respectively. This will enable import sorting on save for all Python files.

For example, to set Ruff as your preferred import sorter, you can add the following setting to your User settings.json or your Workspace settings.json file:

```json
{
  "[python]": {
    "editor.codeActionsOnSave": {
      "source.organizeImports.ruff": "explicit"
    }
  }
}
```

## Format your code

You can format your code by right-clicking on the editor and selecting Format Document, or by using the kb(editor.action.formatDocument) keyboard shortcut.

You can also add the following setting to your User settings.json file to enable formatting on save for your code:

```json
  "[python]": {
    "editor.formatOnSave": true
  }
```

## General formatting settings

You can refer to each formatter extension's README for more details on the supported settings. The following settings are supported by most formatter extensions:

| Setting Suffix<br/> | Default value | Description |
| --- | --- | --- |
| args | [] | Arguments to be passed to the formatter. Each argument should be passed as a separate string in the array. <br> For example:<br> black-formatter.args: ["--line-length", "100"] |
| importStrategy | useBundled | When set to useBundled, the extension uses the version of the tool that it ships with. When set to fromEnvironment, it attempts to load from your selected Python environment first, otherwise it falls back to the bundled version. |
| path | "" | Path to the formatter binary to be used for formatting. Note: Using this option may slow down formatting. |
| interpreter | [] | When set to a path to a Python executable, the extension will use that to launch the formatter server and its subprocesses. |
| showNotifications | off| Controls when notifications are displayed by the extension. Supported values are off, always, onError, and onWarning. |
