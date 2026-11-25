---
title: "Terminal Basics: How can I configure Cmd+. to map to Ctrl+C like macOS' built-in terminal?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/basics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Basics: How can I configure Cmd+. to map to Ctrl+C like macOS' built-in terminal?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-7.md
---

# Terminal Basics

> Source: https://code.visualstudio.com/docs/terminal/basics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Basics: How can I configure Cmd+. to map to Ctrl+C like macOS' built-in terminal?.

## How can I configure Cmd+. to map to Ctrl+C like macOS' built-in terminal?

The macOS default terminal uses kbstyle(Cmd+.) to perform the same as kbstyle(Ctrl+C). To get this behavior in VS Code, add this [custom keyboard shortcut](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md):

```json
{
  "key": "cmd+.",
  "command": "workbench.action.terminal.sendSequence",
  "when": "terminalFocus",
  "args": { "text": "\u0003" }
}
```

## Why are the colors in the terminal not correct?

One of our accessibility features we enable by default is to ensure a minimum contrast ratio of at least 4.5 is met for the foreground text. This feature ensures that text is readable regardless of the shell and theme used which is not possible otherwise. To disable this feature, you can set:

```json
"terminal.integrated.minimumContrastRatio": 1
```

See the [minimum contrast ratio](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance.md) section for more information.
