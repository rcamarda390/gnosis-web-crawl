---
title: "Understand tools in AI agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand tools in AI agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools-2.md
---

# Understand tools in AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand tools in AI agents.

A tool is a capability that lets an [agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md) gather information or take an action. Without tools, a [language model](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) can only generate text. With tools, an agent can read files, edit code, run terminal commands, search your codebase, and connect to external services.

When the agent uses a tool, it makes a tool call with the inputs that the tool needs. The tool runs and returns tool output, which becomes part of the [context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md) for the next step in the [agent loop](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md).

This article explains how tools fit into the agent loop, the types of tools available in VS Code, and how you control their use.

## Tools in the agent loop

For example, when you ask an agent to fix a failing test, it might:

1. Call search and file-reading tools to find the test and related code.
1. Use the returned file contents to decide what to change.
1. Call an editing tool to apply the change.
1. Call the terminal tool to run the test.
1. Use the test output to decide whether the task is complete or another change is needed.

Each call gives the agent new information or changes the development environment. Depending on your [permission level](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md), VS Code might ask you to approve a tool call before it runs.

## Types of tools

VS Code supports three types of tools:

* Built-in tools: tools supplied for common development tasks, like reading and writing files, running terminal commands, and searching your codebase. Which tools are available depends on the harness and interface.
* MCP tools: tools provided by [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) servers, an open standard for connecting AI models to external tools and data sources. MCP tools can come from servers you [configure directly](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md), managed [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors), or servers bundled in [agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). MCP servers can run locally on your machine or be hosted remotely. Use MCP tools to connect to databases, APIs, and other external services.
* Extension tools: tools contributed by VS Code extensions through the Language Model Tools API. Extension tools integrate deeply with the editor and are available when you install the extension.

An MCP server can also supply [skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) feature(mcp-skills) in Copilot harness sessions: tools provide actions the agent can take, while skills provide workflow instructions.

## Connect external services

[Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors) are GitHub-managed connections that add MCP tools to your agent. For example, connect Microsoft Learn Docs so the agent can retrieve official documentation while working on a task.

Use a connector for a supported service when you want a managed connection, an [MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) for a custom integration, or an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) when the integration is part of a packaged workflow. Connectors require a Copilot harness session. Follow the [connector guide](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) for availability and setup.

## How agents choose tools

By default, the agent chooses from the enabled tools based on your request and the current context. You can give the agent a high-level goal without naming each tool that it should use.

To direct the agent to a specific tool or group of tools, add a # reference to your prompt. Learn how to [use tools in a request](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).
