---
title: "Multi-root Workspaces: Workspace file schema"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Multi-root Workspaces: Workspace file schema."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces-3.md
---

# Multi-root Workspaces

> Source: https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Multi-root Workspaces: Workspace file schema.

## Workspace file schema

The schema of .code-workspace is fairly straightforward. You have an array of folders with either absolute or relative paths. Relative paths are better when you want to share Workspace files.

You can override the display name of your folders with the name attribute, to give more meaningful names to folders in the Explorer. For example, you could name your project folders such as 'Product' and 'Documentation' to easily identify the content by folder name:

```json
{
    "folders": [
        {
            // Source code
            "name": "Product",
            "path": "vscode"
        },
        {
            // Docs and release notes
            "name": "Documentation",
            "path": "vscode-docs"
        },
        {
            // Yeoman extension generator
            "name": "Extension generator",
            "path": "vscode-generator-code"
        }
    ]
}
```

which will result in the following Explorer display:

named folders

As you can see from the example above, you can add comments to your Workspace files.

The Workspace file can also contain Workspace global settings under settings and extension recommendations under extensions, which we will discuss below.

workspace file schema

## General UI

### Editor

There are only a few changes to the VS Code UI when you are using multi-root workspaces, primarily to disambiguate files between folders. For example, if there is a name collision between files in multiple folders, VS Code will include the folder name in tabbed headers.

tabbed headers

If you'd always like to see the folder displayed in the tabbed header, you can use the setting(workbench.editor.labelFormat) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) "medium" or "long" values to show the folder or full paths.

```json
"workbench.editor.labelFormat": "medium"
```

VS Code UI such as the OPEN EDITORS and Quick Open (kb(workbench.action.quickOpen)) lists include the folder name.

quick pick has folder name

If you are using a [File Icon Theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) and the active theme supports it, you will see a special Workspace icon.

Below you can see the Workspace icons from the built-in Minimal (Visual Studio Code) file icon theme:

custom workspace icon

### Search

VS Code features like global search work across all folders and group the search results by folder.

multi-root search results

When you have a multi-root workspace open, you can choose to search in a single root folder by using the ./ syntax in the files to include box. For example, if you enter ./project1/**/*.txt, that will search for all .txt files under the project1/ root folder.
