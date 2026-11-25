---
title: "Keyboard shortcuts for Visual Studio Code: Troubleshooting keyboard shortcuts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/keybindings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Keyboard shortcuts for Visual Studio Code: Troubleshooting keyboard shortcuts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-3.md
---

# Keyboard shortcuts for Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/keybindings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Keyboard shortcuts for Visual Studio Code: Troubleshooting keyboard shortcuts.

## Troubleshooting keyboard shortcuts

To troubleshoot keyboard shortcut problems, you can execute the command Developer: Toggle Keyboard Shortcuts Troubleshooting. This activates logging of dispatched keyboard shortcuts and opens the Output panel with the corresponding log file.

You can then press your desired keyboard shortcut and check what keyboard shortcut VS Code detects and what command is invoked.

For example, when pressing cmd+/ in a code editor on macOS, the logging output would be:

```
[KeybindingService]: / Received  keydown event - modifiers: [meta], code: MetaLeft, keyCode: 91, key: Meta
[KeybindingService]: | Converted keydown event - modifiers: [meta], code: MetaLeft, keyCode: 57 ('Meta')
[KeybindingService]: \ Keyboard event cannot be dispatched.
[KeybindingService]: / Received  keydown event - modifiers: [meta], code: Slash, keyCode: 191, key: /
[KeybindingService]: | Converted keydown event - modifiers: [meta], code: Slash, keyCode: 85 ('/')
[KeybindingService]: | Resolving meta+[Slash]
[KeybindingService]: \ From 2 keybinding entries, matched editor.action.commentLine, when: editorTextFocus && !editorReadonly, source: built-in.
```

In the example log, the first keydown event is for the MetaLeft key (cmd) and cannot be dispatched. The second keydown event is for the Slash key (/) and is dispatched as meta+[Slash]. There were two keyboard shortcut entries mapped from meta+[Slash] and the one that matched was for the command editor.action.commentLine, which has the when condition editorTextFocus && !editorReadonly and is a built-in keyboard shortcut entry.

## Viewing modified keyboard shortcuts

To filter the list to only show the shortcuts you have modified, select the Show User Keybindings command in the More Actions (...) menu. This applies the @source:user filter to the Keyboard Shortcuts editor (Source is 'User').

Default Keyboard Shortcuts

## Advanced customization

VS Code keeps track of the keyboard shortcuts you have customized in the keybindings.json file. For advanced customization, you can also directly modify the keybindings.json file.

To open the keybindings.json file:

* Open Keyboard Shortcuts editor, and then select the Open Keyboard Shortcuts (JSON) button on the right of the editor title bar.

Open Keyboard Shortcuts JSON button

* Alternatively, use the Open Default Keyboard Shortcuts (JSON) command in the Command Palette (kb(workbench.action.showCommands)).

### System-wide keyboard shortcuts

To run a VS Code command even when VS Code is not in focus, add "systemWide": true to a user keyboard shortcut. For example, the following keyboard shortcut opens the Agents window from any application on macOS:

```json
{
  "key": "cmd+shift+a",
  "command": "workbench.action.openAgentsWindow",
  "systemWide": true
}
```

System-wide keyboard shortcuts have the following restrictions:

* They are available only in the desktop version of VS Code.
* They apply only to user-defined keyboard shortcuts, not default or extension-contributed shortcuts.
* They support a single key combination, not chords.
* For the system-wide trigger, they ignore the when clause and remain active while VS Code is running.
* They might fail to register if the operating system or another application uses the same key combination. VS Code shows a notification when registration fails.

> [!NOTE]
> A system-wide keyboard shortcut captures its key combination from other applications while VS Code is running.

The command determines whether to bring a VS Code window to the foreground. To reveal the current window before running a command, use runCommands with workbench.action.focusWindow. For example:

```json
{
  "key": "ctrl+cmd+p",
  "command": "runCommands",
  "args": {
    "commands": [
      "workbench.action.focusWindow",
      "workbench.action.quickOpen"
    ]
  },
  "systemWide": true
}
```
