---
title: "MCP configuration reference: Automatic MCP server discovery"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Automatic MCP server discovery."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-10.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Automatic MCP server discovery.

## Automatic MCP server discovery

The editor can automatically detect and reuse MCP server configurations from supported applications. Use setting(chat.mcp.discovery.enabled) to select these discovery sources. This is separate from native Copilot discovery and [plugin-provided servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

| Source | Setting property | Configuration location |
|--------|------------------|------------------------|
| Claude Desktop | claude-desktop | Windows: %APPDATA%\Claude\claude_desktop_config.json<br/>macOS: ~/Library/Application Support/Claude/claude_desktop_config.json<br/>Linux: $XDG_CONFIG_HOME/Claude/claude_desktop_config.json, or ~/.config/Claude/claude_desktop_config.json if XDG_CONFIG_HOME is not set |
| GitHub Copilot CLI | copilot | <COPILOT_HOME>/mcp-config.json, or ~/.copilot/mcp-config.json if COPILOT_HOME is not set |
| Cursor (global) | cursor-global | ~/.cursor/mcp.json |
| Cursor (workspace) | cursor-workspace | <workspace>/.cursor/mcp.json |
| Windsurf | windsurf | ~/.codeium/windsurf/mcp_config.json |

GitHub Copilot CLI discovery is on by default. All other discovery sources are off by default. In a remote window, VS Code resolves configuration locations and environment variables in the remote environment.

For GitHub Copilot CLI, setting COPILOT_HOME replaces the default ~/.copilot location. VS Code does not check both locations.

> [!NOTE]
> Copilot harness sessions read the GitHub Copilot CLI MCP configuration independently, whether you use the Chat view or Agents window. The discovery setting does not change how these sessions receive MCP servers. See configuration formats and forwarding.

## Editor-managed commands

These commands operate on editor-managed configuration or connections. They aren't the native Copilot configuration workflow.

| Command | Scope and purpose |
|---------|-------------------|
| MCP: Browse Resources | Browse resources from editor-managed server connections. This is not a list of every native Copilot server's resources. |
| MCP: Open Remote User Configuration | Open the editor-managed remote mcp.json, not the Copilot user file. |
| MCP: Open User Configuration | Open the editor-managed profile mcp.json, not the Copilot user file. |
| MCP: Open Workspace Folder MCP Configuration | Open the editor-managed .vscode/mcp.json, not workspace-root .mcp.json. |
| MCP: Reset Cached Tools | Clear the editor's cached tool lists. This doesn't reset a Copilot runtime connection. |
| MCP: Reset Trust | Reset separate editor MCP trust decisions for non-workspace sources, not Workspace Trust or runtime tool approvals. |
| MCP: Show Installed Servers | Show installed servers in the editor's Extensions view. |

## Command-line installation

Use code --add-mcp with a JSON object containing a unique name and the server configuration. The command adds a server to the VS Code user-profile configuration.

For example, from a Bash shell:

```bash
code --add-mcp '{"name":"playwright","type":"stdio","command":"npx","args":["-y","@playwright/mcp@latest"]}'
```

This uses the VS Code format, not the portable Copilot user file. To choose a portable destination, use the [guided connection flow](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). After installation, [verify a tool call](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md).
