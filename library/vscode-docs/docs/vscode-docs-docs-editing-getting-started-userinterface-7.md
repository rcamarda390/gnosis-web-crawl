---
title: "User interface: Views"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Views."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-8.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Views.

## Views

The Explorer view is only one of the views available in VS Code. There are also views for:

* Search - Provides global search and replace across your open folder.
* Source Control - VS Code includes Git source control by default.
* Run - VS Code's Run and Debug View displays variables, call stacks, and breakpoints.
* Extensions - Install and manage your extensions within VS Code.
* Custom views - Views contributed by extensions.

> [!TIP]
> You can open any view using the View: Open View command.

views

You can show or hide views by right-clicking the Activity Bar, and reorder them by using drag and drop. Within the Explorer view, you can show or hide sections via the '...' menu, or drag and drop sections to reorder them.

<video src="../images/userinterface/view-management.mp4" autoplay loop controls muted title="View Management"></video>

## Command Palette

VS Code is equally accessible from the keyboard. The most important key combination to know is kb(workbench.action.showCommands), which brings up the Command Palette. From here, you have access to all functionality within VS Code, including keyboard shortcuts for the most common operations.

Command Palette

The Command Palette provides access to many commands. You can run editor commands, open files, search for symbols, and see a quick outline of a file, all using the same interactive window. Here are a few tips:

* kb(workbench.action.quickOpen) enables you to navigate to any file or symbol by typing its name
* kb(workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup) cycles you through the last set of files opened
* kb(workbench.action.showCommands) brings you directly to the editor commands
* kb(workbench.action.gotoSymbol) enables you to navigate to a specific symbol in a file
* kb(workbench.action.gotoLine) enables you to navigate to a specific line in a file

Type ? in the input field to get a list of available commands that you can run from the Command Palette.

Quick Open Help

> [!TIP]
> You can move the Command Palette to another location by grabbing the top edge with the mouse cursor and dragging it somewhere else. You can also select the Customize Layout control in the title bar, and then select one of the preconfigured Quick Input Positions.

Screenshot that shows the Command Palette in a different location, highlighting the Customize Layout control in the title bar and the preconfigured position options.

## Configure the editor

VS Code gives you many options to configure the editor. From the View > Appearance menu, you can hide or toggle various parts of the user interface, such as the Side Bar, Status Bar, and Activity Bar.

## Hide the menu bar (Windows, Linux)

You can hide the menu bar on Windows and Linux by changing the setting setting(window.menuBarVisibility) from classic to toggle or hidden. A setting of toggle means that a single press of the kbstyle(Alt) key shows the menu bar again.

You can also hide the menu bar on Windows and Linux with the View: Toggle Menu Bar command. This command sets setting(window.menuBarVisibility) from classic to compact, resulting in the menu bar moving into the Activity Bar. To return the menu bar to the classic position, you can run the View: Toggle Menu Bar command again.
