---
title: "Hooks reference: Hook handler fields (cont. 8)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Hook handler fields (cont. 8)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-12.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-14.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Hook handler fields (cont. 8).

## Hook handler fields (cont. 8)

| Field | Required | Description |
| :- | :- | :- |
| server | yes | Name of a configured MCP server. For a [plugin-bundled server](https://code.claude.com/docs/en/mcp.md#plugin-provided-mcp-servers), this is the scoped name plugin:<plugin-name>:<server-name>, such as plugin:my-plugin:db, not the bare server key |
| tool | yes | Name of the tool to call on that server |
| input | no | Arguments passed to the tool. String values support ${path} substitution from the hook's JSON input, such as "${tool_input.file_path}" |
| onFailure | no | "continue" or "block". See Block the action when a hook fails |

This example calls the security_scan tool on the my_server MCP server after each Write or Edit, passing the edited file's path:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "mcp_tool",
            "server": "my_server",
            "tool": "security_scan",
            "input": { "file_path": "${tool_input.file_path}" }
          }
        ]
      }
    ]
  }
}
```

##### How the tool's result is read

Claude Code reads the tool's text content the same way it reads command-hook stdout, following the parsing rule under exit code 0. If the tool returns isError: true, the hook produces a non-blocking error and execution continues. To block the action instead, set onFailure: "block".

If a hook error contains one of these messages, Claude Code couldn't read the tool's answer, so the hook gave no verdict:

## Hook handler fields (cont. 9)

```text theme={null}
MCP tool "security_scan" on server "my_server" gave no answer that could be read, because a message from the server was too large, so this hook gave no verdict. If this keeps happening, the tool must send a smaller answer.
MCP tool "security_scan" on server "my_server" answered without its text, which happens when a result is too large, so this hook gave no verdict. If this keeps happening, the tool must send a smaller answer.
```

On PreToolUse, Claude Code refuses the tool call the hook was checking. On other events such as UserPromptSubmit, PostToolUse, and Stop, the error is non-blocking.

If the error keeps appearing, return less data from the tool, or change the hook's tool or input so the answer is smaller.

##### When the server is still connecting

On events where a hook can block or change the result, such as PreToolUse or Stop, Claude Code waits for a connecting server before it calls the tool, for at most [MCP_TIMEOUT](https://code.claude.com/docs/en/env-vars) and within the hook's own timeout. On observational events, such as Notification or SessionEnd, it doesn't wait.

A server showing the [cached status](https://code.claude.com/docs/en/mcp#server-status-detail) connects when the hook calls its tool. If the server isn't connected at that point, the hook fails. The hook doesn't start an OAuth flow, so [authenticate the server from /mcp](https://code.claude.com/docs/en/mcp#authenticate-with-remote-mcp-servers) first.

##### Events that fire before MCP servers are available
