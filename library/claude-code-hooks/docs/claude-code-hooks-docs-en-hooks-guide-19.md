---
title: "Automate actions with hooks: Check what a hook did"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Check what a hook did."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-18.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Check what a hook did.

## Check what a hook did

Press Ctrl+O to open the transcript view and look for the hook's outcome:

* Success: you see nothing, unless the hook's JSON surfaces something, such as systemMessage or Stop hook feedback.
  * To confirm the hook ran, check for its effect, like a reformatted file
* Blocking error: on most events you see the message that came with the block, for example Blocked: rm commands are not allowed. On a few events, such as ConfigChange and Elicitation, you see no message. [Exit code 2](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) covers where the message comes from.
* Non-blocking error: a <hook name> hook error notice with Failed with non-blocking status code: means your hook didn't stop the action. You don't see this notice when a command hook on an event such as Notification fails.

To look up the outcome for a combination of exit code and stdout on an event such as PreToolUse, see [Exit code output](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference. Check the same section for events with their own exit code rules, such as WorktreeCreate.

For execution details, read the [debug log](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md). Start Claude Code with claude --debug-file /tmp/claude.log to write to a known path, then tail -f /tmp/claude.log in another terminal. If you started without that flag, run /debug mid-session to enable logging and find the log path.

## Learn more

* [Hooks reference](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md): full event schemas, JSON output format, async hooks, and MCP tool hooks
* [Security considerations](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md): review before deploying hooks in shared or production environments
* [Bash command validator example](https://github.com/anthropics/claude-code/blob/main/examples/hooks/bash_command_validator_example.py): complete reference implementation
