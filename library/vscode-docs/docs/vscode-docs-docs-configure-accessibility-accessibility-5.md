---
title: "Accessibility: Terminal accessibility"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Accessibility: Terminal accessibility."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-6.md
---

# Accessibility

> Source: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessibility: Terminal accessibility.

## Terminal accessibility

You can display terminal accessibility help via kb(editor.action.accessibilityHelp), which describes useful tips when using a screen reader. One tip is to use kb(workbench.action.terminal.focusAccessibleBuffer) to access the buffer in the terminal. This will automatically enter the screen reader's browse mode, depending on your screen reader, for an accessible view of the entire terminal buffer.

Use setting(editor.tabFocusMode) to control whether the terminal receives the kbstyle(Tab) key instead of the workbench, similar to the editor.

### Shell integration

The terminal has a feature called [shell integration](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md) that enables many additional features that are not found in other terminals. When using a screen reader, the [Run Recent Command](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md) and [Go to Recent Directory](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md) features are particularly useful.

Another shell integration powered command, Go to Symbol in Accessible View (kb(editor.action.accessibleViewGoToSymbol)), lets you navigate between terminal commands similar to Go to Symbol in Editor... navigation in the editor.

### Minimum contrast ratio

Set setting(terminal.integrated.minimumContrastRatio) to a number between 1 and 21 to adjust text color luminance until the desired contrast ratio is met or pure white (#FFFFFF) black (#000000) is hit.

Note that the setting(terminal.integrated.minimumContrastRatio) setting will not apply to powerline characters.

## Status bar accessibility

Once focus is in the Status bar via Focus Next Part (kb(workbench.action.focusNextPart)), you can use arrow navigation to move focus between Status bar entries.

### Diff editor accessibility

There is an Accessible Diff Viewer in the Diff editor that presents changes in a unified patch format. You can navigate between changes with Go to Next Difference (kb(editor.action.accessibleDiffViewer.next)) and Go to Previous Difference (kb(editor.action.accessibleDiffViewer.prev)). Navigate lines with the arrow keys and press kbstyle(Enter) to jump back in the Diff editor and the selected line.

## Debugger accessibility

The VS Code debugger UI is user accessible and has the following features:

* Debug state changes are read out (for example, 'started', 'breakpoint hit', 'terminated', ...).
* All debug actions are keyboard accessible.
* Both the Run and Debug view and Debug Console support Tab navigation.
* Debug hover is keyboard accessible (kb(editor.action.showHover)).
* Keyboard shortcuts can be created to set focus to each debugger area.
* While debugging and with the focus in an editor, invoking the Debug: Add to Watch command announces the variable's value.

## Accessibility Signals

Accessibility signals indicate if the current line has certain markers such as: errors, warnings, breakpoints, folded text regions or inline suggestions.

They are played when the primary cursor changes its line or the first time a marker is added to the current line. Accessibility Signal sounds and announcements may be enabled automatically when a screen reader is attached and can be controlled by the settings accessibility.signals.*.

The command Help: List Signal Sounds lists all available sounds, lets you hear each as you move through the list, and allows for configuring their enabled/disabled status.

The Confetti signal provides an audio cue when chat thumbs-up feedback displays confetti or when you mark a session as done in the Agents window. Configure it with setting(accessibility.signals.confetti).

Aria announcements also inform screen reader and braille users that certain markers have been hit. The command Help: List Signal Announcements informs the user of which are available and allows for configuring their enabled/disabled status.

## Hover accessibility

Some hovers cannot be hovered normally, which makes them hard to use with screen magnifiers. To work around this, hold the kbstyle(Alt) or kbstyle(Option) key while a hover is active to "lock" it in place so that it won't hide when hovered. Release the key to unlock the hover.
