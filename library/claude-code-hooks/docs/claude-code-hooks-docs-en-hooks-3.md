---
title: "Hooks reference: How a hook resolves"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: How a hook resolves."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-2.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-4.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: How a hook resolves.

## How a hook resolves

To see how the event, the matcher, and the handler fit together, consider this PreToolUse hook that blocks rm -rf commands.

> [tab] macOS/Linux
>
> The matcher narrows to Bash tool calls and Monitor commands, and the if condition narrows further to Bash subcommands matching rm *:
>
> ```json theme={null}
> {
>   "hooks": {
>     "PreToolUse": [
>       {
>         "matcher": "Bash",
>         "hooks": [
>           {
>             "type": "command",
>             "if": "Bash(rm *)",
>             "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh",
>             "args": []
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> The script reads the JSON input from stdin, extracts the command, and returns a permissionDecision of "deny" if it contains rm -rf. Save it to .claude/hooks/block-rm.sh in your project and make it executable with chmod +x .claude/hooks/block-rm.sh so Claude Code can run it:
>
> ```bash theme={null}
> #!/bin/bash
> # .claude/hooks/block-rm.sh
> COMMAND=$(jq -r '.tool_input.command')
>
> if echo "$COMMAND" | grep -q 'rm -rf'; then
>   jq -n '{
>     hookSpecificOutput: {
>       hookEventName: "PreToolUse",
>       permissionDecision: "deny",
>       permissionDecisionReason: "Destructive command blocked by hook"
>     }
>   }'
> else
>   exit 0  # no decision; normal permission flow applies
> fi
> ```
>
> This script, like the other Bash examples on this page that parse JSON input, uses jq, so install jq and make sure it is on your PATH before trying them.

## How a hook resolves (cont. 1)

> [tab] Windows (PowerShell)
>
> The matcher Bash|PowerShell covers the PowerShell tool as well as Bash. A single if rule names one tool, so each tool gets its own handler: the first narrows to Bash subcommands matching rm *, the second to PowerShell commands matching Remove-Item *. Both run the same script through powershell.exe:
>
> ```json theme={null}
> {
>   "hooks": {
>     "PreToolUse": [
>       {
>         "matcher": "Bash|PowerShell",
>         "hooks": [
>           {
>             "type": "command",
>             "if": "Bash(rm *)",
>             "command": "powershell.exe",
>             "args": [
>               "-NoProfile",
>               "-ExecutionPolicy",
>               "Bypass",
>               "-File",
>               "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.ps1"
>             ]
>           },
>           {
>             "type": "command",
>             "if": "PowerShell(Remove-Item *)",
>             "command": "powershell.exe",
>             "args": [
>               "-NoProfile",
>               "-ExecutionPolicy",
>               "Bypass",
>               "-File",
>               "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.ps1"
>             ]
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> The -NoProfile flag skips loading your PowerShell profile so the hook starts fast, and -ExecutionPolicy Bypass lets PowerShell run the local script file.
>
> The script reads the JSON input from stdin, extracts the command, and returns a permissionDecision of "deny" if it contains rm -rf or Remove-Item followed by -Recurse. Save it to .claude/hooks/block-rm.ps1 in your project:
>
> ```powershell theme={null}
> # .claude/hooks/block-rm.ps1
> $callInput = [Console]::In.ReadToEnd() | ConvertFrom-Json
> $command = $callInput.tool_input.command
>
> if ($command -match 'rm -rf|Remove-Item.*-Recurse') {
>   @{
>     hookSpecificOutput = @{
>       hookEventName = "PreToolUse"
>       permissionDecision = "deny"
