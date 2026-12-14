---
title: "Connecting to MCP Servers: Manual Tool Refresh (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Manual Tool Refresh (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-14.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-16.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Manual Tool Refresh (cont. 1).

## Manual Tool Refresh (cont. 1)

> [tab] Gateway API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client/{id}/refresh-tools
> ```
>
> ```json theme={null}
> {
>   "status": "success",
>   "message": "MCP client tools refreshed successfully",
>   "tool_count": 12
> }
> ```
>
> Unlike reconnect, this applies to every client type. A sticky client is re-listed over its live connection. A per-call server-level client re-resolves its own configured credential and runs a one-shot connect, tools/list, disconnect cycle; a per-user client (per_user_oauth, per_user_headers, token_exchange) runs the same cycle using its retained admin discovery credential. For the per-call and per-user clients alike it is the only on-demand refresh path.
>
> The freshly discovered set is persisted and the hosted /mcp surface is re-synced automatically, exactly as for a periodic sync. Rediscovering an unchanged tool set writes nothing.
>
> A refresh also re-reads the server's instructions (see [Server Instructions](by-subject/bifrost/mcp/bifrost-mcp-overview.md)). tools/list cannot carry that field, so for a sticky HTTP or SSE client this costs one extra handshake. It is the only way to pick up instructions an operator edited upstream without restarting the server: MCP has no change notification for them, and a healthy sticky client never re-handshakes on its own. STDIO clients are skipped — Bifrost owns the subprocess, so its instructions cannot change without a reconnect.
>
> > [!NOTE]
> >
> > Returns 400 when the client is in a state where discovery is meaningless: disabled (enable it first), needs_reauth (reauthorize it first), or pending_verification (complete the one-time admin verification instead — refreshing a client awaiting that flow would bypass it). Returns 404 if no client is registered under that ID.

> [tab] Web UI
>
> Open the actions menu (⋯) on any row under MCP Servers and choose Refresh tools. The toast reports how many tools the client is serving afterwards.

## Manual Tool Refresh (cont. 2)

> [tab] Go SDK
>
> ```go theme={null}
> // Re-discover this client's tools now, rather than at the next periodic sync
> count, err := client.RefreshMCPClientTools(ctx, "filesystem")
> if err != nil {
>     log.Printf("Tool refresh failed: %v", err)
> } else {
>     log.Printf("filesystem is now serving %d tools", count)
> }
> ```

## Benefits

* Handles transient failures: Brief network hiccups won't cause tool unavailability
* Prevents server overload: Exponential backoff prevents hammering servers
* Automatic recovery: Disconnected clients reconnect automatically
* Production-ready: No manual intervention needed for temporary issues
* Transparent logging: Detailed retry attempts logged for debugging
