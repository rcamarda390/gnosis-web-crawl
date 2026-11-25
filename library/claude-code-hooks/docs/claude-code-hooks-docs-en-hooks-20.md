---
title: "Hooks reference: Exit code output (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-19.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-21.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output (cont. 2).

## Exit code output (cont. 2)

Exit 0 means success, and is the intended exit code when you print JSON for structured control. When your hook exits 0 but prints JSON that can't be parsed or fails schema validation, the action goes ahead unless the hook is one whose failure blocks the action. Instead of a success with your fields applied, the run is a non-blocking error.

If a <hook name> hook error notice carries a parse or validation message, use it to fix your output. For a hook that isn't async, your stdout counts as JSON output only when you print one JSON object, on one line or several, with nothing around it but whitespace. Claude Code reads any other stdout as plain text or a parse failure:

* Output that doesn't start with {, or that starts with { and doesn't end with }: plain text. A JSON array and a quoted JSON string are plain text by this rule.
* Two or more lines that each parse as JSON on their own, the first starting with { and the last ending with }: plain text when no line is a JSON output object that sets a field. When one line is, the output is a parse failure, so print that object with nothing else on stdout.
* Anything else that starts with { and ends with } but isn't valid JSON: a parse failure.

On these events, your plain-text stdout reaches Claude or the compaction summary:

* UserPromptSubmit, UserPromptExpansion, SessionStart, and PostModelSwitch: Claude Code adds plain-text stdout as context that Claude can see and act on. It doesn't add stdout it failed to parse.
* PreCompact: your stdout becomes instructions for the compaction summary

## Exit code output (cont. 3)

Claude never sees stderr from a hook that exits 0. To read it yourself on events such as PreToolUse, enable debug logging. To surface a warning to Claude from a PostToolUse or PostToolUseFailure hook, exit 2 instead so Claude sees the stderr even though the tool already ran.

#### Exit code 2

Exit with code 2 to block the action. On events that can block, Claude Code stops the action: a PreToolUse hook blocks the tool call, for example, and a UserPromptSubmit hook rejects the prompt.

The message that comes with the block is your hook's stderr. If your hook also printed JSON that makes a blocking decision, Claude Code uses that decision's reason instead.

Exit code 2 still blocks with most JSON your hook prints:

* JSON that sets continue: false: on events such as Stop and SubagentStop, the field takes precedence over exit code 2, so Claude or the subagent ends its turn. To keep Claude or the subagent working, leave the field out. On PreToolUse, the tool call stays blocked with or without the field.
* Other JSON that passes schema validation: Claude Code still reads the JSON output fields. Even a permissionDecision of "allow" doesn't let the action through. On Elicitation and ElicitationResult, an exit-2 hook's hookSpecificOutput is ignored.
* JSON that fails schema validation: the hook still blocks. Claude Code uses your stderr as the blocking reason and records the validation failure in the debug log.

This script blocks rm commands by exiting 2 and leaves every other command to the normal permission flow:

```bash theme={null}
#!/bin/bash
# Reads JSON input from stdin, checks the command
input=$(cat)
command=$(jq -r '.tool_input.command' <<<"$input")

if [[ "$command" == rm* ]]; then
  echo "Blocked: rm commands are not allowed" >&2
  exit 2  # Blocking error: tool call is prevented
fi

exit 0  # No decision: the normal permission flow applies
```
