---
title: "Hooks reference: PreToolUse (cont. 4)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 4)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-43.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-45.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 4).

## PreToolUse (cont. 4)

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| changedFiles | array | ["/path/to/src/app.ts"] | Absolute paths of the files the command changed, at most 200. Present whenever files holds a diff or moreFiles is above zero |
| files | array | [{"filePath": "/path/to/src/app.ts", "hunks": [...]}] | Diffs of up to 5 changed files, for display. created or deleted is true for a file the command added or removed |
| moreFiles | number | 2 | Count of changed files with no diff in files |
| unavailable | boolean | true | Set when the diff is incomplete or couldn't be taken |
| skipped | boolean | true | Set for a Git command that moves the working tree, such as git checkout or git stash, so Claude Code takes no diff |
| shared | boolean | true | Set when another Bash tool call, such as a subagent's, ran in the same repository at the same time, so some listed changes may be that command's |

##### PowerShell

Executes PowerShell commands. See the [PowerShell tool](https://code.claude.com/docs/en/tools-reference.md#powershell-tool) for availability by platform.

The fields match the Bash tool, with the command string in command:

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| command | string | "Get-ChildItem -Recurse" | The PowerShell command to execute |
| description | string | "List files recursively" | Optional description of what the command does |
| timeout | number | 120000 | Optional timeout in milliseconds |
| run_in_background | boolean | false | Whether to run the command in background |

Match Bash|PowerShell in hooks that inspect shell commands, so they cover both tools:

* On Windows, wherever the PowerShell tool is enabled, Claude treats PowerShell as the primary shell and routes shell commands through it.
* On Windows without Git Bash, the tool is enabled automatically and Claude Code doesn't register the Bash tool at all.
* A hook that matches only Bash never fires there.

##### Write

Creates or overwrites a file.

## PreToolUse (cont. 5)

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| file_path | string | "/path/to/file.txt" | Absolute path to the file to write |
| content | string | "file content" | Content to write to the file |

##### Edit

Replaces a string in an existing file.

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| file_path | string | "/path/to/file.txt" | Absolute path to the file to edit |
| old_string | string | "original text" | Text to find and replace |
| new_string | string | "replacement text" | Replacement text |
| replace_all | boolean | false | Whether to replace all occurrences |

##### Read

Reads file contents.

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| file_path | string | "/path/to/file.txt" | Absolute path to the file to read |
| offset | number | 10 | Optional line number to start reading from |
| limit | number | 50 | Optional number of lines to read |

##### Glob

Finds files matching a glob pattern.

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| pattern | string | "**/*.ts" | Glob pattern to match files against |
| path | string | "/path/to/dir" | Optional directory to search in. Defaults to current working directory |

##### Grep

Searches file contents with regular expressions.

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| pattern | string | "TODO.*fix" | Regular expression pattern to search for |
| path | string | "/path/to/dir" | Optional file or directory to search in |
| glob | string | "*.ts" | Optional glob pattern to filter files |
| output_mode | string | "content" | "content", "files_with_matches", or "count". Defaults to "files_with_matches" |
| -i | boolean | true | Case insensitive search |
| multiline | boolean | false | Enable multiline matching |

##### WebFetch

Fetches and processes web content.
