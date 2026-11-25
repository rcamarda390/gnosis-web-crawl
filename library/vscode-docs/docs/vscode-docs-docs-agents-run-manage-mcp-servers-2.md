---
title: "Manage and troubleshoot MCP servers: Control or remove a server"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage and troubleshoot MCP servers: Control or remove a server."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-3.md
---

# Manage and troubleshoot MCP servers

> Source: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage and troubleshoot MCP servers: Control or remove a server.

## Control or remove a server

In MCP Servers in the Agent Customizations editor, open the server's ellipsis (...) menu and choose an available action. Alternatively, run MCP: List Servers from the Command Palette, select the server, and choose an available action.

| Action | When to use it |
|--------|----------------|
| Start Server | Start a configured server. |
| Stop Server | End the current run. A later request can start the server again. |
| Restart Server | Restart an editor-managed connection. For Copilot runtime servers, stop the server and then start it again. |
| Authenticate | Complete authorization for a Copilot server that requires sign-in. This action appears when authentication is required. |
| Enable or Disable | Control availability without deleting the configuration. |
| Uninstall | Remove a server you no longer need. |

Starting can require trust or authentication. If the server fails to start, view its output before retrying.

<a name="enable-or-disable-mcp-servers"></a>

Disabling is different from stopping. A disabled server is unavailable in the scope you choose. Use the toggle beside the server, or select an enablement action from its menu to choose a scope. Depending on the server and harness, global, workspace, or session scope is available. The enabled state is separate from shared configuration, so disabling a server doesn't change your teammates' configuration.

The configuration destination doesn't determine the enablement scope. For example, you can disable a workspace-defined server for one session, where supported, without editing its shared configuration. A global action can affect other sessions, even when you open the editor from a particular session. For remote sessions, check the server's source and available actions in that session's context. See [what customization changes affect](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## Control or remove a server (cont. 1)

If a server is unavailable because its plugin is disabled, use Enable Plugin when offered. Review the plugin's other contributions before enabling it.

<a name="remove-an-mcp-server"></a>

Removal depends on the configuration source. If Uninstall isn't available for a manually configured server, remove only its entry from the source configuration, not the whole file. If automatic discovery restores it, review its [discovery source](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md). You can also uninstall an installed server from the MCP SERVERS - INSTALLED section of the Extensions view.

For GitHub-managed MCP servers, [disconnect the Copilot connector](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) instead of uninstalling a server or editing a local configuration file.

## Automatically start MCP servers

feature(mcp-autostart)

When you submit a chat message, VS Code can start servers to discover their tools. The setting(chat.mcp.autostart) setting controls this editor autostart pass:

* never: Don't start servers during this pass.
* onlyNew: Start servers that have never run.
* newAndOutdated (default): Start servers that have never run or whose configuration has changed.

Disabled servers and servers in an error state are excluded.

> [!IMPORTANT]
> Setting setting(chat.mcp.autostart) to never doesn't prevent the Copilot harness from starting its own configured MCP servers independently. To prevent a server from starting, disable it.
