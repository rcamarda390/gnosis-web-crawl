---
title: "Add and use MCP servers in VS Code: If the server does not work"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add and use MCP servers in VS Code: If the server does not work."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers-2.md
---

# Add and use MCP servers in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add and use MCP servers in VS Code: If the server does not work.

## If the server does not work

| What you observe | Next step |
|------------------|-----------|
| The server doesn't appear or cannot start. | Check its configuration scope, runtime requirements, and [server output](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). |
| Sign-in or a connection fails. | Check the publisher's authentication instructions and your organization's access restrictions. See [MCP troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). |
| The server runs, but no tool from it is called. | Check [tool availability and invocation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md). |

After correcting the problem, repeat the request and inspect the tool output again.

## Choose a configuration destination

The connection example uses a personal configuration. Choose a different destination when you need to share a server:

| Your goal | Destination |
|-----------|-------------|
| Use a server across your workspaces and compatible Copilot experiences, including Copilot CLI. | Global > Copilot Global on the same host. |
| Share server configuration with teammates working in the same workspace. | Workspace-root .mcp.json, when offered in the guided flow. Share the file with the workspace, for example through source control. |

Copilot Global applies to clients that read the same personal Copilot configuration. It doesn't synchronize configuration across machines or guarantee shared authentication credentials.

See the [configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) for workspace setup availability, file locations, supported fields, and authentication. For remote hosts or containers, follow the [remote setup guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

For existing Local harness feature(local-harness) configurations, use the [compatibility reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) instead of copying their settings into a new configuration.

## Manage an existing server

Open Chat: Open Customizations > MCP Servers to manage your servers. If you only wanted to try a server, use its ellipsis (...) menu to Disable or Uninstall it. Stopping a server only ends its current run, and a later request can start it again.

For connectors, [disconnect the service](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) instead. If Uninstall isn't available for another server, follow the [removal instructions for its configuration source](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

For editing connections, server output, and sharing configuration, see [Manage and troubleshoot MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). To control which tools the agent can use, see [Manage available tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Related resources

* [Use tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md)
* [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md)
