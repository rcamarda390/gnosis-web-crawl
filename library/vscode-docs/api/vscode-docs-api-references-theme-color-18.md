---
title: "Theme Color: Editor widget colors (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Editor widget colors (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-17.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-19.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Editor widget colors (cont. 1).

## Editor widget colors (cont. 1)

- editorGhostText.border: Border color of the ghost text shown by inline completion providers and the suggest preview.
- editorGhostText.background: Background color of the ghost text in the editor.
- editorGhostText.foreground: Foreground color of the ghost text shown by inline completion providers and the suggest preview.

- editorStickyScroll.background: Editor sticky scroll background color.
- editorStickyScroll.border: Border color of sticky scroll in the editor.
- editorStickyScroll.shadow:  Shadow color of sticky scroll in the editor.
- editorStickyScrollGutter.background: Background color of the gutter part of sticky scroll in the editor.
- editorStickyScrollHover.background: Editor sticky scroll on hover background color.

The Debug Exception widget is a peek view that shows in the editor when debug stops at an exception.

- debugExceptionWidget.background: Exception widget background color.
- debugExceptionWidget.border: Exception widget border color.

The editor marker view shows when navigating to errors and warnings in the editor (Go to Next Error or Warning command).

- editorMarkerNavigation.background: Editor marker navigation widget background.
- editorMarkerNavigationError.background: Editor marker navigation widget error color.
- editorMarkerNavigationWarning.background: Editor marker navigation widget warning color.
- editorMarkerNavigationInfo.background: Editor marker navigation widget info color.
- editorMarkerNavigationError.headerBackground: Editor marker navigation widget error heading background.
- editorMarkerNavigationWarning.headerBackground: Editor marker navigation widget warning heading background.
- editorMarkerNavigationInfo.headerBackground: Editor marker navigation widget info heading background.

## Peek view colors

Peek views are used to show references and declarations as a view inside the editor.

Peek view

- peekView.border: Color of the peek view borders and arrow.
- peekViewEditor.background: Background color of the peek view editor.
- peekViewEditorGutter.background: Background color of the gutter in the peek view editor.
- peekViewEditor.matchHighlightBackground: Match highlight color in the peek view editor.
- peekViewEditor.matchHighlightBorder: Match highlight border color in the peek view editor.
- peekViewResult.background: Background color of the peek view result list.
- peekViewResult.fileForeground: Foreground color for file nodes in the peek view result list.
- peekViewResult.lineForeground: Foreground color for line nodes in the peek view result list.
- peekViewResult.matchHighlightBackground: Match highlight color in the peek view result list.
- peekViewResult.selectionBackground: Background color of the selected entry in the peek view result list.
- peekViewResult.selectionForeground: Foreground color of the selected entry in the peek view result list.
- peekViewTitle.background: Background color of the peek view title area.
- peekViewTitleDescription.foreground: Color of the peek view title info.
- peekViewTitleLabel.foreground: Color of the peek view title.
- peekViewEditorStickyScroll.background: Background color of sticky scroll in the peek view editor.
- peekViewEditorStickyScrollGutter.background: Background color of the gutter part of sticky scroll in the peek view editor.

## Merge conflicts colors

Merge conflict decorations are shown when the editor contains special diff ranges.

Merge ranges
