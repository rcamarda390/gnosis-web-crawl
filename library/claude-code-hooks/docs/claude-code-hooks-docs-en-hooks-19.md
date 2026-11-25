---
title: "Hooks reference: Exit code output"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-18.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-20.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output.

## Exit code output

When your hook's run finishes, Claude Code uses its exit code to decide whether to continue with the action that triggered it, such as a tool call or a prompt:

* Success: your hook exits 0. Claude Code applies any JSON output fields your hook printed, and the action goes ahead unless those fields block or deny it. Hooks that start a background process covers the exception.
* Blocking error: your hook exits 2. On events that can block, Claude Code stops the action.
* Non-blocking error: your hook exits with any other code, or fails in some other way, such as not starting or printing invalid JSON. The action goes ahead, except for hooks whose failure blocks the action, for example a hook with onFailure set to "block". On events such as PreToolUse, you see a <hook name> hook error notice in the transcript.

What your hook prints to stdout can change the outcome. For example, when a PreToolUse hook exits 1 but prints JSON that passes validation, that JSON can still decide what happens. To find your hook's outcome on an event such as PreToolUse, match what it printed to stdout in the first column with its exit code along the top:

## Exit code output (cont. 1)

| Stdout | Exit 0 | Exit 2 | Any other exit code |
| :- | :- | :- | :- |
| JSON object that passes schema validation | Success. The fields apply | Blocking error. Claude Code still reads the fields, but a PreToolUse call stays blocked even if you return "allow" or continue: false. For other events, see Exit code 2 | Success. Claude Code ignores the exit code, and the fields alone decide. For hooks whose failure blocks the action, the run counts as a failure instead |
| JSON that can't be parsed or fails schema validation | Non-blocking error. The notice carries the parse or validation message | Blocking error. Your stderr is the reason | Non-blocking error. The notice carries the parse or validation message |
| Plain text, or nothing | Success | Blocking error. Your stderr is the reason | Non-blocking error |

Some events have their own rules:

* WorktreeCreate: any non-zero exit code makes worktree creation fail, whatever your JSON says.
* WorktreeRemove: any non-zero exit code makes worktree removal fail if the directory still exists afterward.
* Stop, SubagentStop, TaskCompleted, and a plugin's UserPromptSubmit hook: when your hook exits 2 with nothing on stdout and its stderr says a file is missing, such as No such file or directory, Claude Code treats the run as a non-blocking error.
* Elicitation and ElicitationResult: Claude Code applies your hookSpecificOutput when your hook exits 0, and ignores it on any other exit code.
* Events that discard hook output, such as StopFailure: Claude Code ignores your JSON on any exit code, apart from side-effect fields like terminalSequence, which still fire.

To check what exit code 2 does on your event, see Exit code 2 behavior per event. To check which decision fields it honors, see Decision control.

#### Exit code 0
