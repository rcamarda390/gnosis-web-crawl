---
title: "MCP configuration reference: Sandbox configuration (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Sandbox configuration (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-8.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Sandbox configuration (cont. 1).

## Sandbox configuration (cont. 1)

This example grants one server write access to the workspace and network access to specific domains. The top-level rule denies all sandboxed servers in the file access to the .ssh directory:

```json
{
    "servers": {
        "myServer": {
            "type": "stdio",
            "command": "npx",
            "args": ["-y", "@example/mcp-server"],
            "sandboxEnabled": true,
            "sandbox": {
                "filesystem": {
                    "allowWrite": ["${workspaceFolder}"]
                },
                "network": {
                    "allowedDomains": ["api.example.com", "*.cdn.example.com"]
                }
            }
        }
    },
    "sandbox": {
        "filesystem": {
            "denyRead": ["${userHome}/.ssh"]
        }
    }
}
```

</details>

## HTTP and Server-Sent Events (SSE) servers

Use this editor-managed configuration for servers that communicate over HTTP. The editor's MCP client first tries the Streamable HTTP transport and falls back to SSE if HTTP is not supported.

| Field | Required | Description | Examples |
|-------|----------|-------------|----------|
| type | Yes | Server connection type | "http", "sse" |
| url | Yes | URL of the server | "http://localhost:3000", "https://api.example.com/mcp" |
| headers | No | HTTP headers for authentication or configuration | {"Authorization": "Bearer ${input:api-token}"} |
| oauth | No | OAuth configuration for authenticating with the server | {"clientId": "example-client-id"} |

In addition to servers available over the network, VS Code can connect to MCP servers listening for HTTP traffic on Unix sockets or Windows named pipes by specifying the socket or pipe path in the form unix:///path/to/server.sock or pipe:///pipe/named-pipe on Windows. You can specify subpaths by using a URL fragment, such as unix:///tmp/server.sock#/mcp/subpath.

The oauth object supports the following properties:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| clientId | string | Yes | The OAuth client ID to use when authenticating with the server. |

> [!NOTE]
> When oauth is configured, VS Code handles the OAuth flow automatically. A browser window opens for authorization on the first connection to the server.

> [!NOTE]
> A client secret is not part of mcp.json. If the server's OAuth client is confidential, select the Set Client Secret CodeLens that appears above oauth.clientId in mcp.json. VS Code keeps the secret in its secret storage. To change it later, select Replace Client Secret.

<details>
<summary>Example remote server configuration</summary>

This example specifies a remote MCP endpoint. Follow the publisher's authentication instructions before using it:

## HTTP and Server-Sent Events (SSE) servers (cont. 1)

```json
{
    "servers": {
        "context7": {
            "type": "http",
            "url": "https://mcp.context7.com/mcp"
        }
    }
}
```

</details>

<details>
<summary>Example HTTP server with OAuth</summary>

This example shows the configuration for an MCP server that uses OAuth for authentication. On first use, VS Code opens a browser window to complete the OAuth flow.

```json
{
    "servers": {
        "slack": {
            "type": "http",
            "url": "https://mcp.slack.com/mcp",
            "oauth": {
                "clientId": "example-client-id"
            }
        }
    }
}
```

</details>
