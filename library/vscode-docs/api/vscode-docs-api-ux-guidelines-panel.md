---
title: "Panel"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/panel.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Panel."
relates_to:
---

# Panel

> Source: https://code.visualstudio.com/api/ux-guidelines/panel.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Panel.

The Panel functions as another main area to display [View Containers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md).

✔️ Do

- Render Views in the Panel that benefit from more horizontal space
- Use for Views that provide supporting functionality

❌ Don't

- Use for Views that are meant to be always visible since users often minimize the Panel
- Render custom Webview content that fails to resize/reflow properly when dragged to other View Containers (like the Primary or Secondary Sidebars).

Example of a panel

## Panel Toolbar

The Panel Toolbar can expose options scoped to the currently selected View. For example the Terminal view exposes [View Actions](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md) to add a new terminal, split the view layout, and more. Switching to the Problems view exposes a different set of actions. Similar to the [Sidebar Toolbar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-sidebars.md), the toolbar will only render if there is just a single View. If more than one View is used, each View will render its own toolbar.

✔️ Do

- Use an existing [product icon](by-subject/vscode-docs/api/vscode-docs-api-references-icons-in-labels.md) if available
- Provide clear, useful tooltips

❌ Don't

- Don't add an excessive number of icon buttons. Consider using a [Context Menu](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) if more options are needed for a specific button.
- Don't duplicate the default Panel icons (collapse/expand, close, etc.)

Example of a panel toolbar with a single view

*In this example, the single View rendered in the Panel renders its View Actions in the main Panel Toolbar.*

Example of a panel toolbar with multiple views

*In this example, multiple Views are used, so each View exposes its own specific View Actions.*

## Links

- [View Container contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [View contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [View Actions extension guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md)
