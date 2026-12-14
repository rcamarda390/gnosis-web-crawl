---
title: "Connecting to MCP Servers: Error Classification"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Error Classification."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-13.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-15.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Error Classification.

## Error Classification

Bifrost intelligently classifies errors as either transient (retryable) or permanent (fail immediately):

Transient Errors (Retried):

* Connection timeouts or refused connections
* Network unreachable errors
* DNS resolution failures
* HTTP 5xx errors (500, 502, 503, 504)
* HTTP 429 (Too Many Requests)
* I/O errors and broken pipes
* Temporary service unavailability

Permanent Errors (Fail Immediately - No Retry):

* Context deadline exceeded or cancelled - Retrying won't help if time limit is reached
* Authentication failures (401, 403)
* Authorization denied
* Configuration errors (invalid auth, invalid config)
* File or command not found (e.g., "command not found: npx")
* Bad request errors (400, 405, 422)
* Command execution permission denied
* Invalid credentials
* A server that supports none of the MCP protocol versions Bifrost speaks
* A server certificate that fails verification (for example, signed by an authority the client does not trust)
* A STDIO environment variable listed in envs that is not set, or an in-process client without a server

A tls_config.ca_cert_pem that does not parse as a PEM certificate is refused when the client is created or edited, before any connection is attempted.

## What Operations Are Retried

Bifrost applies retry logic to these critical operations:

1. Connection Creation - Establishing initial connection to the MCP server (with error classification)
2. Transport Start - Starting the transport layer (STDIO, HTTP, SSE)
3. Client Initialization - Initializing the MCP client protocol
4. Tool Discovery - Retrieving available tools from the server
5. Automatic Reconnection - When health checks detect disconnection

## Reconnection on Health Check Failure

When a client reaches 5 consecutive health check failures:

1. Client state changes to unstable
2. Bifrost automatically attempts reconnection in the background
3. Reconnection uses the same exponential backoff retry logic
4. Once reconnected, health checks resume normal operation and state returns to healthy

This automatic reconnection happens asynchronously and doesn't block other operations.

## Manual Reconnection

You can also trigger manual reconnection at any time:

> [tab] Gateway API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client/{id}/reconnect
> ```
>
> Manual reconnection also uses the retry logic for robustness. Not applicable (400) to any per-call client — a shared client running per-call, or any per-user auth type — each call resolves its own connection/credential per request, with nothing shared to reconnect. Also not applicable to clients in pending_verification, which need the one-time admin verification instead.

> [tab] Go SDK
>
> ```go theme={null}
> // Reconnect with automatic retry logic
> err := client.ReconnectMCPClient("filesystem")
> if err != nil {
>     log.Printf("Reconnection failed after retries: %v", err)
> }
> ```

## Manual Tool Refresh

Reconnecting recycles a *connection*. If what actually changed is the upstream server's tool set — a tool added, removed, or re-described — the connection is fine and there is nothing to reconnect; the tool list is simply stale until the next periodic sync, up to tool_sync_interval (10 minutes by default).

Refresh it on demand instead:
