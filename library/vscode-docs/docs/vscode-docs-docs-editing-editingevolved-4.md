---
title: "Code Navigation: How can I automatically select the second entry in Quick Open instead of the first?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/editingevolved.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Code Navigation: How can I automatically select the second entry in Quick Open instead of the first?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved-3.md
---

# Code Navigation

> Source: https://code.visualstudio.com/docs/editing/editingevolved.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Code Navigation: How can I automatically select the second entry in Quick Open instead of the first?.

## How can I automatically select the second entry in Quick Open instead of the first?

With the command workbench.action.quickOpenPreviousEditor, you can have the second entry automatically selected in Quick Open. This can be useful if you want to select the previous entry from the list without having to invoke another keyboard shortcut:

```json
[
    {
        "key": "ctrl+p",
        "command": "workbench.action.quickOpenPreviousEditor"
    },
    {
        "key": "ctrl+p",
        "command": "-workbench.action.quickOpen"
    }
]
```

## How can I configure Ctrl+Tab to navigate across all editors of all groups

By default, kbstyle(Ctrl+Tab) navigates between editors of the same editor group. If you want to navigate across all opened editors in all groups, you can create keyboard shortcuts for the workbench.action.quickOpenPreviousRecentlyUsedEditor and workbench.action.quickOpenLeastRecentlyUsedEditor commands:

```json
[
    {
        "key": "ctrl+tab",
        "command": "workbench.action.quickOpenPreviousRecentlyUsedEditor",
        "when": "!inEditorsPicker"
    },
    {
        "key": "ctrl+shift+tab",
        "command": "workbench.action.quickOpenLeastRecentlyUsedEditor",
        "when": "!inEditorsPicker"
    }
]
```

## How can I navigate between recently used editors without a picker

Here is a list of commands you can use to navigate in editors without opening a picker:

Key|Command|Command ID
---|-------|----------
kb(workbench.action.openNextRecentlyUsedEditor)|Open Next Recently Used Editor|workbench.action.openNextRecentlyUsedEditor
kb(workbench.action.openPreviousRecentlyUsedEditor)|Open Previously Used Editor|workbench.action.openPreviousRecentlyUsedEditor
kb(workbench.action.openNextRecentlyUsedEditorInGroup)|Open Next Recently Used Editor in Group|workbench.action.openNextRecentlyUsedEditorInGroup
kb(workbench.action.openPreviousRecentlyUsedEditorInGroup)|Open Previously Used Editor in Group|workbench.action.openPreviousRecentlyUsedEditorInGroup
