---
title: "Theme Color: Editor colors (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Editor colors (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-8.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-10.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Editor colors (cont. 1).

## Editor colors (cont. 1)

- editor.selectionBackground: Color of the editor selection.
- editor.selectionForeground: Color of the selected text for high contrast.
- editor.inactiveSelectionBackground: Color of the selection in an inactive editor. The color must not be opaque so as not to hide underlying decorations.
- editor.selectionHighlightBackground: Color for regions with the same content as the selection. The color must not be opaque so as not to hide underlying decorations.
- editor.selectionHighlightBorder: Border color for regions with the same content as the selection.

Word highlight colors are visible when the cursor is inside a symbol or a word. Depending on the language support available for the file type, all matching references and declarations are highlighted and read and write accesses get different colors. If document symbol language support is not available, this falls back to word highlighting.

occurrences

- editor.wordHighlightBackground: Background color of a symbol during read-access, for example when reading a variable. The color must not be opaque so as not to hide underlying decorations.
- editor.wordHighlightBorder: Border color of a symbol during read-access, for example when reading a variable.
- editor.wordHighlightStrongBackground: Background color of a symbol during write-access, for example when writing to a variable. The color must not be opaque so as not to hide underlying decorations.
- editor.wordHighlightStrongBorder: Border color of a symbol during write-access, for example when writing to a variable.
- editor.wordHighlightTextBackground: Background color of a textual occurrence for a symbol. The color must not be opaque so as not to hide underlying decorations.
- editor.wordHighlightTextBorder: Border color of a textual occurrence for a symbol.

Find colors depend on the current find string in the Find/Replace dialog.

Find matches

## Editor colors (cont. 2)

- editor.findMatchBackground: Color of the current search match.
- editor.findMatchForeground: Text color of the current search match.
- editor.findMatchHighlightForeground: Foreground color of the other search matches.
- editor.findMatchHighlightBackground: Color of the other search matches. The color must not be opaque so as not to hide underlying decorations.
- editor.findRangeHighlightBackground: Color the range limiting the search (Enable 'Find in Selection' in the find widget). The color must not be opaque so as not to hide underlying decorations.
- editor.findMatchBorder: Border color of the current search match.
- editor.findMatchHighlightBorder: Border color of the other search matches.
- editor.findRangeHighlightBorder: Border color the range limiting the search (Enable 'Find in Selection' in the find widget).

Search colors are used in the search viewlet's global search results.

Search Results

- search.resultsInfoForeground: Color of the text in the search viewlet's completion message. For example, this color is used in the text that says "{x} results in {y} files".

Search Editor colors highlight results in a Search Editor. This can be configured separately from other find matches in order to better differentiate between different classes of match in the same editor.

Search Editor Matches

- searchEditor.findMatchBackground: Color of the editor's results.
- searchEditor.findMatchBorder: Border color of the editor's results.
- searchEditor.textInputBorder: Search editor text input box border.

The hover highlight is shown behind the symbol for which a hover is shown.

Hover Highlight

- editor.hoverHighlightBackground: Highlight below the word for which a hover is shown. The color must not be opaque so as not to hide underlying decorations.

The current line is typically shown as either background highlight or a border (not both).

Line Highlight
