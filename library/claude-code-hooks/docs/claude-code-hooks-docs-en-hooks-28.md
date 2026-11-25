---
title: "Hooks reference: JSON output (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: JSON output (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-27.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-29.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: JSON output (cont. 3).

## JSON output (cont. 3)

If you use tmux or GNU screen, complete the setup for them first. The example below fires a desktop notification from a Notification hook in a terminal that reads OSC 777, such as Ghostty or Warp. The script's jq -nc --arg call builds the JSON output and escapes any quotes, backslashes, and newlines in the notification message:

```bash theme={null}
#!/bin/bash
# Notification hook: ping the desktop when Claude Code needs attention.
input=$(cat)
title="Claude Code"
body=$(jq -r '.message // "Needs your attention"' <<<"$input")
seq=$(printf '\033]777;notify;%s;%s\007' "$title" "$body")
jq -nc --arg seq "$seq" '{terminalSequence: $seq}'
```

The { "terminalSequence": "..." } shape is the same from any shell or language.

#### Get terminal notifications inside tmux or GNU screen

When Claude Code runs inside tmux or GNU screen, OSC sequences need the following to reach your terminal application:

* tmux 3.3 or later: add set -g allow-passthrough on to ~/.tmux.conf, then run tmux source-file ~/.tmux.conf from a shell. The option applies to every program in those panes, not only Claude Code. With on, only panes tmux is showing can send them. To let other panes in a session you're attached to send them too, use all in place of on, on tmux 3.4 or later.
* GNU screen: keep Claude Code's window showing in screen, because sequences from a background window don't reach your terminal application

#### Add context for Claude

The additionalContext field passes a string from your hook into Claude's context window. Claude Code wraps the string in a [system reminder](https://code.claude.com/docs/en/glossary.md#system-reminder) and inserts it into the conversation at the point where the hook fired. Claude reads the reminder on the next model request, but it doesn't appear as a chat message in the interface.

Return additionalContext inside hookSpecificOutput alongside the event name:

## JSON output (cont. 4)

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "This file is generated. Edit src/schema.ts and run `bun generate` instead."
  }
}
```

Where the reminder appears depends on the event:

* SessionStart and SubagentStart: at the start of the conversation, before the first prompt
* UserPromptSubmit and UserPromptExpansion: alongside the submitted prompt
* PreToolUse, PostToolUse, PostToolUseFailure, and PostToolBatch: next to the tool result
* Stop and SubagentStop: at the end of the turn. The conversation continues so Claude can act on the feedback. See Stop decision control
* PostModelSwitch: with the next request after the switch. See PostModelSwitch decision control for timing

When several hooks return additionalContext for the same event, Claude receives all of the values.

If your string contains a <system-reminder> or </system-reminder> tag, Claude receives the string with that tag's < replaced by &lt;.

If a value exceeds 10,000 characters, Claude Code writes the text to a file in the session directory and passes Claude the file path with a preview of up to the first 2,000 characters instead. Claude can read the file, but Claude Code doesn't ask it to.

Use additionalContext for information Claude should know about the current state of your environment or the operation that just ran:

* Environment state: the current branch, deployment target, or active feature flags
* Conditional project rules: which test command applies to the file just edited, which directories are read-only in this worktree
* External data: open issues assigned to you, recent CI results, content fetched from an internal service
