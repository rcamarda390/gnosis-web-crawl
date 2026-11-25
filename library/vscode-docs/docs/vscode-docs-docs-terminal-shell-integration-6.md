---
title: "Terminal Shell Integration: VS Code custom sequences 'OSC 633 ; ... ST' (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/shell-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Shell Integration: VS Code custom sequences 'OSC 633 ; ... ST' (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-5.md
---

# Terminal Shell Integration

> Source: https://code.visualstudio.com/docs/terminal/shell-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Shell Integration: VS Code custom sequences 'OSC 633 ; ... ST' (cont. 1).

## VS Code custom sequences 'OSC 633 ; ... ST' (cont. 1)

  - Cwd: Reports the current working directory to the terminal.
  - IsWindows: Indicates whether the terminal is using a Windows backend like winpty or conpty. This may be used to enable additional heuristics as the positioning of the shell integration sequences are not guaranteed to be correct. Valid values are True and False.
  - HasRichCommandDetection: Indicates whether the terminal has rich command detection capabilities. This property is set to True when the shell integration script acts ideally as VS Code expects it, specifically sequences should come in the expected positions in the order A, B, E, C, D.

## Final Term shell integration

VS Code supports Final Term's shell integration sequences, which allow non-VS Code shell integration scripts to work in VS Code. This results in a somewhat degraded experience as it doesn't support as many features as OSC 633. Here are the specific sequences that are supported:

- OSC 133 ; A ST: Mark prompt start.
- OSC 133 ; B ST: Mark prompt end.
- OSC 133 ; C ST: Mark pre-execution.
- OSC 133 ; D [; <exitcode>] ST: Mark execution finished with an optional exit code.

## iTerm2 shell integration

The following sequences that iTerm2 pioneered are supported:

- OSC 1337 ; CurrentDir=<Cwd> ST: Sets the current working directory of the terminal, similar to OSC 633 ; P ; Cwd=<Cwd> ST.
- OSC 1337 ; SetMark ST: Adds a mark to the left of the line it was triggered on and also adds an annotation to the scroll bar:

When the sequence is written to the terminal a small grey circle will appear to the left of the command, with a matching annotation in the scroll bar

    These marks integrate with command navigation to make them easy to navigate to via kb(workbench.action.terminal.scrollToPreviousCommand) and kb(workbench.action.terminal.scrollToNextCommand).

## Common questions

### When does automatic injection not work?

There are several cases where automatic injection doesn't work, here are some common cases:

- $PROMPT_COMMAND is in an unsupported format, changing it to point to a single function is an easy way to work around this. For example:

  ```sh
  prompt() {
    printf "\033]0;%s@%s:%s\007" "${USER}" "${HOSTNAME%%.*}" "${PWD/#$HOME/\~}"
  }
  PROMPT_COMMAND=prompt
  ```

- Some shell plugins may disable VS Code's shell integration explicitly by unsetting $VSCODE_SHELL_INTEGRATION when they initialize.

### Why are command decorations showing when the feature is disabled?

The likely cause of this is that your system has shell integration for another terminal installed that VS Code understands. If you don't want any decorations, you can hide them with the following setting:

```json
"terminal.integrated.shellIntegration.decorationsEnabled": "never"
```

Alternatively, you could remove the shell integration script from your shell rc/startup script but you will lose access to command-aware features like command navigation.

### Why does the command decoration jump around on Windows?

Windows uses an emulated pseudoterminal (pty) backend called ConPTY. It works a little differently to a regular pty because it needs to maintain compatibility with the Windows Console API. One of the impacts of this is the pty handles rendering specially in such a way that the shell integration sequences that identify the commands in the terminal buffer may be misplaced. When the command jumps around it's typically after a command has run, and VS Code's heuristics have kicked in to improve the position of the command decorations.
