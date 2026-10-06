---
title: "Header-Based Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Header-Based Authentication."
relates_to: ["bifrost-mcp-auth-headers-2"]
---

# Header-Based Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Header-Based Authentication.

> Configure static HTTP headers (API keys, bearer tokens, custom auth) shared across all requests to an MCP server.

## Overview

`auth_type: "headers"` attaches a fixed set of HTTP headers to every request Bifrost makes to the upstream MCP server. Use it for shared API keys, bearer tokens, or any other static authentication scheme.

The same headers are used regardless of which caller (which VK, which user, which session) is hitting Bifrost — this is **server-level** auth. If you need each end-user to supply their own credentials, use [Per-User Headers](./per-user-headers) instead.

This auth type is only valid for **HTTP** and **SSE** connections.

***

## When to use

* Shared API key the whole team uses
* Internal MCP servers with a single bearer token
* Custom header-based schemes (`X-Tenant-ID`, `X-Region`, etc.)
* Anything where you'd add headers to a `curl` command

If the upstream service speaks OAuth instead, see [OAuth 2.0](./oauth) (admin authenticates once) or [Per-User OAuth](./per-user-oauth) (each user authenticates themselves). For per-user header values, see [Per-User Headers](./per-user-headers).

***

## Configuration

Header values support environment-variable references — use `env.MY_VAR` (or the UI's env-var picker) to keep secrets out of the config file. Values are encrypted at rest when `BIFROST_ENCRYPTION_KEY` is set.

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **MCP Gateway** in the sidebar
    2. Click **New MCP Server**
    3. Pick **HTTP** or **SSE** as the connection type, fill in the **Connection URL**
    4. Set **Auth Type** to **Headers**
    5. Add one row per header in the **Headers** table:
       * **Header name** (e.g., `Authorization`, `X-API-Key`)
       * **Value** — either a literal string or an environment-variable reference
    6. Configure tool execution as needed
    7. Click **Create**

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-auth-headers-form.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=937b815a37b2ddab7c4e181111e99124" alt="MCP client form with Auth Type set to Headers and two static header rows configured" width="3492" height="2366" data-path="media/ui-mcp-auth-headers-form.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -d '{
        "name": "web-search",
        "connection_type": "http",
        "connection_string": "https://mcp.example.com/mcp",
        "auth_type": "headers",
        "headers": {
          "Authorization": "Bearer your-api-key",
          "X-Tenant-ID":   "acme-corp"
        },
        "tools_to_execute": ["*"]
      }'
    ```

    To reference an environment variable instead of a literal, use the `env.` prefix:

    ```json theme={null}
    "Authorization": "env.MCP_API_KEY"
    ```
  </Tab>

## Configuration (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "web-search",
            "connection_type": "http",
            "connection_string": "https://mcp.example.com/mcp",
            "auth_type": "headers",
            "headers": {
              "Authorization": "Bearer your-api-key",
              "X-Tenant-ID":   "acme-corp"
            },
            "tools_to_execute": ["*"]
          }
        ]
      }
    }
    ```

    Use `"env.MY_VAR"` for environment variable references — e.g. `"Authorization": "env.MCP_API_KEY"`.
  </Tab>
</Tabs>

By default this connection is per-call (a fresh connection per tool call, no shared upstream connection to keep alive) — see [Session Stickiness](../connecting-to-servers#session-stickiness-http-only) to make it sticky instead.

***
