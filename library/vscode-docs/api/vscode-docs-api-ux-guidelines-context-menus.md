---
title: "Context Menus"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/context-menus.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Context Menus."
relates_to:
---

# Context Menus

> Source: https://code.visualstudio.com/api/ux-guidelines/context-menus.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Context Menus.

[Menu items](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) appear in views, actions, and right-click menus. It's important that the grouping of menus remain consistent. If your extension has actions that relate to files, place your actions in the File Explorer context menu (when appropriate). If an extension has actions for certain file types, only display it for those items.

✔️ Do

* Show actions when contextually appropriate
* Group similar actions together
* Place large groups of actions into a submenu

❌ Don't

* Show actions for every file without context

Context Menu

*This example places a Copy GitHub Permalink next to the other copy commands. This action only appears on files that are from a GitHub repository.*

## Links

* [Context Menu API reference](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
