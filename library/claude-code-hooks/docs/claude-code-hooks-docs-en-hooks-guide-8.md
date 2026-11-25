---
title: "Automate actions with hooks: How hooks work (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: How hooks work (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-7.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-9.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: How hooks work (cont. 1).

## How hooks work (cont. 1)

| Event | When it fires |
| :- | :- |
| SessionStart | When a session begins or resumes |
| Setup | When you start Claude Code with --init-only, or with --init or --maintenance in -p mode. For one-time preparation in CI or scripts |
| UserPromptSubmit | When a prompt is submitted, before Claude processes it. Also fires on [turns Claude Code starts on its own](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) |
| UserPromptExpansion | When a user-typed command expands into a prompt, before it reaches Claude. Can block the expansion |
| PreSkillShellCommand | Before a skill's [injected shell command](https://code.claude.com/docs/en/skills.md#inject-dynamic-context) runs. Can block the command |
| PreToolUse | Before a tool call executes. Can block it |
| PermissionRequest | When a tool call needs a permission decision |
| PermissionDenied | When auto mode denies a tool call, including denials without a classifier verdict. Use JSON hookSpecificOutput.retry: true to tell the model it may retry the denied tool call. Claude Code ignores retry when the classifier produced no verdict |
| PostToolUse | After a tool call succeeds |
| PostToolUseFailure | After a tool call fails |
| PostToolBatch | After a full batch of parallel tool calls resolves, before the next model call |
| Notification | When Claude Code sends a notification |
| MessageDisplay | While assistant message text is displayed |
| SubagentStart | When a subagent is spawned |
| SubagentStop | When a subagent finishes |
| TaskCreated | When a task is being created via TaskCreate |
| TaskCompleted | When a task is being marked as completed |
| Stop | When Claude finishes responding |
| StopFailure | When the turn ends due to an API error |
| TeammateIdle | When an [agent team](https://code.claude.com/docs/en/agent-teams.md) teammate is about to go idle |

## How hooks work (cont. 2)

| Event | When it fires |
| :- | :- |
| InstructionsLoaded | When a CLAUDE.md or .claude/rules/*.md file is loaded into context. Fires at session start and when files are lazily loaded during a session |
| ConfigChange | When a configuration file changes during a session |
| CwdChanged | When the working directory changes, for example when Claude executes a cd command. Useful for reactive environment management with tools like direnv |
| DirectoryAdded | When a working directory is added mid-session via /add-dir or the SDK register_repo_root control request |
| FileChanged | When a watched file changes on disk. The matcher field specifies which filenames to watch |
| WorktreeCreate | When a worktree is being created via --worktree, isolation: "worktree", or for a background session. Replaces default git behavior |
| WorktreeRemove | When a worktree that a WorktreeCreate hook created is being removed |
| PreCompact | Before context compaction |
| PostCompact | After context compaction completes |
| PreModelSwitch | Before Claude Code applies a model switch that you or a client requested. Can block the switch |
| PostModelSwitch | After the session's model changes, including changes Claude Code makes on its own, such as restoring the model when you resume a session |
| Elicitation | When an MCP server requests user input during a tool call |
| ElicitationResult | After a user responds to an MCP elicitation, before the response is sent back to the server |
| SessionEnd | When a session terminates |

Each hook has a type that determines how it runs. Most hooks use "type": "command", which runs a shell command. Four other types are available:

## How hooks work (cont. 3)

* "type": "http": POST event data to a URL. See HTTP hooks.
* "type": "mcp_tool": call a tool on a configured MCP server. See [MCP tool hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md).
* "type": "prompt": single-turn LLM evaluation. See Prompt-based hooks.
* "type": "agent": multi-turn verification with tool access. Agent hooks are experimental and may change. See Agent-based hooks.
