---
title: "Hooks reference: JSON output (cont. 5)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: JSON output (cont. 5)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-28.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-30.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: JSON output (cont. 5).

## JSON output (cont. 5)

For instructions that never change, prefer [CLAUDE.md](https://code.claude.com/docs/en/memory.md). It loads without running a script and is the standard place for static project conventions.

Write the text as factual statements rather than imperative system instructions. Phrasing such as "The deployment target is production" or "This repo uses bun test" reads as project information. Text framed as out-of-band system commands can trigger Claude's prompt-injection defenses, which causes Claude to surface the text to you instead of treating it as context.

Claude Code saves the injected text in the session transcript. For mid-session events like PostToolUse or UserPromptSubmit, when you resume with --continue or --resume, Claude Code replays the saved text rather than re-running the hook for past turns, so values like timestamps or commit SHAs become stale. SessionStart hooks run again on resume with source set to "resume", or "fork" if you added --fork-session, so they can refresh their context.

#### Decision control

Not every event supports blocking or controlling behavior through JSON. The events that do each use a different set of fields to express that decision. Use this table as a quick reference before writing a hook:

## JSON output (cont. 6)

| Events | Decision pattern | Key fields |
| :- | :- | :- |
| UserPromptSubmit, UserPromptExpansion, PostToolUse, PostToolUseFailure, PostToolBatch, Stop, SubagentStop, ConfigChange, PreCompact | Top-level decision | decision: "block", reason. Stop and SubagentStop also accept hookSpecificOutput.additionalContext for non-error feedback that continues the conversation |
| TeammateIdle, TaskCompleted | Exit code or top-level decision | Exit code 2 or decision: "block" keeps the teammate working or the task open. With continue: false, the teammate goes idle. Claude Code ignores continue: false on a TaskUpdate call |
| TaskCreated | Exit code or top-level decision | Exit code 2 or decision: "block" cancels the task and returns the message to Claude. continue: false is ignored |
| PreToolUse | hookSpecificOutput | permissionDecision (allow/deny/ask/defer), permissionDecisionReason |
| PreModelSwitch | hookSpecificOutput or top-level decision | permissionDecision (allow/deny/ask), permissionDecisionReason. decision: "block" also cancels the switch |
| PreSkillShellCommand | hookSpecificOutput or top-level decision | permissionDecision, permissionDecisionReason. The hook can only block |
| PermissionRequest | hookSpecificOutput | decision.behavior (allow/deny) |
| PermissionDenied | hookSpecificOutput | retry: true tells the model it may retry the denied tool call; Claude Code ignores it for no-verdict denials |
| WorktreeCreate | path return | Command hook prints path on stdout; HTTP hook returns hookSpecificOutput.worktreePath. Hook failure or missing path fails creation |
| WorktreeRemove | Exit code | Any non-zero exit code makes the removal fail if the directory still exists afterward. JSON output is discarded |
