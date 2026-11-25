---
title: "Hooks reference: Security considerations"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Security considerations."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-86.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-88.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Security considerations.

## Security considerations

### Disclaimer

> [!WARNING]
>
> Command hooks execute shell commands with your full user permissions. They can modify, delete, or access any files your user account can access. Review and test all hook commands before adding them to your configuration.

### Workspace trust

Claude Code checks workspace trust before it runs any hook from a settings file. What counts as trusted depends on the session type:

* Interactive session: Claude Code holds back hooks from every settings file, including your own ~/.claude/settings.json, until you accept the [workspace trust dialog](https://code.claude.com/docs/en/permissions.md#project-allow-rules-and-workspace-trust) for the folder, or for a parent directory whose trust extends to it
* -p or SDK session: Claude Code never shows the dialog and treats the folder as trusted, so hooks committed in a repository's .claude/settings.json run in a folder you've never trusted

Before you script claude -p over a repository you didn't write, review its .claude/ settings files, start with [--bare](https://code.claude.com/docs/en/headless#start-faster-with-bare-mode), or turn hooks off for that run with --settings '{"disableAllHooks": true}'. Frontmatter hooks in a project subagent follow a stricter rule than settings-file hooks. [What runs before you trust a folder](https://code.claude.com/docs/en/permissions.md#what-runs-before-you-trust-a-folder) lists each kind of repository content by session type.

### Security best practices

Keep these practices in mind when writing hooks:

* Validate and sanitize inputs: never trust input data blindly
* Always quote shell variables: use "$VAR" not $VAR
* Block path traversal: check for .. in file paths
* Use absolute paths: specify full paths for scripts. In exec form, use ${CLAUDE_PROJECT_DIR} and the path needs no quoting. In shell form, wrap it in double quotes
* Skip sensitive files: avoid .env, .git/, keys, etc.

## Windows PowerShell tool

On Windows, you can run individual hooks in PowerShell by setting "shell": "powershell" on a command hook. Claude Code auto-detects pwsh.exe, the PowerShell 7 and later executable, and falls back to powershell.exe for Windows PowerShell 5.1.

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "command",
            "shell": "powershell",
            "command": "Write-Host 'File written'"
          }
        ]
      }
    ]
  }
}
```

### Reference scripts by path in PowerShell hooks

To reference the project root from a PowerShell shell-form command, write ${CLAUDE_PROJECT_DIR} or $env:CLAUDE_PROJECT_DIR. Claude Code rewrites the ${CLAUDE_PROJECT_DIR}, ${CLAUDE_PLUGIN_ROOT}, and ${CLAUDE_PLUGIN_DATA} placeholders in a PowerShell shell-form command to PowerShell's ${env:NAME} form, whether the hook is defined in settings.json, a plugin, or a skill. PowerShell then resolves the value from the exported environment after parsing, so the placeholder works inside double-quoted strings but not inside single-quoted strings, where PowerShell never expands variables.

Don't write the bare $CLAUDE_PROJECT_DIR spelling in a PowerShell hook. PowerShell parses it as an undefined local variable and resolves it to $null, which leaves the script path without its project-root prefix. Claude Code doesn't rewrite that form; it logs a warning in the debug log instead.

The example below shows a settings.json hook that runs a project script with the $env: form:

```json theme={null}
{
  "type": "command",
  "shell": "powershell",
  "command": "& \"$env:CLAUDE_PROJECT_DIR\\.claude\\hooks\\check.ps1\""
}
```
