---
title: "Activity Bar"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/activity-bar.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Activity Bar."
relates_to:
---

# Activity Bar

> Source: https://code.visualstudio.com/api/ux-guidelines/activity-bar.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Activity Bar.

The Activity Bar is a core navigation surface in VS Code. Extensions can contribute [View Containers](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md) to the Activity Bar that appear as Activity Bar Items. Users can drag the item to other locations like the Panel to customize their layout.

✔️ Do

- Use an icon that matches the default Activity Bar item icon style
- Use a clear, obvious name for the [View Container](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md) associated with the item

❌ Don't

- Duplicate an existing icon
- Use an Activity Bar item to open a Webview Panel

Example of the Activity Bar

## Links Resources

- [View Container contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- [View contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
