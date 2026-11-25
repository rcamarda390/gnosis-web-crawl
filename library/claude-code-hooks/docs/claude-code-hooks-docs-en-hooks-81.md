---
title: "Hooks reference: Elicitation (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Elicitation (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-80.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-82.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Elicitation (cont. 2).

## Elicitation (cont. 2)

Claude Code ignored a top-level decision from Elicitation and ElicitationResult hooks from v2.1.105 until the fix in v2.1.284.

#### Answer a form request from a script

This example answers one recurring question for the user. An MCP server named issue-tracker asks for a project key in a form, and the hook fills in DOCS. The script accepts when project_key is the form's single field. For any other request it prints nothing, so the dialog appears.

> [tab] macOS/Linux
>
> Register a command hook for the event in your settings file, with the server name as the matcher:
>
> ```json theme={null}
> {
>   "hooks": {
>     "Elicitation": [
>       {
>         "matcher": "issue-tracker",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/answer-project-key.sh",
>             "args": []
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> Save this script to .claude/hooks/answer-project-key.sh in your project and make it executable with chmod +x:
>
> ```bash theme={null}
> #!/bin/bash
> input=$(cat)
> fields=$(jq -c '.requested_schema.properties // {} | keys' <<<"$input")
>
> if [ "$fields" = '["project_key"]' ]; then
>   jq -n '{hookSpecificOutput: {hookEventName: "Elicitation", action: "accept", content: {project_key: "DOCS"}}}'
> fi
> ```

## Elicitation (cont. 3)

> [tab] Windows (PowerShell)
>
> Register a command hook that runs the script through PowerShell, with the server name as the matcher:
>
> ```json theme={null}
> {
>   "hooks": {
>     "Elicitation": [
>       {
>         "matcher": "issue-tracker",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "powershell.exe",
>             "args": [
>               "-NoProfile",
>               "-ExecutionPolicy",
>               "Bypass",
>               "-File",
>               "${CLAUDE_PROJECT_DIR}/.claude/hooks/answer-project-key.ps1"
>             ]
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> Save this script to .claude/hooks/answer-project-key.ps1 in your project:
>
> ```powershell theme={null}
> $request = [Console]::In.ReadToEnd() | ConvertFrom-Json
> $fields = @($request.requested_schema.properties.PSObject.Properties.Name)
>
> if ($fields.Count -eq 1 -and $fields[0] -eq 'project_key') {
>   @{
>     hookSpecificOutput = @{
>       hookEventName = "Elicitation"
>       action = "accept"
>       content = @{ project_key = "DOCS" }
>     }
>   } | ConvertTo-Json -Depth 3
> }
> ```

To confirm the hook works, start Claude Code with claude --debug and give Claude a task that makes the server ask for the project key. No dialog appears, and the debug log has a line that contains Elicitation resolved by hook: and accept.
