---
title: "Terminal Basics: Links"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/basics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Basics: Links."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics-4.md
---

# Terminal Basics

> Source: https://code.visualstudio.com/docs/terminal/basics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Basics: Links.

## Links

The terminal features sophisticated link detection with editor integration and even extension contributed link handlers. Hover over a link to display an underline, then hold the kbstyle(Ctrl)/kbstyle(Cmd) key and click.

These built-in link handlers are used in the following priority order:

* URIs/URLs: Links that look like URIs, such as https://code.visualstudio.com, vscode://path/to/file or file://path/to/file will open using the standard handler for the protocol. For example, https links will open the browser.

Opening a URI link will open it in the system browser

* File links: Links to files that have been verified to exist on the system. These will open the file in a new editor tab and support many common line/column formats such as file:1:2, file:line 1, column 2.

Activating a file link will open it in an editor

* Folder links: Links to folders are similar to file links but will open a new VS Code window at the folder.

Activating a folder link will open it in a new window

* Word links: Fallback link type that uses the setting(terminal.integrated.wordSeparators) setting. The setting defines word boundaries and makes nearly all text into words. Activating a word link searches the workspace for the word. If there is a single result, it will open. Otherwise, it will present the search results. Word links are considered "low confidence" and will not show an underline or tooltip unless you hold the kbstyle(Ctrl)/kbstyle(Cmd) key. They also have limited support for line and column suffixes.

Activating a word link 'terminal:15' will open a Quick Pick searching the workspace for all files containing 'terminal', choosing an option will open the file at line 15

The Open Detected Link command (kb(workbench.action.terminal.openDetectedLink)) can be used to access links via the keyboard:

Open Detected Link opens a quick pick with all links in the viewport, split into categories

## Links (cont. 1)

> [!TIP]
> If link verification causes performance issues, like in high latency remote environments, disable it via the setting(terminal.integrated.enableFileLinks) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Extensions handling links

Extensions can contribute link providers which allow the extension to define what happens when clicked. An example of this is the [GitLens](https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens) extension detecting Git branch links.

When GitLens is installed, hovering a branch name will provide custom behavior to open the branch in the UI

## Keyboard accessibility

Links are keyboard accessible through several commands that open links based on the type of link.

* Terminal: Open Last Local File Link - Opens the most recent local file link. No default keyboard shortcut.
* Terminal: Open Last URL link - Opens the most recent URI/URL link. No default keyboard shortcut.
* Terminal: Open Detected Link... - Opens a searchable Quick Pick with all detected links, including word links. The default keyboard shortcut is kbstyle(Ctrl/Cmd+Shift+O), which is the same as the Go to Symbol in Editor keyboard shortcut.

## Copy & paste

The keyboard shortcuts for copy and paste follow platform standards:

* Linux: kbstyle(Ctrl+Shift+C) and kbstyle(Ctrl+Shift+V); selection paste is available with kbstyle(Shift+Insert)
* macOS: kbstyle(Cmd+C) and kbstyle(Cmd+V)
* Windows: kbstyle(Ctrl+C) and kbstyle(Ctrl+V)

Copying is done automatically on selection when setting(terminal.integrated.copyOnSelection) is enabled.

By default, there is a warning when pasting multiple lines, which can be disabled with the setting(terminal.integrated.enableMultiLinePasteWarning) setting. This is only done when the shell does not support "bracketed paste mode". When that mode is enabled, the shell is indicating that it can handle multiple line pasting.
