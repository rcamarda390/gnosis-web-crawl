---
title: "Terminal Advanced"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/advanced.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Advanced."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced-2.md
---

# Terminal Advanced

> Source: https://code.visualstudio.com/docs/terminal/advanced.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Advanced.

Visual Studio Code's integrated terminal has many advanced features and settings, such as Unicode and emoji support, custom keyboard shortcuts, and automatic replies. This topic explains these advanced features in detail. If you are new to VS Code or the integrated terminal, you may want to review the [Terminal Basics](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) topic first.

## Persistent sessions

The terminal supports two different types of persistent sessions:

* Process reconnection: When reloading a window (for example, after installing an extension), reconnect to the previous process and restore its content.
* Process revive: When restarting VS Code, a terminal's content is restored and the process is relaunched using its original environment.

Both of these persistent sessions can be disabled by setting setting(terminal.integrated.enablePersistentSessions) to false, and the amount of scrollback restored is controlled by thesetting(terminal.integrated.persistentSessionScrollback) setting. Process revive can be configured independently with setting(terminal.integrated.persistentSessionReviveProcess).

### Moving terminals between windows

Terminal tabs can be dragged and dropped between VS Code windows. This can also be done manually through the Command Palette and the Terminal: Detach Session and Terminal: Attach to Session commands.

### Configure terminal visibility

When opening a window, if the terminal view is visible it will either reconnect to the terminal using persistent sessions, or create a new shell. This behavior can be fine-tuned with the setting(terminal.integrated.hideOnStartup) setting.

* never (default): Never hide the terminal view on startup.
* whenEmpty: Only hide the terminal when there are no persistent sessions restored.
* always: Always hide the terminal, even when there are persistent sessions restored.

The setting(terminal.integrated.hideOnLastClosed) setting is also available to override the default behavior of closing the terminal view when the last terminal is closed.

## Keyboard shortcuts and the shell

As an embedded application, the integrated terminal should intercept some, but not all, keyboard shortcuts dispatched within VS Code.

The configurable setting(terminal.integrated.commandsToSkipShell) setting determines which command's keyboard shortcuts should always "skip the shell" and instead be handled by VS Code's keyboard shortcut system. By default, it contains a hard-coded list of commands that are integral to the VS Code experience but you can add or remove specific commands:

```jsonc
{
  "terminal.integrated.commandsToSkipShell": [
    // Ensure the toggle sidebar visibility keyboard shortcut skips the shell
    "workbench.action.toggleSidebarVisibility",
    // Send quick open's keyboard shortcut to the shell
    "-workbench.action.quickOpen",
  ]
}
```

Look at the setting(terminal.integrated.commandsToSkipShell) setting details to see the complete list of default commands.

>Tip: setting(terminal.integrated.sendKeybindingsToShell) can be configured to override setting(terminal.integrated.commandsToSkipShell) and dispatch most keyboard shortcuts to the shell. Note that this will disable keyboard shortcuts like kbstyle(Ctrl+F) to open [find](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) though.

## Chords

Chord keyboard shortcuts are made up of two keyboard shortcuts, for example kbstyle(Ctrl+K) followed by kbstyle(Ctrl+C) to change the line to a comment. Chords always skip the shell by default but can be disabled with setting(terminal.integrated.allowChords).
