---
title: "Terminal Shell Integration: Run recent command"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/shell-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Shell Integration: Run recent command."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-5.md
---

# Terminal Shell Integration

> Source: https://code.visualstudio.com/docs/terminal/shell-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Shell Integration: Run recent command.

## Run recent command

The Terminal: Run Recent Command command surfaces history from various sources in a Quick Pick, providing similar functionality to a shell's reverse search (kbstyle(Ctrl+R)). The sources are the current session's history, previous session history for this shell type and the common shell history file.

The "run recent command" command shows a quick pick with previously run commands that can be filtered similar to the go to file command

Some other functionality of the command:

- By default the search mode is "contiguous search", meaning the search term must exactly match. The button on the right of the search input allows switching to fuzzy search.
- In the current session section, there is a clipboard icon in the right of the Quick Pick that will open the command output in an editor.
- The pin action in the right of the Quick Pick can pin the command to the top of the list.
- kbstyle(Alt) can be held to write the text to the terminal without running it.
- The amount of history stored in the previous session section is determined by the setting(terminal.integrated.shellIntegration.history) setting.

The default keyboard shortcut for this command is kbstyle(Ctrl+Alt+R). However, when accessibility mode is on these are reversed; kbstyle(Ctrl+R) runs a recent command and kbstyle(Ctrl+Alt+R) sends Ctrl+R to the shell.

The keyboard shortcuts can be flipped when accessibility mode is off with the following keyboard shortcuts:

```jsonc
{
    "key": "ctrl+r",
    "command": "workbench.action.terminal.runRecentCommand",
    "when": "terminalFocus"
},
{
  "key": "ctrl+alt+r",
  "command": "workbench.action.terminal.sendSequence",
  "args": { "text": "\u0012"/*^R*/ },
  "when": "terminalFocus"
}
```

## Go to recent directory

Similar to the run recent command feature, the Terminal: Go to Recent Directory command keeps track of directories that have been visited and allows quick filtering and navigating (cd) to them. kbstyle(Alt) can be held to write the text to the terminal without running it.

The default keyboard shortcut for this command is kb(workbench.action.terminal.goToRecentDirectory) as it behaves similarly to the Go to Line/Column command in the editor. Ctrl+G can be sent to the shell with kbstyle(Ctrl+Alt+G).

## Current working directory detection

Shell integration tells VS Code what the current working directory of the shell is. This information is not possible to get on Windows without trying to detect the prompt through regex and requires polling on macOS and Linux, which isn't good for performance.

One of the biggest features this enables is enhanced resolving of links in the terminal. Take a link package.json for example, when the link is activated while shell integration is disabled this will open a search quick pick with package.json as the filter if there are multiple package.json files in the workspace. When shell integration is enabled however, it will open the package.json file in the current folder directly because the current location is known. This allows the output of ls for example to reliably open the correct file.

The current working directory is also used to show the directory in the terminal tab, in the run recent command quick pick and for the "terminal.integrated.splitCwd": "inherited" feature.
