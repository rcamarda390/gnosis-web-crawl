---
title: "Command Line Interface (CLI)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/command-line.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Command Line Interface (CLI)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line-2.md
---

# Command Line Interface (CLI)

> Source: https://code.visualstudio.com/docs/configure/command-line.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command Line Interface (CLI).

Visual Studio Code has a powerful command-line interface built-in that lets you control how you launch the editor. You can open files, install extensions, change the display language, and output diagnostics through command-line options (switches).

command line example

If you are looking for how to run command-line tools inside VS Code, see the [Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md).

## Command line help

To get an overview of the VS Code command-line interface, open a terminal or command prompt and type code --help. You will see the version, usage example, and list of command line options.

command line help

## Launching from command line

You can launch VS Code from the command line to quickly open a file, folder, or project. Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .:

launch VS Code

> [!NOTE]
> On macOS, first run Shell Command: Install 'code' and optionally 'copilot' commands in PATH to add the VS Code executable to the PATH environment variable. Installing GitHub Copilot CLI is optional. Read the [macOS command-line setup instructions](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md) for help.

Windows and Linux installations should add the VS Code binaries location to your system path. If this isn't the case, you can manually add the location to the Path environment variable ($PATH on Linux). For example, on Windows, the default VS Code binaries location is AppData\Local\Programs\Microsoft VS Code\bin. To review platform-specific setup instructions, see [Setup](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md).

> [!NOTE]
> If you are using the VS Code [Insiders](https://code.visualstudio.com/insiders) preview, you launch your Insiders build with code-insiders.

## Core CLI options

Here are optional arguments you can use when starting VS Code at the command line via code:

Argument|Description
------------------|-----------
-h or --help | Print usage
-v or --version | Print VS Code version (for example, 1.22.2), GitHub commit ID, and architecture (for example, x64).
-n or --new-window| Opens a new session of VS Code instead of restoring the previous session (default).
-r or --reuse-window | Forces opening a file or folder in the last active window.
- | Read from stdin and open it in VS Code (for example, 'echo Hello World | code.exe -')
-g or --goto | When used with *file:line{:character}*, opens a file at a specific line and optional character position. This argument is provided since some operating systems permit : in a file name.
-d or --diff <file1> <file2> | Open a file difference editor. Requires two file paths as arguments.
-m or --merge  <path1> <path2> <base> <result> | Perform a three-way merge by providing paths for two modified versions of a file, the common origin of both modified versions, and the output file to save merge results.
-w or --wait | Wait for the files to be closed before returning.
--locale <locale> | Set the [display language](by-subject/vscode-docs/docs/vscode-docs-docs-configure-locales.md) (locale) for the VS Code session. (for example, en-US or zh-TW)

launch with locale
