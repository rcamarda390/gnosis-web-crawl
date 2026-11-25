---
title: "Integrate MCP servers with Copilot: Editor resource browsing"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: Editor resource browsing."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-8.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: Editor resource browsing.

## Editor resource browsing

These browsing, attachment, and template workflows use servers discovered by the editor's MCP client in Local harness feature(local-harness) sessions. They are separate from native resource reads for MCP Apps.

For an editor-discovered server, the resource name appears in the MCP Resources picker. Users can open resources with MCP: Browse Resources. In sessions that support MCP resource attachments, users can also select Add Context > MCP Resources. Resources can contain text or binary content.

Screenshot showing the editor's MCP Resources picker.

The editor client supports resource updates so users can see changes to a resource's contents in the editor.

#### Resource templates

The editor client also supports [resource templates](https://modelcontextprotocol.io/docs/concepts/resources#resource-templates), which collect input parameters when referencing a resource. For example, a database resource can ask for the table name.

When accessing a resource with a template, users are prompted for the required parameters in a Quick Pick. You can provide completions to suggest values for the parameter.

## Editor-managed workspace roots

The editor's MCP client provides workspace root folders to servers it connects to and notifies them when the roots change. This describes the editor-managed connection used by Local. It doesn't establish which roots a separate native Copilot connection receives.

## Icons

The editor's MCP client supports icons provided on servers, resources, and tools. Don't rely on the same presentation in every harness or client. MCP icons have a src property that identifies the image:

* MCP servers using the HTTP or SSE transports can serve images from the same authority the MCP server is hosted on. For example, a server configured at https://example.com/mcp can serve images from example.com.
* MCP servers using the stdio transport can serve images from the file system using file:/// URIs.
* Any MCP server can embed images as data URIs beginning with data:.

## Interactive extension-provider resolution

For an editor-managed launch used by the Local harness feature(local-harness), an extension can use resolveMcpServerDefinition to request missing information, such as an API key, before starting its server:

1. Return the server definitions from provideMcpServerDefinitions without prompting the user.
1. In resolveMcpServerDefinition, complete any required authentication or input collection and update the definition before returning it.
1. If resolution is canceled or credentials are unavailable, return undefined or throw an appropriate error rather than starting an incomplete definition.

Don't write secrets to a workspace configuration or log them. This interactive launch flow isn't a native Copilot setup mechanism. For Copilot forwarding, publish a complete definition after an explicit setup action instead.

## Local harness prompt commands

Prompts are reusable templates that can introduce your server's tools or describe a workflow. In Local harness feature(local-harness) sessions, users invoke /mcp.<server>.<prompt> and supply any arguments in the editor.

Define [completions](https://modelcontextprotocol.io/specification/2025-06-18/server/utilities/completion) to suggest values in the editor's prompt argument dialog:

```typescript
server.prompt(
    "teamGreeting", "Generate a greeting for team members",
    {
        name: completable(z.string(), (value) => {
            return ["Alice", "Bob", "Charlie"].filter(n => n.startsWith(value));
        })
    },
    async ({ name }) => ({
        messages: [{
            role: "assistant",
            content: { type: "text", text: `Hello ${name}, welcome to the team!` }
        }]
    })
);
```

Screenshot showing the Local harness dialog for an MCP prompt with input parameters.

> [!NOTE]
> Users can enter a terminal command in the prompt dialog and use the command output as input for the prompt.

When you include a resource type in the prompt response, this editor workflow attaches the resource as context to the chat prompt in Local harness feature(local-harness) sessions.
