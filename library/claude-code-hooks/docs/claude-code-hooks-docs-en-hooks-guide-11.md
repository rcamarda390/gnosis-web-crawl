---
title: "Automate actions with hooks: Read input and return output (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Read input and return output (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-10.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-12.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Read input and return output (cont. 3).

## Read input and return output (cont. 3)

A PreModelSwitch hook returns the same permissionDecision field: "allow" lets a model switch proceed, and "deny" cancels it. "ask" has you confirm the switch when you run /model in an interactive session; everywhere else, Claude Code treats "ask" as a refusal. See [PreModelSwitch decision control](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md).

Other events use different decision patterns. For example, PostToolUse and Stop hooks use a top-level decision: "block" field, while PermissionRequest uses hookSpecificOutput.decision.behavior. See the [summary table](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference for a full breakdown by event.

For UserPromptSubmit hooks, use hookSpecificOutput.additionalContext instead to inject text into Claude's context. Nest additionalContext inside hookSpecificOutput; if you place it at the top level of the JSON, Claude Code silently ignores it. For example, this output adds the current branch state to every prompt:

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "Current branch: release-42. Deploy freeze until Friday."
  }
}
```

See [UserPromptSubmit decision control](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for the full output shape, including blocking prompts and setting the session title.

Hooks with type: "prompt" handle output differently: see Prompt-based hooks.

## Filter hooks with matchers

Without a matcher, a hook fires on every occurrence of its event. Matchers let you narrow that down. For example, if you want to run a formatter only after file edits, not after every tool call, add a matcher to your PostToolUse hook:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          { "type": "command", "command": "prettier --write ..." }
        ]
      }
    ]
  }
}
```

The "Edit|Write" matcher fires only when Claude uses the Edit or Write tool, not when it uses Bash, Read, or any other tool. A comma separates alternatives the same way, so "Edit, Write" is equivalent. See [Matcher patterns](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for how plain names and regular expressions are evaluated.

> [!NOTE]
>
> Claude can also create or modify files by running shell commands. If your hook must see every file change, such as for compliance scanning or audit logging, add a [Stop](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) hook that scans the working tree once per turn. For per-call coverage instead, also match Bash|PowerShell and have your script list modified and untracked files with git status --porcelain. The [PowerShell hook input section](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) explains why matching Bash alone is not enough. To run a hook when a specific file changes on disk, whatever wrote it, use a [FileChanged](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) hook.

Each event type matches on a specific field:
