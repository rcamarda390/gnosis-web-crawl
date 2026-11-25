---
title: "Integrate MCP servers with Copilot: Native configuration"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: Native configuration."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-3.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: Native configuration.

## Native configuration

In VS Code, users add servers through Chat: Open Customizations > MCP Servers > Add Server. Global > Copilot Global selects the native user configuration. Link your installation instructions to the [connection walkthrough](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md).

For manual configuration, provide an entry using the portable mcpServers format. This example connects to an HTTP server:

```json
{
    "mcpServers": {
        "myService": {
            "type": "http",
            "url": "https://example.com/mcp",
            "tools": ["*"]
        }
    }
}
```

Replace the example URL with your server's MCP endpoint and document any authentication requirements. Don't include credentials in shared configuration.

The harness reads native configuration directly on the host where it runs:

* Workspace: .mcp.json at the workspace root.
* User: $COPILOT_HOME/mcp-config.json, or ~/.copilot/mcp-config.json when COPILOT_HOME is unset.

For stdio commands, supported fields, secrets, and remote hosts, see the [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md). Don't use the deprecated Local servers format for new native configurations.

Before distributing an integration, [verify an actual tool call](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) in the intended Copilot experience. Adding configuration alone doesn't confirm that the session can use its tools. For failures, see [MCP troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

## MCP support in Copilot

Start with tools, then add capabilities that your integration needs. Support depends on both the Copilot harness that runs the session and the client that presents it. Some capabilities require a connected client, such as the editor that renders MCP Apps or handles authentication.

| Capability | Support and limitations in Copilot |
|------------|------------------------------------|
| Tools | Invokes server tools under the session's tool availability and approval policies. |
| Sampling | Deprecated in MCP. Supported on compatible connections during an active turn, with per-server approval. |
| Elicitation | Presents form and URL requests through host-rendered input during an active turn. |
| MCP Apps | Displays interactive tool UI in a connected client that renders MCP Apps. This integration is Experimental. |
| Authorization | Supports MCP OAuth with authentication handled by the connected client. |
| Resources | Reads resources for MCP Apps. Native servers don't automatically appear in the editor's resource browser. |
| Roots | Deprecated in MCP. Existing integrations must check the runtime's negotiated capability and returned roots. |
| Prompts | The editor's /mcp.<server>.<prompt> completion flow isn't exposed in Copilot sessions. Use skills to distribute reusable workflows. |

This table describes available integrations, not full MCP specification conformance. Check the capabilities negotiated with the target client and match your implementation to the [SDK's protocol-version guidance](https://ts.sdk.modelcontextprotocol.io/v2/protocol-versions). Sampling and roots are [deprecated in MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/deprecated), so prefer their alternatives for new integrations.

## MCP support in Copilot (cont. 1)

For stdio, Streamable HTTP, and legacy SSE transport configuration, see the [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).
