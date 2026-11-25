---
title: "Theme Color: Editor Groups & Tabs (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Editor Groups & Tabs (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-7.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-9.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Editor Groups & Tabs (cont. 2).

## Editor Groups & Tabs (cont. 2)

- tab.unfocusedHoverBackground: Tab background color in an unfocused group when hovering
- tab.hoverForeground: Tab foreground color when hovering
- tab.unfocusedHoverForeground: Tab foreground color in an unfocused group when hovering
- tab.hoverBorder: Border to highlight tabs when hovering
- tab.unfocusedHoverBorder: Border to highlight tabs in an unfocused group when hovering
- tab.activeModifiedBorder: Border on the top of modified (dirty) active tabs in an active group.
- tab.inactiveModifiedBorder: Border on the top of modified (dirty) inactive tabs in an active group.
- tab.unfocusedActiveModifiedBorder: Border on the top of modified (dirty) active tabs in an unfocused group.
- tab.unfocusedInactiveModifiedBorder: Border on the top of modified (dirty) inactive tabs in an unfocused group.
- editorPane.background: Background color of the editor pane visible on the left and right side of the centered editor layout.
- sideBySideEditor.horizontalBorder: Color to separate two editors from each other when shown side by side in an editor group from top to bottom.
- sideBySideEditor.verticalBorder: Color to separate two editors from each other when shown side by side in an editor group from left to right.

## Editor colors

The most prominent editor colors are the token colors used for syntax highlighting and are based on the language grammar installed. These colors are defined by the Color Theme but can also be customized with the editor.tokenColorCustomizations setting. See [Customize a Color Theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) for details on updating a Color Theme and the available token types.

All other editor colors are listed here:

- editor.background: Editor background color.
- editor.foreground: Editor default foreground color.
- editorLineNumber.foreground: Color of editor line numbers.
- editorLineNumber.activeForeground: Color of the active editor line number.
- editorLineNumber.dimmedForeground: Color of the final editor line when editor.renderFinalNewline is set to dimmed.
- editorCursor.background: The background color of the editor cursor. Allows customizing the color of a character overlapped by a block cursor.
- editorCursor.foreground: Color of the editor cursor.
- editorMultiCursor.primary.foreground: Color of the primary editor cursor when multiple cursors are present.
- editorMultiCursor.primary.background: The background color of the primary editor cursor when multiple cursors are present. Allows customizing the color of a character overlapped by a block cursor.
- editorMultiCursor.secondary.foreground: Color of secondary editor cursors when multiple cursors are present.
- editorMultiCursor.secondary.background: The background color of secondary editor cursors when multiple cursors are present. Allows customizing the color of a character overlapped by a block cursor.
- editor.placeholder.foreground: Foreground color of the placeholder text in the editor.
- editor.compositionBorder: The border color for an IME composition.

Selection colors are visible when selecting one or more characters. In addition to the selection also all regions with the same content are highlighted.

selection highlight
