---
title: "Use tools with agents: Manage available tools"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use tools with agents: Manage available tools."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-3.md
---

# Use tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use tools with agents: Manage available tools.

## Manage available tools

Use the Tools tab in the Agent Customizations editor to see which capabilities are available to your Copilot session and turn optional tools on or off. For example, you can stop offering an extension's tools without uninstalling the extension. To keep a tool available but review its actions before they run, configure [approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) instead.

Tool selections aren't limited to the current request. They persist for the harness across windows and [user profiles](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md), and can affect other sessions using that harness and host. Remote sessions have a separate selection for each remote host and harness. Check the session before changing the selection.

1. Select the intended Copilot session and check its workspace and whether it runs on your machine or a remote host.

1. Open the Agent Customizations editor:

    * In the Chat view, select Open Customizations in the title bar, or run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)).
    * In the Agents window, select Customizations in the sidebar.

1. Select Tools, then select or deselect an editable tool group. Expand a group to change individual tools.

    The Copilot group lists built-in tools for Copilot itself, for example: file editing, command execution, and other core capabilities.

    Tools provided by an extension require that extension to run and the editor or Agents window that contributes them to remain connected.

## Add tools

If the agent is missing a capability, you can add tools from different sources.

| Your task | Where to start |
|---|---|
| Connect a service supported by a Copilot connector. | [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors). |
| Use another service or program through an MCP server. | [Add an MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). |
| Install a packaged integration that bundles MCP tools with other customizations. | [Install an agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). |
| Use tools contributed by a VS Code extension. | Add extension tools in the editor or Agents window. |

After setup, return to the intended session and ask the agent to perform a small task with the new capability. If the tools aren't available, check that their source is enabled, connected, and authenticated where required. Installing or connecting a tool doesn't approve its actions automatically.
