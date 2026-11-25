---
title: "Hooks reference: Exit code output (cont. 10)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output (cont. 10)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-23.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-25.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output (cont. 10).

## Exit code output (cont. 10)

* The call should go ahead when the hook fails: add "onFailure": "continue" to the hook
* The hook exits 1 to warn but must block when it crashes: with "onFailure": "continue", the call goes ahead on exit code 1, warning or crash alike. Add "onFailure": "block" instead, and have the script exit 0 where it warns, so those calls go ahead. To still show the warning on PreToolUse, print it to stdout as the systemMessage field of one JSON object.
* The hook is written for Bash: without Git Bash, a shell-form hook with no shell set runs in PowerShell, where it can fail. Install [Git for Windows](https://git-scm.com/downloads/win), or set [CLAUDE_CODE_GIT_BASH_PATH](https://code.claude.com/docs/en/env-vars) if Git Bash is installed where Claude Code doesn't find it. Then start a new session.
* The hook runs one .exe, not a .cmd or .bat file: put the program in command and its arguments in args to use exec form, and add "onFailure": "block". Claude Code then starts the program with no shell. Without "onFailure": "block", the call can go ahead when the program fails, is missing, or times out
* A PowerShell guard hook that must block on failure: with onFailure unset, it stops doing so once Git for Windows is installed and Claude Code finds Git Bash. Add "onFailure": "block" so a failure or a timeout blocks the call with or without Git Bash. Also set "shell": "powershell" so the hook keeps running in PowerShell from then on instead of in Git Bash

Before v2.1.309, the message read blocking because Git Bash wasn't found and this hook doesn't set "shell" to "powershell", so only exit code 0 or 2 counts as its verdict.

#### PowerShell started no program

A hook with this error ran in PowerShell, which prints a command that is only quoted strings, such as "command": "\"C:\\Tools\\guard.exe\"", instead of running it.

## Exit code output (cont. 11)

* To print text, such as JSON: set "shell": "powershell", and the hook exits 0
* To run a .ps1, .cmd, or .bat file, or a .exe whose path has a variable: set "shell": "powershell" and put & before the quoted path. Leave $HOME as written, and spell environment variables as the check.ps1 example spells $env:CLAUDE_PROJECT_DIR
* To run one .exe at a path without $: remove the inner quotes from command, then apply the fix for a hook that runs one .exe, writing "args": [] if the program takes no arguments
* To run a script written for Bash: apply the fix for a hook written for Bash

#### Exit code 2 behavior per event

Exit code 2 is the way a hook signals "stop, don't do this." The effect depends on the event, because some events represent actions that can be blocked (like a tool call that hasn't happened yet) and others represent things that already happened or can't be prevented.

If your hook exits 2 and also sets continue: false, check Exit code 2 first, because the result can differ from your event's row.
