---
title: "Automate actions with hooks: /hooks shows no hooks configured"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: /hooks shows no hooks configured."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-17.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-19.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: /hooks shows no hooks configured.

## /hooks shows no hooks configured

You edited a settings file but the hooks don't appear in the menu.

* File edits are normally picked up automatically. If they haven't appeared after a few seconds, the file watcher may have missed the change: restart your session to force a reload.
* Verify your JSON is valid: trailing commas and comments aren't allowed
* Confirm the settings file is in the correct location: .claude/settings.json for project hooks, ~/.claude/settings.json for global hooks
* If the menu shows Only hooks from managed settings run here, your organization has set [allowManagedHooksOnly](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly). Hooks in your user, project, and local settings files don't run and aren't listed

## Stop hook hits the block cap

Claude keeps working instead of stopping, then ends the turn with a warning that the Stop hook blocked too many consecutive times.

Claude Code overrides a Stop hook after it blocks eight times in a row with no tool call from Claude in between. Your hook script needs to check whether it already triggered a continuation. Parse the stop_hook_active field from the JSON input and exit early if it's true:

```bash theme={null}
#!/bin/bash
INPUT=$(cat)
if [ "$(echo "$INPUT" | jq -r '.stop_hook_active')" = "true" ]; then
  exit 0  # Allow Claude to stop
fi
# ... rest of your hook logic
```

If your hook legitimately needs more than eight iterations to converge, raise the cap with [CLAUDE_CODE_STOP_HOOK_BLOCK_CAP](https://code.claude.com/docs/en/env-vars).

## Hook JSON has no effect

Your hook prints valid JSON, but the decision doesn't take effect and no error appears in the transcript. Check which cause applies:

* Extra output before the JSON: something else writes to stdout first, usually an unconditional echo in your shell profile, so the output no longer starts with {. See Shell profile output before the JSON.
* A field at the wrong level: compare each field's placement against the [JSON output](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) format. For example, permissionDecision belongs inside hookSpecificOutput, not at the top level. See Fields at the wrong level.

#### Shell profile output before the JSON

Hooks run in non-interactive shells, but Git Bash and some configurations, such as BASH_ENV pointing at ~/.bashrc, still source your profile, and anything the profile prints reaches stdout ahead of your hook's JSON:

```text theme={null}
Shell ready on arm64
{"decision": "block", "reason": "Not allowed"}
```

Unless the hook is [async](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md), Claude Code reads output that doesn't start with { as plain text, so your JSON is ignored. Because the hook exited 0, the transcript shows no error either. To check for this cause, start Claude Code with claude --debug, trigger the hook, and search the [debug log](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for Hook output does not start with {. To fix it, wrap the echo statements in your profile so they run only in interactive shells:

```bash theme={null}
# In ~/.zshrc or ~/.bashrc
if [[ $- == *i* ]]; then
  echo "Shell ready"
fi
```

The $- variable contains shell flags, and i means interactive. Hooks run in non-interactive shells, so the echo is skipped.

#### Fields at the wrong level

## Hook JSON has no effect (cont. 1)

When your hook returns permissionDecision or additionalContext at the top level instead of inside hookSpecificOutput, the JSON still parses, and Claude Code ignores the misplaced fields without reporting an error. To see which fields it ignored, start Claude Code with claude --debug and search the [debug log](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for Hook JSON output had unrecognized keys.
