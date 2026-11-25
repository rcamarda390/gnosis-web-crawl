---
title: "MCP configuration reference: Commands"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Commands."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-5.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Commands.

## Commands

Use these commands for Copilot setup and management from the Command Palette (kb(workbench.action.showCommands)).

| Command | Copilot workflow |
|---------|------------------|
| Chat: Open Customizations | Open MCP Servers in the intended session's context to add, edit, or manage servers. |
| MCP: Add Server | Start guided setup. Choose Copilot Global for native user configuration or workspace-root .mcp.json when offered. |
| MCP: Browse MCP Servers | Open [MCP discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). With marketplace discovery enabled, continue in the Agent Customizations editor. |
| MCP: Install Server from Manifest | Install from an MCP manifest. Review the destination rather than assuming it uses native Copilot configuration. |
| MCP: List Servers | Open available server controls. Use the intended session's context because Copilot runtime and editor-managed connections have different actions. |

Commands that open profile mcp.json or .vscode/mcp.json, and code --add-mcp, target editor-managed configuration, not the portable Copilot files.

## Settings

These settings are relevant to Copilot setup or its connected editor. They don't replace the server entries in the native configuration file.

| Setting | Copilot workflow |
|---------|------------------|
| setting(chat.mcp.access) | Manage which MCP servers can be used in VS Code. |
| setting(chat.mcp.workspaceRootConfig.enabled) | (Experimental) Offer workspace-root .mcp.json in MCP: Add Server. Existing .mcp.json files remain available when this setting is off. |
| setting(chat.mcp.apps.enabled) feature(mcp-apps) | Control whether the connected editor displays MCP Apps, which provide interactive tool UI. |
| setting(chat.agent.sandbox.mcpServers) | Configure MCP server inclusion in the [Copilot harness sandbox](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). Review the required session sandbox settings; this is separate from Local per-server sandboxing. |
| setting(accessibility.verbosity.mcpServerConfiguration) | Control whether the MCP configuration form announces information about opening Accessibility Help. |

Copilot reads its native configuration independently of the editor's discovery setting. The editor's autostart and sampling-model settings also don't control the native runtime. Use [server enablement](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md) to prevent a server from starting, and review the [Copilot sampling approval flow](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md) for model requests.

For the full settings list, see the [AI Settings Reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md). Settings for the deprecated Local path are listed under editor-managed settings.
