---
title: "Hooks reference: MessageDisplay (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: MessageDisplay (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-41.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-43.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: MessageDisplay (cont. 3).

## MessageDisplay (cont. 3)

> [tab] Windows (PowerShell)
>
> Register a command hook that runs the script through PowerShell:
>
> ```json theme={null}
> {
>   "hooks": {
>     "MessageDisplay": [
>       {
>         "hooks": [
>           {
>             "type": "command",
>             "command": "powershell.exe",
>             "args": [
>               "-NoProfile",
>               "-ExecutionPolicy",
>               "Bypass",
>               "-File",
>               "${CLAUDE_PROJECT_DIR}/.claude/hooks/plain-display.ps1"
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
> Save this script to .claude/hooks/plain-display.ps1 in your project:
>
> ```powershell theme={null}
> $batch = [Console]::In.ReadToEnd() | ConvertFrom-Json
> $text = $batch.delta -replace '\*\*', '' -replace '`', ''
> @{
>   hookSpecificOutput = @{
>     hookEventName = "MessageDisplay"
>     displayContent = $text
>   }
> } | ConvertTo-Json
> ```

Batches with no markdown pass through unchanged. If the script fails, for example because jq is missing, Claude Code displays the original text and notes the failure only in debug output, not in the session.

## PreToolUse

Runs after Claude creates tool parameters and before processing the tool call. Matches on tool names other than EndConversation: built-in tools such as Bash, PowerShell, Edit, Write, Read, Glob, Grep, Agent, Workflow, WebFetch, WebSearch, AskUserQuestion, and ExitPlanMode, and any MCP tool names.

To run a hook when a specific file changes on disk, whatever wrote it, use FileChanged instead of matching file-editing tools by name. Unlike PreToolUse, Claude Code runs FileChanged hooks after the change, and they have no decision control, so they can't block the write.

## PreToolUse (cont. 1)

> [!WARNING]
>
> PreToolUse runs when Claude calls a tool. It doesn't fire for [injected commands](https://code.claude.com/docs/en/skills.md#inject-dynamic-context), the shell commands that pass a [permission check](https://code.claude.com/docs/en/skills.md#permission-checks-on-injected-commands) and run while a skill loads. To log or block those, add a PreSkillShellCommand hook.
>
> By default, files you [reference with @ in your prompt](https://code.claude.com/docs/en/common-workflows#reference-files-and-directories) are added without any tool call. Claude Code inserts their contents while building the prompt, so no PreToolUse hook fires for them, including hooks matching Read. PreToolUse also doesn't fire for [EndConversation](https://code.claude.com/docs/en/tools-reference#endconversation-tool-behavior).
>
> You can block specific paths from @ references, or turn the insertion off:
>
> * Block specific paths: add a [Read deny rule](https://code.claude.com/docs/en/permissions#read-and-edit) for them
> * Turn the insertion off: set [CLAUDE_CODE_DISABLE_FILE_MENTIONS=1](https://code.claude.com/docs/en/env-vars#variables) in your shell, user settings, or managed settings. Claude then gets the mentioned paths with a note to read them using its file tools. If it does, your matching PreToolUse hooks run. The variable requires Claude Code v2.1.299 or later, and Claude Code ignores it in project and local settings.

Use PreToolUse decision control to allow, deny, ask, or defer the tool call.

An [Agent SDK callback hook](https://code.claude.com/docs/en/agent-sdk/hooks.md#hook-timeout) on PreToolUse that exceeds its timeout blocks the tool call.

#### PreToolUse input

In addition to the common input fields, PreToolUse hooks receive tool_name, tool_input, and tool_use_id.
