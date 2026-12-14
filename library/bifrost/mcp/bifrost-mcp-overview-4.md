---
title: "Overview: POST /mcp (JSON-RPC)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: POST /mcp (JSON-RPC)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-5.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: POST /mcp (JSON-RPC).

## POST /mcp (JSON-RPC)

Handle JSON-RPC 2.0 messages for tool listing and execution:

```bash theme={null}
# List available tools
curl -X POST http://localhost:8080/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/list"
  }'

# Call a tool
curl -X POST http://localhost:8080/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
      "name": "filesystem_read_file",
      "arguments": {
        "path": "/tmp/test.txt"
      }
    }
  }'
```

## GET /mcp (SSE)

Establish a persistent SSE connection for real-time communication:

```bash theme={null}
curl -N http://localhost:8080/mcp \
  -H "Accept: text/event-stream"
```

The SSE endpoint sends:

* connection/opened message on connect
* Keeps connection alive until client disconnects

## External MCP Client Integration

The /mcp endpoint supports any MCP-compatible client that can communicate via HTTP or SSE:

* Claude Desktop - macOS and Windows desktop application
* Cursor - IDE with MCP support
* Custom Applications - Any app implementing the MCP protocol
* Browser Extensions - Tools with MCP client capability

To connect an external MCP client, configure it to connect to:

```
http://your-bifrost-gateway/mcp
```

Include any required Virtual Key authentication headers if governance is enabled. If Bifrost is served under a path prefix (server.base_path), the prefix comes first, for example https://example.com/bifrost/mcp; the dashboard's usage guide and the virtual MCP endpoint copy buttons already include it.

## Virtual Key Authentication

Every request to /mcp is scoped to what its credentials allow, so different clients see different tools from the same endpoint.

> [!NOTE]
>
> Header credentials are one of two ways clients authenticate to /mcp. Clients can also connect through a browser-based OAuth flow — see [Gateway Authentication](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md) for the mcp_server_auth_mode setting and the OAuth connect flow.

## Anonymous Access (No Credentials)

When enforce_auth_on_inference is false, requests without credentials see all available tools.

## Scoped by Virtual Key

With a Virtual Key, tools/list returns only the tools the key allows: the clients configured on the key (see Tool Filtering) plus any client marked Allow by Default. tools/call is checked against the same allow-list, and a key that is inactive or expired is refused with 403, exactly as on the inference endpoints. An x-bf-mcp-include-tools header can narrow the list further for a request, never widen it.

Authenticate with Virtual Key:

```bash theme={null}
# Via x-bf-vk header
curl -X POST http://localhost:8080/mcp \
  -H "x-bf-vk: vk_your_virtual_key" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}'

# Via Authorization header
curl -X POST http://localhost:8080/mcp \
  -H "Authorization: Bearer vk_your_virtual_key" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}'

# Via X-Api-Key header
curl -X POST http://localhost:8080/mcp \
  -H "X-Api-Key: vk_your_virtual_key" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}'

# Via x-goog-api-key header
curl -X POST http://localhost:8080/mcp \
  -H "x-goog-api-key: vk_your_virtual_key" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}'
```

Claude Desktop with Virtual Key:

```json theme={null}
{
  "mcpServers": {
    "bifrost-production": {
      "url": "http://localhost:8080/mcp",
      "headers": {
        "Authorization": "Bearer vk_your_production_key"
      }
    },
    "bifrost-development": {
      "url": "http://localhost:8080/mcp",
      "headers": {
        "Authorization": "Bearer vk_your_development_key"
      }
    }
  }
}
```

## Tool Filtering for MCP Clients

Control which tools are exposed to MCP clients using Virtual Keys:
