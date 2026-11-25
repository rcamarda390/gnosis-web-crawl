---
title: "Hooks reference: PreSkillShellCommand (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreSkillShellCommand (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-39.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-41.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreSkillShellCommand (cont. 3).

## PreSkillShellCommand (cont. 3)

For a JSON response, use the PreToolUse format. To use one script on both events, leave hookEventName as PreToolUse. For a script you run only on this event, you can set hookEventName to PreSkillShellCommand.

| Hook outcome | What happens |
| :- | :- |
| Exit 0 with no decision, or permissionDecision: "allow" | The command runs unless another hook blocks it |
| Exit 2, permissionDecision: "deny", or top-level decision: "block" | The command doesn't run. The skill still loads, and Claude reads [not run: blocked by hook: <reason>] in place of the command's output. |
| permissionDecision: "ask" or "defer", or any updatedInput | Claude Code blocks the command the same way as "deny" |
| continue: false | Invoking the skill fails with Operation stopped by hook: <stopReason>. None of its injected commands runs, because Claude Code collects your hooks' answers before it runs the first one. |
| A command, http, or mcp_tool hook fails, for example by exiting 1 with no JSON output, or times out | The command runs unless the hook is one whose failure blocks the action. In a [Code Mode](https://code.claude.com/docs/en/code-mode.md#tool-call-refused-by-a-hook) session where Claude has already run code, a timeout blocks the command by default. |

When you type a skill's name in your terminal, a Not run in /<name> line reports a blocked command. A Ran anyway in /<name> line reports a command that ran after its hook failed or timed out.

To give a reason for a block, write it to stderr when you exit 2. In JSON, put it in permissionDecisionReason, or in reason beside a top-level decision. While [Remote Control](https://code.claude.com/docs/en/remote-control.md) is connected, the hook still blocks, and neither you nor Claude sees the reason. Find it in the debug log.

## MessageDisplay

Runs while an assistant message streams to the screen. Claude Code displays the message in increments: each time a batch of newly completed lines is ready to render, the hook runs once with those lines and Claude Code renders the hook's replacement text in their place. A long message produces several calls; a short message may produce only one.

Use MessageDisplay to:

* strip markdown for a minimal display
* transform the text an Agent SDK application shows its users

Claude Code holds each batch until your hook returns, so keep the hook fast. If the hook fails or times out, Claude Code displays the original text. The default timeout for this event is 10 seconds; if your hook needs more time, set the timeout field in the hook entry.

MessageDisplay is display-only: the replacement text changes only what is rendered on screen. The transcript and what Claude sees keep the original text, so Claude never sees the replacement, and verbose mode shows the original. The hook receives assistant message text only, so tool results and the text you type render unchanged.

MessageDisplay doesn't support matchers and fires for every assistant message that streams text; messages with no text, such as tool-call-only responses, don't trigger it.

In non-interactive runs, including Agent SDK queries and claude -p, MessageDisplay runs once per assistant message instead of once per batch of lines. The single call arrives after the message completes and carries the full message text: index is 0, final is true, and delta holds the entire message. A hook that collects the delta text for each message receives the same total text in both modes.

#### MessageDisplay input
