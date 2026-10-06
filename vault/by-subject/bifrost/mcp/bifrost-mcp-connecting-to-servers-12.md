---
title: "Connecting to MCP Servers: Manual Reconnection"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connecting to MCP Servers: Manual Reconnection."
relates_to: ["bifrost-mcp-connecting-to-servers", "bifrost-mcp-connecting-to-servers-11"]
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connecting to MCP Servers: Manual Reconnection.

## Manual Reconnection

You can also trigger manual reconnection at any time:

<Tabs>
  <Tab title="Gateway API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client/{id}/reconnect
    ```

    Manual reconnection also uses the retry logic for robustness. Not applicable (`400`) to any per-call client — a shared client running per-call, or any per-user auth type — each call resolves its own connection/credential per request, with nothing shared to reconnect. Also not applicable to clients in `pending_verification`, which need the one-time admin verification instead.
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    // Reconnect with automatic retry logic
    err := client.ReconnectMCPClient("filesystem")
    if err != nil {
        log.Printf("Reconnection failed after retries: %v", err)
    }
    ```
  </Tab>
</Tabs>

## Benefits

* **Handles transient failures**: Brief network hiccups won't cause tool unavailability
* **Prevents server overload**: Exponential backoff prevents hammering servers
* **Automatic recovery**: Disconnected clients reconnect automatically
* **Production-ready**: No manual intervention needed for temporary issues
* **Transparent logging**: Detailed retry attempts logged for debugging

***

## Disabling and Re-enabling Clients

You can temporarily disable an MCP client without removing it. When disabled, Bifrost shuts down the client's connection, health monitor, and tool syncer. The client entry is preserved and its tools are invisible to inference requests until it is re-enabled.

<Tabs>
  <Tab title="Web UI">
    Use the **Enabled** toggle in the MCP Server Catalog table to disable or re-enable a client with a single click. The toggle shows a loading spinner while the API call is in flight and automatically reflects the updated state.

    <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/images/placeholder-mcp-disable-toggle.png" alt="MCP client enable/disable toggle in the server catalog table" />
  </Tab>

  <Tab title="Gateway API">
    ```bash theme={null}
    # Disable a client
    curl -X PUT http://localhost:8080/api/mcp/client/{id} \
      -H "Content-Type: application/json" \
      -d '{"disabled": true}'

    # Re-enable a client (reconnects automatically)
    curl -X PUT http://localhost:8080/api/mcp/client/{id} \
      -H "Content-Type: application/json" \
      -d '{"disabled": false}'
    ```
  </Tab>

  <Tab title="config.json">
    The `disabled` field is a runtime API state and **cannot** be set in `config.json`. Clients defined in `config.json` always start enabled. Use the Web UI or Gateway API to disable a client after it has been created.
  </Tab>
</Tabs>

The `disabled` state persists across restarts — a disabled client is loaded into memory on boot but its connection is not established until it is explicitly re-enabled. Config changes (name, tools, headers) sent in the same PUT request as a `disabled` change are applied before the connection is shut down or re-established.

***

## Naming Conventions

MCP client names have specific requirements:

<Warning>
  * Must contain only ASCII characters
  * Cannot contain hyphens (`-`) or spaces
  * Cannot start with a number
  * Must be unique across all clients
</Warning>

**Valid names:** `filesystem`, `web_search`, `myAPI`, `tool123`

**Invalid names:** `my-tools`, `web search`, `123tools`, `datos-api`

***

## Next Steps

<CardGroup cols={2}>
  <Card title="Tool Execution" icon="play" href="./tool-execution">
    Learn how to execute tools from connected MCP servers
  </Card>

  <Card title="Agent Mode" icon="robot" href="./agent-mode">
    Enable autonomous tool execution with auto-approval
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
