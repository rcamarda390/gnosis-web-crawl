---
title: "Tree View API: Activation"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/tree-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Tree View API: Activation."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view-6.md
---

# Tree View API

> Source: https://code.visualstudio.com/api/extension-guides/tree-view.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Tree View API: Activation.

## Activation

It is important that your extension is activated only when user needs the functionality that your extension provides. In this case, you should consider activating your extension only when the user starts using the view. VS Code automatically does this for you when your extension declares a view contribution. VS Code emits an activationEvent [onView:${viewId}](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md) (onView:nodeDependencies for the example above) when the user opens the view.

> Note: For VS Code versions prior to 1.74.0, you must explicitly register this activation event in package.json for VS Code to activate your extension on this view:
>```json
>"activationEvents": [
>        "onView:nodeDependencies",
>],
>```

## View Container

A View Container contains a list of views that are displayed in the Activity Bar or Panel along with the built-in View Containers. Examples of built-in View Containers are Source Control and Explorer.

View Container

To contribute a View Container, you should first register it using [contributes.viewsContainers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point in package.json.

You have to specify the following required fields:

- id - The ID of the new view container you're creating.
- title - The name that will show up at the top of the view container.
- icon - An image that will be displayed for the view container when in the Activity Bar.

```json
"contributes": {
  "viewsContainers": {
    "activitybar": [
      {
        "id": "package-explorer",
        "title": "Package Explorer",
        "icon": "media/dep.svg"
      }
    ]
  }
}
```

Alternatively, you could contribute this view to the panel by placing it under the panel node.

```json
"contributes": {
  "viewsContainers": {
    "panel": [
      {
        "id": "package-explorer",
        "title": "Package Explorer",
        "icon": "media/dep.svg"
      }
    ]
  }
}
```

## Contributing views to View Containers

Once you've created a View Container, you can use the [contributes.views](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point in package.json.

```json
"contributes": {
  "views": {
    "package-explorer": [
      {
        "id": "nodeDependencies",
        "name": "Node Dependencies",
        "icon": "media/dep.svg",
        "contextualTitle": "Package Explorer"
      }
    ]
  }
}
```

A view can also have an optional visibility property which can be set to visible, collapsed, or hidden. This property is only respected by VS Code the first time a workspace is opened with this view. After that, the visibility is set to whatever the user has chosen. If you have a view container with many views, or if your view will not be useful to every user of your extension, consider setting the view the collapsed or hidden. A hidden view will appear in the view containers "Views" menu:

Views Menu

## View Actions

Actions are available as inline icons on your individual tree items, in tree item context menus, and at the top of your view in the view title. Actions are commands that you set to show up in these locations by adding contributions to your package.json.

To contribute to these three places, you can use the following menu contribution points in your package.json:

- view/title - Location to show actions in the view title. Primary or inline actions use "group": "navigation" and rest are secondary actions, which are in ... menu.
- view/item/context - Location to show actions for the tree item. Inline actions use "group": "inline" and rest are secondary actions, which are in ... menu.

You can control the visibility of these actions using a [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md).

View Actions

Examples:
