---
title: "AI settings reference: Agent behavior"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Agent behavior."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-7.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Agent behavior.

## Agent behavior

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agent.enabled:true)<br/>Enable or disable using agents (requires VS Code 1.99 or later). | true |
| setting(chat.agent.maxRequests)<br/>Maximum number of requests that the agent can make. | 25 |
| setting(github.copilot.chat.agent.autoFix)<br/>Automatically diagnose and fix issues in the generated code changes. | true |
| setting(chat.subagents.allowInvocationsFromSubagents)<br/>Allow [Local harness subagents to delegate further](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md) feature(local-harness), up to a maximum depth of five. Doesn't configure other harnesses. | false |
| setting(github.copilot.chat.searchSubagent.subagentSemanticSearchEnabled) _(Experimental)_<br/>Enable the semantic search tool for the Search subagent. This only affects the Search subagent and does not disable semantic search elsewhere. | true |
| setting(chat.agent.thinking.collapsedTools) _(Experimental)_<br/>Configure how tool calls are grouped with thinking content: off keeps tool calls separate, withThinking groups them only when thinking is present, and always always groups tool calls in collapsible sections. | always |
| setting(chat.agent.thinkingStyle) _(Experimental)_<br/>Configure how thinking is rendered in chat: collapsed collapses thinking by default and can separate reasoning from grouped tool calls, collapsedPreview starts expanded and collapses after non-thinking content appears, and fixedScrolling shows thinking in a fixed-height auto-scrolling panel that you can expand. | fixedScrolling |

## MCP settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.mcp.access)<br/>Manage which Model Context Protocol (MCP) servers can be used in VS Code. | true |
| setting(chat.mcp.discovery.enabled)<br/>Configure automatic discovery of MCP server configuration from other applications. | false |
| setting(chat.mcp.serverSampling)<br/>Configure which models are exposed to MCP servers for sampling. | {} |
| setting(chat.mcp.apps.enabled) feature(mcp-apps)<br/>Enable or disable MCP Apps, which are rich user interfaces provided by MCP servers. | true |
| setting(chat.mcp.apps.enabled) _(Experimental)_<br/>Enable or disable MCP Apps, which are rich user interfaces provided by MCP servers. | true |
| setting(chat.mcp.autostart) _(Experimental)_<br/>Control which MCP servers VS Code starts automatically when you submit a chat message. This setting doesn't prevent a Copilot harness session from starting servers it manages independently. See [MCP autostart behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). | newAndOutdated |
