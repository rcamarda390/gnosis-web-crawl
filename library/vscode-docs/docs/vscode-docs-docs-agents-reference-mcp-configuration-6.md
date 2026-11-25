---
title: "MCP configuration reference: Standard I/O (stdio) servers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Standard I/O (stdio) servers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-7.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Standard I/O (stdio) servers.

## Standard I/O (stdio) servers

Use this editor-managed configuration for servers that communicate through standard input and output streams.

| Field | Required | Description | Examples |
|-------|----------|-------------|----------|
| type | Yes | Server connection type | "stdio" |
| command | Yes | Command to start the server executable. Must be available on your system path or contain its full path. | "npx", "node", "python", "docker" |
| args | No | Array of arguments passed to the command | ["server.py", "--port", "3000"] |
| cwd | No | Working directory for the server command. Defaults to the workspace folder when run in a workspace. | "${workspaceFolder}" |
| env | No | Environment variables for the server. Values can be strings, numbers, or null. | {"API_KEY": "${input:api-key}"} |
| envFile | No | Path to an environment file to load more variables | "${workspaceFolder}/.env" |
| dev | No | Development mode settings to watch for file changes and debug the server. See Development mode. | {"watch": "src/**/*.ts"} |
| sandboxEnabled | No | Run the server in a sandboxed environment. Only supported on macOS and Linux. | true |
| sandbox | No | File system and network permissions for this server. Root-level sandbox deny rules also apply. | {"filesystem": {"allowWrite": ["${workspaceFolder}"]}} |

> [!NOTE]
> When using Docker with stdio servers, don't use the detach option (-d). The server must run in the foreground to communicate with VS Code.

<details>
<summary>Example local server configuration</summary>

This example configures the same Playwright server in the VS Code format:

```json
{
    "servers": {
        "playwright": {
            "type": "stdio",
            "command": "npx",
            "args": ["-y", "@playwright/mcp@latest"]
        }
    }
}
```

</details>

## Sandbox configuration

Editor-managed sandboxing restricts file system and network access for stdio MCP servers on macOS and Linux. It does not configure the [Copilot harness sandbox](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) and its setting(chat.agent.sandbox.mcpServers) setting.

To enable sandboxing for a server, set "sandboxEnabled": true in its configuration. Add a sandbox object to the server to define its file system and network permissions. You can also add a top-level sandbox object as a sibling of servers and inputs to define deny rules that apply to all sandboxed servers in the file.

Allow rules are supported only in a server's sandbox object. Top-level allowWrite and allowedDomains rules are ignored.

> [!NOTE]
> In Local harness feature(local-harness) sessions, editor-sandboxed MCP tools are auto-approved. This does not describe the Copilot harness's approval behavior.

The server-level and top-level sandbox objects support the following properties:

| Property | Type | Supported scope | Description |
|----------|------|-----------------|-------------|
| filesystem.allowWrite | string[] | Server only | File paths that the server is allowed to write to. |
| filesystem.denyRead | string[] | Server and top level | File paths that the server is not allowed to read. |
| filesystem.denyWrite | string[] | Server and top level | File paths that the server is not allowed to write to. |
| network.allowedDomains | string[] | Server only | Domains that the server is allowed to access. Wildcards are supported, for example *.example.com. |
| network.deniedDomains | string[] | Server and top level | Domains that the server is not allowed to access. |

You can use [predefined variables](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md), such as ${workspaceFolder}, in file system path values.

<details>
<summary>Example sandbox configuration</summary>
