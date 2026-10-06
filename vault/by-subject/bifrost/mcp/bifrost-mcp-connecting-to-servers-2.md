---
title: "Connecting to MCP Servers: HTTP Connections (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connecting to MCP Servers: HTTP Connections (cont. 1)."
relates_to: ["bifrost-mcp-connecting-to-servers", "bifrost-mcp-connecting-to-servers-3"]
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connecting to MCP Servers: HTTP Connections (cont. 1).

## HTTP Connections (cont. 1)

    <Frame>
      <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-mcp-session-stickiness.png" alt="MCP client edit sheet showing the Session Stickiness toggle" />
    </Frame>
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -d '{
        "name": "shared-api",
        "connection_type": "http",
        "connection_string": "https://mcp-server.example.com/mcp",
        "auth_type": "oauth",
        "needs_session_stickiness": false
      }'
    ```

    Omit the field to get the default (per-call). Existing clients can flip it via `PUT /api/mcp/client/{id}`.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "shared-api",
            "connection_type": "http",
            "connection_string": "https://mcp-server.example.com/mcp",
            "auth_type": "oauth",
            "needs_session_stickiness": false
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

## SSE Connections

Server-Sent Events (SSE) connections provide a persistent transport to MCP servers that stream events. Supports the same auth options as HTTP.

```json theme={null}
{
  "name": "live-data",
  "connection_type": "sse",
  "connection_string": "https://stream.example.com/mcp/sse",
  "auth_type": "none",
  "tools_to_execute": ["*"]
}
```

**Use Cases:**

* Real-time market data
* Live system monitoring
* Event-driven workflows
* Anything where the MCP server pushes notifications

***

## Gateway Setup

<Tabs>
  <Tab title="Web UI">
    ### Adding an MCP Client

    1. Navigate to **MCP Gateway** in the sidebar - you'll see a table of all registered servers

    <Frame>
      <img src="https://mintcdn.com/bifrost/_ilYf7u7HJP58LQG/media/ui-mcp-servers-table.png?fit=max&auto=format&n=_ilYf7u7HJP58LQG&q=85&s=acc11a832be51d34ea562844ed995101" alt="MCP Servers Table" width="3492" height="2358" data-path="media/ui-mcp-servers-table.png" />
    </Frame>

    2. Click **New MCP Server** button to open the creation form

    3. Fill in the connection details:

    <Frame>
      <img src="https://mintcdn.com/bifrost/_ilYf7u7HJP58LQG/media/ui-mcp-new-server.png?fit=max&auto=format&n=_ilYf7u7HJP58LQG&q=85&s=0158ff55a228d790c9d77432269a1c2f" alt="Add MCP Client Form" width="3492" height="2358" data-path="media/ui-mcp-new-server.png" />
    </Frame>

    **Fields:**

    * **Name**: Unique identifier (no spaces or hyphens, ASCII only)
    * **Connection Type**: STDIO, HTTP, or SSE
    * **For STDIO**: Command, arguments, and environment variables
    * **For HTTP/SSE**: Connection URL

    4. Click **Create** to connect

    ### Viewing and Managing Connected Tools

    Once connected, click on any client row to open the configuration sheet:

    <Frame>
      <img src="https://mintcdn.com/bifrost/_ilYf7u7HJP58LQG/media/ui-mcp-tool-config.png?fit=max&auto=format&n=_ilYf7u7HJP58LQG&q=85&s=e8897d79c05c622c8bee14f56fae51b5" alt="MCP Client Configuration and Tools" width="3492" height="2358" data-path="media/ui-mcp-tool-config.png" />
    </Frame>

    Here you can:

    * View all discovered tools with their descriptions and parameters
    * Enable/disable individual tools via toggle switches
    * Configure auto-execution for specific tools
    * Edit custom headers for HTTP/SSE connections
    * View the full connection configuration as JSON
  </Tab>

  <Tab title="API">
    ### Add STDIO Client
