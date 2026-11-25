---
title: "Contribution Points: contributes.menus (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.menus (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-14.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-16.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.menus (cont. 1).

## contributes.menus (cont. 1)

- commandPalette - global Command Palette
- comments/comment/title - Comments title menu bar
- comments/comment/context - Comments context menu
- comments/commentThread/title - Comments thread title menu bar
- comments/commentThread/context- Comments thread context menu
- debug/callstack/context - Debug Call Stack view context menu
- debug/callstack/context group inline - Debug Call Stack view inline actions
- debug/toolBar - Debug view toolbar
- debug/variables/context - Debug Variables view context menu
- editor/context - editor context menu
- editor/context/copy - Copy as submenu in the editor context menu
- editor/lineNumber/context - editor line number context menu
- editor/title - editor title menu bar
- editor/title/context - editor title context menu
- editor/title/run - Run submenu on the editor title menu bar
- explorer/context - Explorer view context menu
- extension/context - Extensions view context menu
- file/newFile  - New File item in the File menu and Welcome page
- interactive/toolbar - Interactive Window toolbar
- interactive/cell/title - Interactive Window cell title menu bar
- notebook/toolbar - notebook toolbar
- notebook/cell/title - notebook cell title menu bar
- notebook/cell/execute - notebook cell execution menu
- scm/title - [SCM title menu](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md)
- scm/resourceGroup/context - [SCM resource groups](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md) menus
- scm/resourceFolder/context - [SCM resource folders](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md) menus
- scm/resourceState/context - [SCM resources](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md) menus
- scm/change/title - [SCM change title](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md) menus
- scm/repository - [SCM repository menu](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md)
- scm/sourceControl- [SCM source control menu](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md)
- terminal/context - terminal context menu
- terminal/title/context - terminal title context menu

## contributes.menus (cont. 2)

- testing/item/context - Test Explorer item context menu
- testing/item/gutter - menu for a gutter decoration for a test item
- timeline/title - [Timeline view title menu](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md)
- timeline/item/context - [Timeline view item context menu](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md)
- touchBar - macOS Touch Bar
- view/title - [View title menu](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- view/item/context - [View item context menu](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
- webview/context - any [webview](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) context menu
- Any [contributed submenu](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)

In addition to a title, a contributed command can specify the icon which VS Code will show when the invoking menu item is represented as a button, for example on a title menu bar.
