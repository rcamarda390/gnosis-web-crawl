---
title: "Terminal Shell Integration: Manual installation (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/shell-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Shell Integration: Manual installation (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-3.md
---

# Terminal Shell Integration

> Source: https://code.visualstudio.com/docs/terminal/shell-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Shell Integration: Manual installation (cont. 1).

## Manual installation (cont. 1)

The above shell integration installation is cross-platform and compatible with any installation type if code is in the $PATH. However, this recommended approach starts Node.js to fetch the script path, leading to a slight delay in shell startup. To mitigate this delay, inline the script above by resolving the path ahead of time and adding it directly into your init script.

```sh
# Output the executable's path first:
code --locate-shell-integration-path bash

# Add the result of the above to the source statement:
[[ "$TERM_PROGRAM" == "vscode" ]] && . "/path/to/shell/integration/script.sh"
```

## Shell integration quality

When using shell integration, it has a "quality" associated with it that declares the capabilities of it. These qualities are determined by how the shell integration script behaves.

- None: No shell integration is active.
- Rich: Shell integration is active and command detection is working in an ideal way.
- Basic: Shell integration is active, but command detection might not support all functionality. For example, the command run location is detected, but not its exit status.

To view the shell integration quality, hover the terminal tab. Optionally, select Show Details on the hover to view more detailed information.

## IntelliSense

IntelliSense in the terminal enables you to receive suggestions for files, folders, commands, command arguments and options. This feature can be enabled or disabled with the setting(terminal.integrated.suggest.enabled) setting.

Screenshot of the terminal showing a user has typed git checkout and receives suggestions for the branch name.

As you type, a list of suggestions will appear. To manually trigger the suggestions, use the kb(workbench.action.terminal.triggerSuggest) keyboard shortcut.

> [!TIP]
> kbstyle(Ctrl+Space) may be the keybinding to trigger your Input Method Editor (IME) at the OS level. If so, you can rebind the workbench.action.terminal.triggerSuggest command with a custom [keybinding](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) or change the OS-level shortcut.

By default, kbstyle(Tab) inserts the suggestion. Once you navigate the list, kbstyle(Enter) inserts the suggestion. You can configure this behavior with the setting(terminal.integrated.suggest.selectionMode) setting.

There are various settings to configure how terminal IntelliSense behaves:

## IntelliSense (cont. 1)

- setting(terminal.integrated.suggest.quickSuggestions): show automatically depending on the content of the command line, as opposed to manually via kbstyle(Ctrl+Space).
- setting(terminal.integrated.suggest.suggestOnTriggerCharacters): show automatically after a "trigger character" such as - or /.
- setting(terminal.integrated.suggest.runOnEnter): optionally run the command when kbstyle(Enter) is used (not kbstyle(Tab)).
- setting(terminal.integrated.suggest.windowsExecutableExtensions): the list of extensions that are treated as executables on Windows.
- setting(terminal.integrated.suggest.providers): provides the ability to disable specific providers, for example extensions may contribute completions you don't want.
- setting(terminal.integrated.suggest.showStatusBar): show the status bar at the bottom of the IntelliSense popup.
- setting(terminal.integrated.suggest.cdPath): enable $CDPATH integration.
- setting(terminal.integrated.suggest.inlineSuggestion): integrate with shell "ghost text" and how to present it.
- setting(terminal.integrated.suggest.upArrowNavigatesHistory): send up arrow to the shell instead of browsing completions, this is particularly useful on zsh where you can filter and then press up to do a history search with that prefix.
- setting(terminal.integrated.suggest.selectionMode): how the Intellisense popup is focused which determines what kbstyle(Enter) and kbstyle(Tab) do.
- setting(terminal.integrated.suggest.insertTrailingSpace): insert a trailing space and re-trigger completions after accepting.
