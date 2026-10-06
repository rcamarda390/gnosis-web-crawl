---
title: "No Authentication: STDIO example"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/none.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use No Authentication: STDIO example."
relates_to: ["bifrost-mcp-auth-none"]
---

# No Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/none.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use No Authentication: STDIO example.

## STDIO example

STDIO connections must use `auth_type: "none"`:

<Tabs>
  <Tab title="Web UI">
    1. **New MCP Server** → **Connection Type: STDIO**
    2. Fill in **Command**, **Args** (comma-separated), and **Envs** (env-var names to pass through)
    3. Auth Type stays on **None**
    4. Click **Create**
  </Tab>

  <Tab title="API">
    <Note>
      `auth_type: "none"` for a STDIO client is about the upstream connection, not Bifrost's own admin
      API - creating one still requires an authenticated admin session; see the note in
      [Connecting to Servers](/mcp/connecting-to-servers#add-stdio-client).
    </Note>

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer <admin-session-token>" \
      -d '{
        "name": "filesystem",
        "connection_type": "stdio",
        "stdio_config": {
          "command": "npx",
          "args": ["-y", "@anthropic/mcp-filesystem"],
          "envs": ["HOME", "PATH"]
        },
        "auth_type": "none",
        "tools_to_execute": ["*"]
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "filesystem",
            "connection_type": "stdio",
            "stdio_config": {
              "command": "npx",
              "args": ["-y", "@anthropic/mcp-filesystem"],
              "envs": ["HOME", "PATH"]
            },
            "auth_type": "none",
            "tools_to_execute": ["*"]
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

<Warning>
  **Docker users:** STDIO connections won't work if the spawned command (e.g., `npx`, `python`) isn't installed in the container. For STDIO-based MCP servers, build a custom Docker image that includes the dependencies, or host the server separately and connect via HTTP/SSE.
</Warning>

***

## Next Steps

* [Headers](./headers) — when the upstream needs an API key
* [OAuth 2.0](./oauth) — for shared OAuth services
* [Connecting to MCP Servers](../connecting-to-servers) — connection-type details (STDIO, HTTP, SSE)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
