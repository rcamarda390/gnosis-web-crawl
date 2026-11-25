---
title: "Terminal Advanced: macOS clear screen"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/advanced.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Advanced: macOS clear screen."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced-3.md
---

# Terminal Advanced

> Source: https://code.visualstudio.com/docs/terminal/advanced.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Advanced: macOS clear screen.

## macOS clear screen

On macOS, kbstyle(Cmd+K) is a common keyboard shortcuts in terminals to clear the screen so VS Code also respects that, which means kbstyle(Cmd+K) chords will not work. kbstyle(Cmd+K) chords can be enabled by [removing the clear keyboard shortcut](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md):

```json
{
    "key": "cmd+k",
    "command": "-workbench.action.terminal.clear"
}
```

Additionally, this keyboard shortcut will be overridden automatically if any extensions contribute kbstyle(Cmd+K) keyboard shortcuts due to how keyboard shortcut priority works. To re-enable the kbstyle(Cmd+K) clear keyboard shortcut in this case, you can redefine it in user keyboard shortcuts, which have a higher priority than extension keyboard shortcuts:

```json
{
    "key": "cmd+k",
    "command": "workbench.action.terminal.clear",
    "when": "terminalFocus && terminalHasBeenCreated || terminalFocus && terminalProcessSupported"
}
```

## Mnemonics

Using mnemonics to access VS Code's menu (for example, kbstyle(Alt+F) for File menu) is disabled by default in the terminal as these key events are often important hotkeys in shells. Set setting(terminal.integrated.allowMnemonics) to enable mnemonics, but note that this will disallow any kbstyle(Alt) key events to go to the shell. This setting does nothing on macOS.

## Custom sequence keyboard shortcuts

The workbench.action.terminal.sendSequence command can be used to send a specific sequence of text to the terminal, including escape sequences that are interpreted specially by the shell. The command enables you to send Arrow keys, kbstyle(Enter), cursor moves, and more. Run this command via the Command Palette, which allows for manual input, but it's most useful when you assign a custom keyboard shortcut with arguments.

For example, the sequence below jumps over the word to the left of the cursor (kbstyle(Ctrl+Left)) and then presses kbstyle(Backspace):

```jsonc
{
  "key": "ctrl+u",
  "command": "workbench.action.terminal.sendSequence",
  "args": {
    "text": "\u001b[1;5D\u007f"
  }
}
```

This feature supports [variable substitution](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md).

The sendSequence command only works with the \u0000 format for using characters via their character code (not \x00). Read more about these hex codes and terminal sequences in the following resources:

* [XTerm Control Sequences](https://invisible-island.net/xterm/ctlseqs/ctlseqs.html)
* [List of C0 and C1 control codes](https://github.com/xtermjs/xterm.js/blob/0e45909c7e79c83452493d2cd46d99c0a0bb585f/src/common/data/EscapeSequences.ts)

## Send a custom signal

The workbench.action.terminal.sendSignal command can be used to send an arbitrary signal to the foreground process in the active terminal.

For example, the below keybinding will send SIGTERM, causing it to terminate gracefully.

```jsonc
{
  "key": "ctrl+shift+/",
  "command": "workbench.action.terminal.sendSignal",
  "args": {
    "signal": "SIGTERM"
  }
}
```

## Confirmation dialogs

In order to avoid unnecessary output and user prompts, the terminal does not show warning dialogs when processes exit. If warnings are desirable, they can be configured with the following settings:

* setting(terminal.integrated.confirmOnExit) - Controls whether to confirm when the window closes if there are active terminal sessions.
* setting(terminal.integrated.confirmOnKill) - Controls whether to confirm killing terminals when they have child processes.
* setting(terminal.integrated.showExitAlert) - Controls whether to show the alert "The terminal process terminated with exit code" when exit code is non-zero.
