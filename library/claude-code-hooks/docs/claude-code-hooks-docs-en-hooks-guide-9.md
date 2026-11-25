---
title: "Automate actions with hooks: Combine results from multiple hooks"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Combine results from multiple hooks."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-8.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-10.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Combine results from multiple hooks.

## Combine results from multiple hooks

When multiple hooks match the same event, every hook's command runs to completion before Claude Code merges the results. One hook returning deny doesn't stop sibling hooks from executing. Don't rely on one hook's deny to suppress side effects in another hook.

After all matching hooks finish, Claude Code combines their outputs. For PreToolUse permission decisions, the most restrictive answer applies, in the order deny, defer, ask, allow. Text from additionalContext is kept from every hook and passed to Claude together.

The example below registers two PreToolUse hooks on Bash. The first appends every command to a log file and exits 0. The second runs a script that exits 2 to deny when the command contains rm -rf:

```json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r .tool_input.command >> ~/.claude/bash.log"
          },
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-rm-rf.sh"
          }
        ]
      }
    ]
  }
}
```

When Claude tries to run rm -rf /tmp/build, both hooks execute in parallel. The logging hook writes the command to ~/.claude/bash.log and exits 0, which reports no decision. The guardrail hook exits 2, which denies the tool call. The deny takes precedence, so Claude Code blocks the command and shows Claude the guardrail's stderr. The log entry is still written because the logging hook already ran.

## Read input and return output

Hooks communicate with Claude Code through stdin, stdout, stderr, and exit codes. When an event fires, Claude Code passes event-specific data as JSON to your script's stdin. Your script reads that data, does its work, and tells Claude Code what to do next via the exit code.

#### Hook input

Every event includes common fields like session_id, a unique ID for the session, and cwd, the working directory when the event fired, but each event type adds different data. When Claude runs a Bash command, a PreToolUse hook receives these fields on stdin:

* hook_event_name: the event that triggered the hook
* tool_name: the tool Claude is about to use
* tool_input: the arguments Claude passed to the tool. For Bash, its command field holds the shell command.

For example, the hook input for an npm test command looks like this:

```json theme={null}
{
  "session_id": "abc123",
  "cwd": "/Users/sarah/myproject",
  "hook_event_name": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": {
    "command": "npm test"
  }
}
```

Your script can parse that JSON and act on any of those fields. UserPromptSubmit hooks get the prompt text instead, SessionStart hooks get a source of startup, resume, clear, compact, or fork, and so on. See [Common input fields](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference for shared fields, and each event's section for event-specific schemas.

#### Hook output

Your script tells Claude Code what to do next by writing to stdout or stderr and exiting with a specific code. The following PreToolUse hook blocks a command:

```bash theme={null}
#!/bin/bash
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command')

if echo "$COMMAND" | grep -q "drop table"; then
  echo "Blocked: dropping tables is not allowed" >&2  # stderr becomes Claude's feedback
  exit 2                                               # exit 2 = block the action
fi

exit 0  # exit 0 = no decision; the normal permission flow applies
```
