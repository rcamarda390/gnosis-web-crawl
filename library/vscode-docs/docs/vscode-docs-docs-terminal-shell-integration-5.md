---
title: "Terminal Shell Integration: Extended PowerShell keyboard shortcuts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/shell-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Shell Integration: Extended PowerShell keyboard shortcuts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration-6.md
---

# Terminal Shell Integration

> Source: https://code.visualstudio.com/docs/terminal/shell-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Shell Integration: Extended PowerShell keyboard shortcuts.

## Extended PowerShell keyboard shortcuts

Windows' console API allows for more keyboard shortcuts than Linux/macOS terminals, since VS Code's terminal emulates the latter even on Windows there are some PowerShell keyboard shortcuts that aren't possible using the standard means due to lack of VT encoding such as kbstyle(Ctrl+Space). Shell integration allows VS Code to attach a custom keyboard shortcuts to send a special sequence to PowerShell that then gets handled in the shell integration script and forwarded to the proper key handler.

The following keyboard shortcuts should work in PowerShell when shell integration is enabled:

- kbstyle(Ctrl+Space): Defaults to MenuComplete on Windows only
- kbstyle(Alt+Space): Defaults to SetMark on all platforms
- kbstyle(Shift+Enter): Defaults to AddLine on all platforms
- kbstyle(Shift+End): Defaults to SelectLine on all platforms
- kbstyle(Shift+Home): Defaults to SelectBackwardsLine on all platforms

## Enhanced accessibility

The information that shell integration provides to VS Code is used to improve [accessibility in the terminal](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md). Some examples of enhancements are:

- Navigation through detected commands in the accessible buffer (kb(workbench.action.terminal.focusAccessibleBuffer))
- An [audio cue](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md) plays when a command fails.
- Underlying text box synchronizing such that using the arrow and backspace keys behave more correctly.

## Supported escape sequences

VS Code supports several custom escape sequences:

## VS Code custom sequences 'OSC 633 ; ... ST'

VS Code has a set of custom escape sequences designed to enable the shell integration feature when run in VS Code's terminal. These are used by the built-in scripts but can also be used by any application capable of sending sequences to the terminal, for example the [Julia extension](https://marketplace.visualstudio.com/items?itemName=julialang.language-julia) uses these to support shell integration in the Julia REPL.

These sequences should be ignored by other terminals, but unless other terminals end up adopting the sequences more widely, it's recommended to check that $TERM_PROGRAM is vscode before writing them.

- OSC 633 ; A ST: Mark prompt start.
- OSC 633 ; B ST: Mark prompt end.
- OSC 633 ; C ST: Mark pre-execution.
- OSC 633 ; D [; <exitcode>] ST: Mark execution finished with an optional exit code.
- OSC 633 ; E ; <commandline> [; <nonce>] ST: Explicitly set the command line with an optional nonce.

  The E sequence allows the terminal to reliably get the exact command line interpreted by the shell. When this is not specified, the terminal may fall back to using the A, B and C sequences to get the command, or disable the detection altogether if it's unreliable.

  The optional nonce can be used to verify the sequence came from the shell integration script to prevent command spoofing. When the nonce is verified successfully, some protections before using the commands will be removed for an improved user experience.

  The command line can escape ASCII characters using the \xAB format, where AB is the hexadecimal representation of the character code (case insensitive), and escape the \ character using \\. It's required to escape semicolons (0x3b) and characters 0x20 and below, which is particularly important for newlines and semicolons.

  Some examples:

  ```text
  "\"  -> "\\"
  "\n" -> "\x0a"
  ";"  -> "\x3b"
  ```

- OSC 633 ; P ; <Property>=<Value> ST: Set a property on the terminal, only known properties will be handled.

  Known properties:
