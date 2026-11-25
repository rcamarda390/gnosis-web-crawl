---
title: "Keyboard shortcuts for Visual Studio Code: Common questions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/keybindings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Keyboard shortcuts for Visual Studio Code: Common questions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-6.md
---

# Keyboard shortcuts for Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/keybindings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Keyboard shortcuts for Visual Studio Code: Common questions.

## Common questions

### How can I find out what command is bound to a specific key?

In the Keyboard Shortcuts editor, you can filter on specific keystrokes to see which commands are bound to which keys. In the following screenshot, you can see that kbstyle(Ctrl+Shift+P) is bound to Show All Commands to bring up the Command Palette.

Keyboard shortcuts quick outline

### How to add a keyboard shortcut to an action, for example, add Ctrl+D to Delete Lines

Find a rule that triggers the action in the Default Keyboard Shortcuts and write a modified version of it in your keybindings.json file:

```json
// Original, in Default Keyboard Shortcuts
{ "key": "ctrl+shift+k",          "command": "editor.action.deleteLines",
                                     "when": "editorTextFocus" },
// Modified, in User/keybindings.json, Ctrl+D now will also trigger this action
{ "key": "ctrl+d",                "command": "editor.action.deleteLines",
                                     "when": "editorTextFocus" },
```

### How can I add a keyboard shortcut for only certain file types?

Use the editorLangId context key in your when clause:

```json
{ "key": "shift+alt+a",           "command": "editor.action.blockComment",
                                     "when": "editorTextFocus && editorLangId == csharp" },
```

### I have modified my keyboard shortcuts in keybindings.json; why don't they work?

The most common problem is a syntax error in the file. Otherwise, try removing the when clause or picking a different key. Unfortunately, at this point, it is a trial and error process.
