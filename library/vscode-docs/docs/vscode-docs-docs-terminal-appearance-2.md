---
title: "Terminal Appearance: Tab text"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/appearance.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Appearance: Tab text."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance-3.md
---

# Terminal Appearance

> Source: https://code.visualstudio.com/docs/terminal/appearance.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Appearance: Tab text.

## Tab text

The text on each tab is determined by the following settings:

- setting(terminal.integrated.tabs.title): Tab title.
- setting(terminal.integrated.tabs.description): Text that appears to the right of the title.
- setting(terminal.integrated.tabs.separator): Separator character between the title and description.

By default, the title displays what the shell's detected process name.

Other terminals often display the escape sequence sent by the shell as the title, which can be configured with:

```json
"terminal.integrated.tabs.title": "${sequence}"
```

Here are all variables available for use:

- ${cwd}: the terminal's current working directory.
- ${cwdFolder}: the terminal's current working directory, displayed for multi-root workspaces or in a single root workspace when the value differs from the initial working directory. On Windows, this will only be displayed when shell integration is enabled.
- ${workspaceFolder}: the workspace in which the terminal was launched.
- ${workspaceFolderName}: the name of the workspace in which the terminal was launched.
- ${local}: indicates a local terminal in a remote workspace.
- ${process}: the name of the terminal process.
- ${progress}: the progress state as reported by the OSC 9;4 sequence.
- ${separator}: a conditional separator (-) that only shows when it's surrounded by variables with values or static text.
- ${sequence}: the name provided to the terminal by the process.
- ${task}: indicates this terminal is associated with a task.
- ${shellType}: the detected shell type.
- ${shellCommand}: the command being executed according to shell integration. This also requires high confidence in the detected command line, which may not work in some prompt frameworks.
- ${shellPromptInput}: the shell's full prompt input according to shell integration.

## Icons

Each terminal has an associated icon that is determined by its [terminal profile](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles.md). The default icon and its color, which will be used if not defined in a profile, can be configured with the setting(terminal.integrated.tabs.defaultIcon) and setting(terminal.integrated.tabs.defaultColor) settings.

## Status

A terminal's "status", if any, is signified by an icon that appears on the right of the tab. Some statuses involve animation. If this is distracting the animation can be disabled with:

```json
"terminal.integrated.tabs.enableAnimation": false
```

## Visual bell

When the terminal's bell is triggered, a yellow bell icon is briefly shown. This can be disabled with setting(terminal.integrated.enableBell) and the duration can be configured with setting(terminal.integrated.bellDuration).

## Terminal colors

While the terminal is capable of displaying true color, programs commonly use 8 ANSI colors (black, red, green, yellow, blue, magenta, cyan and white) and bright variants of each. These ANSI colors are determined by the active [color theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md), but they can also be configured independently from the theme with the [workbench.colorCustomizations](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) setting.

Whether bold text uses the normal ANSI colors or the bright variant can be configured with the setting(terminal.integrated.drawBoldTextInBrightColors) setting.

### Minimum contrast ratio

Terminals often have contrast issues due to some conflict with dark/light themes, ANSI colors or shells/programs running, and more.

The minimum contrast ratio feature solves this problem by either increasing or reducing the luminance of the text's foreground color until a 4.5:1 contrast ratio is met.

One downside of this is that colored text may sometimes lose some of its saturation. This feature can be configured or disabled to get the original colors with:

```json
"terminal.integrated.minimumContrastRatio": 1
```
