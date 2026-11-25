---
title: "Hooks reference: Hook handler fields (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Hook handler fields (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-9.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-11.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Hook handler fields (cont. 2).

## Hook handler fields (cont. 2)

| Field | Required | Description |
| :- | :- | :- |
| type | yes | "command", "http", "mcp_tool", "prompt", or "agent" |
| if | no | [Permission rule syntax](https://code.claude.com/docs/en/permissions.md#permission-rule-syntax) to filter when this hook runs, such as "Bash(git *)" or "Edit(*.ts)". The hook command only runs if the tool call matches the pattern. See the Bash matching table for how Bash patterns evaluate against subcommands, $(), and backticks. Only evaluated on PreToolUse, PostToolUse, PostToolUseFailure, PermissionRequest, PermissionDenied, and PreSkillShellCommand. On other events, a hook with if set doesn't run |
| timeout | no | Seconds before canceling. Claude Code doesn't enforce it on a command hook you run with async: true. Defaults: 600 for command, http, and mcp_tool; 30 for prompt; 60 for agent. Claude Code lowers the command, http, and mcp_tool default to 30 on UserPromptSubmit, PreModelSwitch, and PostModelSwitch, and to 10 on MessageDisplay. SessionEnd hooks share a 1.5-second budget; if your settings set a longer per-hook timeout, Claude Code raises the budget to match, up to 60 seconds |
| statusMessage | no | Custom spinner message displayed while the hook runs |
| once | no | If true, Claude Code removes the hook after its first successful run. A run that fails, blocks with exit code 2, or times out leaves the hook in place, so it runs again on the next matching event. Only honored for hooks declared in skill frontmatter; ignored in settings files and agent frontmatter |

The if field holds exactly one permission rule. There is no &&, ||, or list syntax for combining rules; to apply multiple conditions, define a separate hook handler for each.

## Hook handler fields (cont. 3)

In an if condition for a file tool, a single-segment directory pattern like "Edit(src/)" matches only the src directory in the working directory and the files under it. To match a directory named src at any depth, write "Edit(/src/**)".

#### How if patterns match Bash commands

For Bash patterns in the if field, whether your hook command runs depends on the shape of the pattern and the Bash command Claude is invoking. Leading VAR=value assignments are stripped before matching.

| if pattern | Bash command | Hook runs? | Why |
| :- | :- | :- | :- |
| Bash(git *) | FOO=bar git push | yes | leading assignments are stripped; git push matches |
| Bash(git *) | npm test && git push | yes | each subcommand is checked; git push matches |
| Bash(rm *) | echo $(rm -rf /) | yes | commands inside $() and backticks are checked; rm -rf / matches |
| Bash(rm *) | echo $(date) | no | no subcommand matches rm * |
| Bash(git push *) | echo $(date) | yes | patterns that specify more than the command name run the hook anyway on $(), backticks, or $VAR |

When Claude Code can't split the Bash input into subcommands, it runs your hook regardless of the pattern. Because the if filter is best-effort, use the [permission system](https://code.claude.com/docs/en/permissions.md) rather than a hook to enforce a hard allow or deny.

#### Command hook fields

In addition to the common fields, command hooks accept these fields:
