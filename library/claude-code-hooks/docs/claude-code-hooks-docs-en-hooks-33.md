---
title: "Hooks reference: SessionStart (cont. 4)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: SessionStart (cont. 4)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-32.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-34.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: SessionStart (cont. 4).

## SessionStart (cont. 4)

To make skills that a SessionStart hook installs available in the same session, return reloadSkills. Skill discovery normally runs before SessionStart hooks finish, so without it, files a hook writes into ~/.claude/skills/ or .claude/skills/ can be missing when the first prompt runs.

This example syncs a shared skills repository and requests the re-scan:

```bash theme={null}
#!/bin/bash

git -C ~/.claude/skills/team-skills pull --quiet 2>/dev/null || \
  git -c protocol.file.allow=never clone --quiet https://git.example.com/your-org/team-skills.git ~/.claude/skills/team-skills

echo '{"hookSpecificOutput": {"hookEventName": "SessionStart", "reloadSkills": true}}'
```

The repository URL is a placeholder. Replace it with your skills repository's HTTPS or SSH URL. With protocol.file.allow=never in the command, you can't clone from a folder path.

#### Persist environment variables

SessionStart hooks have access to the CLAUDE_ENV_FILE environment variable, which provides a file path where you can persist environment variables for the shell commands Claude runs later in the session.

To set individual environment variables, write export statements to CLAUDE_ENV_FILE. Use append (>>) to preserve variables set by other hooks:

```bash theme={null}
#!/bin/bash

if [ -n "$CLAUDE_ENV_FILE" ]; then
  echo 'export NODE_ENV=production' >> "$CLAUDE_ENV_FILE"
  echo 'export DEBUG_LOG=true' >> "$CLAUDE_ENV_FILE"
  echo 'export PATH="$PATH:./node_modules/.bin"' >> "$CLAUDE_ENV_FILE"
fi

exit 0
```

To capture all environment changes from setup commands, compare the exported variables before and after:

```bash theme={null}
#!/bin/bash

ENV_BEFORE=$(export -p | sort)

# Run your setup commands that modify the environment
source ~/.nvm/nvm.sh
nvm use 20

if [ -n "$CLAUDE_ENV_FILE" ]; then
  ENV_AFTER=$(export -p | sort)
  comm -13 <(echo "$ENV_BEFORE") <(echo "$ENV_AFTER") >> "$CLAUDE_ENV_FILE"
fi

exit 0
```

## SessionStart (cont. 5)

Each Bash command runs the file's contents as shell code before the command itself, so a line there can use anything Bash evaluates, such as the $PATH reference in export PATH="$PATH:./node_modules/.bin".

##### Persisted variables in PowerShell commands

[PowerShell](https://code.claude.com/docs/en/tools-reference.md#powershell-tool) commands receive the variables from CLAUDE_ENV_FILE too, in Claude Code v2.1.296 or later, but PowerShell never runs the file. Claude Code reads the assignments out of it and copies them into the PowerShell command's environment instead. It does so only when every line is one of the following, across what every hook in this session wrote and any script you [set CLAUDE_ENV_FILE to](https://code.claude.com/docs/en/env-vars) before launch:

* A blank line or a # comment
* One assignment at the start of the line, written export NAME=value, declare -x NAME=value, or NAME=value, with a value Bash would use exactly as written, made of any mix of these parts: unquoted text that uses only letters, digits, and the characters _ @ % + = : , . / -, text in single quotes, and text in double quotes where any $, backtick, or " inside is escaped with a backslash

If any line is of another kind, such as export PATH="$PATH:./node_modules/.bin" with its unescaped $PATH, a source command, or the $'...' strings that direnv export bash prints, PowerShell commands receive none of the variables, and claude --debug logs Session environment is not all plain assignments. Bash commands still receive all of them. On Windows, PowerShell commands also don't receive a variable whose value contains / or \, because Git Bash and Windows write paths differently. A [sandboxed](https://code.claude.com/docs/en/sandboxing.md) PowerShell command receives none of the variables.

## SessionStart (cont. 6)

> [!NOTE]
>
> CLAUDE_ENV_FILE is available for SessionStart, Setup, CwdChanged, and FileChanged hooks. Other hook events don't have access to this variable, and neither does a hook that runs in PowerShell, whether through "shell": "powershell" or by default on Windows without Git Bash.
