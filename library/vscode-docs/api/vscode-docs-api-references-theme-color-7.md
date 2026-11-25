---
title: "Theme Color: Editor Groups & Tabs"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Editor Groups & Tabs."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-8.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Editor Groups & Tabs.

## Editor Groups & Tabs

Editor Groups are the containers of editors. There can be many editor groups. A Tab is the container of an editor. Multiple Tabs can be opened in one editor group.

- editorGroup.border: Color to separate multiple editor groups from each other.

editorGroup.border

- editorGroup.dropBackground: Background color when dragging editors around.

editorGroup.dropBackground

- editorGroupHeader.noTabsBackground: Background color of the editor group title header when using single Tab (set "workbench.editor.showTabs": "single").

editorGroupHeader.noTabsBackground

- editorGroupHeader.tabsBackground: Background color of the Tabs container.

editorGroupHeader.tabsBackground

- editorGroupHeader.tabsBorder: Border color below the editor tabs control when tabs are enabled.

editorGroupHeader.tabsBorder

- editorGroupHeader.border: Border color between editor group header and editor (below breadcrumbs if enabled).
- editorGroup.emptyBackground: Background color of an empty editor group.
- editorGroup.focusedEmptyBorder: Border color of an empty editor group that is focused.
- editorGroup.dropIntoPromptForeground: Foreground color of text shown over editors when dragging files. This text informs the user that they can hold shift to drop into the editor.
- editorGroup.dropIntoPromptBackground: Background color of text shown over editors when dragging files. This text informs the user that they can hold shift to drop into the editor.
- editorGroup.dropIntoPromptBorder: Border color of text shown over editors when dragging files. This text informs the user that they can hold shift to drop into the editor.

## Editor Groups & Tabs (cont. 1)

- tab.activeBackground: Active Tab background color in an active group.
- tab.unfocusedActiveBackground: Active Tab background color in an inactive editor group.
- tab.activeForeground: Active Tab foreground color in an active group.
- tab.border: Border to separate Tabs from each other.
- tab.activeBorder: Bottom border for the active tab.
- tab.selectedBorderTop: Border to the top of a selected tab. Tabs are the containers for editors in the editor area. Multiple tabs can be opened in one editor group. There can be multiple editor groups.
- tab.selectedBackground: Background of a selected tab. Tabs are the containers for editors in the editor area. Multiple tabs can be opened in one editor group. There can be multiple editor groups.
- tab.selectedForeground: Foreground of a selected tab. Tabs are the containers for editors in the editor area. Multiple tabs can be opened in one editor group. There can be multiple editor groups.
- tab.dragAndDropBorder: Border between tabs to indicate that a tab can be inserted between two tabs. Tabs are the containers for editors in the editor area. Multiple tabs can be opened in one editor group. There can be multiple editor groups.
- tab.unfocusedActiveBorder: Bottom border for the active tab in an inactive editor group.
- tab.activeBorderTop: Top border for the active tab.
- tab.unfocusedActiveBorderTop: Top border for the active tab in an inactive editor group
- tab.lastPinnedBorder: Border on the right of the last pinned editor to separate from unpinned editors.
- tab.inactiveBackground: Inactive Tab background color.
- tab.unfocusedInactiveBackground: Inactive Tab background color in an unfocused group
- tab.inactiveForeground: Inactive Tab foreground color in an active group.
- tab.unfocusedActiveForeground: Active tab foreground color in an inactive editor group.
- tab.unfocusedInactiveForeground: Inactive tab foreground color in an inactive editor group.
- tab.hoverBackground: Tab background color when hovering
