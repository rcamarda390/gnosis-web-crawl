---
title: "MCP: GET /api/mcp/sessions: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/sessions: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-49.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-51.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/sessions: responses (cont. 1).

## GET /api/mcp/sessions: responses (cont. 1)

- sessions: array of MCPSessionRow, required
  - id: string, required. Row primary key — token UUID, header credential UUID, or flow UUID
  - kind: string, required. Row type: - token: completed per-user OAuth credential - header: completed per-user-headers credential - flow: pending submission / consent flow (use auth_kind to disambiguate OAuth vs Headers). One of: token, header, flow
  - auth_kind: string, required. Disambiguates flow rows by which auth surface they belong to. For kind=token this is always oauth; for kind=header always headers.. One of: oauth, headers
  - auth_mode: string, required. Identity dimension this credential is keyed against. One of: user, vk, session
  - user_id: string, nullable. Populated on user-keyed rows; refers to the SCIM user table
  - user: MCPUserSummary. Minimal user view embedded on user-keyed session rows.
    - id: string
    - name: string
  - virtual_key: MCPVirtualKeySummary. Minimal virtual-key view embedded in session rows.
    - id: string
    - name: string
  - mcp_client: MCPClientSummary. Minimal MCP client view embedded in session rows.
    - client_id: string
    - name: string
    - per_user_discovery: boolean. Set on sessions list rows. True when each caller keeps their own discovery on this client; absent when the client keeps one discovery every caller shares.
  - session_id: string, nullable. Populated only on session-keyed rows
  - status: string, required. OAuth tokens use: active | orphaned | needs_reauth. Header credentials use: active | orphaned | needs_update. Flow rows use: pending.. One of: active, orphaned, pending, needs_reauth, needs_update
  - expires_at: string (date-time), nullable. When the OAuth access token expires; nil for header rows
  - created_at: string (date-time), required
  - last_refreshed_at: string (date-time), nullable. OAuth token rows only — last successful refresh
  - updated_at: string (date-time), nullable. Header credential rows only — last submission / edit

## GET /api/mcp/sessions: responses (cont. 2)

  - oauth_config_id: string, nullable. OAuth rows only
  - can_reauth: boolean, required. Mirrors the server-side identity gate on POST /api/mcp/sessions/{id}/reauth. Always true for vk- and session-mode rows. For user-mode rows, true only when the calling user matches the row's bound user — admin DAC scope is enough to see the row, but reauthing mints credentials under whoever clicks the URL, so the server returns 403 to non-bound callers. The UI hides the Re-authenticate / Edit values action when this is false.
  - can_refresh: boolean, required. Whether POST /api/mcp/sessions/{id}/refresh accepts this row for the calling user: an active OAuth token or header credential of a user or vk caller on an MCP client with per_user_discovery on that is not awaiting admin verification; for a user row, only when the calling user is the row's user, and for a vk row, only when the caller may refresh other identities' sessions (MCPGateway:Create). The UI offers Refresh tools only when this is true.
  - owned_by_caller: boolean. Whether the row is bound to the calling user's own identity: a user row of their user ID, a credential or a pending flow. A caller manages their own rows end to end.
  - discovery: object, nullable. What Bifrost discovered with this credential's binding on a client with per_user_discovery on. Token and header rows of user and virtual-key callers only; absent when the binding holds none.
    - discovered_at: string (date-time), required. When the upstream last answered tools/list for this caller
    - tool_count: integer, required
    - prompt_count: integer, required
    - resource_count: integer, required. Resources plus resource templates

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
