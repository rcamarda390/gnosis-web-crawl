---
title: "Terminal Profiles: Configuring the task/debug profile"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/profiles.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Terminal Profiles: Configuring the task/debug profile."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles-3.md
---

# Terminal Profiles

> Source: https://code.visualstudio.com/docs/terminal/profiles.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Terminal Profiles: Configuring the task/debug profile.

## Configuring the task/debug profile

By default, the task/debug features will use the default profile. This may not be ideal if your default has a heavy PowerShell startup script or a non-POSIX compliant shell for example. To configure a profile to be used only in the debug/tasks features, use the terminal.integrated.automationProfile.<platform> setting:

```jsonc
{
  "terminal.integrated.defaultProfile.osx": "fish",
  // Use a fully POSIX-compatible shell and avoid running a complex ~/.config/fish/config.fish
  // for tasks and debug
  "terminal.integrated.automationProfile.osx": {
    "path": "/bin/sh"
  }
}
```

## Profile-specific keyboard shortcuts

Launching a terminal with a specific profile via a [dedicated keyboard shortcut](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) can be accomplished with the workbench.action.terminal.newWithProfile command. This command takes a profile name and optional location as arguments. For example, to bind kbstyle(Ctrl+Shift+T) to open a terminal with the zsh profile:

```json
{
  "key": "ctrl+shift+t",
  "command": "workbench.action.terminal.newWithProfile",
  "args": {
    "profileName": "zsh",
    "location": "editor"
  }
}
```

## Unsafe profile detection

Certain shells are installed in unsafe paths by default, like a path that could be written to by another user on a Windows environment. VS Code will still detect these but not expose them as a proper profile until they have been explicitly configured via the Terminal: Select Default Profile command. When configuring an unsafe profile, there will be a warning before it's added:

Shells with unsafe paths like c:\msys64 will show a warning before you can use the detected profile

## Cmder

Cmder itself is a terminal, but you can use the [Cmder](https://cmder.app) shell in VS Code with the following profile:

```json
{
  "terminal.integrated.profiles.windows": {
    "cmder": {
      "path": "C:\\WINDOWS\\System32\\cmd.exe",
      "args": ["/K", "C:\\cmder\\vendor\\bin\\vscode_init.cmd"]
    }
  },
  "terminal.integrated.defaultProfile.windows": "cmder"
}
```

This profile should be picked up automatically when the CMDER_ROOT environment variable is set. It will also be detected as an unsafe profile if installed at C:\cmder. You may refer to [Cmder's wiki](https://github.com/cmderdev/cmder/wiki/Seamless-VS-Code-Integration) for more information.

## Cygwin

Cygwin itself is a terminal, but you can use the [Cygwin](https://www.cygwin.com/) shell in VS Code with the following profile:

```json
{
  "terminal.integrated.profiles.windows": {
    "Cygwin": {
      "path": "C:\\cygwin64\\bin\\bash.exe",
      "args": ["--login"]
    }
  },
  "terminal.integrated.defaultProfile.windows": "Cygwin"
}
```

This profile should be detected automatically as an unsafe profile when installed at the default paths C:\cygwin or C:\cygwin64.

## Git Bash

A [limitation of Git Bash](https://github.com/microsoft/vscode/issues/85831#issuecomment-943403803) when VS Code uses bash.exe (the shell) as opposed to git-bash.exe (the terminal) is that history will not be retained across shell sessions. You can work around this by adding the following to your ~/.bashrc or ~/.bash_profile files:

```bash
export PROMPT_COMMAND='history -a'
```

This will cause the shell to call history -a whenever the prompt is printed which flushes the session's current session commands to the backing history file.

## MSYS2

MSYS2's bash shell can be configured with the following profile:

```json
{
  "terminal.integrated.profiles.windows": {
    "bash (MSYS2)": {
      "path": "C:\\msys64\\usr\\bin\\bash.exe",
      "args": [
        "--login",
        "-i"
      ],
      "env": { "CHERE_INVOKING": "1" }
    }
  }
}
```

The [CHERE_INVOKING environment variable](https://www.msys2.org/wiki/Launchers/#the-idea) is used to tell the login initialization script to preserve the working directory, instead of opening at $HOME.

This profile should be detected automatically as an unsafe profile when installed at the default path C:\\msys64.
