---
title: "Hooks reference: SessionStart (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: SessionStart (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-31.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-33.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: SessionStart (cont. 2).

## SessionStart (cont. 2)

| Field | Description |
| :- | :- |
| seconds_since_last_response | Wall-clock seconds since the last response in the resumed transcript |
| context_tokens | Tokens the first request of the resumed session re-sends as its prompt |
| prompt_cache_likely_expired | true when the last response is older than the session's [prompt cache lifetime](https://code.claude.com/docs/en/prompt-caching.md#cache-lifetime) or a later compaction replaced the cached conversation |
| estimated_cache_write_usd | Estimated cost in US dollars of writing context_tokens to the prompt cache on the session's model, excluding the response |

This example shows the input for a session resumed 90 minutes after its last response:

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "SessionStart",
  "source": "resume",
  "model": "claude-opus-5",
  "seconds_since_last_response": 5400,
  "context_tokens": 182340,
  "prompt_cache_likely_expired": true,
  "estimated_cache_write_usd": 1.1396
}
```

#### SessionStart decision control

A SessionStart hook can add context for Claude, supply the first user message, set the session title, watch files, and reload skills. Return the field for each one, in addition to the JSON output fields available to all hooks:

## SessionStart (cont. 3)

| Field | Description |
| :- | :- |
| additionalContext | String added to Claude's context at the start of the conversation, before the first prompt. See Add context for Claude for how the text is delivered and what to put in it |
| initialUserMessage | String used as the first user message of the session, in [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the -p flag. It becomes the first turn even if you pass no prompt. A prompt you do pass follows as the next turn |
| sessionTitle | Sets the session title, with the same effect as /rename. Applies when source is "startup", "resume", or "fork" |
| watchPaths | Array of absolute paths to watch for FileChanged events during this session |
| reloadSkills | Boolean. When true, Claude Code re-scans the [skill](https://code.claude.com/docs/en/skills.md) and command directories after the SessionStart hooks complete. See Reload skills that a hook installs |

This output adds context and names the session:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "Current branch: feat/auth-refactor\nUncommitted changes: src/auth.ts, src/login.tsx\nActive issue: #4211 Migrate to OAuth2",
    "sessionTitle": "auth-refactor"
  }
}
```

A hook that only adds context can print it without building JSON, because Claude Code adds a SessionStart hook's plain-text stdout to Claude's context.

If your plugin's SessionStart hook supplies initialUserMessage or sessionTitle, install the plugin before the session starts. Claude Code ignores both fields from a plugin that finishes installing after the SessionStart hooks have run.

#### Reload skills that a hook installs
