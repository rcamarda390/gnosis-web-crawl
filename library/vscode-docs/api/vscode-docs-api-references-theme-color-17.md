---
title: "Theme Color: Inline Chat colors"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Inline Chat colors."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-16.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-18.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Inline Chat colors.

## Inline Chat colors

- inlineChat.background: Background color of the interactive editor widget.
- inlineChat.foreground: Foreground color of the interactive editor widget
- inlineChat.border: Border color of the interactive editor widget.
- inlineChat.shadow: Shadow color of the interactive editor widget.
- inlineChatInput.border: Border color of the interactive editor input.
- inlineChatInput.focusBorder: Border color of the interactive editor input when focused.
- inlineChatInput.placeholderForeground: Foreground color of the interactive editor input placeholder.
- inlineChatInput.background: Background color of the interactive editor input.
- inlineChatDiff.inserted: Background color of inserted text in the interactive editor input.
- inlineChatDiff.removed: Background color of removed text in the interactive editor input.

## Panel Chat colors

- interactive.activeCodeBorder: The border color for the current interactive code cell when the editor has focus.
- interactive.inactiveCodeBorder: The border color for the current interactive code cell when the editor does not have focus.

## Editor widget colors

The Editor widget is shown in front of the editor content. Examples are the Find/Replace dialog, the suggestion widget, and the editor hover.

- editorWidget.foreground: Foreground color of editor widgets, such as find/replace.
- editorWidget.background: Background color of editor widgets, such as Find/Replace.
- editorWidget.border: Border color of the editor widget unless the widget does not contain a border or defines its own border color.
- editorWidget.resizeBorder: Border color of the resize bar of editor widgets. The color is only used if the widget chooses to have a resize border and if the color is not overridden by a widget.

- editorSuggestWidget.background: Background color of the suggestion widget.
- editorSuggestWidget.border: Border color of the suggestion widget.
- editorSuggestWidget.foreground: Foreground color of the suggestion widget.
- editorSuggestWidget.focusHighlightForeground: Color of the match highlights in the suggest widget when an item is focused.
- editorSuggestWidget.highlightForeground: Color of the match highlights in the suggestion widget.
- editorSuggestWidget.selectedBackground: Background color of the selected entry in the suggestion widget.
- editorSuggestWidget.selectedForeground: Foreground color of the selected entry in the suggest widget.
- editorSuggestWidget.selectedIconForeground: Icon foreground color of the selected entry in the suggest widget.
- editorSuggestWidgetStatus.foreground: Foreground color of the suggest widget status.

- editorHoverWidget.foreground: Foreground color of the editor hover.
- editorHoverWidget.background: Background color of the editor hover.
- editorHoverWidget.border: Border color of the editor hover.
- editorHoverWidget.highlightForeground: Foreground color of the active item in the parameter hint.
- editorHoverWidget.statusBarBackground: Background color of the editor hover status bar.
