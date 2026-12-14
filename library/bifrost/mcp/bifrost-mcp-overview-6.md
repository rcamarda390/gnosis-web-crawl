---
title: "Overview: Health Monitoring"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Health Monitoring."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-5.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-7.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Health Monitoring.

## Health Monitoring

Bifrost automatically monitors the health of connected MCP clients:

How it works:

* What a check does: a ping (when the server supports one) plus a tools/list over the same connection, so one pass covers both liveness and tool-list refresh
* Adaptive cadence: once a client is healthy, checks run on its tool sync interval (10 minutes by default). While a client is unstable they run every 10 seconds, so recovery is detected quickly
* Check timeout: each ping or tools/list attempt is bounded at 5 seconds and retried with backoff inside the check
* Failure threshold: a single failed check marks the client unstable. There is no consecutive-failure counter across checks; the retries inside each check are what absorb an ordinary blip
* Automatic recovery: a failed check reconnects the client in the background, so a session the server expired, a dropped SSE stream, or a stdio server whose process exited is replaced without anyone intervening. For http and sse the replacement is dialled before the old connection is dropped, so calls keep flowing throughout. stdio and in-process clients close first instead, because two subprocesses would double resource use and clash over anything held exclusively, such as a port bind or a lockfile
* Tool calls repair too: a call that fails because the credential was rejected or the session is gone triggers the same reconnect immediately, and usually retries the caller's own request on the healed connection (see [Auth failure recovery](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md))
* unstable does not hide tools: it reflects Bifrost's own checks, never the outcome of real tool calls, and tool calls keep being attempted normally throughout
* needs_reauth is sticky: clients whose OAuth credential permanently died are parked in needs_reauth, health checks won't flip them back, and Reconnect is disabled for them; an admin must [reauthorize](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) instead

## Health Monitoring (cont. 1)

Configuration: the cadence is the only knob. Set it per client with tool_sync_interval on a client_configs[] entry, or globally under the mcp section:

```json theme={null}
{
  "mcp": {
    "tool_sync_interval": "10m"
  }
}
```

Both take a Go duration string ("30s", "10m"). A bare number is read as nanoseconds, so 10 means 10ns rather than 10 minutes, and the global additionally has to be a whole number of minutes. A per-client 0 or unset value inherits the global; an unset global means 10 minutes. See [State reference](by-subject/bifrost/mcp/bifrost-mcp-connections.md) for what each state means and how recovery works per connection mode.

Recovery is automatic, but you can also force a reconnect yourself for any client except one sitting in needs_reauth, which needs [reauthorization](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) rather than another redial:

Gateway API:

```bash theme={null}
POST /api/mcp/client/{id}/reconnect
```

Go SDK:

```go theme={null}
// Reconnect a disconnected MCP client
err := client.ReconnectMCPClient(context.Background(), clientID)
if err != nil {
    // Handle reconnection error
    log.Printf("Failed to reconnect client: %v", err)
}
```
