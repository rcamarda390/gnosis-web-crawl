---
title: "Hooks reference: PreModelSwitch"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreModelSwitch."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-75.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-77.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreModelSwitch.

## PreModelSwitch

Runs before Claude Code applies a model switch that you or a client requested. Use it to block a switch, require confirmation, or show what the switch will cost before it happens.

PreModelSwitch requires Claude Code v2.1.251 or later. Claude Code runs it for these requests:

* /model <name> and the /model picker
* The Option+P or Alt+P model picker
* The Model setting in /config
* Turning on [fast mode](https://code.claude.com/docs/en/fast-mode.md) when that changes the session's model
* A set_model request, or a model change in an apply_flag_settings request, from an [Agent SDK](https://code.claude.com/docs/en/agent-sdk/typescript.md#query-object) host or [Remote Control](https://code.claude.com/docs/en/remote-control.md)

Claude Code doesn't run PreModelSwitch hooks for switches it makes on its own, such as an [automatic model fallback](https://code.claude.com/docs/en/model-config.md#automatic-model-fallback) or restoring the model when you resume a session. Those changes reach PostModelSwitch only.

Claude Code compares the matcher against the canonical name of the model the session is switching to, ignoring any [1m] suffix. An alias such as opus, a dated model ID, and a provider-specific ID such as an Amazon Bedrock model ID all match the one canonical name they resolve to, so claude-opus-5 covers every spelling of Opus 5.

When Claude Code can't determine a canonical name for the target, for example a custom model ID that only your [LLM gateway](https://code.claude.com/docs/en/llm-gateway) knows, it runs every PreModelSwitch hook regardless of matcher. A hook that blocks should therefore check to_model from its input rather than rely on the matcher alone.

## PreModelSwitch (cont. 1)

Write the matcher as an exact name, a |-separated list such as claude-opus-4-6|claude-opus-5, or a regular expression such as .*opus.*. This example uses an exact-name matcher and also checks to_model from the hook input, so it refuses a switch to Opus 4.6 by exiting with code 2 and lets any other target through:

> [tab] macOS/Linux
>
> The command checks to_model with jq:
>
> ```json theme={null}
> {
>   "hooks": {
>     "PreModelSwitch": [
>       {
>         "matcher": "claude-opus-4-6",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "jq -e '.to_model | test(\"opus-4-6\")' > /dev/null && { echo 'Opus 4.6 is retired for this project. Use a newer model.' >&2; exit 2; }; exit 0"
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

> [tab] Windows (PowerShell)
>
> Register a command hook that runs a script through PowerShell:
>
> ```json theme={null}
> {
>   "hooks": {
>     "PreModelSwitch": [
>       {
>         "matcher": "claude-opus-4-6",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "powershell.exe",
>             "args": [
>               "-NoProfile",
>               "-ExecutionPolicy",
>               "Bypass",
>               "-File",
>               "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-opus-46.ps1"
>             ]
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> Save this script to .claude/hooks/block-opus-46.ps1 in your project:
>
> ```powershell theme={null}
> $hookInput = [Console]::In.ReadToEnd() | ConvertFrom-Json
> if ($hookInput.to_model -match 'opus-4-6') {
>   [Console]::Error.WriteLine('Opus 4.6 is retired for this project. Use a newer model.')
>   exit 2
> }
> exit 0
> ```

To confirm the hook works, run /model claude-opus-4-6 from a session running a different model. Claude Code keeps the current model and reports that a PreModelSwitch hook blocked the switch, with your message as the reason.

#### PreModelSwitch input
