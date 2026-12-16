---
title: "MCP: POST /api/mcp/client/{id}/reauthorize: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client/{id}/reauthorize: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-30.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-32.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client/{id}/reauthorize: responses (cont. 1).

## POST /api/mcp/client/{id}/reauthorize: responses (cont. 1)

Response 400: Client is not an OAuth-based auth type (oauth, per_user_oauth), has never completed initial OAuth authorization (use initiate-verification instead), or has per_user_discovery on and so keeps no admin credential. Schema: BifrostError

Response 404: MCP client not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: OAuth provider not configured. Schema: BifrostError

## POST /api/mcp/client/{id}/reconnect

Reconnect MCP client

Reconnects an MCP client that is in an error or unstable state.
Not applicable (400) to any per-call client — a shared client running
per-call (needs_session_stickiness false/omitted) as well as any
per-user auth type — since none of them hold a shared upstream
connection to re-establish. Also not applicable to clients in
pending_verification state — complete the admin verification instead.

Operation ID: reconnectMCPClient. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/mcp/client/{id}/reconnect: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

### POST /api/mcp/client/{id}/reconnect: responses

Response 200: MCP client reconnected successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/mcp/client/{id}/refresh-tools

Refresh MCP client tools

Re-discovers an MCP client's tools from its upstream server immediately,
instead of waiting for the periodic connection checker's next tick (the
client's tool_sync_interval, or the global mcp_tool_sync_interval —
10 minutes by default).

Use it after adding, removing, or re-describing a tool on the upstream
MCP server. Unlike reconnect, this applies to every connection mode,
including per-call clients (any per-user auth type, and any shared http
client with needs_session_stickiness false/omitted), which hold no
persistent connection and so have no other on-demand refresh path. The
exception is a client with per_user_discovery on, which keeps no tool
list of its own: refresh a per_user_oauth or per_user_headers caller's
tools with POST /api/mcp/sessions/{id}/refresh instead. A
token_exchange caller has no session, so their discovery is made again
only after it is deleted.

How the refresh runs depends on the client: a sticky client with a live
connection is re-listed over it; a per-call client goes through an
ephemeral connect-discover-close cycle; a sticky client whose connection
is currently down is reconnected, which re-discovers as part of the dial.

## POST /api/mcp/client/{id}/refresh-tools (cont. 1)

The freshly discovered set is persisted and the hosted /mcp surface is
re-synced automatically, exactly as for every other discovery path.
A refresh also re-reads the server's instructions, which costs one extra
handshake for a sticky http or sse client because tools/list cannot
carry that field. STDIO clients are skipped: Bifrost owns the
subprocess, so its instructions cannot change without a reconnect. This
is the only way to pick up instructions edited upstream without
restarting, since MCP defines no change notification for them.
Rejected with 400 when the client is not in a state where discovery
means anything: disabled (enable it first), needs_reauth (reauthorize
it first), or still pending_verification (complete the one-time admin
verification instead — refreshing a client awaiting that flow would
bypass it), and for a client with per_user_discovery on. 404 if no
client is registered under the given ID.

Operation ID: refreshMCPClientTools. Auth: ManagementBearerAuth.

## POST /api/mcp/client/{id}/refresh-tools: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |
