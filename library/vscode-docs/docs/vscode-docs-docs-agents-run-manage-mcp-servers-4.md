---
title: "Manage and troubleshoot MCP servers: MCP server trust"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage and troubleshoot MCP servers: MCP server trust."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers-5.md
---

# Manage and troubleshoot MCP servers

> Source: https://code.visualstudio.com/docs/agents/run/manage-mcp-servers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage and troubleshoot MCP servers: MCP server trust.

## MCP server trust

Workspace .vscode/mcp.json and .mcp.json configurations inherit [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md). Restricted mode prevents these servers from starting. In a trusted workspace, they can start without a separate MCP trust prompt, including after configuration changes.

Review MCP configuration before trusting a repository because stdio servers can run code in their execution environment.

Non-workspace sources can use a separate trust decision and might prompt on first start or after a configuration change. Review the configuration linked from the prompt. If you don't trust it, continue without that server.

Run MCP: Reset Trust to reset separate editor-managed MCP trust decisions. This doesn't reset Workspace Trust or Copilot runtime tool approvals.

## Sampling and model access

Sampling lets an MCP server request a model response. In Copilot sessions, review the sampling request in the conversation and choose Allow Once, Always Allow for This Server, or Skip. Sampling has its own approval flow; trusting the server or enabling its tools does not grant sampling access. See [sampling behavior and limits](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md).

For editor-managed connections used by the Local harness feature(local-harness), MCP: List Servers can offer Configure Model Access and Show Sampling Requests. These controls and setting(chat.mcp.serverSampling) apply to the editor's sampling service, not the Copilot runtime's model selection.

## Sandbox MCP servers

On macOS and Linux, per-server sandboxing restricts file system and network access for stdio MCP servers. Set sandboxEnabled in a supported VS Code-format configuration and define the required access rules. Follow the [sandbox configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) for the schema and example.

This mechanism isn't available on Windows. It's separate from the [Copilot harness sandbox](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md), which uses setting(chat.agent.sandbox.mcpServers) for its servers. Their scope and approval behavior differ.

## Troubleshoot MCP servers

Start with the symptom, then inspect the server output. A running server doesn't guarantee that its tools are available to the current session or that the agent chooses to call them.
