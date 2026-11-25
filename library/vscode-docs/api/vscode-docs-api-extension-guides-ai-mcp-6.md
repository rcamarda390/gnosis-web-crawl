---
title: "Integrate MCP servers with Copilot: 2. Implement the provider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: 2. Implement the provider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-7.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: 2. Implement the provider.

## 2. Implement the provider

To register an MCP server in your extension, use the [vscode.lm.registerMcpServerDefinitionProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API to provide the [MCP configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) for the server. The API takes a providerId string and a McpServerDefinitionProvider object.

The McpServerDefinitionProvider object has three properties:

* onDidChangeMcpServerDefinitions: An event that signals a change to the server definitions.
* provideMcpServerDefinitions: A function that returns server definitions (vscode.McpServerDefinition[]). Keep discovery noninteractive.
* resolveMcpServerDefinition: An optional function for an editor-managed launch. Don't use it as the setup path for a native Copilot server. See interactive resolution for Local.

Don't rely on an interactive resolver running during background forwarding to Copilot. Provide a complete, safely usable definition, or perform setup through an explicit user action before publishing the updated definition. Input and command variables aren't a workaround: forwarding rejects configurations that require them before resolving variables.

An McpServerDefinition object can be one of the following types:

- vscode.McpStdioServerDefinition: represents an MCP server available by running a local process and operating on its stdin and stdout streams.
- vscode.McpHttpServerDefinition: represents an MCP server available using the Streamable HTTP transport.

## Local harness compatibility (deprecated)

feature(local-harness)

Use this appendix only to maintain an existing Local harness integration. For new integrations, use the Copilot delivery methods.

<details>
<summary>Maintain an editor-managed Local integration</summary>

The Local harness uses the editor's MCP client directly. The workflows below describe that editor-managed connection, not a native Copilot connection. Some editor UI can also be available outside Local harness sessions; its availability doesn't imply that native servers use the same connection or discovery path.

Shared integrations that serve Copilot, including OAuth, MCP Apps, and extension registration, remain in the main guidance.

## Local harness configuration

Users can retain .vscode/mcp.json and user-profile mcp.json. These are deprecated destinations in the guided flow, not native Copilot configuration files. Eligible definitions can be forwarded by the connected editor, but editor-specific behavior doesn't automatically carry over. See [editor forwarding and its restrictions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

## Local harness tool controls

The following screenshots show the Local harness's feature(local-harness) editor-managed tools picker and confirmation UI. They aren't the native Copilot tool controls for other harnesses.

Screenshot showing the Local harness tools picker with tools from an MCP server.

Screenshot showing the Local harness confirmation dialog with input parameters for an MCP tool.

In Local harness feature(local-harness) sessions, readOnlyHint affects default pre-execution confirmation, and openWorldHint affects confirmation of tool results. The editor's MCP client also supports dynamic tool discovery. Don't infer identical approval or refresh behavior in another harness.
