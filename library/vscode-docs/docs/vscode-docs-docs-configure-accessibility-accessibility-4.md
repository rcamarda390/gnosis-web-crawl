---
title: "Accessibility: Screen readers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Accessibility: Screen readers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-5.md
---

# Accessibility

> Source: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessibility: Screen readers.

## Screen readers

VS Code supports screen readers in the editor using a strategy based on text pagination. The following screen readers have been tested:

* Windows: [NVDA](https://www.nvaccess.org) and [JAWS](https://www.freedomscientific.com/products/software/jaws)
* macOS: [VoiceOver](https://support.apple.com/guide/voiceover/welcome/mac)
* Linux: [Orca](https://help.gnome.org/users/orca/stable/)

> For NVDA, we recommend that you stay in focus mode and use the hotkeys to navigate, instead of using browse mode.

The Go to Next/Previous Error or Warning actions (kb(editor.action.marker.nextInFiles) and kb(editor.action.marker.prevInFiles)) allow screen readers to announce the error and warning messages.

When suggestions pop up, they are announced to screen readers. Navigate the suggestions using kbstyle(Ctrl+Up) and kbstyle(Ctrl+Down) and dismiss them with kbstyle(Shift+Escape). If suggestions get in your way, you can turn them off with the setting(editor.quickSuggestions) setting.

In the diff view pane, the Go to Next/Previous Difference actions (kb(editor.action.accessibleDiffViewer.next) and kb(editor.action.accessibleDiffViewer.prev)) will show the Accessible Diff Viewer with diffs presented in a unified patch format. Navigate through the unchanged, inserted, or deleted lines with kbstyle(Up) and kbstyle(Down). Press kbstyle(Enter) to return focus to the modified pane of the diff editor at the selected line number (or the closest line number that still exists, if a deleted line is selected). Use kbstyle(Escape) or kbstyle(Shift+Escape) to dismiss the Accessible Diff Viewer.

## Screen reader mode

When VS Code detects that a screen reader is being used, it goes into an optimized screen reader mode for UI such as the editor and Integrated Terminal. The Status Bar displays Screen Reader Optimized in the lower right. In the Agents window, the Screen Reader Optimized badge appears in the title bar. Select either indicator or run the Toggle Screen Reader Accessibility Mode command to turn off screen reader mode.

Screenshot showing the Screen Reader Optimized status bar item and notification to turn off screen reader mode.

Some features, such as folding and minimap (code overview), are disabled when in screen reader mode. You can control whether VS Code uses screen reader mode with the Editor: Accessibility Support setting (setting(editor.accessibilitySupport)) and the values are on, off, or the default auto that automatically detects a screen reader through querying the platform.

## Resize table columns via the keyboard

The list.resizeColumn command enables you to resize columns by using the keyboard. You can assign a keyboard shortcut to trigger this command.

When you trigger this command, select the column you want to resize, and provide a percentage of the width you want to set. The following video shows how to apply this to resize a column in the Keyboard Shortcuts editor.

<video src="images/accessibility/resize-columns.mp4" title="Resize columns in the Keyboard Shortcuts editor via the keyboard." autoplay loop controls muted></video>

## Accessible View

Run the command Open Accessible View kb(editor.action.accessibleView) to display an Accessible View and inspect content character by character, line by line. The Accessible View is currently available for hovers, notifications, comments, notebook output, terminal output, chat responses, inline completions, debug console output, and more.

## Input control and result navigation

Navigating between an input control (for example, search or filter input) and its results is consistent across the Extensions view, the Keyboard Shortcuts editor, and the Comments, Problems, and Debug Console panels using (kb(widgetNavigation.focusNext)) and (kb(widgetNavigation.focusPrevious)).
