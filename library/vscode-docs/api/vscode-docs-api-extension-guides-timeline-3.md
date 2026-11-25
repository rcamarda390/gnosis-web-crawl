---
title: "Timeline API: Provide workspace history"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/timeline.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Timeline API: Provide workspace history."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline-4.md
---

# Timeline API

> Source: https://code.visualstudio.com/api/extension-guides/timeline.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timeline API: Provide workspace history.

## Provide workspace history

Register a separate [WorkspaceTimelineProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) with [workspace.registerWorkspaceTimelineProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md). It receives options and a cancellation token, but no resource URI or scheme filter.

The workspace timeline covers all workspace folders, including multi-root workspaces. Users can select Pin Workspace Timeline from the Timeline view's title menu to show it.

Add this registration inside activate to reuse the first example's saved events:

```ts
const workspaceChanges = new vscode.EventEmitter<void>();
context.subscriptions.push(
  workspaceChanges,
  changes.event(() => workspaceChanges.fire()),
  vscode.workspace.onDidChangeWorkspaceFolders(() => workspaceChanges.fire()),
  vscode.workspace.registerWorkspaceTimelineProvider(
    'example.saveHistory', 'Save history', {
      onDidChangeWorkspaceTimeline: workspaceChanges.event,
      provideWorkspaceTimeline(options, token) {
        if (token.isCancellationRequested) {
          return;
        }

        const items = [...history.entries()]
          .filter(([uri]) => vscode.workspace.getWorkspaceFolder(vscode.Uri.parse(uri)) !== undefined)
          .flatMap(([, entries]) => entries)
          .sort((a, b) => b.timestamp - a.timestamp);
        return getPage(items, options);
      }
    }
  )
);
```

Fire onDidChangeWorkspaceTimeline when workspace history changes. In this example, file-history changes also signal a workspace-history change.

A resource provider and workspace provider registered by the same extension can share an ID and appear as one source in the filter menu. Registering two resource providers, or two workspace providers, with the same ID fails.

## Add timeline actions

Contribute commands to timeline/item/context for item actions, or timeline/title for view actions. Use TimelineItem.contextValue through the timelineItem context key to target your entries:

```json
{
  "contributes": {
    "commands": [
      {
        "command": "example.copyTimelineLabels",
        "title": "Copy Timeline Labels"
      }
    ],
    "menus": {
      "timeline/item/context": [
        {
          "command": "example.copyTimelineLabels",
          "when": "timelineItem == saveHistoryEntry",
          "group": "5_copy"
        }
      ]
    }
  }
}
```

An item command receives (item, uri, providerId, selectedItems):

* item is the entry on which the command runs.
* uri is the file or folder whose timeline is shown, or undefined for the workspace timeline.
* providerId is the ID supplied when registering the item's provider.
* selectedItems is defined when the target belongs to a multi-selection. It contains only selected items from that provider, including the target. Otherwise, it is undefined.

Add a handler inside activate:

```ts
context.subscriptions.push(
  vscode.commands.registerCommand('example.copyTimelineLabels', (
    item: vscode.TimelineItem | undefined,
    _uri: vscode.Uri | undefined,
    _providerId: string | undefined,
    selectedItems?: readonly vscode.TimelineItem[]
  ) => {
    if (!item) {
      return vscode.window.showWarningMessage('Select a Timeline item to copy its label.');
    }

    return vscode.env.clipboard.writeText(
      (selectedItems ?? [item])
        .map(entry => entry.label ?? entry.resourceUri?.toString() ?? String(entry.timestamp))
        .join('\n')
    );
  })
);
```

The guard handles invocation without an item, such as from the Command Palette. Menu arguments are not automatically supplied by other invocation methods.

Your extension receives its original items. Commands contributed by another extension receive read-only copies of the items, without the command property.
