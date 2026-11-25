---
title: "Hooks reference: Notification (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Notification (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-59.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-61.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Notification (cont. 3).

## Notification (cont. 3)

> [!NOTE]
>
> The permission_prompt, idle_prompt, elicitation_dialog, and elicitation_url_dialog types share their timing with desktop notifications, so in terminal sessions you only see them when you appear to be away from the terminal:
>
> * Expect permission_prompt once you haven't typed for about six seconds. The timer starts when the permission prompt appears, and each keystroke defers it. To run a hook immediately when Claude asks for permission to use a tool, use PermissionRequest instead.
> * Expect idle_prompt about 60 seconds after Claude finishes responding, and only if you haven't typed since and no background agent, such as a background [subagent](https://code.claude.com/docs/en/sub-agents.md), is still running. Claude Code doesn't send idle_prompt while it waits for a claude.ai usage limit to reset. When the wait ends on its own, one of the quota_auto_resume_* types fires instead.
> * Expect elicitation_dialog for an elicitation form, or elicitation_url_dialog for a browser URL request, once you haven't typed for about six seconds.
>
> A permission request or elicitation that arrives while another dialog is on screen keeps the same six-second timing, timed from when the request arrives. Its notification can reach you while the request still waits behind the open dialog.

Claude Code times permission_prompt differently in sessions where it sends permission requests to the Agent SDK's [canUseTool callback](https://code.claude.com/docs/en/agent-sdk/user-input), which is how Claude Desktop and the VS Code extension host Claude Code:

* Expect permission_prompt about six seconds after Claude asks for permission. Claude Code doesn't defer it while you type.
* If you or a PermissionRequest hook answer sooner, Claude Code doesn't run permission_prompt.
* Set [CLAUDE_CODE_DISABLE_PERMISSION_PROMPT_NOTIFY_HOOKS](https://code.claude.com/docs/en/env-vars) to 1 to turn permission_prompt off in these sessions.

## Notification (cont. 4)

Before v2.1.233, permission_prompt didn't fire in these sessions.

Use separate matchers to run different handlers depending on the notification type. This configuration triggers a permission-specific alert script when Claude needs permission approval and a different notification when Claude has been idle:

```json theme={null}
{
  "hooks": {
    "Notification": [
      {
        "matcher": "permission_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/permission-alert.sh"
          }
        ]
      },
      {
        "matcher": "idle_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/idle-notification.sh"
          }
        ]
      }
    ]
  }
}
```

#### Notification input

In addition to the common input fields, Notification hooks receive message with the notification text, an optional title, and notification_type indicating which type fired.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "Notification",
  "message": "Claude needs your permission",
  "notification_type": "permission_prompt"
}
```

Notification hooks can't block or modify notifications. Claude Code discards their systemMessage and continue fields but still emits terminalSequence.
