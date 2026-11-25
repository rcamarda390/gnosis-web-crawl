---
title: "Manage and troubleshoot MCP servers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage and troubleshoot MCP servers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-2.md
---

# Manage and troubleshoot MCP servers

> Source: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage and troubleshoot MCP servers.

Change, stop, share, or troubleshoot an existing MCP server in Visual Studio Code. For first-time setup, see [Add MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). For formats and properties, see the [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

Use the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) to edit connections, start or stop servers, change their enabled state, and view output. The editor uses the selected session's harness, workspace, and execution environment as its context. The configuration form steps below use the Copilot harness. For differences in server support and configuration, see [Agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

The Copilot runtime and the editor can connect to the same configured server independently. A control for the editor-managed connection does not necessarily affect the Copilot connection. Use the intended session's server entry, rather than assuming that a profile configuration, CodeLens action, or editor log represents the runtime server.

## Open the server controls

1. In the Chat view, select the agent harness whose servers you want to manage.

1. Select Open Customizations in the title bar, or run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)).

1. Select MCP Servers. Select a server to edit its configuration, use its toggle to change its enabled state, or open its ellipsis (...) menu for server actions.

Screenshot showing the MCP Servers section in the Agent Customizations editor, with a server's enabled-state toggle and open actions menu.

## Edit an MCP server configuration

To edit an existing server, open the server controls:

1. In MCP Servers in the Agent Customizations editor, select the server from the list.

1. Change the server type or fields: command, arguments, and environment variables for stdio, or URL and headers for HTTP.

1. Select Save. If a value isn't supported by the destination file, Save is unavailable and the form explains what to change.

Select Discard Changes to restore saved values. Saving preserves unchanged file content and properties the form doesn't display, such as tools. Select Other Properties to open the entry in its source JSON file.

Enter arguments as a space-separated string or a JSON array of strings. With focus in the form, press kbstyle(Alt+F1) (kbstyle(Option+F1) on macOS) to open Accessibility Help.

Screenshot showing the MCP server configuration form for a workspace-root .mcp.json server.

Portable configurations support form editing. VS Code formats appear as read-only JSON, so edit their source file instead. Check the [configuration file comparison](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) for supported fields and forwarding restrictions. Legacy destinations can still be necessary for VS Code-specific capabilities.

For credentials, use [environment-variable references](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) instead of literal secrets. The workspace-root form rejects ${...} expressions; edit those references through Other Properties in the source .mcp.json. The Copilot user configuration form accepts environment-variable references.

<a name="start-stop-or-restart-a-server"></a>
