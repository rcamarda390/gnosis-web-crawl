---
title: "Tree View API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/tree-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Tree View API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view-2.md
---

# Tree View API

> Source: https://code.visualstudio.com/api/extension-guides/tree-view.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Tree View API.

The Tree View API allows extensions to show content in the sidebar in Visual Studio Code. This content is structured as a tree and conforms to the style of the [built-in views](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) of VS Code.

For example, the built-in References Search View extension shows reference search results as a separate view.

References Search View

The Find All References results are displayed in a References: Results Tree View, which is in the References View Container.

This guide teaches you how to write an extension that contributes Tree Views and View Containers to Visual Studio Code.

## Tree View API Basics

To explain the Tree View API, we are going to build a sample extension called Node Dependencies. This extension will use a treeview to display all Node.js dependencies in the current folder. The steps for adding a treeview are to contribute the treeview in your package.json, create a TreeDataProvider, and register the TreeDataProvider. You can find the complete source code of this sample extension in the tree-view-sample in the [vscode-extension-samples](https://github.com/microsoft/vscode-extension-samples/tree/main/tree-view-sample/README.md) GitHub repository.

## package.json Contribution

First you have to let VS Code know that you are contributing a view, using the [contributes.views](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point in package.json.

Here's the package.json for the first version of our extension:

```json
{
    "name": "custom-view-samples",
    "displayName": "Custom view Samples",
    "description": "Samples for VS Code's view API",
    "version": "0.0.1",
    "publisher": "alexr00",
    "engines": {
        "vscode": "^1.74.0"
    },
    "activationEvents": [],
    "main": "./out/extension.js",
    "contributes": {
        "views": {
            "explorer": [
                {
                    "id": "nodeDependencies",
                    "name": "Node Dependencies"
                }
            ]
        }
    },
    "scripts": {
        "vscode:prepublish": "npm run compile",
        "compile": "tsc -p ./",
        "watch": "tsc -watch -p ./"
    },
    "devDependencies": {
        "@types/node": "^10.12.21",
        "@types/vscode": "^1.42.0",
        "typescript": "^3.5.1",
        "tslint": "^5.12.1"
    }
}
```

> Note: If your extension targets a VS Code version prior to 1.74, you must explicitly list onView:nodeDependencies in activationEvents.

You must specify an identifier and name for the view, and you can contribute to following locations:

- explorer: Explorer view in the Side Bar
- debug: Run and Debug view in the Side Bar
- scm: Source Control view in the Side Bar
- test: Test explorer view in the Side Bar
- Custom View Containers
