---
title: "Theme Color: Extensions colors"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color: Extensions colors."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-22.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-24.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color: Extensions colors.

## Extensions colors

- extensionButton.prominentForeground: Extension view button foreground color (for example Install button).
- extensionButton.prominentBackground: Extension view button background color.
- extensionButton.prominentHoverBackground: Extension view button background hover color.
- extensionButton.background: Button background color for extension actions.
- extensionButton.foreground: Button foreground color for extension actions.
- extensionButton.hoverBackground: Button background hover color for extension actions.
- extensionButton.separator: Button separator color for extension actions.
- extensionButton.border: Button border color for extension actions.
- extensionBadge.remoteBackground: Background color for the remote badge in the extensions view.
- extensionBadge.remoteForeground: Foreground color for the remote badge in the extensions view.
- extensionIcon.starForeground: The icon color for extension ratings.
- extensionIcon.verifiedForeground: The icon color for extension verified publisher.
- extensionIcon.preReleaseForeground: The icon color for pre-release extension.
- extensionIcon.sponsorForeground: The icon color for extension sponsor.
- extensionIcon.privateForeground: The icon color for private extensions.
- mcpIcon.starForeground: The icon color for mcp starred.

## Quick picker colors

- pickerGroup.border: Quick picker (Quick Open) color for grouping borders.
- pickerGroup.foreground: Quick picker (Quick Open) color for grouping labels.
- quickInput.background: Quick input background color. The quick input widget is the container for views like the color theme picker.
- quickInput.foreground: Quick input foreground color. The quick input widget is the container for views like the color theme picker.
- quickInputList.focusBackground: Quick picker background color for the focused item.
- quickInputList.focusForeground: Quick picker foreground color for the focused item.
- quickInputList.focusIconForeground: Quick picker icon foreground color for the focused item.
- quickInputTitle.background: Quick picker title background color. The quick picker widget is the container for pickers like the Command Palette.

## Keybinding label colors

Keybinding labels are shown when there is a keybinding associated with a command. An example of the keybinding label can be seen in the Command Palette:

Keybinding label

Usages of the keybinding label include (but are not limited to):

- The Command Palette
- The Keyboard Shortcuts editor
- The Keyboard Shortcuts recorder modal
- The "feature contribution" section of an extension's marketplace page

The following customizations are available:

- keybindingLabel.background: Keybinding label background color. The keybinding label is used to represent a keyboard shortcut.
- keybindingLabel.foreground: Keybinding label foreground color. The keybinding label is used to represent a keyboard shortcut.
- keybindingLabel.border: Keybinding label border color. The keybinding label is used to represent a keyboard shortcut.
- keybindingLabel.bottomBorder: Keybinding label border bottom color. The keybinding label is used to represent a keyboard shortcut.

## Keyboard shortcut table colors

- keybindingTable.headerBackground: Background color for the keyboard shortcuts table header.
- keybindingTable.rowsBackground: Background color for the keyboard shortcuts table alternating rows.
