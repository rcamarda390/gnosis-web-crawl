---
title: "Theme Color: Editor colors (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Editor colors (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-12.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-14.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Editor colors (cont. 9).

## Editor colors (cont. 9)

- editorUnnecessaryCode.border: Border color of unnecessary (unused) source code in the editor.
- editorUnnecessaryCode.opacity: Opacity of unnecessary (unused) source code in the editor. For example, "#000000c0" will render the code with 75% opacity. For high contrast themes, use the "editorUnnecessaryCode.border" theme color to underline unnecessary code instead of fading it out.

The gutter contains the glyph margins and the line numbers:

- editorGutter.background: Background color of the editor gutter. The gutter contains the glyph margins and the line numbers.
- editorGutter.modifiedBackground: Editor gutter background color for lines that are modified.
- editorGutter.modifiedSecondaryBackground: Editor gutter secondary background color for lines that are modified.
- editorGutter.addedBackground: Editor gutter background color for lines that are added.
- editorGutter.addedSecondaryBackground: Editor gutter secondary background color for lines that are added.
- editorGutter.deletedBackground: Editor gutter background color for lines that are deleted.
- editorGutter.deletedSecondaryBackground: Editor gutter secondary background color for lines that are deleted.
- editorGutter.commentRangeForeground: Editor gutter decoration color for commenting ranges.
- editorGutter.commentGlyphForeground: Editor gutter decoration color for commenting glyphs.
- editorGutter.commentUnresolvedGlyphForeground: Editor gutter decoration color for commenting glyphs for unresolved comment threads.
- editorGutter.foldingControlForeground: Color of the folding control in the editor gutter.
- editorGutter.itemGlyphForeground: Editor gutter decoration color for gutter item glyphs.
- editorGutter.itemBackground: Editor gutter decoration color for gutter item background. This color should be opaque.
- editorGutter.commentDraftGlyphForeground: Editor gutter decoration color for commenting glyphs for comment threads with draft comments.

## Editor colors (cont. 10)

The editor comments widget can be seen when reviewing pull requests:

- editorCommentsWidget.resolvedBorder: Color of borders and arrow for resolved comments.
- editorCommentsWidget.unresolvedBorder: Color of borders and arrow for unresolved comments.
- editorCommentsWidget.rangeBackground: Color of background for comment ranges.
- editorCommentsWidget.rangeActiveBackground: Color of background for currently selected or hovered comment range.
- editorCommentsWidget.replyInputBackground: Background color for comment reply input box.

Editor inline edits can be seen when using Copilot to suggest the next change to make:
