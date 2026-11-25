---
title: "MCP configuration reference: Editor-managed settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Editor-managed settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-9.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Editor-managed settings.

## Editor-managed settings

These settings control the editor's MCP client, which the deprecated Local harness uses. They don't configure native Copilot discovery, startup, or sampling.

| Setting | Description |
|---------|-------------|
| setting(chat.mcp.discovery.enabled) | Configure automatic discovery of MCP server configuration from other applications. |
| setting(chat.mcp.autostart) feature(mcp-autostart) | Control which MCP servers VS Code starts automatically when you submit a chat message. This setting doesn't prevent a Copilot harness session from starting servers it manages independently. See [MCP autostart behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). |
| setting(chat.mcp.serverSampling) | Configure model access for editor-managed sampling. Copilot runtime sampling has a separate [approval flow](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md). |

## Related resources

* [Add MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md)
* [Manage and troubleshoot MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md)
* [MCP tool extensibility overview](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview.md)
