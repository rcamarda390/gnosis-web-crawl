---
title: "Understand tools in AI agents: Control which tools are available"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand tools in AI agents: Control which tools are available."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md
---

# Understand tools in AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand tools in AI agents: Control which tools are available.

## Control which tools are available

An available tool comes from VS Code, an installed extension, or an MCP server. To add MCP tools, configure a server, connect a Copilot connector, or install an agent plugin that bundles a server. An enabled tool is one that the agent is permitted to choose for a request.

Limit enabled tools to the capabilities that are relevant to your task. A focused set helps the agent choose appropriate tools, reduces the chance of unnecessary actions, and limits the tool output added to the [context window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

Tool selection and how long it persists depend on the harness. Tools can also be configured for a reusable [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md). Learn how to [manage available tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

An enabled tool isn't automatically approved to run. The agent can request it, but the applicable permission checks still determine whether the call proceeds.

## Tool approval and trust

Tools can edit files, modify your environment, or access external services. VS Code provides controls for reviewing and limiting these actions:

* Approval prompts: based on your permission level, a tool call can require confirmation before it runs.
* URL approval: when a tool accesses a URL, a two-step process verifies both the request and the response content.
* Permission levels: the [permissions picker](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) controls how much autonomy the agent has, from requiring manual approval to fully autonomous operation.

Review the tool name and inputs before you approve a call. Learn more about [trust and safety](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).

## Related resources

* [Use tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md)
* [Manage approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md)
* [Add MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md)
