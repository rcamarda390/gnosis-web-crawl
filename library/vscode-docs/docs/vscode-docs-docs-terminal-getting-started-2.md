---
title: "Getting started with the terminal: Navigate to previous commands"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/getting-started.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Getting started with the terminal: Navigate to previous commands."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-getting-started.md
---

# Getting started with the terminal

> Source: https://code.visualstudio.com/docs/terminal/getting-started.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Getting started with the terminal: Navigate to previous commands.

## Navigate to previous commands

As you work in the terminal, you might need to review a previous command and its output, or maybe you want to rerun a command. You can quickly navigate to the previous commands by using keyboard shortcuts.

To navigate to previous commands:

1. Open the terminal you used previously.

1. Press the kb(workbench.action.terminal.scrollToPreviousCommand) keyboard shortcut to scroll to the previous command in the terminal history.

    Notice that the terminal scrolls to the previous command and highlights it.

Navigate to the previous command

    If you press kb(workbench.action.terminal.scrollToPreviousCommand) multiple times, the terminal scrolls further through the command history. You can use the kb(workbench.action.terminal.scrollToNextCommand) keyboard shortcut to navigate in the other direction.

1. You might see a circle icon in the gutter next to a previously run command. Select the circle icon, and then select Rerun Command to run the command again.

Rerun a command

Learn more about [navigating through the command history](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md).

## Run commands in another shell

The terminal supports having multiple terminals open at the same time. For example, you could dedicate one terminal to run Git commands and another terminal to run build scripts. You can also run commands in different shells based on your preference.

To add a new terminal in a different shell:

1. Select the ˅ icon in the terminal panel to open the terminal dropdown, and then select from one of the available shells.

    > Note: The available shells depend on the shells installed on your machine.

Select a different shell

    A new terminal opens with the selected shell, where you can enter commands like you did previously.

    > Tip: You can also select the + icon to create a new terminal for the default shell, use the kb(workbench.action.terminal.new) keyboard shortcut, or select Terminal > New Terminal from the menu bar.

1. You can view the open terminals from the list in the terminal panel.

View the list of terminals

    To switch to another terminal, select it from the list of terminals.

    > Tip: You can rename a terminal in the list by right-clicking on it and selecting Rename.

1. Drag a terminal from the terminal list into the editor area.

    The terminal is moved to an editor tab, where you can arrange it like other editor tabs. For example, you can drag the terminal tab out of the VS Code window to make it a floating window. Learn more about [custom layouts](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md).

Move a terminal to the editor area

1. Select the trashcan icon when hovering over the terminal list to close an open terminal.

Close a terminal

Learn more about [managing terminals](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md).

## Next steps

In this tutorial, you learned how to get started with the terminal in VS Code. Here are some more topics to explore:

* Learn the [fundamental concepts and features of the terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md)
* Explore how to [create and manage terminal profiles](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles.md)
* Discover various ways to [customize the appearance and behavior](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance.md) of the terminal
