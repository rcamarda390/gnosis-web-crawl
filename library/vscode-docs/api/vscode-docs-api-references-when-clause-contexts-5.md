---
title: "when clause contexts: Available context keys (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/when-clause-contexts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use when clause contexts: Available context keys (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-6.md
---

# when clause contexts

> Source: https://code.visualstudio.com/api/references/when-clause-contexts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use when clause contexts: Available context keys (cont. 5).

## Available context keys (cont. 5)

canNavigateForward | True if it is possible to navigate forward.
canNavigateToLastEditLocation | True if it is possible to navigate to the last edit location.
Global Editor UI contexts |
textCompareEditorVisible | At least one diff (compare) editor is visible.
textCompareEditorActive | A diff (compare) editor is active.
editorIsOpen | True if one editor is open.
groupEditorsCount | Number of editors in a group.
activeEditorGroupEmpty | True if the active editor group has no editors.
activeEditorGroupIndex | A number starting from 1 reflecting the position of an editor group in the editor grid.<br>The group with index 1 will be the first in the top-left corner.
activeEditorGroupLast | Will be true for the last editor group in the editor grid.
multipleEditorGroups | True when multiple editor groups are present.
activeEditor | The identifier of the active editor in a group.
activeEditorIsDirty | True when the active editor in a group is dirty.
activeEditorIsNotPreview | True when the active editor in a group is not in preview mode.
activeEditorIsPinned | True when the active editor in a group is pinned.
inSearchEditor | True when focus is inside a search editor.
activeWebviewPanelId | The view type of the currently active [webview panel](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md); this matches the first argument to window.createWebviewPanel. See [editor title actions](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md).
activeCustomEditorId | The id of the currently active [custom editor](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md).
Configuration settings contexts |
config.editor.minimap.enabled | True when the setting editor.minimap.enabled is true.

>Note: You can use any user or workspace setting that evaluates to a boolean here with the prefix "config.".

## Visible/focused view when clause context

You can have a when clause that checks if a specific [View](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md) is visible or focused.

Context name  | True when
------------- | ----------
view.${viewId}.visible | True when specific view is visible.<br>Example: "view.workbench.explorer.fileView.visible"
focusedView | True when specific view is focused.<br>Example: "focusedView == 'workbench.explorer.fileView'"

View identifiers:

* workbench.explorer.fileView - File Explorer
* workbench.explorer.openEditorsView - Open Editors
* outline - Outline view
* timeline - Timeline view
* workbench.scm - Source Control
* workbench.scm.repositories - Source Control Repositories
* workbench.debug.variablesView - Variables
* workbench.debug.watchExpressionsView - Watch
* workbench.debug.callStackView - Call Stack
* workbench.debug.loadedScriptsView - Loaded Scripts
* workbench.debug.breakPointsView - Breakpoints
* workbench.debug.disassemblyView - Disassembly
* workbench.views.extensions.installed - Installed extensions
* extensions.recommendedList - Recommended extensions
* workbench.panel.markers.view - Problems
* workbench.panel.output - Output
* workbench.panel.repl.view - Debug Console
* terminal - Integrated Terminal
* workbench.panel.comments - Comments
