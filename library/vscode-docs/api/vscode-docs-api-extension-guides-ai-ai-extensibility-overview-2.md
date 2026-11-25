---
title: "AI extensibility in VS Code: MCP tool"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/ai-extensibility-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI extensibility in VS Code: MCP tool."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview-3.md
---

# AI extensibility in VS Code

> Source: https://code.visualstudio.com/api/extension-guides/ai/ai-extensibility-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI extensibility in VS Code: MCP tool.

## MCP tool

Model Context Protocol (MCP) tools provide a way to integrate external services with language models by using a standardized protocol. In agent mode, these tools are automatically invoked based on the user's chat prompt to perform specialized tasks or retrieve information from external data sources.

MCP tools run outside of VS Code, either locally on the user's machine or as a remote service. Users can add MCP tools through JSON configuration or VS Code extension can configure them programmatically. You can implement MCP tools through various language SDKs and deployment options.

As MCP tools run outside of VS Code, they do not have access to the VS Code extension APIs.

Key benefits:

- Add domain-specific capabilities as part of an autonomous coding workflow
- Local and remote deployment options
- Reuse MCP servers in other MCP clients

Key considerations:

- No access to VS Code extension APIs
- Distribution and deployment require users to set up the MCP server

## Chat participant (deprecated)

Chat participants are not supported in the Copilot harness. The API remains available for Local harness compatibility, but new integrations should use plugins or tools. See [Replace chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md), including options for interactive UI and custom orchestration.

## Build your own AI-powered features

VS Code gives you direct programmatic access to AI models for creating custom AI-powered features in your extensions. This approach enables you to build editor-specific interactions that use AI capabilities without relying on the chat interface.

To use language models directly, use the [Language Model API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model.md) within your VS Code extension. You can incorporate these AI capabilities into any extension feature, such as code actions, hover providers, custom views, and more.

Key benefits:

- Integrate AI capabilities into existing extension features or build new ones
- Running in the extension host process allows access to VS Code extension APIs
- Easy distribution and deployment via the Visual Studio Marketplace

Key considerations:

- Reuse across different experiences requires modular design and implementation

## Decide which option to use

When choosing the right approach for extending AI in your VS Code extension, consider the following guidelines:

1. Choose an agent plugin when:
    * You want to distribute domain expertise and workflows with their MCP integrations
    * You are replacing a chat participant with skills, tools, and optional MCP Apps
    * Your integration should work across clients rather than depend on editor APIs

1. Choose Language Model Tool when:
    - You want to extend chat in VS Code with specialized capabilities
    - You want automatic invocation based on user intent in agent mode
    - You want access to VS Code APIs for deep integration in VS Code
    - You want to distribute your tool through the VS Code Marketplace

1. Choose MCP Tool when:
    - You want to extend chat in VS Code with specialized capabilities
    - You want automatic invocation based on user intent in agent mode
    - You don't need to integrate with VS Code APIs
    - Your tool needs to work across different environments (not just VS Code)
    - Your tool should run remotely or locally

1. Choose Language Model API when:
    - You want to integrate AI capabilities into existing extension features
    - You're building UI experiences outside the chat interface
    - You need direct programmatic control over AI model requests
