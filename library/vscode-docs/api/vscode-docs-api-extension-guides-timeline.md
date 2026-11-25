---
title: "Timeline API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/timeline.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Timeline API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline-2.md
---

# Timeline API

> Source: https://code.visualstudio.com/api/extension-guides/timeline.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timeline API.

Use the Timeline API to add your extension's history to the built-in Timeline view, alongside Git and Local History. You can provide events for individual files and folders, or for the whole workspace. This guide shows how to register providers, refresh and paginate their results, and add commands to timeline items.

The API is available in VS Code 1.145 and later. It does not require enabledApiProposals.

> [!NOTE]
> Until version 1.145 is released to Stable, use VS Code Insiders. Run npx @vscode/dts main -f in your extension directory to download the finalized API declarations.

## Register a provider

Start with a [TypeScript extension](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md). Set the minimum supported version and add the onView:timeline activation event in your extension's package.json:

```json
{
  "engines": {
    "vscode": "^1.145.0"
  },
  "activationEvents": [
    "onView:timeline"
  ]
}
```

Unlike views contributed by your extension, the built-in Timeline view requires an explicit activation event to activate your provider when the view is shown. You do not need to contribute a new view.

Register a [TimelineProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) with [workspace.registerTimelineProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md). Supply a unique provider ID, a label for the view's source filter, and the URI schemes your provider supports. Use '*' to support all schemes.

The following example records file saves while the extension is active. Add it to your extension's entry point, together with the getPage helper in Paginate results.

## Register a provider (cont. 1)

```ts
import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
  const history = new Map<string, vscode.TimelineItem[]>();
  const changes = new vscode.EventEmitter<vscode.Uri | vscode.Uri[] | undefined>();
  let sequence = 0;

  const provider: vscode.TimelineProvider = {
    onDidChangeTimeline: changes.event,
    provideTimeline(uri, options, token) {
      if (token.isCancellationRequested) {
        return;
      }

      return getPage(history.get(uri.toString()) ?? [], options);
    }
  };

  context.subscriptions.push(
    changes,
    vscode.workspace.registerTimelineProvider(
      'example.saveHistory', 'Save history', 'file', provider
    ),
    vscode.workspace.onDidSaveTextDocument(document => {
      const item = new vscode.TimelineItem(
        `Saved ${vscode.workspace.asRelativePath(document.uri)}`, Date.now()
      );
      item.id = `save-${++sequence}`;
      item.iconPath = new vscode.ThemeIcon('save');
      item.contextValue = 'saveHistoryEntry';
      item.command = {
        command: 'vscode.open',
        title: 'Open file',
        arguments: [document.uri]
      };

      const key = document.uri.toString();
      const items = history.get(key) ?? [];
      items.unshift(item);
      history.set(key, items);
      changes.fire(document.uri);
    })
  );
}
```

Open the Timeline view in the Explorer, then save a file to see an entry. The source filter lists the provider as Save history. This example keeps only event metadata in memory, not saved file contents, and clears its history when the extension stops.

The provider receives the URI of the file or folder whose timeline is shown. Users can open a folder's timeline with Open Timeline in the Explorer context menu. This example records individual files. To support folder history, return events associated with the requested folder, such as commits affecting its descendants.

## Register a provider (cont. 2)

Providers run in parallel, and their results are merged. An error from one provider does not prevent other providers from displaying their results. Dispose of registrations when your extension stops, as the example does through context.subscriptions.
