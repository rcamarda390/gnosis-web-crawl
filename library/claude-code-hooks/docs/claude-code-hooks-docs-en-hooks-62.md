---
title: "Hooks reference: SubagentStop"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: SubagentStop."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-61.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-63.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: SubagentStop.

## SubagentStop

Runs when a Claude Code subagent has finished responding. Matches on agent type, same values as SubagentStart.

> [!NOTE]
>
> For the built-in [web-fetch subagent](https://code.claude.com/docs/en/tools-reference#web-fetch-subagent), Claude Code runs SubagentStop hooks from managed settings only. For a hook set anywhere else, match WebFetch in a PostToolUse hook instead.

#### SubagentStop input

In addition to the common input fields, SubagentStop hooks receive stop_hook_active, agent_id, agent_type, agent_transcript_path, and last_assistant_message. The transcript_path is the main session's transcript, while agent_transcript_path is the subagent's own transcript stored in a nested subagents/ folder. The last_assistant_message field contains the text content of the subagent's final response.

Claude Code runs internal agents for some of its own features, such as [prompt suggestions](https://code.claude.com/docs/en/interactive-mode.md#prompt-suggestions) and [/btw side questions](https://code.claude.com/docs/en/interactive-mode#side-questions-with-%2Fbtw), and SubagentStop fires when one of those finishes too. For those events, agent_type is the agent name the session itself runs as, such as one set with [--agent](https://code.claude.com/docs/en/cli-reference#cli-flags) or the [agent setting](https://code.claude.com/docs/en/settings-reference#agent), and an empty string when the session runs without one.

A matcher that names agent types doesn't match an empty agent_type. A hook whose matcher is omitted, "", or "*", or is a regular expression that matches an empty string, runs for events with an empty agent_type too.

## SubagentStop (cont. 1)

On Claude Code v2.1.271 or later, a subagent that runs with the [SubagentHandback](https://code.claude.com/docs/en/tools-reference) tool delivers its report through that tool before it stops. The last_assistant_message field then holds the subagent's closing text, if any, which is not the delivered report. The report is that call's message input, which a PreToolUse or PostToolUse hook matched on SubagentHandback receives as tool_input.message.

SubagentStop hooks also receive the background_tasks and session_crons arrays described under Stop input. Both arrays are scoped to the parent session, not the subagent.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "~/.claude/projects/.../abc123.jsonl",
  "cwd": "/Users/...",
  "permission_mode": "default",
  "hook_event_name": "SubagentStop",
  "stop_hook_active": false,
  "agent_id": "def456",
  "agent_type": "Explore",
  "agent_transcript_path": "~/.claude/projects/.../abc123/subagents/agent-def456.jsonl",
  "last_assistant_message": "Analysis complete. Found 3 potential issues...",
  "background_tasks": [],
  "session_crons": []
}
```

SubagentStop hooks use the same decision control format as Stop hooks, including hookSpecificOutput.additionalContext with hookEventName set to "SubagentStop", for non-error feedback that keeps the subagent running. Returning decision: "block" with a reason keeps the subagent running and delivers reason to the subagent as its next instruction. To inject context into the parent session after a subagent returns, use a PostToolUse hook on the Agent tool instead.
