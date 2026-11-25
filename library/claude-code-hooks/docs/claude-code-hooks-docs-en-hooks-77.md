---
title: "Hooks reference: PreModelSwitch (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreModelSwitch (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-76.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-78.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreModelSwitch (cont. 2).

## PreModelSwitch (cont. 2)

In addition to the common input fields, PreModelSwitch hooks receive the fields in this table. The last five describe what re-sending the conversation to the new model costs, so a hook can show that figure before the switch happens.

| Field | Type | Description |
| :- | :- | :- |
| from_model | string | Model ID the switch changes from |
| to_model | string | Model ID the switch changes to. The matcher compares against this model's canonical name |
| requested_model | string or null | The model the request named: an alias such as opus, a full model ID, or null when the request was for the default model |
| source | string | Where the request came from: "command" for /model <name>, the Model setting in /config, or turning on fast mode; "picker" for a model picker; "sdk" for a set_model request, or a model change in an apply_flag_settings request, from an Agent SDK host or Remote Control |
| context_tokens | number | Tokens the next request re-sends as its prompt: the input, cache read, cache creation, and output tokens of the last response in the main conversation, combined. 0 before the first response |
| prompt_cache_warm | boolean | Whether the current model's prompt cache is likely still warm, meaning the switch forfeits it |
| cache_ttl | string | [Prompt cache lifetime](https://code.claude.com/docs/en/prompt-caching.md#cache-lifetime) of the main conversation at the time of this switch: "5m" or "1h" |
| estimated_cache_write_usd | number | Estimated cost in US dollars of writing context_tokens to the prompt cache on to_model at the cache_ttl rate, excluding the next response. The server may not need to re-cache the whole context, so treat it as an estimate |
| pricing | string | How Claude Code priced estimated_cache_write_usd: "configured" at your organization's own rates when it has configured them, "catalog" at list price, or "default" when to_model has no known price and Claude Code assumed a default rate |

## PreModelSwitch (cont. 3)

This example shows the input for /model opus in a session running Sonnet 5:

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "PreModelSwitch",
  "from_model": "claude-sonnet-5",
  "to_model": "claude-opus-5",
  "requested_model": "opus",
  "source": "command",
  "context_tokens": 182340,
  "prompt_cache_warm": true,
  "cache_ttl": "5m",
  "estimated_cache_write_usd": 1.1396,
  "pricing": "catalog"
}
```

#### PreModelSwitch decision control

PreModelSwitch hooks can cancel the switch, ask the user to confirm it, or let it proceed. Exit code 2 or a top-level decision: "block" cancels the switch.

For finer control, return permissionDecision and permissionDecisionReason in a hookSpecificOutput object, as on PreToolUse. PreModelSwitch accepts "allow", "deny", and "ask". It doesn't accept "defer", updatedInput, or additionalContext. The table below describes both fields:

| Field | Description |
| :- | :- |
| permissionDecision | "allow" proceeds and skips the [confirmation Claude Code shows while the prompt cache is warm](https://code.claude.com/docs/en/prompt-caching.md#switching-models). "deny" cancels the switch. "ask" prompts the user to confirm it |
| permissionDecisionReason | For "deny", shown to the user as the reason the switch was blocked, or returned as the error for a set_model request. For "ask", shown in the confirmation prompt. Ignored for "allow" |

Only /model in an interactive session can show the "ask" prompt. On every other surface, including non-interactive mode with the -p flag, /config, and set_model requests, Claude Code treats "ask" as a refusal.

This example asks the user to confirm and quotes the token count from context_tokens:
