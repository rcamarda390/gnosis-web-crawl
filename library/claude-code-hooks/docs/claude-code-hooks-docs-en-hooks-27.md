---
title: "Hooks reference: JSON output (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: JSON output (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-26.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-28.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: JSON output (cont. 1).

## JSON output (cont. 1)

* Universal fields like continue are listed in the table below. Every event accepts them, but some events discard them or deliver systemMessage somewhere other than the transcript. Each event's section says so. terminalSequence works on those events too, with the exceptions listed under Emit terminal notifications.
* Top-level decision and reason are used by some events to block or provide feedback.
* hookSpecificOutput is a nested object for events that need richer control. It requires a hookEventName field set to the event name.

| Field | Default | Description |
| :- | :- | :- |
| continue | true | If false, Claude stops processing entirely after the hook runs. It doesn't block a PreToolUse tool call, so to do that, also return permissionDecision: "deny" |
| stopReason | none | Message shown to the user when continue is false. It stays in the conversation, so Claude sees it if the conversation continues |
| suppressOutput | false | Has no effect |
| systemMessage | none | Warning message shown to the user. In [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview.md) and [--output-format stream-json](https://code.claude.com/docs/en/headless) output, it can arrive as an [SDKInformationalMessage](https://code.claude.com/docs/en/agent-sdk/typescript#sdkinformationalmessage) |
| terminalSequence | none | A terminal escape sequence for Claude Code to emit on your behalf, such as a desktop notification, window title, or bell. Restricted to OSC 0/1/2/9/99/777 and BEL. If the value contains anything outside the allowlist, the field is ignored. Use this instead of writing to /dev/tty, which is unavailable to hooks |

To stop Claude entirely:

```json theme={null}
{ "continue": false, "stopReason": "Build failed, fix errors before continuing" }
```

## JSON output (cont. 2)

For PreToolUse and PostToolUse hooks, the stop applies even when the tool call fails or completes while Claude is still streaming a response. It doesn't apply when the permission check refuses a PreToolUse call.

#### Emit terminal notifications

Hooks run without a controlling terminal, so writing escape sequences directly to /dev/tty fails. Instead, return the escape sequence in the terminalSequence field and Claude Code emits it for you through its own terminal write path. This is race-free and works on Windows where there is no /dev/tty.

The field accepts a string of one or more allowlisted escape sequences:

* OSC 0, 1, 2: window and icon titles
* OSC 9: iTerm2, ConEmu, Windows Terminal, and WezTerm notifications, including 9;4 taskbar progress
* OSC 99: Kitty notifications
* OSC 777: urxvt, Ghostty, and Warp notifications
* Bare BEL

Sequences may be terminated with BEL or with ST. Anything outside the allowlist, including CSI cursor and color sequences, OSC palette sequences, OSC 8 hyperlinks, OSC 52 clipboard writes, and OSC 1337, is rejected and the field is ignored.

Claude Code writes the sequence itself when it processes your hook's output, so the field works on events that discard systemMessage and continue, such as Notification and StopFailure. It has some limits:

* Claude Code writes the sequence only in an interactive session, and only while its interface is open. In non-interactive mode with the -p flag and in the Agent SDK, it ignores the field.
* The field works only from a hook that doesn't run in the background, so leave async and asyncRewake off.
* A WorktreeCreate command hook can't return JSON, because Claude Code reads its stdout as the worktree path. An HTTP WorktreeCreate hook returns JSON and can include the field.
