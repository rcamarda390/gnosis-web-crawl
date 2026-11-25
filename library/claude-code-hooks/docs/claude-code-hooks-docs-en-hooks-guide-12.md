---
title: "Automate actions with hooks: Filter hooks with matchers (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Filter hooks with matchers (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-11.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-13.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Filter hooks with matchers (cont. 1).

## Filter hooks with matchers (cont. 1)

| Event | What the matcher filters | Example matcher values |
| :- | :- | :- |
| PreToolUse, PostToolUse, PostToolUseFailure, PermissionRequest, PermissionDenied | tool name | Bash, Edit\|Write, mcp__.* |
| SessionStart | how the session started | startup, resume, clear, compact, fork |
| Setup | which CLI flag triggered setup | init, maintenance |
| SessionEnd | why the session ended | clear, resume, logout, prompt_input_exit, other |
| Notification | notification type | permission_prompt, idle_prompt, auth_success, auth_storage_failure, elicitation_dialog, elicitation_url_dialog, elicitation_complete, elicitation_response, agent_needs_input, agent_completed, quota_auto_resume_fired, quota_auto_resume_stale, quota_auto_resume_disabled, plugin_notification |
| SubagentStart | agent type | general-purpose, Explore, Plan, or custom agent names |
| PreCompact, PostCompact | what triggered compaction | manual, auto |
| PreModelSwitch, PostModelSwitch | canonical name of the model the session switches to, as described under [PreModelSwitch](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) | claude-opus-5, claude-opus-4-6\|claude-opus-5, .*opus.* |
| SubagentStop | agent type | same values as SubagentStart |
| ConfigChange | configuration source | user_settings, project_settings, local_settings, policy_settings, skills |
| DirectoryAdded | how the directory was added | slash_command, register_repo_root |
| StopFailure | error type | rate_limit, authentication_failed, oauth_org_not_allowed, account_on_hold, billing_error, invalid_request, model_not_found, server_error, max_output_tokens, cloud_credential_error, unknown |
| InstructionsLoaded | load reason | session_start, nested_traversal, path_glob_match, include, compact |
| Elicitation | MCP server name | your configured MCP server names |
| ElicitationResult | MCP server name | same values as Elicitation |

## Filter hooks with matchers (cont. 2)

| Event | What the matcher filters | Example matcher values |
| :- | :- | :- |
| FileChanged | literal filenames to watch (see [FileChanged](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md)) | .envrc\|.env |
| UserPromptExpansion | command name | your skill or command names |
| PreSkillShellCommand | tool that runs the command | Bash, PowerShell |
| UserPromptSubmit, PostToolBatch, Stop, TeammateIdle, TaskCreated, TaskCompleted, WorktreeCreate, WorktreeRemove, CwdChanged, MessageDisplay | no matcher support | always fires on every occurrence |

The tabs below show a few more matchers on different event types.

> [tab] Log successful Bash commands
>
> Match only Bash tool calls and log each successful command to a file. The PostToolUse event fires after a command succeeds, so tool_input.command contains what ran. The hook receives the event data as JSON on stdin, and jq -r '.tool_input.command' extracts only the command string, which >> appends to the log file:
>
> ```json theme={null}
> {
>   "hooks": {
>     "PostToolUse": [
>       {
>         "matcher": "Bash",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "jq -r '.tool_input.command' >> ~/.claude/command-log.txt"
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
