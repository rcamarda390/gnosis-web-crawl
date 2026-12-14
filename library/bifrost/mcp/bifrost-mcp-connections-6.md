---
title: "Connections, States & Lifecycles: Recovery endpoints by combination"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connections.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connections, States & Lifecycles: Recovery endpoints by combination."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connections.md
  - by-subject/bifrost/mcp/bifrost-mcp-connections-5.md
---

# Connections, States & Lifecycles

> Source: https://docs.getbifrost.ai/mcp/connections.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connections, States & Lifecycles: Recovery endpoints by combination.

## Recovery endpoints by combination

| Endpoint | Sticky server-level | Per-call server-level | Per-user |
| - | - | - | - |
| POST /api/mcp/client/{id}/reconnect | ✅ Re-dials the persistent connection | ❌ 400 — nothing to reconnect | ❌ 400 — nothing to reconnect |
| POST /api/mcp/client/{id}/refresh-tools | ✅ Re-lists over the live connection | ✅ Ephemeral connect, tools/list, disconnect | ✅ Same, via the retained admin discovery credential |
| POST /api/mcp/client/{id}/reauthorize | ✅ Re-establishes a dead oauth credential | ✅ Same, for oauth | ✅ Re-establishes the *admin discovery* credential for per_user_oauth only |
| POST /api/mcp/client/{id}/verify-headers | — (headers has no expiring credential) | — | ✅ per_user_headers bootstrap + repair |
| POST /api/mcp/client/{id}/verify-exchange | — | — | ✅ token_exchange bootstrap + repair |
| POST /api/mcp/client/{id}/initiate-verification | ✅ oauth clients still in pending_verification (config.json bootstrap) | ✅ Same | ✅ per_user_oauth bootstrap (first step of the two-step OAuth dance) |
| POST /api/mcp/client/{oauth_config_id}/complete-oauth | ✅ Completes the bootstrap or reauthorize OAuth dance | ✅ Same | ✅ Completes per_user_oauth bootstrap or admin-credential repair |
| PUT /api/mcp/client/{id} (disable/enable, non-credential edits) | ✅ | ✅ | ✅ |

The per-user column assumes the client keeps an admin discovery credential. With [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on it keeps none, so once it is verified, refresh-tools, reauthorize and the repair runs of verify-headers and verify-exchange return 400. Its first verification works as in the table, and so does POST /api/mcp/client/{id}/reregister for per_user_oauth.

## Recovery endpoints by combination (cont. 1)

A reconnect/reauthorize/close call that doesn't apply to a client's current connection mode returns a consistent error (client uses per-call connections; there is no persistent connection to reconnect/close) rather than one that implies something is specifically wrong with per-user auth — the same message applies to any per-call client, shared or per-user.

refresh-tools is the exception to that table's shape: it applies to every combination of connection mode and auth type. Where the others recover a *connection* or a *credential* — and so only mean something for the modes that hold one — it re-discovers the *tool list*, which every client has regardless of how it connects. Reach for it when an upstream server's tools changed and you don't want to wait out the [tool sync interval](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) (10 minutes by default). It returns 400 when the client is in a state where discovery is meaningless: disabled, needs_reauth, or pending_verification. It also returns 400 for a client with [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on, which keeps no tool list of its own: refresh a Per-User OAuth or Per-User Headers caller's tools from their [session](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) instead. A Token Exchange caller has no session, so their discovery is made again only after it is [deleted](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md).

## Next Steps

* [Session Stickiness](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) — how to set needs_session_stickiness
* [MCP Authentication](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) — which auth type to pick
* [MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-overview.md) — reconnection behavior, dynamic tool discovery, health monitoring
