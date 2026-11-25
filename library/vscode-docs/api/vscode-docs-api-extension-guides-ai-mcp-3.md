---
title: "Integrate MCP servers with Copilot: Tools"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: Tools."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-4.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: Tools.

## Tools

For native servers, tool availability depends on the server's tools filter and the controls for the selected harness. See [native MCP configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) and [tool management](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

Tool approval depends on session permissions, organization policy, and existing approvals. Don't assume every call prompts the user or that readOnlyHint bypasses approval. [Tool annotations](https://modelcontextprotocol.io/docs/concepts/tools#tool-annotations) describe behavior, not permission grants.

If your server uses [dynamic tool discovery](https://modelcontextprotocol.io/docs/concepts/tools#tool-discovery-and-updates), verify tool-list changes in each target Copilot client. Clients can refresh their tool catalogs differently, and discovered tools still need to pass the session's availability filters.

## Resources

In Copilot sessions, MCP Apps can read resources, but native servers don't automatically appear in the editor's resource browser. Return content in a tool result when the agent needs it to complete a task, rather than relying on resource discovery. For editor-managed browsing, see the Local compatibility appendix.

## Prompts

To distribute reusable workflows for Copilot, bundle [skills in an agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Skills are separate from the MCP prompts protocol.

The editor's /mcp.<server>.<prompt> picker and argument dialogs aren't exposed in Copilot sessions. For existing integrations that still need this workflow, expand the Local compatibility appendix and see Local prompt commands.

## Authorization

Copilot sessions support MCP servers that require OAuth authentication. For directly configured servers, the runtime requests authentication through the connected client. VS Code stores these credentials, rather than relying on the runtime's keychain store.

Choose an authentication method that works with your configuration source. An editor input variable or an extension's SecretStorage value isn't automatically forwarded to a native server. See [authentication and secrets](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

#### Connected-editor OAuth integration

The connected editor provides OAuth integration for Copilot sessions, including built-in authentication support for GitHub and Microsoft Entra. It also supports other OAuth identity providers through [Dynamic Client Registration (DCR)](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization#dynamic-client-registration) or a pre-registered OAuth client.

For your server integration:

1. Implement the [MCP authorization specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization).
1. Choose an identity provider that supports DCR, or provide instructions for a pre-registered client ID and, when required, a client secret. This isn't the OAuth client credentials grant.
1. Include http://127.0.0.1:33418 and https://vscode.dev/redirect in the client's allowed redirect URLs.
1. Test sign-in from the intended Copilot session. For setup and credential handling, follow [authentication and secrets](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

## Sampling

Copilot handles [sampling](https://ts.sdk.modelcontextprotocol.io/v2/servers/sampling) during an active turn with per-server approval. Autopilot requires prior approval. Handle rejected or canceled requests without blocking the server.

The runtime executes the model request. Treat modelPreferences as hints, not a guarantee of a particular model or access to every model configured in the editor. The Local harness's model-access controls don't configure this runtime path.
