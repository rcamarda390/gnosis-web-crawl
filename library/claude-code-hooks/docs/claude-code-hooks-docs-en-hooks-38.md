---
title: "Hooks reference: UserPromptExpansion"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: UserPromptExpansion."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-37.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-39.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: UserPromptExpansion.

## UserPromptExpansion

Runs when a user-typed command expands into a prompt before reaching Claude. Use this to block specific commands from direct invocation, inject context for a particular skill, or log which commands users invoke. For example, a hook matching deploy can block /deploy unless an approval file is present, or a hook matching a review skill can append the team's review checklist as additionalContext.

This event covers the path PreToolUse doesn't: a PreToolUse hook matching the Skill tool fires only when Claude calls the tool, but typing /skillname directly bypasses PreToolUse. UserPromptExpansion fires on that direct path.

Matches on command_name. Leave the matcher empty to fire on every prompt-type command.

#### UserPromptExpansion input

In addition to the common input fields, UserPromptExpansion hooks receive expansion_type, command_name, command_args, command_source, and the prompt string. The expansion_type field is slash_command for skill and custom commands, or mcp_prompt for MCP server prompts.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../00893aaf.jsonl",
  "cwd": "/Users/...",
  "permission_mode": "default",
  "hook_event_name": "UserPromptExpansion",
  "expansion_type": "slash_command",
  "command_name": "my-plugin:example-skill",
  "command_args": "arg1 arg2",
  "command_source": "plugin",
  "prompt": "/my-plugin:example-skill arg1 arg2"
}
```

#### UserPromptExpansion decision control

UserPromptExpansion hooks can block the expansion or add context. All JSON output fields are available.

| Field | Description |
| :- | :- |
| decision | "block" prevents the command from expanding. Omit to allow it to proceed |
| reason | Shown to the user when decision is "block" |
| additionalContext | String added to Claude's context alongside the expanded prompt. See Add context for Claude |

## UserPromptExpansion (cont. 1)

A hook that blocks by exiting 2 routes the same way as reason: the block message shows the stderr text to the user.

```json theme={null}
{
  "decision": "block",
  "reason": "This slash command is not available",
  "hookSpecificOutput": {
    "hookEventName": "UserPromptExpansion",
    "additionalContext": "Additional context for this expansion"
  }
}
```

## PreSkillShellCommand

Runs before an [injected command](https://code.claude.com/docs/en/skills.md#inject-dynamic-context), a shell command that runs while a skill or a command such as /security-review loads. PreToolUse hooks don't fire for injected commands. To log or block them with a script you already run on PreToolUse, add the script to this event too. In a skill's file, injected commands appear as  !<command>  or in a  !  block.

Requires Claude Code v2.1.332 or later, including in the desktop app and VS Code extension. Update before you add the hook, because earlier versions run injected commands without calling it. If you add it to a settings file first, an earlier version such as v2.1.331 opens each interactive terminal session with a [warning dialog](https://code.claude.com/docs/en/settings.md#fix-a-broken-settings-file): Unknown hook event "PreSkillShellCommand" was ignored. To enforce a minimum version, see [requiredMinimumVersion](https://code.claude.com/docs/en/settings-reference#requiredminimumversion).

For a hook that has to block commands, set the matcher, type, location, and failure handling this way:
