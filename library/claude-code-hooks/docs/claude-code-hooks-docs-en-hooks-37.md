---
title: "Hooks reference: UserPromptSubmit (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: UserPromptSubmit (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-36.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-38.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: UserPromptSubmit (cont. 2).

## UserPromptSubmit (cont. 2)

When the prompt is a [skill](https://code.claude.com/docs/en/skills.md) or custom command you typed, such as /deploy staging, the hook receives that line as you typed it rather than the expanded skill content. If the hook blocks the prompt, the command doesn't run, so shell commands the skill [injects with  !<command> ](https://code.claude.com/docs/en/skills#inject-dynamic-context) don't run either. To match on the command's name or arguments instead, use UserPromptExpansion.

#### UserPromptSubmit decision control

UserPromptSubmit hooks can control whether a submitted prompt is processed and add context. All JSON output fields are available.

There are two ways to add context to the conversation on exit code 0:

* Plain text stdout: Claude Code adds stdout it treats as plain text to Claude's context
* JSON with additionalContext: use the JSON format below for more control. The additionalContext field is added as context

Neither channel produces a visible transcript entry. Plain stdout and the additionalContext value are each injected as a system reminder that starts with the hook's name; Claude reads both. To confirm delivery, check the debug log.

To block a prompt, return a JSON object with decision set to "block":

## UserPromptSubmit (cont. 3)

| Field | Description |
| :- | :- |
| decision | "block" rejects the prompt. Omit to allow the prompt to proceed |
| reason | Shown to the user when decision is "block". Not added to context, except when the hook blocks [Code Mode output](https://code.claude.com/docs/en/code-mode.md#code-output-withheld-by-a-hook) before v2.1.328 |
| additionalContext | String added to Claude's context alongside the submitted prompt. See Add context for Claude |
| sessionTitle | Sets the session title. Use to name sessions automatically based on the prompt content |
| suppressOriginalPrompt | If true when the hook blocks the prompt, leaves the prompt text out of the block message. See What a blocked prompt leaves behind |

If your hook blocks by exiting 2, its stderr text is treated the same way as reason.

```json theme={null}
{
  "decision": "block",
  "reason": "Explanation for decision",
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "My additional context here",
    "sessionTitle": "My session title",
    "suppressOriginalPrompt": true
  }
}
```

#### What a blocked prompt leaves behind

By default the block message shown to the user ends with Original prompt: and the submitted prompt. To leave the prompt out of the message, print JSON with "suppressOriginalPrompt": true inside hookSpecificOutput, whether the hook blocks with decision: "block" or by exiting 2.

Either way, the prompt can still appear in local files such as the session transcript and your prompt history. A blocking hook isn't a way to keep a secret off disk. To limit or remove those files, see [Plaintext storage](https://code.claude.com/docs/en/claude-directory.md#plaintext-storage) and [Clear local data](https://code.claude.com/docs/en/claude-directory.md#clear-local-data).
