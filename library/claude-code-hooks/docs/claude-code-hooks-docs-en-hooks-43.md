---
title: "Hooks reference: PreToolUse (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-42.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-44.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 2).

## PreToolUse (cont. 2)

For an MCP tool, the input also carries mcp_server, an object with the server's name and a source that says where the server's definition came from. The source values include plugin, sdk, and configuration scopes such as user and project. [McpServerProvenance](https://code.claude.com/docs/en/agent-sdk/typescript#mcpserverprovenance) in the Agent SDK reference lists them all and says how to treat one you don't recognize. Base trust decisions on source rather than on name or the mcp__<server>__ tool-name prefix. The mcp_server field requires Claude Code v2.1.274 or later.

For the file tools Write, Edit, and Read, tool_input.file_path is always absolute:

* Claude Code expands ~ and relative paths before hooks run, so a hook that matches on paths can't be bypassed via ~ or a relative spelling of the same path
* On Windows, the path arrives with backslash separators, even when your hook runs under Git Bash where $PWD looks like /c/project
* A comparison written with forward slashes, such as a /src/ check, never matches a backslash path, and the tool call proceeds as if the hook had nothing to block
* Normalize separators before comparing: FILE_PATH="${FILE_PATH//\\//}" in Bash, or file_path.replace("\\", "/") in Python, then match a path segment such as /src/ rather than anchoring with ^, since the path is absolute

A Write call on Windows delivers:

```json theme={null}
{
  "hook_event_name": "PreToolUse",
  "tool_name": "Write",
  "tool_input": {
    "file_path": "C:\\project\\src\\index.ts",
    "content": "..."
  },
  ...
}
```

The tool_input fields depend on the tool:

##### Bash

Executes shell commands.

## PreToolUse (cont. 3)

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| command | string | "npm test" | The shell command to execute |
| description | string | "Run test suite" | Optional description of what the command does |
| timeout | number | 120000 | Optional timeout in milliseconds. Values above the [maximum](https://code.claude.com/docs/en/tools-reference.md#bash-tool-behavior) are reduced to the maximum rather than rejected |
| run_in_background | boolean | false | Whether to run the command in background |

When a Bash command changes files in a Git repository, Claude Code can record what changed. It records the changes in every permission mode when the [bashEditDiffEnabled](https://code.claude.com/docs/en/settings-reference#basheditdiffenabled) setting turns recording on; that setting's entry says which files can set it. Otherwise it records them only in auto mode and bypassPermissions mode, and only when Claude Code directs Claude to edit files through Bash. Set bashEditDiffEnabled to false to turn the recording off. Background commands and read-only commands carry no diff.

Your PostToolUse hook then receives the changed files in tool_response.bashEditDiff. The list covers what changed under the repository while the command ran. Files that Git ignores and files in submodules aren't listed. Requires Claude Code v2.1.269 or later.

> [!NOTE]
>
> The list is best effort and in public beta. Claude Code can miss a change, include a file that another process changed at the same time, or stop at its size limits. The field shape may change. Use the list to find what to review, not to enforce a policy.

changedFiles and files list what the command changed; the remaining fields say how complete and how reliable that list is.
