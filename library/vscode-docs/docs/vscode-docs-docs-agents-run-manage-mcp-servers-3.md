---
title: "Manage and troubleshoot MCP servers: Share and reuse configuration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage and troubleshoot MCP servers: Share and reuse configuration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-4.md
---

# Manage and troubleshoot MCP servers

> Source: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage and troubleshoot MCP servers: Share and reuse configuration.

## Share and reuse configuration

For compatible Copilot configurations, commit a workspace-root .mcp.json to share server definitions with your team. Review the [supported configuration formats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) before copying entries between files.

Don't commit secrets. Follow the [authentication and secrets guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) for the configuration format you use. Each environment needs its own runtime, credentials, and access to external services. Sharing a configuration doesn't install a server runtime or transport those credentials.

To reuse configuration from another application, see [automatic MCP server discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

## Remote workspaces and dev containers

For Copilot sessions, configure native servers in .mcp.json in the session's workspace or in the Copilot user configuration on the host where the harness runs. Install stdio runtimes and provide credentials in that environment. A local client's Copilot user file is not forwarded to a remote host.

An HTTP server's URL identifies the service. Storing its configuration remotely doesn't move the service.

For editor-managed compatibility, local user-profile stdio servers run locally. Use MCP: Open Remote User Configuration for the editor's remote mcp.json, not the Copilot user file. Eligible definitions can be [forwarded to Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md), where paths and dependencies must work in the harness's execution environment.

To supply an editor-managed configuration through a Dev Container, add customizations.vscode.mcp to devcontainer.json. This example uses an image with Node.js for the npx command:

```json
{
    "image": "mcr.microsoft.com/devcontainers/typescript-node:latest",
    "customizations": {
        "vscode": {
            "mcp": {
                "servers": {
                    "playwright": {
                        "type": "stdio",
                        "command": "npx",
                        "args": ["-y", "@playwright/mcp@latest"]
                    }
                }
            }
        }
    }
}
```

When the container is created, VS Code writes this configuration to the remote mcp.json. This is the VS Code format, not portable .mcp.json. Its [forwarding restrictions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) still apply, including restrictions on configurations that require interactive input.

## Synchronize MCP configuration across devices

To synchronize your VS Code user-profile MCP configuration:

1. Turn on [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md).
1. Run Settings Sync: Configure from the Command Palette.
1. Select MCP Servers.

This synchronizes the user-profile mcp.json, not workspace .mcp.json files or the Copilot user mcp-config.json. Sync doesn't install runtimes or provision access to external services. Check those prerequisites on each device.

## Review trust and isolation

Trust controls whether a server can start. Authentication controls access to its service. Tool availability controls what the agent can use, while [approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) control individual actions. Resolving one of these doesn't automatically resolve the others.

For native Copilot configuration, use the server's tools list to limit which tools are available. For editor-provided tools, use the [Tools tab](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md). Neither a tool selection nor a server's readOnlyHint annotation is a substitute for the applicable approval policy.
