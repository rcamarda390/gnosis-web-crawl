---
title: "Hooks reference: Matcher patterns (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Matcher patterns (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-6.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-8.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Matcher patterns (cont. 1).

## Matcher patterns (cont. 1)

| Event | What the matcher filters | Example matcher values |
| :- | :- | :- |
| PreToolUse, PostToolUse, PostToolUseFailure, PermissionRequest, PermissionDenied | tool name | Bash, Edit\|Write, mcp__.* |
| SessionStart | how the session started | startup, resume, clear, compact, fork |
| Setup | which CLI flag triggered setup | init, maintenance |
| SessionEnd | why the session ended | clear, resume, logout, prompt_input_exit, other |
| Notification | notification type | permission_prompt, idle_prompt, auth_success, auth_storage_failure, elicitation_dialog, elicitation_url_dialog, elicitation_complete, elicitation_response, agent_needs_input, agent_completed, quota_auto_resume_fired, quota_auto_resume_stale, quota_auto_resume_disabled, plugin_notification |
| SubagentStart | agent type | general-purpose, Explore, Plan, custom agent names, or plugin-scoped names like ^my-plugin:reviewer$ |
| PreCompact, PostCompact | what triggered compaction | manual, auto |
| PreModelSwitch, PostModelSwitch | canonical name of the model the session switches to, as described under PreModelSwitch | claude-opus-5, claude-opus-4-6\|claude-opus-5, .*opus.* |
| SubagentStop | agent type | same values as SubagentStart |
| ConfigChange | configuration source | user_settings, project_settings, local_settings, policy_settings, skills |
| CwdChanged | no matcher support | always fires on every occurrence |
| DirectoryAdded | how the directory was added | slash_command, register_repo_root |
| FileChanged | literal filenames to watch (see FileChanged) | .envrc\|.env |
| StopFailure | error type | rate_limit, authentication_failed, oauth_org_not_allowed, account_on_hold, billing_error, invalid_request, model_not_found, server_error, max_output_tokens, cloud_credential_error, unknown |
| InstructionsLoaded | load reason | session_start, nested_traversal, path_glob_match, include, compact |
| UserPromptExpansion | command name | your skill or command names |

## Matcher patterns (cont. 2)

| Event | What the matcher filters | Example matcher values |
| :- | :- | :- |
| PreSkillShellCommand | tool that runs the command | Bash, PowerShell |
| Elicitation | MCP server name | your configured MCP server names |
| ElicitationResult | MCP server name | same values as Elicitation |
| UserPromptSubmit, PostToolBatch, Stop, TeammateIdle, TaskCreated, TaskCompleted, WorktreeCreate, WorktreeRemove, MessageDisplay | no matcher support | always fires on every occurrence |

Matching StopFailure on cloud_credential_error requires Claude Code v2.1.267 or later, the first version that reports credential-load failures under that value rather than server_error or unknown.

For most events, Claude Code evaluates the matcher against a field from the JSON input it sends to your hook on stdin. For tool events, that field is tool_name. For PreModelSwitch and PostModelSwitch, Claude Code evaluates the matcher against the canonical name it derives from to_model, as described under PreModelSwitch. Each hook event section lists the full set of matcher values and the input schema for that event.

This example runs a linting script only when Claude writes or edits a file:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/lint-check.sh"
          }
        ]
      }
    ]
  }
}
```

If you add a matcher field to an event without matcher support, it is silently ignored.

For tool events, you can filter more narrowly by setting the if field on individual hook handlers. if uses [permission rule syntax](https://code.claude.com/docs/en/permissions.md) to match against the tool name and arguments together, so "Bash(git *)" runs when any subcommand of the Bash input matches git * and "Edit(*.ts)" runs only for TypeScript files.

#### Match MCP tools
