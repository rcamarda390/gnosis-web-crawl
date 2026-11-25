---
title: "Theme Color: Activity Bar (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Activity Bar (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-7.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Activity Bar (cont. 2).

## Activity Bar (cont. 2)

- activityWarningBadge.background: Background color of the warning activity badge
- activityErrorBadge.foreground: Foreground color of the error activity badge
- activityErrorBadge.background: Background color of the error activity badge

## Profiles

- profileBadge.background: Profile badge background color. The profile badge shows on top of the settings gear icon in the activity bar.
- profileBadge.foreground: Profile badge foreground color. The profile badge shows on top of the settings gear icon in the activity bar.
- profiles.sashBorder: The color of the Profiles editor splitview sash border.

## Side Bar

The Side Bar contains views like the Explorer and Search.

- sideBar.background: Side Bar background color.
- sideBar.foreground: Side Bar foreground color. The Side Bar is the container for views like Explorer and Search.
- sideBar.border: Side Bar border color on the side separating the editor.
- sideBar.dropBackground: Drag and drop feedback color for the side bar sections. The color should have transparency so that the side bar sections can still shine through.

- sideBarTitle.foreground: Side Bar title foreground color.
- sideBarSectionHeader.background: Side Bar section header background color.
- sideBarSectionHeader.foreground: Side Bar section header foreground color.
- sideBarSectionHeader.border: Side bar section header border color.
- sideBarActivityBarTop.border: Border color between the activity bar at the top/bottom and the views.
- sideBarTitle.background: Side bar title background color. The side bar is the container for views like explorer and search.
- sideBarTitle.border: Side bar title border color on the bottom, separating the title from the views. The side bar is the container for views like explorer and search.
- sideBarStickyScroll.background: Background color of sticky scroll in the side bar.
- sideBarStickyScroll.border: Border color of sticky scroll in the side bar.
- sideBarStickyScroll.shadow: Shadow color of sticky scroll in the side bar.

## Minimap

The Minimap shows a minified version of the current file.

- minimap.findMatchHighlight: Highlight color for matches from search within files.
- minimap.selectionHighlight: Highlight color for the editor selection.
- minimap.errorHighlight: Highlight color for errors within the editor.
- minimap.warningHighlight: Highlight color for warnings within the editor.
- minimap.background: Minimap background color.
- minimap.selectionOccurrenceHighlight: Minimap marker color for repeating editor selections.
- minimap.foregroundOpacity: Opacity of foreground elements rendered in the minimap. For example, "#000000c0" will render the elements with 75% opacity.
- minimap.infoHighlight: Minimap marker color for infos.
- minimap.chatEditHighlight: Color of pending edit regions in the minimap.

- minimapSlider.background: Minimap slider background color.
- minimapSlider.hoverBackground: Minimap slider background color when hovering.
- minimapSlider.activeBackground: Minimap slider background color when clicked on.

- minimapGutter.addedBackground: Minimap gutter color for added content.
- minimapGutter.modifiedBackground: Minimap gutter color for modified content.
- minimapGutter.deletedBackground: Minimap gutter color for deleted content.
- editorMinimap.inlineChatInserted: Minimap marker color for inline chat inserted content.
