---
title: "Contribution Points: contributes.notebooks"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.notebooks."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-18.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-20.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.notebooks.

## contributes.notebooks

The notebooks contribution point is how your extension tells VS Code about the notebook document providers it supports. VS Code uses this to determine which notebook type to associate with matching files and how to identify your notebook in the UI.

Here is a basic notebooks contribution:

```json
{
  "contributes": {
    "notebooks": [
      {
        "type": "my-custom-notebook",
        "displayName": "My Custom Notebook",
        "selector": [
          {
            "filenamePattern": "*.customnb"
          }
        ]
      }
    ]
  }
}
```

notebooks is an array, so your extension can contribute multiple notebook types.

- type - Unique identifier for the notebook type. This is used in code when registering your notebook serializer with vscode.workspace.registerNotebookSerializer and controllers with vscode.notebooks.createNotebookController.
- displayName - Human-readable name of the notebook type displayed in VS Code's UI.
- selector - Specifies which files the notebook is enabled for. An array of objects containing:
  - filenamePattern - A glob pattern matching file names or extensions (for example, "*.customnb" or "**/notebooks/*.json").
  - excludeFileNamePattern - (optional) A glob pattern specifying files to exclude from matching this notebook type.
- priority - (optional, deprecated) Controls if the notebook editor is enabled automatically when opening a matching file. Possible values are "default" (attempt to use by default) and "option" (not default, but selectable by the user). Can be overridden by the user with the workbench.editorAssociations setting.

You can learn more in the [Notebooks](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-notebook.md) extension guide.

## contributes.problemMatchers

Contribute problem matcher patterns. These contributions work in both the output panel runner and in the terminal runner. Below is an example to contribute a problem matcher for the gcc compiler in an extension:

```json
{
  "contributes": {
    "problemMatchers": [
      {
        "name": "gcc",
        "owner": "cpp",
        "fileLocation": ["relative", "${workspaceFolder}"],
        "pattern": {
          "regexp": "^(.*):(\\d+):(\\d+):\\s+(warning|error):\\s+(.*)$",
          "file": 1,
          "line": 2,
          "column": 3,
          "severity": 4,
          "message": 5
        }
      }
    ]
  }
}
```

This problem matcher can now be used in a tasks.json file via a name reference $gcc. An example looks like this:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "build",
      "command": "gcc",
      "args": ["-Wall", "helloWorld.c", "-o", "helloWorld"],
      "problemMatcher": "$gcc"
    }
  ]
}
```

Also see: [Defining a Problem Matcher](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md)

## contributes.problemPatterns

Contributes named problem patterns that can be used in problem matchers (see above).

## contributes.productIconThemes

Contribute a product icon theme to VS Code. Product icons are all icons used in VS Code except file icons and icons contributed from extensions.

You must specify an id (used in the settings), a label and the path to the icon definition file.

### product icon theme example

```json
{
  "contributes": {
    "productIconThemes": [
      {
        "id": "elegant",
        "label": "Elegant Icon Theme",
        "path": "./producticons/elegant-product-icon-theme.json"
      }
    ]
  }
}
```

product icon theme extension point example

See the [Product Icon Theme Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-product-icon-theme.md) on how to create a Product Icon Theme.
