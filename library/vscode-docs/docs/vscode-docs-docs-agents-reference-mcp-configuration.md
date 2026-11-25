---
title: "MCP configuration reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-2.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference.

Configure MCP servers for the Copilot harness with the portable mcpServers format. This reference covers configuration locations, fields, authentication, and relevant controls.

* Connect a server to Copilot: choose a configuration destination, then use the portable examples and fields.
* Reuse an existing editor configuration: check forwarding and migration.
* Maintain a deprecated Local configuration: use the separate Local compatibility reference.

For a complete first-time walkthrough, see [Add MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). To operate an existing server, see [Manage and troubleshoot MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

Configuration compatibility is separate from protocol support. For tools, prompts, resources, roots, sampling, elicitation, and MCP Apps, see [MCP support and limitations](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md).

## Configure MCP for Copilot

Use the Agent Customizations editor to add a server to the intended Copilot session:

1. Select the Copilot harness in a chat session, then run Chat: Open Customizations and select MCP Servers.

1. Select Add Server, provide the publisher's command or endpoint, and choose a destination below. For personal configuration, select Global > Copilot Global.

1. Complete any authentication prompts and [verify a tool call](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). Adding a configuration alone doesn't confirm that the session can use the server.

## Configuration file

Choose a native Copilot destination. Both files use a top-level mcpServers object, and the harness reads them directly.

| Your goal | Configuration file | Guided setup destination |
|-----------|--------------------|--------------------------|
| Use a server across your workspaces | $COPILOT_HOME/mcp-config.json, or ~/.copilot/mcp-config.json when COPILOT_HOME is unset | Global > Copilot Global |
| Share server definitions with your team | .mcp.json at the workspace root | Workspace-root .mcp.json, offered when the Experimental setting(chat.mcp.workspaceRootConfig.enabled) setting is on |

As an alternative to guided setup, edit the native file using the portable configuration examples. Existing workspace-root .mcp.json files remain available when the guided-setup setting is off.

> [!IMPORTANT]
> For new Copilot configurations, use these native destinations, not .vscode/mcp.json or profile mcp.json. Those files use the deprecated Local harness's feature(local-harness) editor-managed servers format. Eligible existing definitions can be forwarded, but the harness doesn't read those files directly.

[Plugin-provided servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) travel with their plugin. Installing a plugin is different from copying its server definitions into a personal or workspace configuration.

For remote and Dev Container sessions, native user configuration refers to the home directory where the harness runs. The connected client's $COPILOT_HOME/mcp-config.json (or ~/.copilot/mcp-config.json) isn't forwarded to another host or harness. Configure the server in the execution environment or use an eligible forwarded configuration instead. See [remote session customization sources](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).
