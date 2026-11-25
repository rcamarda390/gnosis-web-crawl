---
title: "Timeline API: Add timeline actions (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/timeline.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Timeline API: Add timeline actions (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline-3.md
---

# Timeline API

> Source: https://code.visualstudio.com/api/extension-guides/timeline.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timeline API: Add timeline actions (cont. 1).

## Add timeline actions (cont. 1)

Use listMultiSelection and listDoubleSelection in when clauses to target selection sizes. For example, timelineItem == saveHistoryEntry && !listMultiSelection restricts an action to a single item.

Title-menu commands receive the resource URI, or undefined for the workspace timeline. Use timelineForWorkspace in a when clause to distinguish workspace actions from file and folder actions.

## Migrate from the proposed API

If your extension uses the former Timeline proposal:

* Remove timeline from enabledApiProposals and remove the proposed Timeline declaration file.
* Pass the provider ID and label to the registration function instead of defining them on the provider.
* Return Timeline.cursor instead of Timeline.paging.cursor, and treat options.limit as an optional number.
* Replace TimelineChangeEvent with Uri | Uri[] | undefined events for resource timelines. Use the separate workspace provider and its Event<void> for workspace history.

## Related resources

* [Commands guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md)
* [Menu contribution points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
* [When clause contexts](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md)
