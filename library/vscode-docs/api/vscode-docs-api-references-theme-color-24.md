---
title: "Theme Color: Integrated Terminal colors"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Integrated Terminal colors."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-23.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-25.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Integrated Terminal colors.

## Integrated Terminal colors

- terminal.background: The background of the Integrated Terminal's viewport.
- terminal.border: The color of the border that separates split panes within the terminal. This defaults to panel.border.
- terminal.foreground: The default foreground color of the Integrated Terminal.
- terminal.ansiBlack: 'Black' ANSI color in the terminal.
- terminal.ansiBlue: 'Blue' ANSI color in the terminal.
- terminal.ansiBrightBlack: 'BrightBlack' ANSI color in the terminal.
- terminal.ansiBrightBlue: 'BrightBlue' ANSI color in the terminal.
- terminal.ansiBrightCyan: 'BrightCyan' ANSI color in the terminal.
- terminal.ansiBrightGreen: 'BrightGreen' ANSI color in the terminal.
- terminal.ansiBrightMagenta: 'BrightMagenta' ANSI color in the terminal.
- terminal.ansiBrightRed: 'BrightRed' ANSI color in the terminal.
- terminal.ansiBrightWhite: 'BrightWhite' ANSI color in the terminal.
- terminal.ansiBrightYellow: 'BrightYellow' ANSI color in the terminal.
- terminal.ansiCyan: 'Cyan' ANSI color in the terminal.
- terminal.ansiGreen: 'Green' ANSI color in the terminal.
- terminal.ansiMagenta: 'Magenta' ANSI color in the terminal.
- terminal.ansiRed: 'Red' ANSI color in the terminal.
- terminal.ansiWhite: 'White' ANSI color in the terminal.
- terminal.ansiYellow: 'Yellow' ANSI color in the terminal.
- terminal.selectionBackground: The selection background color of the terminal.
- terminal.selectionForeground: The selection foreground color of the terminal. When this is null the selection foreground will be retained and have the minimum contrast ratio feature applied.
- terminal.inactiveSelectionBackground: The selection background color of the terminal when it does not have focus.
- terminal.findMatchBackground: Color of the current search match in the terminal. The color must not be opaque so as not to hide underlying terminal content.
- terminal.findMatchBorder: Border color of the current search match in the terminal.

## Integrated Terminal colors (cont. 1)

- terminal.findMatchHighlightBackground: Color of the other search matches in the terminal. The color must not be opaque so as not to hide underlying terminal content.
- terminal.findMatchHighlightBorder: Border color of the other search matches in the terminal.
- terminal.hoverHighlightBackground: Color of the highlight when hovering a link in the terminal.
- terminalCursor.background: The background color of the terminal cursor. Allows customizing the color of a character overlapped by a block cursor.
- terminalCursor.foreground: The foreground color of the terminal cursor.
- terminal.dropBackground: The background color when dragging on top of terminals. The color should have transparency so that the terminal contents can still shine through.
- terminal.tab.activeBorder: Border on the side of the terminal tab in the panel. This defaults to tab.activeBorder.
- terminalCommandDecoration.defaultBackground: The default terminal command decoration background color.
- terminalCommandDecoration.successBackground: The terminal command decoration background color for successful commands.
- terminalCommandDecoration.errorBackground: The terminal command decoration background color for error commands.
- terminalOverviewRuler.cursorForeground: The overview ruler cursor color.
- terminalOverviewRuler.findMatchForeground: Overview ruler marker color for find matches in the terminal.
- terminalStickyScroll.background: The background color of the sticky scroll overlay in the terminal.
- terminalStickyScroll.border: The border of the sticky scroll overlay in the terminal.
- terminalStickyScrollHover.background: The background color of the sticky scroll overlay in the terminal when hovered.
- terminal.initialHintForeground: Foreground color of the terminal initial hint.
- terminalOverviewRuler.border: The overview ruler left-side border color.

## Integrated Terminal colors (cont. 2)

- terminalCommandGuide.foreground: The foreground color of the terminal command guide that appears to the left of a command and its output on hover.
