---
title: "Connecting to MCP Servers: How It Works"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connecting to MCP Servers: How It Works."
relates_to: ["bifrost-mcp-connecting-to-servers", "bifrost-mcp-connecting-to-servers-7", "bifrost-mcp-connecting-to-servers-9"]
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connecting to MCP Servers: How It Works.

## How It Works

1. An incoming request carries one or more headers matching a client's `allowed_extra_headers` pattern
2. Bifrost captures those headers from the request (using the union of all clients' allowlists)
3. At tool execution time, each client **re-checks** the header against its own allowlist - so the same header can be forwarded to one MCP server but not another

<Note>
  Headers are matched case-insensitively. The only wildcard supported is a standalone `"*"` (allow all headers) - partial patterns like `x-tenant-*` are not supported. If `"*"` is used, it must be the only entry in the list.
</Note>

<Tabs>
  <Tab title="UI">
    **Configure:** Navigate to **MCP Gateway**, open the configuration sheet for an HTTP or SSE client, and set the **Allowed Extra Headers** field:

    <Frame>
      <img src="https://mintcdn.com/bifrost/XWBHah5n2zyNpISn/media/ui-mcp-allowed-extra-headers.png?fit=max&auto=format&n=XWBHah5n2zyNpISn&q=85&s=e25abafc4709ec9400b6e246542b20a9" alt="Allowed Extra Headers configuration in the MCP client edit sheet" width="3492" height="2366" data-path="media/ui-mcp-allowed-extra-headers.png" />
    </Frame>

    **Send headers:** Include the allowed headers in any inference request to the LLM gateway:

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -H "x-user-token: eyJhbGci..." \
      -H "x-tenant-id: acme-corp" \
      -d '{
        "model": "openai/gpt-4o",
        "messages": [{"role": "user", "content": "Look up my account details"}]
      }'
    ```
  </Tab>

  <Tab title="Management API">
    **Configure:** Include `allowed_extra_headers` when creating or updating a client:

## How It Works (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -d '{
        "name": "my_api",
        "connection_type": "http",
        "connection_string": "https://mcp.example.com/mcp",
        "auth_type": "headers",
        "headers": {
          "Authorization": "Bearer service-token"
        },
        "allowed_extra_headers": ["x-user-token", "x-tenant-id", "x-request-id"],
        "tools_to_execute": ["*"]
      }'
    ```

    **Send headers:** Include the allowed headers in any inference request:

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -H "x-user-token: eyJhbGci..." \
      -H "x-tenant-id: acme-corp" \
      -d '{
        "model": "openai/gpt-4o",
        "messages": [{"role": "user", "content": "Look up my account details"}]
      }'
    ```
  </Tab>

  <Tab title="Config File">
    **Configure:**

    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "my_api",
            "connection_type": "http",
            "connection_string": "https://mcp.example.com/mcp",
            "auth_type": "headers",
            "headers": {
              "Authorization": "Bearer service-token"
            },
            "allowed_extra_headers": ["x-user-token", "x-tenant-id", "x-request-id"],
            "tools_to_execute": ["*"]
          }
        ]
      }
    }
    ```

    **Send headers:** Include the allowed headers in any inference request:

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -H "x-user-token: eyJhbGci..." \
      -H "x-tenant-id: acme-corp" \
      -d '{
        "model": "openai/gpt-4o",
        "messages": [{"role": "user", "content": "Look up my account details"}]
      }'
    ```
  </Tab>
