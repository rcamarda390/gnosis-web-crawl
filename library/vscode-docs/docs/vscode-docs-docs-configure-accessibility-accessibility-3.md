---
title: "Accessibility: Keyboard navigation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Accessibility: Keyboard navigation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-4.md
---

# Accessibility

> Source: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessibility: Keyboard navigation.

## Keyboard navigation

VS Code provides an exhaustive list of commands in the Command Palette (kb(workbench.action.showCommands)) so that you can use VS Code without a mouse. Press kb(workbench.action.showCommands), then type a command name (for example 'git') to filter the list of commands.

VS Code also has many preset keyboard shortcuts for commands.

Key bindings for commands are displayed at the end of the command palette entry

You can also set your own keyboard shortcuts. File > Preferences > Keyboard Shortcuts (kb(workbench.action.openGlobalKeybindings)) opens the Keyboard Shortcuts editor, where you can discover and modify keyboard shortcuts for VS Code actions. See [Key Bindings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) for more details on customizing or adding your own keyboard shortcuts.

For quick navigation across the workbench, we recommend using Focus Next Part (kb(workbench.action.focusNextPart)) and Focus Previous Part (kb(workbench.action.focusPreviousPart)) commands.

### Anchor selection

To make it easier to start and end selections with the keyboard, there are four commands: Set Selection Anchor (kb(editor.action.setSelectionAnchor)), Select From Anchor to Cursor (kb(editor.action.selectFromAnchorToCursor)), Cancel Selection Anchor (kb(editor.action.cancelSelectionAnchor)) and Go to Selection Anchor.

## Tab navigation

You can use the kbstyle(Tab) key to navigate between UI controls in VS Code. Use kbstyle(Shift+Tab) to tab in reverse order. As you tab through the UI controls, an indicator will appear around each UI element when it has focus.

All elements in the workbench support tab navigation. To avoid having too many tab stops, workbench toolbars and tab lists each have only one. Once a toolbar or a tab list has focus, you can use the arrow keys to navigate within them.

> Note: Tab navigation goes in the visually natural order, with the exception of WebViews (like Markdown preview). For WebViews, we recommend using the kb(workbench.action.focusNextPart) and kb(workbench.action.focusPreviousPart) commands to navigate between the WebViews and the rest of the workbench. Alternatively, you can use one of many Focus Editor commands.

## Tab trapping

By default, pressing kbstyle(Tab) within a source code file inserts the Tab character (or spaces depending on your indentation setting) and does not leave the open file. You can toggle kbstyle(Tab) trapping with kb(editor.action.toggleTabFocusMode), and subsequent kbstyle(Tab) keys will move focus out of the file.  When default kbstyle(Tab) trapping is off, you will see a Tab moves focus indicator in the Status Bar.

Tab trapping also exists in the integrated terminal. The default behavior for the feature can be configured with setting(editor.tabFocusMode).

A Tab moves focus status bar item shows when the mode is active

You can also toggle kbstyle(Tab) trapping on and off from the Command Palette (kb(workbench.action.showCommands)) with the Toggle Tab Key Moves Focus action.

Read-only files never trap the kbstyle(Tab) key. The Integrated Terminal panel respects the kbstyle(Tab) trapping mode and can be toggled with kb(editor.action.toggleTabFocusMode).
