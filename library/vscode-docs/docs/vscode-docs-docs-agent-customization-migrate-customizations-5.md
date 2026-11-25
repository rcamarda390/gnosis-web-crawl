---
title: "Migrate customizations to the Copilot harness in VS Code: Check MCP values before migration (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Check MCP values before migration (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-6.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Check MCP values before migration (cont. 2).

## Check MCP values before migration (cont. 2)

> [!IMPORTANT]
> VS Code per-server sandbox settings and top-level sandbox rules do not transfer to the Copilot harness configuration. The Copilot harness uses session-level sandbox settings. Local stdio MCP servers run in the Copilot harness sandbox only when local sandboxing and MCP server sandboxing are enabled. Remote HTTP and SSE servers are not locally sandboxed. Review these settings before enabling a migrated server.

When a server requires manual work:

1. Keep the original configuration until the Copilot server starts and provides the expected tools.
1. Open the source configuration and identify each unsupported field or variable.
1. Follow the [Copilot CLI MCP server guidance](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers) for the destination configuration.
1. Decide how to provide secrets, authentication, or environment-specific paths. Do not copy sensitive values into a committed file.
1. Test the server with the Copilot harness before you remove the original entry.

## Replace input prompts with environment variables

Portable .mcp.json and Copilot user mcp-config.json support environment-variable references. If your security requirements permit environment variables, use them instead of input prompts. This keeps credential values out of the configuration file, but does not provide prompting or secret storage.

For example, an HTTP server in .vscode/mcp.json might use "Authorization": "Bearer ${input:api-key}". Create the corresponding portable entry with ${SERVICE_API_KEY} instead:

```json
{
    "mcpServers": {
        "service": {
            "type": "http",
            "url": "https://api.example.com/mcp",
            "headers": {
                "Authorization": "Bearer ${SERVICE_API_KEY}"
            },
            "tools": ["*"]
        }
    }
}
```

Replace the example URL with your server's endpoint. For a stdio server, reference the variable in its env values instead:

```json
{
    "env": {
        "API_KEY": "${SERVICE_API_KEY}"
    }
}
```

Add this env object to the server's existing command and arguments. To update a portable entry, use Chat: Open Customizations > MCP Servers and select the server. For Copilot user configuration, enter references in the headers or environment-variable fields of the [configuration form](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md), then select Save. For workspace-root .mcp.json, select Other Properties and edit the source JSON because the form rejects ${...} expressions. Enter the reference, not the credential value.

Before testing:

## Replace input prompts with environment variables (cont. 1)

1. Provide SERVICE_API_KEY through your organization's approved environment or credential-injection mechanism. It must be available to the host that runs the stdio server or connects to the HTTP server.
1. For a remote or Dev Container session, configure the variable in that host or container. Setting it in an unrelated terminal does not update an already-running Agent Host. If you change the launch environment, restart the affected client or Agent Host so it inherits the change.
1. Verify that the server connects and its tools work in a Copilot session. Remove an old input declaration only after no remaining server uses it, and retire the original server entry after verification.

Use ${NAME} rather than the VS Code-specific ${env:NAME} in the portable file. For non-secret defaults, ${NAME:-default} is also supported. Do not put a secret in a default or replace a reference with a literal credential in the form or JSON.

Environment variables are not a secret store. This migration does not meet a requirement to avoid both environment variables and credentials in files. See prompted-secret limitations.
