---
title: "Tree View API: Tree Data Provider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/tree-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Tree View API: Tree Data Provider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view-3.md
---

# Tree View API

> Source: https://code.visualstudio.com/api/extension-guides/tree-view.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Tree View API: Tree Data Provider.

## Tree Data Provider

The second step is to provide data to the view you registered so that VS Code can display the data in the view. To do so, you should first implement the [TreeDataProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md). Our TreeDataProvider will provide node dependencies data, but you can have a data provider that provides other types of data.

There are two necessary methods in this API that you need to implement:

- getChildren(element?: T): ProviderResult<T[]> - Implement this to return the children for the given element or root (if no element is passed).
- getTreeItem(element: T): TreeItem | Thenable<TreeItem> - Implement this to return the UI representation ([TreeItem](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)) of the element that gets displayed in the view.

When the user opens the Tree View, the getChildren method will be called without an element. From there, your TreeDataProvider should return your top-level tree items. In our example, the collapsibleState of the top-level tree items is TreeItemCollapsibleState.Collapsed, meaning that the top-level tree items will show as collapsed. Setting the collapsibleState to TreeItemCollapsibleState.Expanded will cause tree items to show as expanded. Leaving the collapsibleState as its default of TreeItemCollapsibleState.None indicates that the tree item has no children. getChildren will not be called for tree items with a collapsibleState of TreeItemCollapsibleState.None.

Here is an example of a TreeDataProvider implementation that provides node dependencies data:
