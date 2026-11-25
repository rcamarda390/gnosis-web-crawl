---
title: "Hooks reference: Matcher patterns (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Matcher patterns (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-7.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-9.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Matcher patterns (cont. 3).

## Matcher patterns (cont. 3)

[MCP](https://code.claude.com/docs/en/mcp.md) server tools appear as regular tools in tool events (PreToolUse, PostToolUse, PostToolUseFailure, PermissionRequest, PermissionDenied), so you can match them the same way you match any other tool name.

MCP tools follow the naming pattern mcp__<server>__<tool>, for example:

* mcp__memory__create_entities: Memory server's create entities tool
* mcp__filesystem__read_file: Filesystem server's read file tool
* mcp__github__search_repositories: GitHub server's search tool

To match every tool from a server, append .* to the server prefix. The .* is required: a matcher like mcp__memory or mcp__brave-search contains only exact-match characters, so it is compared as an exact string and matches no tool.

* mcp__memory__.* matches all tools from the memory server
* mcp__brave-search__.* matches all tools from a server whose name contains a hyphen
* mcp__.*__write.* matches any tool whose name starts with write from any server

Tools from a [plugin-bundled MCP server](https://code.claude.com/docs/en/mcp.md#plugin-provided-mcp-servers) use a scoped server segment that includes the plugin name: mcp__plugin_<plugin-name>_<server-name>__<tool>. A matcher written against the bare server key never fires for these tools. For a plugin named my-plugin that bundles a server under the key db, a query tool appears as mcp__plugin_my-plugin_db__query, so the matcher for every tool from that server is mcp__plugin_my-plugin_db__.*. Use the same scoped tool name in a handler's if field. See [Plugin-provided MCP servers](https://code.claude.com/docs/en/mcp.md#plugin-provided-mcp-servers) for how the scoped name is built.

This example logs all memory server operations and validates write operations from any MCP server:

## Matcher patterns (cont. 4)

```json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__memory__.*",
        "hooks": [
          {
            "type": "command",
            "command": "echo 'Memory operation initiated' >> ~/mcp-operations.log"
          }
        ]
      },
      {
        "matcher": "mcp__.*__write.*",
        "hooks": [
          {
            "type": "command",
            "command": "/home/user/scripts/validate-mcp-write.py"
          }
        ]
      }
    ]
  }
}
```

#### Match Monitor commands

A PreToolUse or PermissionRequest hook with a Bash matcher also runs on shell commands Claude starts with the [Monitor tool](https://code.claude.com/docs/en/tools-reference.md#monitor-tool), but its allow and updatedInput have no effect on them. Requires Claude Code v2.1.314 or later. Matchers such as Bash|PowerShell, ^Bash$, and Bash.* are Bash matchers too. A hook with a Bash matcher doesn't run for a [WebSocket watch](https://code.claude.com/docs/en/tools-reference.md#websocket-source), and a PostToolUse hook with one doesn't run for Monitor.

A hook that runs for a Monitor command can deny it or have Claude Code ask you about it. To allow or rewrite the command, switch from a Bash matcher to one that includes Monitor:

* Matcher that includes Monitor: with a matcher such as Bash|Monitor or .*, or with no matcher, the hook gets the Monitor call's own input, and allow and updatedInput apply. In if, name Monitor, as in Monitor(tail *), which matches by the rules Bash(tail *) follows. If its if names Bash, the hook still gets the Monitor call's input, but allow and updatedInput have no effect
* Bash matcher: the hook gets a Bash call. In if, name Bash, as in Bash(tail *). The hook doesn't run if its if names Monitor
