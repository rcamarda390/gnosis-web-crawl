---
title: "Hooks reference: Exit code output (cont. 12)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output (cont. 12)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-24.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-26.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output (cont. 12).

## Exit code output (cont. 12)

| Hook event | Can block? | What happens on exit 2 |
| :- | :- | :- |
| PreToolUse | Yes | Blocks the tool call |
| PermissionRequest | No | Not read as a decision. Deny through the decision object instead |
| UserPromptSubmit | Yes | Blocks the prompt. See What a blocked prompt leaves behind |
| UserPromptExpansion | Yes | Blocks the expansion |
| PreSkillShellCommand | Yes | Blocks the command, and the skill loads without its output |
| Stop | Yes | Prevents Claude from stopping, continues the conversation |
| SubagentStop | Yes | Prevents the subagent from stopping |
| TeammateIdle | Yes | Prevents the teammate from going idle, so it continues working |
| TaskCreated | Yes | Rolls back the task creation |
| TaskCompleted | Yes | Prevents the task from being marked as completed |
| ConfigChange | Yes | Blocks the configuration change from taking effect (except policy_settings) |
| StopFailure | No | Output and exit code are ignored, except terminalSequence |
| PostToolUse | No | Shows stderr to Claude; the tool already ran |
| PostToolUseFailure | No | Shows stderr to Claude; the tool already failed |
| PostToolBatch | Yes | Stops the agentic loop before the next model call |
| PermissionDenied | No | Exit code and stderr are ignored because the denial already occurred. Use JSON hookSpecificOutput.retry: true to tell the model it may retry; Claude Code ignores retry: true for no-verdict denials |
| Notification | No | Exit code and stderr are ignored |
| SubagentStart | No | Shows stderr to user only |
| SessionStart | No | Shows stderr to user only |
| Setup | No | Exit code and stderr are ignored |
| SessionEnd | No | Shows stderr to user only |
| CwdChanged | No | Shows stderr to user only |
| DirectoryAdded | No | Stderr goes to the debug log; the directory is already added |
| FileChanged | No | Shows stderr to user only |

## Exit code output (cont. 13)

| Hook event | Can block? | What happens on exit 2 |
| :- | :- | :- |
| PreCompact | Yes | Blocks compaction |
| PostCompact | No | Shows stderr to user only |
| PreModelSwitch | Yes | Blocks the model switch and shows stderr to the user |
| PostModelSwitch | No | Shows stderr to user only; the model already switched |
| Elicitation | Yes | Declines the request, and no dialog appears |
| ElicitationResult | Yes | Blocks the response (action becomes decline) |
| WorktreeCreate | Yes | Any non-zero exit code causes worktree creation to fail |
| WorktreeRemove | Yes | Any non-zero exit code causes worktree removal to fail if the directory still exists afterward. See WorktreeRemove for what happens to the directory |
| InstructionsLoaded | No | Exit code is ignored |
| MessageDisplay | No | The original text is displayed |

For SessionStart, SubagentStart, and PostModelSwitch, Claude Code renders the exit code 2 stderr in the transcript as a <hook name> hook error notice, the same way it renders a non-blocking error. Claude doesn't see it, and the session or subagent proceeds. For SubagentStart, the notice appears in the subagent's own transcript, not in the parent conversation.
