---
title: "MCP: GET /api/mcp/per-user-headers/flows/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/per-user-headers/flows/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-47.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-49.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/per-user-headers/flows/{id}.

## GET /api/mcp/per-user-headers/flows/{id}

Get per-user-headers submission flow

Returns the pending submission flow row plus the live MCP client's schema
(required header names + optional admin header names). Used by the
/workspace/mcp-sessions/auth?flow=<id>&kind=headers landing page to
render the values form.

Requires management API authentication via Authorization: Bearer <API key>.

Operation ID: getPerUserHeadersFlow. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp/per-user-headers/flows/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Flow row ID |

## GET /api/mcp/per-user-headers/flows/{id}: responses

Response 200: Flow detail

Content type: application/json. Schema: MCPHeadersFlowDetail
Response for GET /api/mcp/per-user-headers/flows/{id}. Carries the schema the end-user needs to fill in plus identity binding info for display.

- id: string, required
- flow_mode: string, required. One of: user, vk, session
- status: string, required. One of: pending, completed, expired
- mcp_client: MCPClientSummary. Minimal MCP client view embedded in session rows.
  - client_id: string
  - name: string
  - per_user_discovery: boolean. Set on sessions list rows. True when each caller keeps their own discovery on this client; absent when the client keeps one discovery every caller shares.
- user_id: string, nullable
- user: MCPUserSummary. Minimal user view embedded on user-keyed session rows.
  - id: string
  - name: string
- virtual_key: MCPVirtualKeySummary. Minimal virtual-key view embedded in session rows.
  - id: string
  - name: string
- session_id: string, nullable
- expires_at: string (date-time), required
- created_at: string (date-time), required
- required_header_keys: array of string, required. Header names the end-user must supply on this submission
- admin_header_keys: array of string. Names (not values) of static admin headers attached to every per-user request. Surfaced so the user understands what context will accompany their values.
- submitted_keys: array of string. Names of header keys already on the caller's existing credential. Populated whenever a credential exists for the binding (both active and needs_update states — orphaned credentials are filtered server-side). Values are never returned. has_active_credential only flips to true when the credential is in active state.
- has_active_credential: boolean, required. True when a credential already exists for the flow's (mode, identity, mcp_client) triple. The submission UI uses this to render an "edit" affordance instead of a fresh form.

## GET /api/mcp/per-user-headers/flows/{id}: responses (cont. 1)

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
