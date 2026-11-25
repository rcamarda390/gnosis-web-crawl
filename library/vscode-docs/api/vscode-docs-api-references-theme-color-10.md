---
title: "Theme Color: Editor colors (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Editor colors (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-9.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-11.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Editor colors (cont. 3).

## Editor colors (cont. 3)

- editor.lineHighlightBackground: Background color for the highlight of line at the cursor position.
- editor.inactiveLineHighlightBackground: Background color for the highlight of line at the cursor position when the editor is not focused.
- editor.lineHighlightBorder: Background color for the border around the line at the cursor position.

The color for unicode highlights

- editorUnicodeHighlight.border: Border color used to highlight unicode characters.
- editorUnicodeHighlight.background: Background color used to highlight unicode characters.

The link color is visible when clicking on a link.

Link

- editorLink.activeForeground: Color of active links.

The range highlight is visible when selecting a search result.

Range Highlight

- editor.rangeHighlightBackground: Background color of highlighted ranges, used by Quick Open, Symbol in File and Find features. The color must not be opaque so as not to hide underlying decorations.
- editor.rangeHighlightBorder: Background color of the border around highlighted ranges.

The symbol highlight is visible when navigating to a symbol via a command such as Go to Definition.

- editor.symbolHighlightBackground: Background color of highlighted symbol. The color must not be opaque so as not to hide underlying decorations.
- editor.symbolHighlightBorder: Background color of the border around highlighted symbols.

To see the editor white spaces, enable Toggle Render Whitespace.

- editorWhitespace.foreground: Color of whitespace characters in the editor.

To see the editor indent guides, set "editor.guides.indentation": true and "editor.guides.highlightActiveIndentation": true.

## Editor colors (cont. 4)

- editorIndentGuide.background: Color of the editor indentation guides.
- editorIndentGuide.background1: Color of the editor indentation guides (1).
- editorIndentGuide.background2: Color of the editor indentation guides (2).
- editorIndentGuide.background3: Color of the editor indentation guides (3).
- editorIndentGuide.background4: Color of the editor indentation guides (4).
- editorIndentGuide.background5: Color of the editor indentation guides (5).
- editorIndentGuide.background6: Color of the editor indentation guides (6).
- editorIndentGuide.activeBackground: Color of the active editor indentation guide.
- editorIndentGuide.activeBackground1: Color of the active editor indentation guides (1).
- editorIndentGuide.activeBackground2: Color of the active editor indentation guides (2).
- editorIndentGuide.activeBackground3: Color of the active editor indentation guides (3).
- editorIndentGuide.activeBackground4: Color of the active editor indentation guides (4).
- editorIndentGuide.activeBackground5: Color of the active editor indentation guides (5).
- editorIndentGuide.activeBackground6: Color of the active editor indentation guides (6).

To see the editor inline hints, set "editor.inlineSuggest.enabled": true.

- editorInlayHint.background: Background color of inline hints.
- editorInlayHint.foreground: Foreground color of inline hints.
- editorInlayHint.typeForeground: Foreground color of inline hints for types
- editorInlayHint.typeBackground: Background color of inline hints for types
- editorInlayHint.parameterForeground: Foreground color of inline hints for parameters
- editorInlayHint.parameterBackground: Background color of inline hints for parameters

To see editor rulers, define their location with "editor.rulers"

- editorRuler.foreground: Color of the editor rulers.

- editor.linkedEditingBackground: Background color when the editor is in linked editing mode.

CodeLens:

CodeLens

- editorCodeLens.foreground: Foreground color of an editor CodeLens.
