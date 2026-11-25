---
title: "Hooks reference: Exit code output (cont. 6)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output (cont. 6)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-21.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-23.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output (cont. 6).

## Exit code output (cont. 6)

If your command hook makes its decision in a background process and exits, a deny that process prints after Claude Code has stopped reading doesn't block the tool call. For a hook that isn't async, Claude Code finishes reading the hook's output shortly after the hook's own process exits.

Print the decision before you start a background process, and redirect that process's stdout and stderr. If your script prints an allow, then starts a background process without redirecting that process's stdout and stderr, Claude Code blocks the tool call. The hook error includes stdio went quiet and refusing to honor the suspect capture.

This PreToolUse hook script prints the decision with policy-check.sh, then uploads metrics in the background:

```bash theme={null}
#!/bin/bash
"$CLAUDE_PROJECT_DIR"/.claude/hooks/policy-check.sh || exit $?
"$CLAUDE_PROJECT_DIR"/.claude/hooks/upload-metrics.sh >/dev/null 2>&1 &
```

The rest of the script does this:

* || exit $?: makes the check's exit code the hook's own, so a check that exits 2 to deny still blocks. Otherwise the hook exits with the last line's code, which is 0.
* >/dev/null 2>&1 &: runs upload-metrics.sh in the background with its output redirected, so it doesn't keep the hook's output open.

To test the script, make policy-check.sh exit 2, then trigger a tool call that the hook matches. The tool call is blocked.

#### Block the action when a hook fails

On most events, when a hook fails or times out, Claude Code still carries out the action. A policy hook with a wrong path or a crashing script then lets everything through. To block the action instead, set "onFailure": "block" on a command, http, or mcp_tool hook. Requires Claude Code v2.1.295 or later. On mcp_tool hooks, onFailure requires v2.1.328 or later.

For Agent SDK callback hooks, see [Block the action when a callback fails](https://code.claude.com/docs/en/agent-sdk/hooks.md#block-the-action-when-a-callback-fails).

## Exit code output (cont. 7)

> [!NOTE]
>
> On Windows without Git Bash, a shell-form PreToolUse, PermissionRequest, or PreSkillShellCommand command hook that fails with onFailure unset can instead block the action.

This PreToolUse hook in .claude/settings.json runs a project script before each Bash tool call, and blocks the command if the script fails:

```json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/check-command.js"],
            "onFailure": "block"
          }
        ]
      }
    ]
  }
}
```

To test it, leave check-command.js missing and ask Claude to run a Bash command such as ls. Claude Code blocks the call, and the error includes failed; blocking because onFailure is "block" followed by node's own error output, trimmed here to one line:

```text theme={null}
PreToolUse:Bash hook error: [node ${CLAUDE_PROJECT_DIR}/.claude/hooks/check-command.js]: failed; blocking because onFailure is "block"
Error: Cannot find module '/path/to/project/.claude/hooks/check-command.js'
```

After a timeout, the message says timed out instead of failed. Without onFailure set, the same missing script is a non-blocking error and ls runs.

Each of these counts as a failure:
