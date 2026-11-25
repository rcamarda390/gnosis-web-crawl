---
title: "Terminal Advanced: Environment variables between VS Code instances"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/advanced.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Advanced: Environment variables between VS Code instances."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced-5.md
---

# Terminal Advanced

> Source: https://code.visualstudio.com/docs/terminal/advanced.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Advanced: Environment variables between VS Code instances.

## Environment variables between VS Code instances

When launching multiple VS Code instances, environment variables are shared between them:

* The first VS Code instance inherits environment variables from the parent process (for example, the shell or application that launched VS Code).
* Subsequent VS Code instances inherit environment variables from the first running VS Code instance, not from the parent process.

To isolate environment variables between VS Code instances, use the [--user-data-dir command-line option](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md) to run each instance with a separate user data directory. This ensures that each instance maintains its own environment, settings, and extensions.

## Interaction with $LANG

There is some special interaction with the $LANG environment variable, which determines how characters are presented in the terminal. This feature is configured with the setting(terminal.integrated.detectLocale) setting:

| Value            | Behavior
|------------------|---
| on             | Always set $LANG to the most commonly desired value. The chosen value is based on the operating system locale (falling back to en-US) with UTF-8 encoding.
| auto (default) | Set $LANG similar to the on behavior if $LANG is not properly configured (is not set to a UTF or EUC encoding).
| off            | Do not modify $LANG.

## Extension environment contributions

Extensions are able to [contribute to terminal environments](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md), allowing them to provide some integration with the terminal. For example, the built-in Git extension injects the GIT_ASKPASS environment variable to allow VS Code to handle authentication to a Git remote.

If an extension changes the terminal environment, any existing terminals will be relaunched if it is safe to do so, otherwise a warning will show in the terminal status. More information about the change can be viewed in the hover, which also includes a relaunch button.

A warning icon appears next to the terminal tab when a relaunch is required, information on the changes can be viewed by hovering it

## Windows and ConPTY

VS Code's terminal is built on the [xterm.js](https://github.com/xtermjs/xterm.js) project to implement a Unix-style terminal that serializes all data into a string and pipes it through a "pseudoterminal". Historically, this was not how the terminal worked on Windows, which used the [Console API](https://learn.microsoft.com/windows/console/console-functions) to implement its console called 'conhost'.

An open source project called [winpty](https://github.com/rprichard/winpty) was created to try to fix this issue by providing an emulation/translation layer between a Unix-style terminal and a Windows console. VS Code's terminal was originally implemented using only winpty. This was great at the time, but in 2018, Windows 10 received [the ConPTY API](https://devblogs.microsoft.com/commandline/windows-command-line-introducing-the-windows-pseudo-console-conpty/), which took the idea pioneered by winpty and baked it into Windows, providing a more reliable and supported system to leverage Unix-style terminals and apps on Windows.

VS Code defaults to ConPTY on Windows 10+ (from build number 18309) and falls back to winpty as a legacy option for older versions of Windows. ConPTY can be explicitly disabled via the setting(terminal.integrated.windowsEnableConpty) settings but this should normally be avoided.

Since ConPTY is an emulation layer, it does come with some quirks. The most common is that ConPTY considers itself the owner of the viewport and because of that will sometimes reprint the screen. This reprinting can cause unexpected behavior such as old content displaying after running the Terminal: Clear command.
