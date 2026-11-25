---
title: "Hooks reference: PreToolUse (cont. 15)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 15)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-48.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-50.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 15).

## PreToolUse (cont. 15)

For AskUserQuestion, echo back the original questions array and add an answers object mapping each question's text to the chosen answer. This output answers one question with React:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "updatedInput": {
      "questions": [
        {
          "question": "Which framework?",
          "header": "Framework",
          "options": [{"label": "React", "description": "Component library"}, {"label": "Vue", "description": "Progressive framework"}],
          "multiSelect": false
        }
      ],
      "answers": {"Which framework?": "React"}
    }
  }
}
```

An MCP tool whose server marks it with [_meta["anthropic/requiresUserInteraction"]](https://code.claude.com/docs/en/mcp#require-approval-for-a-specific-tool) is stricter: a hook can't skip its approval prompt with "allow", with or without updatedInput, because Claude Code can't confirm the hook collected the interaction the tool needs.

#### Defer a tool call for later

"defer" is for integrations that run claude -p as a subprocess and read its JSON output, such as an Agent SDK app or a custom UI built on top of Claude Code. It lets that calling process pause Claude at a tool call, collect input through its own interface, and resume where it left off.

Claude Code honors "defer" only in [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the -p flag, and only when Claude makes a single tool call in the turn:

* In interactive sessions: it logs a warning and ignores the hook result
* Several tool calls at once: "defer" is ignored with a warning and the tool proceeds through the normal permission flow

## PreToolUse (cont. 16)

The AskUserQuestion tool is the typical case: Claude wants to ask the user something, but there is no terminal to answer in. A -p run offers AskUserQuestion only when it has a [permission host](https://code.claude.com/docs/en/headless.md#turn-off-permission-prompts-in-unattended-runs), such as an MCP tool you pass with --permission-prompt-tool, so start the run with one. The round trip works like this:

1. Claude calls AskUserQuestion. The PreToolUse hook fires.
2. The hook returns permissionDecision: "defer". The tool doesn't execute. The turn ends with a result carrying stop_reason: "tool_deferred", and the pending tool call stays in the transcript.
3. The calling process reads deferred_tool_use from the SDK result, surfaces the question in its own UI, and waits for an answer.
4. The calling process runs claude -p --resume <session-id> with the same permission host. The same tool call fires PreToolUse again.
5. The hook returns permissionDecision: "allow" with the answer in updatedInput. The tool executes and Claude continues.

The deferred_tool_use field carries the tool's id, name, and input:

```json theme={null}
{
  "type": "result",
  "subtype": "success",
  "stop_reason": "tool_deferred",
  "session_id": "abc123",
  "deferred_tool_use": {
    "id": "toolu_01abc",
    "name": "AskUserQuestion",
    "input": { "questions": [{ "question": "Which framework?", "header": "Framework", "options": [{"label": "React", "description": "Component library"}, {"label": "Vue", "description": "Progressive framework"}], "multiSelect": false }] }
  }
}
```

There is no timeout or retry limit. The session stays on disk until the [cleanupPeriodDays](https://code.claude.com/docs/en/settings-reference#cleanupperioddays) [retention sweep](https://code.claude.com/docs/en/claude-directory.md#cleaned-up-automatically) deletes it, after 30 days by default.
