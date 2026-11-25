---
title: "Terminal Appearance: Customizing your prompt"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/appearance.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Appearance: Customizing your prompt."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance-3.md
---

# Terminal Appearance

> Source: https://code.visualstudio.com/docs/terminal/appearance.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Appearance: Customizing your prompt.

## Customizing your prompt

Most shells allow extensive customization of the terminal prompt. This is done by configuring your shell outside VS Code, typically by modifying the $PS1 variable, setting a $PROMPT_COMMAND or installing a plugin.

Some prompts like [Starship](https://starship.rs/) and [oh-my-posh](https://ohmyposh.dev/) show things like git status and work with most shells, so they're a good choice when starting out.

## Common questions

### Why is my terminal showing a multi-colored triangle or a black rectangle?

The terminal can have problems with GPU accelerated rendering in some environments. For example, you might see a big multi-colored triangle instead of text. This is typically caused by driver/VM graphics issues and the same also happens in Chromium. Work around these issues by launching code with the --disable-gpu flag or by setting setting(terminal.integrated.gpuAcceleration) to off to avoid using the canvas in the terminal. See the GPU acceleration section for more information.

### Why are the colors in the terminal not correct?

The minimum contrast ratio feature can cause colors to not be displayed as expected. It can be disabled with:

```json
"terminal.integrated.minimumContrastRatio": 1
```

Background on why this is the default is explained in [vscode#146406](https://github.com/microsoft/vscode/issues/146406#issuecomment-1084825473).
