---
title: "Terminal Shell Integration: Global completion caching"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/shell-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Shell Integration: Global completion caching."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-4.md
---

# Terminal Shell Integration

> Source: https://code.visualstudio.com/docs/terminal/shell-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Shell Integration: Global completion caching.

## Global completion caching

To improve performance, VS Code aggressively caches globals for a particular shell. When you make changes to shell startup logic that adds commands, manually refresh the cache with the Terminal: Clear Suggest Cached Globals command (terminal.integrated.suggest.clearCachedGlobals) if they weren't picked up automatically.

## Command decorations and the overview ruler

One of the things that shell integration enables is the ability to get the exit codes of the commands run within the terminal. Using this information, decorations are added to the left of the line to indicate whether the command succeeded or failed. These decorations also show up in the relatively new overview ruler in the scroll bar, just like in the editor.

Blue circles appear next to successful commands, red circles with crosses appear next to failed commands. The color of the circles appears in the scroll bar

The decorations can be interacted with to give some contextual actions like re-running the command:

Clicking a successful command decoration shows a context menu containing items: Copy Output, Copy Output as HTML, Rerun Command and How does this work?

The command and overview ruler decorations can be configured with the setting(terminal.integrated.shellIntegration.decorationsEnabled) setting.

## Command navigation

The commands detected by shell integration feed into the command navigation feature (kbStyle(Ctrl/Cmd+Up), kbStyle(Ctrl/Cmd+Down)) to give it more reliable command positions. This feature allows for quick navigation between commands and selection of their output. To select from the current position to the command, you can also hold down kbStyle(Shift), pressing kbStyle(Shift+Ctrl/Cmd+Up) and kbStyle(Shift+Ctrl/Cmd+Down).

## Command guide

The command guide is a bar that shows up beside a command and its output when hovered. This helps more quickly identify the command and also is a way to verify that shell integration is working properly.

Screenshot of the terminal, highlighting the command guide vertical bar on the left-hand side to indicate the boundary of a command.

You can customize the color of the command guide by using Color Themes. To toggle the command guide, configure the setting(terminal.integrated.shellIntegration.showCommandGuide) setting.

## Sticky scroll

The sticky scroll feature will "stick" the command that is partially showing at the top of the terminal, making it much easier to see what command that output belongs to. Clicking on the sticky scroll component will scroll to the command's location in the terminal buffer.

Sticky scroll will show the command at the top of the terminal viewport

This can be enabled with the setting(terminal.integrated.stickyScroll.enabled) setting.

## Quick fixes

VS Code scans the output of a command and presents a Quick Fix with actions that have a high likelihood of being what the user will want to do next.

Running 'git push --set-upstream' will present a lightbulb that opens a dropdown with an option to open a new PR on github.com

Here are some of the built-in Quick Fixes:

- When it's detected that a port is already being listened to, suggest killing the process and re-run the previous command.
- When git push fails due to an upstream not being set, suggest to push with the upstream set.
- When a git subcommand fails with a similar command error, suggest using the similar command(s).
- When git push results in a suggestion to create a GitHub PR, suggest opening the link.
- When a General or cmd-not-found PowerShell feedback provider triggers, suggest each suggestion.

The Quick Fix feature also supports [accessibility signals](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md) for additional feedback when a Quick Fix is available.
