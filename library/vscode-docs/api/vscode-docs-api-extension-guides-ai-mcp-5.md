---
title: "Integrate MCP servers with Copilot: Open an MCP server from a registry or gallery"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: Open an MCP server from a registry or gallery."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-6.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: Open an MCP server from a registry or gallery.

## Open an MCP server from a registry or gallery

If your MCP server is listed in an active MCP registry or gallery, you can provide deep links that resolve the server against the gallery and open its details view in VS Code:

* Lookup by name:

  ```text
  vscode:mcp/by-name/<registry-server-name>
  ```

  Resolves the exact registry name against the active MCP gallery and opens the server details page for user review. For example, GitHub's server uses the registry name io.github.github/github-mcp-server:

  ```text
  vscode:mcp/by-name/io.github.github/github-mcp-server
  ```

* Lookup by gallery metadata URL:

  ```text
  vscode:mcp/<https-server-url-without-scheme>
  ```

  Opens a server using its HTTPS metadata URL in the active MCP gallery (omitting the https:// prefix). The URL must be within the configured gallery's origin and path; it is not the server's MCP connection endpoint or an arbitrary project website. For example, for a gallery hosted at https://example.com/mcp, a server metadata resource might be:

  ```text
  vscode:mcp/example.com/mcp/server
  ```

Both lookup routes open the server details page in VS Code so the user can review tools and permissions before choosing to install; they do not silently install the server or execute tools.

## Shareable web badges and redirect wrapper

To embed installation or lookup links on websites or documentation badges, use the HTTPS redirect wrapper:

```text
https://vscode.dev/redirect?url=<url-encoded-vscode-URL>
```

For example, to link to the GitHub server by its exact registry name:

```text
https://vscode.dev/redirect?url=vscode%3Amcp%2Fby-name%2Fio.github.github%2Fgithub-mcp-server
```

> [!NOTE]
> For VS Code Insiders, use the vscode-insiders: scheme prefix (for example, vscode-insiders:mcp/by-name/<registry-server-name>). For more information about URL schemes across extensions, plugins, and workspaces, see [URL handling](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

## Register an MCP server in your extension

Use this API when your server needs integration with an installed VS Code extension. Registration requires a connected editor and its extension host. Eligible extension-provided definitions can be forwarded to Copilot sessions. The extension isn't available in a standalone runtime.

For an integration that must work independently of the editor, prefer native configuration or an agent plugin. For forwarding limitations, see [editor forwarding to Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

To register an MCP server in your extension, you need to perform the following steps:

1. Define the MCP server definition provider in the package.json file of your extension.
1. Implement the MCP server definition provider in your extension code by using the [vscode.lm.registerMcpServerDefinitionProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API.

You can get started with a basic [example of how to register an MCP server in a VS Code extension](https://github.com/microsoft/vscode-extension-samples/blob/main/mcp-extension-sample).

## 1. Static configuration in package.json

Extensions that want to register MCP servers must contribute the contributes.mcpServerDefinitionProviders extension point in the package.json with the id of the provider. This id should match the one used in the implementation.

```json
{
    ...
    "contributes": {
        "mcpServerDefinitionProviders": [
            {
                "id": "exampleProvider",
                "label": "Example MCP Server Provider"
            }
        ]
    }
    ...
}
```
