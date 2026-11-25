---
title: "Contribution Points: contributes.views"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.views."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-22.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-24.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.views.

## contributes.views

Contribute a view to VS Code. You must specify an identifier and name for the view. You can contribute to following view containers:

- explorer: Explorer view container in the Activity Bar
- scm: Source Control Management (SCM) view container in the Activity Bar
- debug: Run and Debug view container in the Activity Bar
- test: Test view container in the Activity Bar
- Custom view containers contributed by Extensions.

When the user opens the view, VS Code will then emit an activationEvent onView:${viewId} (onView:nodeDependencies for the example below). You can also control the visibility of the view by providing the when context value. The icon specified will be used when the title cannot be shown (e.g. when the view is dragged to the Activity Bar). The contextualTitle is used when the view is moved out of its default view container and needs additional context.

```json
{
  "contributes": {
    "views": {
      "explorer": [
        {
          "id": "nodeDependencies",
          "name": "Node Dependencies",
          "when": "workspaceHasPackageJSON",
          "icon": "media/dep.svg",
          "contextualTitle": "Package Explorer"
        }
      ]
    }
  }
}
```

views extension point example

The content of a view can be populated in two ways:

## contributes.views (cont. 1)

- With a [TreeView](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) by providing a [data provider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) through createTreeView API or register the [data provider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) directly through registerTreeDataProvider API to populate data. TreeViews are ideal for showing hierarchical data and lists. Refer to the [tree-view-sample](https://github.com/microsoft/vscode-extension-samples/tree/main/tree-view-sample).
- With a [WebviewView](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) by registering a [provider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) with registerWebviewViewProvider. Webview views allow rendering arbitrary HTML in the view. See the [webview view sample extension](https://github.com/microsoft/vscode-extension-samples/tree/main/webview-view-sample) for more details.

## contributes.viewsContainers

Contribute a view container into which Custom views can be contributed. You must specify an identifier, title, and an icon for the view container. At present, you can contribute them to the Activity Bar (activitybar) and Panel (panel). Below example shows how the Package Explorer view container is contributed to the Activity Bar and how views are contributed to it.

```json
{
  "contributes": {
    "viewsContainers": {
      "activitybar": [
        {
          "id": "package-explorer",
          "title": "Package Explorer",
          "icon": "resources/package-explorer.svg"
        }
      ]
    },
    "views": {
      "package-explorer": [
        {
          "id": "package-dependencies",
          "name": "Dependencies"
        },
        {
          "id": "package-outline",
          "name": "Outline"
        }
      ]
    }
  }
}
```

Custom views container

### Icon specifications

- Size: Icons should be 24x24 and centered.
- Color: Icons should use a single color.
- Format: It is recommended that icons be in SVG, though any image file type is accepted.
- States: All icons inherit the following state styles:

  | State   | Opacity |
  | ------- | ------- |
  | Default | 60%     |
  | Hover   | 100%    |
  | Active  | 100%    |
