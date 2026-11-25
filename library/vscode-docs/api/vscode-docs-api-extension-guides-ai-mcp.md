---
title: "Integrate MCP servers with Copilot"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-2.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot.

This reference helps Model Context Protocol (MCP) server and plugin authors integrate their tools with Copilot in VS Code. It covers configuration, supported capabilities, and editor-specific integrations.

The [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) uses the Copilot SDK, the shared agent runtime used by VS Code, [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers), and the [GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app#configuring-mcp-servers). Building for its MCP support makes the same server usable across these compatible Copilot experiences, not only in the editor. Your server implements MCP and doesn't need to depend on the Copilot SDK.

* Make your server available: choose a delivery method.
* Check compatibility: review Copilot capability support and connected-client requirements.
* Maintain an existing Local integration: expand the deprecated Local compatibility appendix feature(local-harness).

For protocol and server implementation guidance, use the [MCP documentation and SDKs](https://modelcontextprotocol.io/docs/sdk).

> [!TIP]
> For information about using MCP servers as an end user, see [Use MCP servers in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md).

## Make your server available to Copilot

Use a managed connection for a supported service, or distribute your own server configuration or integration:

| Delivery method | When to use it |
|-----------------|----------------|
| Copilot connector feature(copilot-connectors) | Use a [GitHub-managed MCP connection](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) for a supported service. GitHub handles configuration and authentication, with no local server setup. |
| Native configuration | Provide a launch command or HTTP endpoint that compatible Copilot clients can use without an editor extension. |
| Agent plugin | [Bundle the server with skills and other customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) for a reusable workflow. Servers load through the plugin, not as copies in an editor profile. |
| Connected-editor integration | Offer an installation URL or register the server from an extension. Eligible editor-provided definitions can be forwarded to the runtime. |

Connectors reuse the managed connection across supported Copilot clients signed in with the same account. For self-managed servers, prefer native configuration or an agent plugin for cross-client reuse. Each execution host needs the required dependencies, credentials, and service access. Editor-dependent features don't automatically transfer to another client.
