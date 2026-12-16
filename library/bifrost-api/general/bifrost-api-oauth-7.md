---
title: "OAuth: GET /api/oauth/config/{id}/status: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: GET /api/oauth/config/{id}/status: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-6.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-8.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: GET /api/oauth/config/{id}/status: responses.

## GET /api/oauth/config/{id}/status: responses

Response 200: OAuth config status retrieved successfully

Content type: application/json. Schema: OAuthConfigStatus
Status of an OAuth configuration

- id: string. OAuth config ID
- status: string. Current status of the OAuth flow: - pending: User has not yet authorized - authorized: User authorized and token is stored - failed: Authorization failed - expired: The flow's deadline passed before the provider redirected back (only with flow_id). One of: pending, authorized, failed, expired
- created_at: string (date-time). When this OAuth config was created
- flow_id: string. Echo of the flow_id query parameter, when one was given
- flow_status: string. Raw status of the flow row (pending, claiming, failed) when flow_id was given and the row still exists
- token_id: string. ID of the associated OAuth token (only present if status is authorized)
- token_expires_at: string (date-time). When the OAuth access token expires (only present if status is authorized)
- token_scopes: array of string. Scopes granted in the OAuth token (only present if status is authorized)

Response 404: OAuth config not found, or flow_id does not belong to this OAuth config. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/oauth/per-user/flows/{id}

Get per-user OAuth flow detail

Returns the pending OAuth flow row metadata: which MCP client is being
authorized, which identity (user / VK / session) the resulting token
will be bound to, and whether an active token already exists for that
binding (has_active_token).

Requires management API authentication via Authorization: Bearer <API key>.

Operation ID: getPerUserOauthFlow. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/oauth/per-user/flows/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Flow row ID |

## GET /api/oauth/per-user/flows/{id}: responses

Response 200: Flow detail

Content type: application/json. Schema: MCPOauthFlowDetail
Response for GET /api/oauth/per-user/flows/{id}. Mirrors the headers-side MCPHeadersFlowDetail — identity binding for display plus the bits the consent UI needs to decide its copy.

- id: string, required
- flow_mode: string, required. One of: user, vk, session
- status: string, required. One of: pending, authorized, failed, expired
- mcp_client: MCPClientSummary, required. Minimal MCP client view embedded in session rows.
  - client_id: string
  - name: string
  - per_user_discovery: boolean. Set on sessions list rows. True when each caller keeps their own discovery on this client; absent when the client keeps one discovery every caller shares.
- oauth_config_id: string, required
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
- has_active_token: boolean, required. True when an active token already exists for the flow's binding. A pending flow with this set means OAuth was re-initiated unnecessarily; the consent page can render this as "already authenticated" instead of prompting again.

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
