---
title: "Timeline API: Create timeline items"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/timeline.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Timeline API: Create timeline items."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline-3.md
---

# Timeline API

> Source: https://code.visualstudio.com/api/extension-guides/timeline.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timeline API: Create timeline items.

## Create timeline items

Create a [TimelineItem](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) with a label and a timestamp in milliseconds since the Unix epoch. Return items ordered from newest to oldest.

Set id to a stable identifier that is unique across your provider's items. Without an ID, the timestamp identifies the item, so items with the same timestamp need distinct IDs.

Customize an item with these properties:

* description: Less prominent text displayed with the item.
* iconPath: An icon URI, light and dark icon paths, or a ThemeIcon.
* tooltip: Plain text or a MarkdownString.
* command: The command to run when the user opens the item.
* contextValue: A value for targeting item actions.
* accessibilityInformation: An accessible label and optional role for screen readers.

## Resource-based items and comparisons

Set resourceUri to the content of a resource as of that entry, not its current working copy. For example, use the URI of a saved revision exposed through a [text document content provider](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-virtual-documents.md).

When two selected items have a resourceUri, users can choose Compare Selected, including across providers such as your extension and Local History. Leave resourceUri unset for entries that represent multiple resources, such as a workspace commit.

You can also pass a resource URI instead of a label to the constructor:

```ts
function createSnapshotItem(
  id: string, snapshotUri: vscode.Uri, timestamp: number
): vscode.TimelineItem {
  const item = new vscode.TimelineItem(snapshotUri, timestamp);
  item.id = id;
  item.command = {
    command: 'vscode.open',
    title: 'Open saved version',
    arguments: [snapshotUri]
  };
  return item;
}
```

When label is unset or empty, the filename, file icon, and file decorations are derived from resourceUri. An explicit icon other than ThemeIcon.File or ThemeIcon.Folder overrides the file icon. With a label set, the item does not derive its label, icon, or decorations from the URI.

## Refresh results

Expose onDidChangeTimeline to notify the view when your data changes. Fire a URI to refresh one resource, an array of URIs to refresh several resources, or undefined to refresh all timelines from your provider.

The view requests the newest items again, including enough items to cover the results already loaded. Updated and removed items are reflected in the view.

Use options.triggerKind to distinguish an explicit user refresh (TimelineTriggerKind.Invoke) from automatic requests (TimelineTriggerKind.Automatic), such as switching editors, loading more items, or receiving a change event. Providers that cache remote history should fetch fresh data for an explicit refresh.

Honor the cancellation token when retrieving history. The in-memory example checks it before returning. For asynchronous work, also stop pending work or discard its result when cancellation is requested.

## Paginate results

Return a Timeline containing items and, when more items are available, a provider-defined cursor. The view passes that cursor back as options.cursor to request the next page. Omit the result cursor when no items remain.

options.limit is the requested number of items, not a required page size. You can return fewer or more items. Return a cursor whenever another page is available, even if you return fewer items than requested. An undefined limit requests all items, and an undefined cursor requests the newest items.

Add this helper outside activate for the in-memory example:

```ts
function getPage(
  items: readonly vscode.TimelineItem[], options: vscode.TimelineOptions
): vscode.Timeline {
  const start = options.cursor === undefined ? 0 : Number(options.cursor);
  if (!Number.isSafeInteger(start) || start < 0) {
    throw new Error('Invalid save history cursor.');
  }

  const end = options.limit === undefined ? items.length : start + options.limit;
  return {
    items: items.slice(start, end),
    cursor: end < items.length ? String(end) : undefined
  };
}
```

This example uses an offset as its cursor. For remote history, use the cursor supplied by your backend.
