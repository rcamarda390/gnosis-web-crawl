---
title: "AI extensibility in VS Code"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/ai-extensibility-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI extensibility in VS Code."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview-2.md
---

# AI extensibility in VS Code

> Source: https://code.visualstudio.com/api/extension-guides/ai/ai-extensibility-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI extensibility in VS Code.

This article provides an overview of AI extensibility options in Visual Studio Code, helping you choose the right approach for your extension.

VS Code includes powerful AI features that enhance the coding experience:

- Code completion: Offers inline code suggestions as you type
- Agent mode: Enables AI to autonomously plan and execute development tasks with specialized tools
- Chat: Lets developers use natural language to ask questions or make edits in codebase through chat interfaces
- Smart actions: Use AI-enhanced actions for common development tasks, integrated throughout the editor

You can extend and customize each of these built-in capabilities to create tailored AI experiences that meet the specific needs of your users.

## Why extend AI in VS Code?

Adding AI capabilities to your extension brings several benefits to your users:

- Domain-specific knowledge in agent mode: Let agent mode access your company's data sources and services
- Enhanced user experience: Provide intelligent assistance tailored to your extension's domain
- Domain specialization: Create AI features specific to a programming language, framework, or domain
- Extend chat capabilities: Add specialized tools or assistants to the chat interface for more powerful interactions
- Improved developer productivity: Enhance common developer tasks, like debugging, code reviewing or testing, with AI capabilities

## Agent plugin

Start with an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) to distribute a domain-specific chat workflow. Package skills for expertise and reusable tasks with an MCP server for data access and actions. Add a custom agent when users need an ongoing specialist role.

For interactive workflows, [MCP Apps](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md) can provide buttons, forms, and other controls in chat. Provide useful tool results for clients that do not render the app.

Plugins are the recommended replacement for [deprecated chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). They do not require a participant request handler. Use extension tools instead when a capability depends on editor APIs or live editor state.

## Language model tool

Language model tools enable you to extend agent mode in VS Code with domain-specific capabilities. In agent mode, these tools are automatically invoked based on the user's chat prompt to perform specialized tasks or retrieve information from a data source or service. Users can also reference these tools explicitly in their chat prompt by #-mentioning the tool.

To implement a language model tool, use the [Language Model Tools API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) within your VS Code extension. A language model tool can access all VS Code extension APIs and provide deep integration with the editor.

Key benefits:

- Domain-specific capabilities as part of an autonomous coding workflow
- Your tool implementation can use VS Code APIs since it runs in the extension host process
- Easy distribution and deployment via the Visual Studio Marketplace

Key considerations:

- Remote deployment requires the extension to implement the client-server communication
- Reuse across different tools requires modular design and implementation
