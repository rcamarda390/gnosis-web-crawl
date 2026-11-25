---
title: "Keyboard shortcuts for Visual Studio Code: Keyboard rules"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/keybindings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Keyboard shortcuts for Visual Studio Code: Keyboard rules."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-4.md
---

# Keyboard shortcuts for Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/keybindings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Keyboard shortcuts for Visual Studio Code: Keyboard rules.

## Keyboard rules

A keyboard shortcut configuration in VS Code is also known as a _keyboard rule_. Each rule consists of the following attributes:

* key: describes the pressed key(s), for example kb(actions.find).
* command: the identifier of the VS Code command to execute, for example workbench.view.explorer to open the Explorer view.
* when: (optional) clause containing a boolean expression that is evaluated depending on the current context.
* systemWide: (optional) boolean that registers a system-wide keyboard shortcut.

Chords (two separate keypress actions) are described by separating the two keypresses with a space. For example, kbstyle(Ctrl+K Ctrl+C).

When a key is pressed, the following evaluation rules are applied:

* Rules are evaluated from bottom to top.
* The first rule that matches both the key and when clause, is accepted.
* If a rule is found, no more rules are processed.
* If a rule is found and has a command set, the command is executed.

The additional keybindings.json rules are appended at runtime to the bottom of the default rules, thus allowing them to overwrite the default rules. The keybindings.json file is watched by VS Code, so editing it while VS Code is running will update the rules at run-time.

The keyboard shortcuts dispatching is done by analyzing a list of rules that are expressed in JSON. Here are some examples:

## Keyboard rules (cont. 1)

```json
// Keyboard shortcuts that are active when the focus is in the editor
{ "key": "home",            "command": "cursorHome",                  "when": "editorTextFocus" },
{ "key": "shift+home",      "command": "cursorHomeSelect",            "when": "editorTextFocus" },

// Keyboard shortcuts that are complementary
{ "key": "f5",              "command": "workbench.action.debug.continue", "when": "inDebugMode" },
{ "key": "f5",              "command": "workbench.action.debug.start",    "when": "!inDebugMode" },

// Global keyboard shortcuts
{ "key": "ctrl+f",          "command": "actions.find" },
{ "key": "alt+left",        "command": "workbench.action.navigateBack" },
{ "key": "alt+right",       "command": "workbench.action.navigateForward" },

// Global keyboard shortcuts using chords (two separate keypress actions)
{ "key": "ctrl+k enter",    "command": "workbench.action.keepEditor" },
{ "key": "ctrl+k ctrl+w",   "command": "workbench.action.closeAllEditors" },
```

## Accepted keys

The key is made up of modifiers and the key itself.

The following modifiers are accepted:

| Platform | Modifiers |
| -- | --------- |
| macOS | kbstyle(Ctrl+), kbstyle(Shift+), kbstyle(Alt+), kbstyle(Cmd+) |
| Windows | kbstyle(Ctrl+), kbstyle(Shift+), kbstyle(Alt+), kbstyle(Win+) |
| Linux | kbstyle(Ctrl+), kbstyle(Shift+), kbstyle(Alt+), kbstyle(Meta+) |

The following keys are accepted:

* kbstyle(f1-f19), kbstyle(a-z), kbstyle(0-9)
* kbstyle(), kbstyle(-), kbstyle(=), kbstyle([), kbstyle(]), kbstyle(\), kbstyle(;), kbstyle('), kbstyle(,), kbstyle(.), kbstyle(/)`
* kbstyle(left), kbstyle(up), kbstyle(right), kbstyle(down), kbstyle(pageup), kbstyle(pagedown), kbstyle(end), kbstyle(home)
* kbstyle(tab), kbstyle(enter), kbstyle(escape), kbstyle(space), kbstyle(backspace), kbstyle(delete)
* kbstyle(pausebreak), kbstyle(capslock), kbstyle(insert)
* kbstyle(numpad0-numpad9), kbstyle(numpad_multiply), kbstyle(numpad_add), kbstyle(numpad_separator)
* kbstyle(numpad_subtract), kbstyle(numpad_decimal), kbstyle(numpad_divide)
