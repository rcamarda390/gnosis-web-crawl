---
title: "Language Model Tool API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Tool API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-2.md
---

# Language Model Tool API

> Source: https://code.visualstudio.com/api/extension-guides/ai/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Tool API.

Language model tools enable you to extend the functionality of a large language model (LLM) in chat with domain-specific capabilities. To process a user's chat prompt, [agents](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) in VS Code can automatically invoke these tools to perform specialized tasks as part of the conversation.

By contributing a language model tool in your VS Code extension, you can extend the agentic coding workflow while also providing deep integration with the editor. Extension tools are one of three types of tools available in VS Code, alongside [built-in tools and MCP tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md).

In this extension guide, you learn how to create a language model tool by using the Language Model Tools API and how to implement tool calling in a chat extension.

You can also extend the chat experience with specialized tools by contributing an [MCP server](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md). See the [AI Extensibility Overview](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-ai-extensibility-overview.md) for details on the different options and how to decide which approach to use.

> [!TIP]
> For information about using tools as an end user, see [Use tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## What is tool calling in an LLM?

A language model tool is a function that can be invoked as part of a language model request. For example, you might have a function that retrieves information from a database, performs some calculation, or calls an online API. When you contribute a tool in a VS Code extension, agent mode can then invoke the tool based on the context of the conversation.

The LLM never actually executes the tool itself, instead the LLM generates the parameters that are used to call your tool. It's important to clearly describe the tool's purpose, functionality, and input parameters so that the tool can be invoked in the right context.

The following diagram shows the tool-calling flow in agent mode in VS Code. See Tool-calling flow for details about the specific steps involved.

Diagram that shows the Copilot tool-calling flow

Read more about [function calling](https://platform.openai.com/docs/guides/function-calling) in the OpenAI documentation.

## Why implement a language model tool in your extension?

Implementing a language model tool in your extension has several benefits:

- Extend agent mode with specialized, domain-specific tools that are automatically invoked as part of responding to a user prompt. For example, enable database scaffolding and querying to dynamically provide the LLM with relevant context.
- Deeply integrate with VS Code by using the broad set of extension APIs. For example, use the [debug APIs](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md) to get the current debugging context and use it as part of the tool's functionality.
- Distribute and deploy tools via the Visual Studio Marketplace, providing a reliable and seamless experience for users. Users don't need a separate installation and update process for your tool.

You might consider implementing a language model tool with an [MCP server](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md) in the following scenarios:

- You already have an MCP server implementation and also want to use it in VS Code.
- You want to reuse the same tool across different development environments and platforms.
- Your tool is hosted remotely as a service.
- You don't need access to VS Code APIs.

Learn more about the [differences between tool types](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md).

## Create a language model tool

Implementing a language model tool consists of two main parts:

1. Define the tool's configuration in the package.json file of your extension.
1. Implement the tool in your extension code by using the [Language Model API reference](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)

You can get started with a [basic example project](https://github.com/microsoft/vscode-extension-samples/tree/main/chat-sample).
