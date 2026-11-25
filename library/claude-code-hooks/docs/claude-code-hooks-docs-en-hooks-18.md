---
title: "Hooks reference: Common input fields (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Common input fields (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-17.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-19.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Common input fields (cont. 1).

## Common input fields (cont. 1)

| Field | Description |
| :- | :- |
| effort | Object whose level is the [effort level](https://code.claude.com/docs/en/model-config.md#adjust-effort-level) setting when the hook runs, including a skill's, subagent's, or ultrathink level: "low", "medium", "high", "xhigh", or "max". Present for PreToolUse, PostToolUse, Stop, SubagentStop, and other events with a tool-use context, on models with effort. If the model doesn't support your level, level is the level that ran. A level you changed can show here before it [starts](https://code.claude.com/docs/en/model-config.md#when-a-new-effort-level-starts). $CLAUDE_EFFORT holds the same level. |
| hook_event_name | Name of the event that fired |

agent_id and agent_type tell your script which agent a hook fired in, such as a subagent, an [in-process teammate](https://code.claude.com/docs/en/agent-teams.md#choose-a-display-mode), or the agent you chose with --agent:

| Field | Description |
| :- | :- |
| agent_id | Unique identifier for the subagent or in-process teammate the hook fires in. |
| agent_type | Agent name (for example, "Explore" or "security-reviewer"). Present when the session uses --agent or the hook fires inside a subagent. For subagents, the subagent's type takes precedence over the session's --agent value. See SubagentStart for the values custom and plugin subagents report and how to write a matcher against a plugin-scoped name. |

Only SessionStart hooks can receive a model field, and Claude Code doesn't always include it. PreModelSwitch and PostModelSwitch hooks receive from_model and to_model instead, so use a PostModelSwitch hook to follow the model as it changes during a session.

There is no $CLAUDE_MODEL environment variable. The hook can read $ANTHROPIC_MODEL if you set it in your shell, but that value doesn't change when you switch models with /model during a session.

## Common input fields (cont. 2)

A hook process inherits the parent environment, apart from the OTEL_* exporter variables that Claude Code [removes from every subprocess it spawns](https://code.claude.com/docs/en/monitoring-usage.md#administrator-configuration) and, when [CLAUDE_CODE_SUBPROCESS_ENV_SCRUB](https://code.claude.com/docs/en/env-vars#variables) is set to 1, the variables it strips. In a session that [gets the HIPAA configuration](https://code.claude.com/docs/en/hipaa-setup.md#check-how-developers-sign-in-and-connect), Claude Code also [removes Anthropic credentials](https://code.claude.com/docs/en/hipaa-setup.md#anthropic-credentials-in-commands-hooks-and-mcp-servers) from the hook's environment.

For example, a PreToolUse hook for a Bash command receives this on stdin:

```json theme={null}
{
  "session_id": "abc123",
  "prompt_id": "550e8400-e29b-41d4-a716-446655440000",
  "transcript_path": "/home/user/.claude/projects/.../transcript.jsonl",
  "cwd": "/home/user/my-project",
  "scratchpad_dir": "/tmp/claude-1000/-home-user-my-project/abc123/scratchpad",
  "permission_mode": "default",
  "hook_event_name": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": {
    "command": "npm test",
    "description": "Run test suite",
    "timeout": 120000,
    "run_in_background": false
  },
  "tool_use_id": "toolu_01ABC123..."
}
```

The tool_name, tool_input, and tool_use_id fields are event-specific. Each hook event section documents the additional fields for that event.
