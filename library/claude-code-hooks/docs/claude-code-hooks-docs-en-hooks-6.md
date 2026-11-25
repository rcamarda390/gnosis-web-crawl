---
title: "Hooks reference: Hook locations (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Hook locations (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-5.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-7.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Hook locations (cont. 2).

## Hook locations (cont. 2)

Hook entries merge across settings levels rather than replacing each other: user, project, and local settings add their own hooks without removing managed ones, and the disableAllHooks setting can't disable managed hooks from outside managed settings.

#### Limit HTTP hooks

Set these [HTTP hook allowlists](https://code.claude.com/docs/en/settings-reference.md#hook-and-skill-settings) in managed settings to cover hooks your organization deploys, or in any settings file to cover other hooks:

* allowedHttpHookUrls: when defined, Claude Code runs an HTTP hook handler only if its URL matches the merged allowlist
* httpHookAllowedEnvVars: when defined, Claude Code interpolates only the environment variables on that list into hook headers

## Matcher patterns

The matcher field filters when hooks fire. How a matcher is evaluated depends on the characters it contains:

| Matcher value | Evaluated as | Example |
| :- | :- | :- |
| "*", "", or omitted | Match all | fires on every occurrence of the event |
| Only letters, digits, _, -, spaces, ,, and \| | Exact string, or list of exact strings separated by \| or , with optional surrounding whitespace | Bash matches the Bash tool, and on PreToolUse and PermissionRequest also Monitor commands; Edit\|Write and Edit, Write each match either tool exactly; code-reviewer matches only that agent type |
| Contains any other character | JavaScript regular expression, unanchored | ^Notebook matches any tool whose name starts with Notebook; mcp__memory__.* matches every tool from the memory server |

A matcher on the regular-expression path is tested with JavaScript's RegExp.prototype.test, which succeeds on a match anywhere in the value. Edit.* matches both Edit and NotebookEdit; wrap the pattern in ^ and $, as in ^Edit$, when you need a whole-string match.

FileChanged and StopFailure use a narrower exact-match set of letters, digits, _, and | only. A hyphen, space, or comma in a matcher for those two events keeps it on the regular-expression path, and only | separates alternatives. Every other event with matcher support in the table that follows accepts | or ,.

The FileChanged event doesn't follow these rules when building its watch list. See FileChanged.

Each event type matches on a different field:
