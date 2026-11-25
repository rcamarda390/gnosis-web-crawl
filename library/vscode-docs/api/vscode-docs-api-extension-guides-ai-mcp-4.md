---
title: "Integrate MCP servers with Copilot: Elicitation"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: Elicitation."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-5.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: Elicitation.

## Elicitation

Copilot supports form and URL [elicitation](https://ts.sdk.modelcontextprotocol.io/v2/servers/elicitation) during an active turn. Requests are canceled in Autopilot and declined when there is no active turn. Handle both outcomes without continuing the action that needs input.

The connected host renders the input UI. For your own HTML interface, use MCP Apps. Keep sensitive input, such as credentials, in a browser-based flow rather than a form.

If you're replacing a chat participant that collects user input, see the [participant migration guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) for choosing between elicitation and MCP Apps.

## Workspace roots

For existing integrations using [roots](https://modelcontextprotocol.io/specification/2025-11-25/client/roots), check the runtime's negotiated capability and returned roots. The editor's workspace folders don't establish which roots a native Copilot connection receives. Don't treat those roots, the server's working directory, and the harness's working directory as interchangeable.

## MCP Apps

Use MCP Apps (Experimental) when a tool needs an interactive visualization or custom form. VS Code renders the UI for Copilot sessions. A connected client with MCP Apps support is required.

Include a useful text result for clients that don't render Apps. For ordinary questions, use elicitation instead.

For implementation, use the MCP Apps SDK's [server helpers](https://apps.extensions.modelcontextprotocol.io/api/modules/server-helpers.html) and [plain JavaScript example](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/basic-server-vanillajs).

#### VS Code behavior and limitations

The following describes the editor renderer, including when it displays an App from a Copilot session. Other MCP clients can provide different UI capabilities.

| Feature | VS Code Support |
| ------- | --------------- |
| Display modes | inline only (not fullscreen or pip) |
| Send message | Fills chat input box; does not auto-send |
| Context updates | Appear as attachments |
| Clipboard write | Supported |
| Camera, microphone, geolocation | Not supported |

#### Security

MCP Apps run in sandboxed iframes with Content Security Policy (CSP) enforcement. Declare only the domains the UI resource needs: connectDomains for network requests, resourceDomains for assets, and frameDomains for embedded frames.

## Create an MCP installation or lookup URL

VS Code provides URL handlers for installing an MCP server directly from configuration or looking it up in an active MCP registry or gallery.

## Install an MCP server from configuration

Use vscode:mcp/install?{json-configuration} (Insiders: vscode-insiders:mcp/install?{json-configuration}) to prompt the user to add an MCP server configured with JSON:

Provide the JSON server configuration in the form {\"name\":\"server-name\",\"command\":...} and then perform a JSON-stringify and URL encode on it. For example, use the following logic to create the installation URL:

```typescript
// For Insiders, use `vscode-insiders` instead of `vscode`
const link = `vscode:mcp/install?${encodeURIComponent(JSON.stringify(obj))}`;
```

This link opens the MCP server details editor in VS Code so the user can review the configuration before choosing to install.
