---
title: "Keyboard shortcuts for Visual Studio Code: Removing a keyboard shortcut"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/keybindings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Keyboard shortcuts for Visual Studio Code: Removing a keyboard shortcut."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-6.md
---

# Keyboard shortcuts for Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/keybindings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Keyboard shortcuts for Visual Studio Code: Removing a keyboard shortcut.

## Removing a keyboard shortcut

To remove a keyboard shortcut, right-click on the entry in the Keyboard Shortcuts editor, and select Remove Keybinding.

To remove a keyboard shortcut by using the keybindings.json file, add a - to the command and the rule will be a removal rule.

Here is an example:

```json
// In Default Keyboard Shortcuts
...
{ "key": "tab", "command": "tab", "when": ... },
{ "key": "tab", "command": "jumpToNextSnippetPlaceholder", "when": ... },
{ "key": "tab", "command": "acceptSelectedSuggestion", "when": ... },
...

// To remove the second rule, for example, add in keybindings.json:
{ "key": "tab", "command": "-jumpToNextSnippetPlaceholder" }

```

To override a specific keyboard shortcut rule with an empty action, you can specify an empty command:

```json
// To override and disable any `tab` keyboard shortcut, for example, add in keybindings.json:
{ "key": "tab", "command": "" }
```

## Keyboard layouts

> [!NOTE]
> This section relates only to keyboard shortcuts, not to typing in the editor.

Keys are string representations for virtual keys and do not necessarily relate to the produced character when they are pressed. More precisely:

* Reference: [Virtual-Key Codes (Windows)](https://learn.microsoft.com/en-us/windows/win32/inputdev/virtual-key-codes)
* kbstyle(tab) for VK_TAB (0x09)
* kbstyle(;) for VK_OEM_1 (0xBA)
* kbstyle(=) for VK_OEM_PLUS (0xBB)
* kbstyle(,) for VK_OEM_COMMA (0xBC)
* kbstyle(-) for VK_OEM_MINUS (0xBD)
* kbstyle(.) for VK_OEM_PERIOD (0xBE)
* kbstyle(/) for VK_OEM_2 (0xBF)
* kbstyle() for VK_OEM_3 (0xC0`)
* kbstyle([) for VK_OEM_4 (0xDB)
* kbstyle(\) for VK_OEM_5 (0xDC)
* kbstyle(]) for VK_OEM_6 (0xDD)
* kbstyle(') for VK_OEM_7 (0xDE)
* etc.

Different keyboard layouts usually reposition these virtual keys or change the characters produced when they are pressed. When using a different keyboard layout than the standard US, Visual Studio Code does the following:

All the keyboard shortcuts are rendered in the UI using the current system's keyboard layout. For example, Split Editor when using a French (France) keyboard layout is now rendered as kbstyle(Ctrl+*):

render keyboard shortcut

When editing keybindings.json, VS Code highlights misleading keyboard shortcuts, those that are represented in the file with the character produced under the standard US keyboard layout, but that need pressing keys with different labels under the current system's keyboard layout. For example, here is how the default keyboard shortcut rules look like when using a French (France) keyboard layout:

keybindings.json guidance

## Keyboard layouts (cont. 1)

There is also a UI control that helps input the keyboard shortcut rule when editing keybindings.json. To launch the Define Keybinding control, press kb(editor.action.defineKeybinding). The control listens for key presses and renders the serialized JSON representation in the text box and below it, the keys that VS Code has detected under your current keyboard layout. Once you've typed the key combination you want, you can press kbstyle(Enter) and a rule snippet is inserted.

keyboard shortcut widget

> [!NOTE]
> On Linux, VS Code detects your current keyboard layout on startup, and then caches this information. We recommend that you restart VS Code when you change your keyboard layout.
