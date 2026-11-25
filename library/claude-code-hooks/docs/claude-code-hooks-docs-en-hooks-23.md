---
title: "Hooks reference: Exit code output (cont. 8)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output (cont. 8)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-22.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-24.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output (cont. 8).

## Exit code output (cont. 8)

* Can't start: a command hook fails to start, for example because the script or executable doesn't exist
* Exit code other than 0 or 2: counts for a command hook even if it printed JSON that allows the action, such as permissionDecision: "allow". To return a JSON decision, exit 0
* HTTP error: an HTTP hook's connection fails, or the response status isn't 2xx
* MCP failure: an mcp_tool hook's server isn't connected, or its tool returns an error. With "block" set on an event such as PreToolUse or UserPromptSubmit, a non-empty answer also counts unless it's {} or JSON that sets a hook output field other than reason
* Timeout: the hook reaches its timeout
* Invalid output: the JSON output can't be parsed or fails schema validation. For an HTTP hook, a 2xx body that is neither empty nor a JSON object also counts. Plain-text stdout from a command hook isn't a failure

With "block" set, a failure does what exit code 2 does on that event, except on PermissionRequest, where it denies the request. For example, a PreToolUse failure blocks the tool call and a UserPromptSubmit failure blocks the prompt.

The field has no effect on these hooks:

* Stop, SubagentStop, TaskCompleted, and TeammateIdle hooks: exit code 2 on these events sends Claude back to keep working, and Claude can't repair a hook that won't run
* Background command hooks: command hooks that set async or asyncRewake

> [!NOTE]
>
> If you use Code Mode, timeouts on PreToolUse work differently. See [Tool call refused by a hook](https://code.claude.com/docs/en/code-mode.md#tool-call-refused-by-a-hook).

#### Failed hooks on Windows without Git Bash

If the error for a blocked tool call or injected command includes this text, a command hook on PreToolUse, PermissionRequest, or PreSkillShellCommand failed or timed out and blocked it:

## Exit code output (cont. 9)

```text theme={null}
blocking because Git Bash wasn't found, so only exit code 0 or 2 counts as this hook's verdict.
```

If the error also says PowerShell started no program, start with the fixes for a command that is only quoted strings, which PowerShell prints instead of running.

Without Git Bash, any exit code other than 0 or 2 from that hook counts as a failure, even when it prints JSON that doesn't deny the call. To find out why the hook failed, check the debug log. Then pick the fix that matches your hook:
