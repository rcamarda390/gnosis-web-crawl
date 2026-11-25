---
title: "MCP configuration reference: Configuration file (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Configuration file (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-3.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Configuration file (cont. 1).

## Configuration file (cont. 1)

For other providers, use the provider's MCP configuration documentation. Their configuration locations and schemas can differ.

The guided setup and configuration form support a subset of the native file's options. Both native destinations have a configuration form in the Agent Customizations editor:

| Destination | Transports offered in the form | Working-directory field |
|-------------|--------------------------------|-------------------------|
| Copilot user mcp-config.json | stdio, HTTP, and legacy SSE | Yes |
| Workspace-root .mcp.json | stdio and HTTP | No |

The configuration form preserves properties that it doesn't display. Select Other Properties in the form to open the complete server entry in JSON.

## Portable configuration

Use a top-level mcpServers object in workspace-root .mcp.json or Copilot user mcp-config.json. This example configures one local Playwright server:

```json
{
    "mcpServers": {
        "playwright": {
            "type": "stdio",
            "command": "npx",
            "args": ["-y", "@playwright/mcp@latest"],
            "tools": ["*"]
        }
    }
}
```

Install the publisher's runtime prerequisites before starting the server. The [Playwright setup requirements](https://github.com/microsoft/playwright-mcp#requirements) include Node.js 18 or newer.

For an HTTP server, replace the server entry with the publisher's endpoint:

```json
{
    "mcpServers": {
        "context7": {
            "type": "http",
            "url": "https://mcp.context7.com/mcp",
            "tools": ["*"]
        }
    }
}
```

Follow the [Context7 setup instructions](https://context7.com/docs/resources/all-clients) for authentication and service limits. An endpoint alone doesn't grant access to a service.

These are common fields in a portable server entry:

## Portable configuration (cont. 1)

| Field | Applies to | Purpose |
|-------|------------|---------|
| type | All servers | stdio for a command, http for Streamable HTTP, or sse for a legacy SSE endpoint. Prefer HTTP when the server supports it. |
| command, args | stdio | Executable and its arguments. Install the runtime where the harness runs. |
| env | stdio | Environment-variable values or references. Use strings for values. |
| cwd | stdio | Working directory. The Copilot user configuration form supports this field; the workspace-root form does not. |
| url, headers | HTTP and SSE | Endpoint and optional request headers. Don't store literal credentials in shared files. |
| tools | All servers | Tool names to make available. ["*"] makes all server tools available; use specific names to limit the selection. This doesn't bypass tool approvals. |
| oauthClientId | HTTP and SSE | Client ID for a server that requires a pre-registered OAuth client. This is a flat field, not the editor format's nested oauth object. |

For additional runtime-specific options, see the [Copilot CLI MCP configuration guidance](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers). Don't copy editor-only fields such as inputs, envFile, dev, or sandboxEnabled into a portable file.
