---
title: "Source Control API: Source Control View"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/scm-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Source Control API: Source Control View."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider-3.md
---

# Source Control API

> Source: https://code.visualstudio.com/api/extension-guides/scm-provider.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Source Control API: Source Control View.

## Source Control View

VS Code is able to populate the Source Control view, as the Source Control model changes. Resource states are customizable using SourceControlResourceDecorations:

```ts
export interface SourceControlResourceState {
  readonly decorations?: SourceControlResourceDecorations;
}
```

The previous example would be sufficient to populate a simple list in the Source Control view, but there are many user interactions that the user might want to perform with each resource. For instance, what happens when the user clicks a resource state? The resource state can optionally provide a command to handle this action:

```ts
export interface SourceControlResourceState {
  readonly command?: Command;
}
```

## Menus

There are six Source Control menu ids where you can place menu items, in order to provide the user with a much richer user interface.

The scm/title menu is located to the right of the SCM view title. The menu items in the navigation group will be inline, while all the others will be within the … dropdown menu.

These three are similar:

- scm/resourceGroup/context adds commands to [SourceControlResourceGroup](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) items.
- scm/resourceState/context adds commands to [SourceControlResourceState](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) items.
- scm/resourceFolder/context add commands to the intermediate folders that appear when a [SourceControlResourceState](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)'s resourceUri path includes folders and the user has opted for tree-view rather than list-view mode.

Place menu items in the inline group to have them inline. All other menu item groups will be represented in a context menu usually accessible using the mouse right-click.

Note that the SCM view supports multiple selection, so a command receives as its argument an array of one or more resources.

For example, Git supports staging multiple files by adding the git.stage command to the scm/resourceState/context menu and using such a method declaration:

```ts
stage(...resourceStates: SourceControlResourceState[]): Promise<void>;
```

When creating them, SourceControl and SourceControlResourceGroup instances require you to provide an id string. These values will be populated in the scmProvider and scmResourceGroup context keys, respectively. You can rely on these [context keys](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) in the when clauses of your menu items. Here's how Git is able to show an inline menu item for its git.stage command:

```json
{
  "command": "git.stage",
  "when": "scmProvider == git && scmResourceGroup == merge",
  "group": "inline"
}
```

## Menus (cont. 1)

The scm/repository menu is the menu on each SourceControl instance in the Source Control Repositories view. Place menu items in the inline group to have them appear inline. All other menu item groups will be shown in the ... menu. The inline group is rendered given the available space and menu items that do not fit are automatically moved into the ... menu.

The scm/sourceControl menu is the context menu on each SourceControl instance in the Source Control Repositories view:

source control menu

The scm/change/title allows you to contribute commands to the title bar of the [Quick Diff](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) inline diff editor, described further ahead. The command will be passed as arguments the URI of the document, the array of changes within it, and the index of the change which the inline change diff editor is currently focused on. For example, here's the declaration of the stageChange Git command which is contributed to this menu with a when clause testing that the originalResourceScheme [context key](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) equals git:

```ts
async stageChange(uri: Uri, changes: LineChange[], index: number): Promise<void>;
```
