---
title: "Hooks reference: MessageDisplay (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: MessageDisplay (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-40.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-42.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: MessageDisplay (cont. 1).

## MessageDisplay (cont. 1)

In addition to the common input fields, MessageDisplay hooks receive identifiers for the turn and message, the position of this call within the message, and the new text in delta. Batch boundaries depend on how the text streams, so use index and final to track progress through a message rather than expecting lines to be grouped a particular way.

| Field | Description |
| :- | :- |
| turn_id | UUID of the current turn |
| message_id | UUID of the assistant message being displayed. Stable across every batch of the same message. This is not the API msg_… id, so it can't be correlated with transcript message ids |
| index | Zero-based index of this batch within the message |
| final | true on the message's last batch. Each message has exactly one final batch |
| delta | The newly completed lines since the prior batch, terminating newlines included. Always whole lines, except the final batch which may end mid-line. In interactive runs, the final batch's delta is empty when the message ends on a newline, so treat final, not a non-empty delta, as the end-of-message signal. In Agent SDK and claude -p runs, the single call carries the entire message |

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../transcript.jsonl",
  "cwd": "/Users/my-project",
  "hook_event_name": "MessageDisplay",
  "turn_id": "0c9e6a2f-7d41-4f4e-9a15-3f4f7c2b8d10",
  "message_id": "5b2a9c8e-1f63-4d8a-b7c4-9e0d2a6f1c3b",
  "index": 0,
  "final": false,
  "delta": "Here is the plan:\n"
}
```

#### MessageDisplay output

In addition to the JSON output fields available to all hooks, MessageDisplay hooks can return displayContent to replace the delta on screen:

| Field | Description |
| :- | :- |
| displayContent | Text displayed in place of the delta. Omit it to display the original |

## MessageDisplay (cont. 2)

MessageDisplay hooks have no decision control. They can't block the message or change what is stored in the transcript or sent to Claude. Claude Code acts on displayContent from their JSON output and discards systemMessage and continue.

This example strips markdown formatting from Claude's responses for a plain-text display. The script reads each batch from stdin, removes bold markers and inline code backticks from delta, and returns the result as displayContent.

> [tab] macOS/Linux
>
> Register a command hook for the event in your settings file:
>
> ```json theme={null}
> {
>   "hooks": {
>     "MessageDisplay": [
>       {
>         "hooks": [
>           {
>             "type": "command",
>             "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/plain-display.sh",
>             "args": []
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> Save this script to .claude/hooks/plain-display.sh in your project and make it executable with chmod +x:
>
> ```bash theme={null}
> #!/bin/bash
> jq '{hookSpecificOutput: {hookEventName: "MessageDisplay", displayContent: (.delta | gsub("\\*\\*"; "") | gsub("`"; ""))}}'
> ```
