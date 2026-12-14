---
title: "Connecting to MCP Servers: Disabling and Re-enabling Clients"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Disabling and Re-enabling Clients."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-15.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Disabling and Re-enabling Clients.

## Disabling and Re-enabling Clients

You can temporarily disable an MCP client without removing it. When disabled, Bifrost shuts down the client's connection, health monitor, and tool syncer. The client entry is preserved and its tools are invisible to inference requests until it is re-enabled.

> [tab] Web UI
>
> Use the Status toggle in the MCP Server Catalog table to disable or re-enable a client with a single click. The toggle shows a loading spinner while the API call is in flight and automatically reflects the updated state.
>
> MCP Server Catalog table with the Status toggle for each client

> [tab] Gateway API
>
> ```bash theme={null}
> # Disable a client
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{"disabled": true}'
>
> # Re-enable a client (reconnects automatically)
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{"disabled": false}'
> ```

> [tab] config.json
>
> The disabled field is a runtime API state and cannot be set in config.json. Clients defined in config.json always start enabled. Use the Web UI or Gateway API to disable a client after it has been created.

The disabled state persists across restarts — a disabled client is loaded into memory on boot but its connection is not established until it is explicitly re-enabled. Config changes (name, tools, headers) sent in the same PUT request as a disabled change are applied before the connection is shut down or re-established.

If the server cannot be reached when you re-enable a client, the request still enables it and answers with "status": "partial_success". The client shows unstable while its connection checker keeps retrying, and turns healthy once the server is back, with no second enable needed. You can disable it again at any point.

## Naming Conventions

MCP client names have specific requirements:

> [!WARNING]
>
> * Must contain only ASCII characters
> * Cannot contain hyphens (-) or spaces
> * Cannot start with a number
> * Must be unique across all clients

Valid names: filesystem, web_search, myAPI, tool123

Invalid names: my-tools, web search, 123tools, datos-api

## Next Steps

> [card] [Tool Execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md)
>
> Learn how to execute tools from connected MCP servers

> [card] [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
>
> Enable autonomous tool execution with auto-approval
