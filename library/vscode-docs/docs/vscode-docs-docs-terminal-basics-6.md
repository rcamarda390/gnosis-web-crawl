---
title: "Terminal Basics: GitHub Copilot in the terminal"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/basics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Basics: GitHub Copilot in the terminal."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-7.md
---

# Terminal Basics

> Source: https://code.visualstudio.com/docs/terminal/basics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Basics: GitHub Copilot in the terminal.

## GitHub Copilot in the terminal

If you have access to [GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md), you can use it to get AI-powered help with terminal commands and shell scripting. There are several ways to use Copilot with the terminal:

### Terminal inline chat

Start an inline chat directly in the terminal to get help with shell commands:

1. Open the terminal (kb(workbench.action.terminal.toggleTerminal))
2. Press kb(workbench.action.terminal.chat.start) or run the Terminal Inline Chat command from the Command Palette
3. Enter your question or request in natural language, such as:
   * "How do I find the largest files in this directory?"
   * "Show me how to undo the last git commit"
   * "Create a bash script to analyze log files"

Terminal inline chat helps you quickly get and run shell commands

When Copilot provides a response, you can select Run to execute the command directly or Insert to add it to the terminal for further editing.

For more information about using GitHub Copilot with the terminal, see [Use terminal inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md).

<a name="terminal-chat-participant"></a>

### Ask about terminal commands

Ask the agent directly about shell commands and attach relevant terminal output. For example, ask How do I search for a pattern recursively? or Explain this command without running it.

The @terminal chat participant is deprecated and is not supported in the Copilot harness. See [Replace chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

### Reference terminal context in chat

You can include terminal information as context in your chat prompts:

* Use #terminalSelection to add selected text from the terminal to your chat prompt
* Use #terminalLastCommand to include the last command you ran in the terminal

## Next steps

The basics of the terminal have been covered in this document. Read on to find out more about:

* [Terminal inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) - AI-powered suggestions right in your terminal.
* [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - Tasks let you integrate with external tools and leverage the terminal heavily.
* [Mastering VS Code's Terminal](https://www.growingwiththeweb.com/2017/03/mastering-vscodes-terminal.html) - An external blog with plenty of power user tips for the terminal.
* Explore terminal commands by browsing the keyboard shortcuts within VS Code (Preferences: Open Keyboard Shortcuts then search on 'terminal').

## I'm having problems launching the terminal

There's a [dedicated troubleshooting guide](https://code.visualstudio.com/docs/supporting/troubleshoot-terminal-launch.md) for these sorts of problems.

## How do I create an Admin terminal?

The integrated terminal shell is running with the permissions of VS Code. If you need to run a shell command with elevated (administrator) or different permissions, use platform utilities such as runas.exe within a terminal.

You can learn more about customizing terminals via terminal profiles in [Configuring Profiles](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles.md).

## Can I add a keyboard shortcut for the Explorer's Open in Integrated Terminal command?

You can open new terminals for specific folders from the Explorer via the Open in Integrated Terminal context menu command.

A folder selected in the Explorer displaying the context menu with the Open in Integrated Terminal command

By default, there is no keyboard shortcut associated with Open in Integrated Terminal but you can add your own via the Keyboard Shortcuts editor (kb(workbench.action.openGlobalKeybindings)) to add a keyboard shortcut to your keybindings.json.

The keybindings.json example below adds the keyboard shortcut kbstyle(Ctrl+T) for openInTerminal.

```json
{
  "key": "ctrl+t",
  "command": "openInTerminal",
  "when": "filesExplorerFocus"
}
```
