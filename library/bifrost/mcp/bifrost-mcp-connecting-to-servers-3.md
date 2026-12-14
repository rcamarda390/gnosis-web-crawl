---
title: "Connecting to MCP Servers: OpenAPI Connections"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: OpenAPI Connections."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-4.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: OpenAPI Connections.

## OpenAPI Connections

An OpenAPI connection has no MCP server to dial: Bifrost parses the document and serves one tool per supported operation, proxying each call to the API. See [OpenAPI Servers](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md) for the full flow, including the preview that lets you pick operations.

```json theme={null}
{
  "name": "petstore",
  "connection_type": "openapi",
  "auth_type": "none",
  "tools_to_execute": ["getInventory", "getPetById"],
  "openapi_config": {
    "spec_file": "specs/petstore.yaml",
    "base_url": "https://petstore3.swagger.io/api/v3"
  }
}
```

## Gateway Setup

> [tab] Web UI
>
> ### Adding an MCP Client
>
> 1. Navigate to MCP Gateway in the sidebar - you'll see a table of all registered servers
>
> MCP Servers Table
>
> 2. Click Add MCP Server to open the creation form
>
> 3. Fill in the connection details:
>
> Add MCP Client Form
>
> Fields:
>
> * Name: Unique identifier (no spaces or hyphens, ASCII only)
>
> * Server source: Connect to an MCP server, then pick its Connection Type (STDIO, HTTP or SSE), or Generate from an OpenAPI spec (beta)
>
> * For STDIO: Command, arguments, and environment variables
>
> * For HTTP/SSE: Connection URL
>
> * For OpenAPI: Paste or upload the document (it parses on its own) or fetch it from a URL, then pick the base URL, credentials and operations (see [OpenAPI Servers](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md))
>
> 4. Click Create to connect
>
> ### Viewing and Managing Connected Tools
>
> Once connected, click on any client row to open the configuration sheet:
>
> MCP Client Configuration and Tools
>
> Here you can:
>
> * View all discovered tools with their descriptions and parameters
>
> * Enable/disable individual tools via toggle switches
>
> * Configure auto-execution for specific tools
>
> * Edit custom headers for HTTP/SSE connections
>
> * View the full connection configuration as JSON
>
> > [!NOTE]
> >
> > Alongside the tools, Bifrost captures whatever the server returns in the instructions field of
> > the MCP initialize handshake. Whether that text reaches your clients is a separate setting —
> > see [Server Instructions](by-subject/bifrost/mcp/bifrost-mcp-overview.md).
