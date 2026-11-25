---
title: "Editor Actions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/editor-actions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Editor Actions."
relates_to:
---

# Editor Actions

> Source: https://code.visualstudio.com/api/ux-guidelines/editor-actions.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Editor Actions.

[Editor actions](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) can appear in the editor toolbar. You can either add an icon as a quick action or add menu item under the overflow menu (...).

✔️ Do

* Show only when contextually appropriate
* Use icons from the icon library
* Use the overflow menu for secondary actions

❌ Don't

* Add more than one icon
* Add custom colors
* Use emojis

Editor Actions

*This example from the GitHub Pull Requests and Issues extension opens a diff view and only shows on files with changes.*

## Links

* [Custom Editor extension guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md)
* [Custom Editor API reference](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
* [Custom Editor extension sample](https://github.com/microsoft/vscode-extension-samples/tree/main/custom-editor-sample)
* [Webview extension guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md)
* [Webview extension sample](https://github.com/microsoft/vscode-extension-samples/blob/main/webview-sample)
