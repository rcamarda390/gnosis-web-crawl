---
title: "MCP: PUT /api/mcp/per-user-headers/flows/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/per-user-headers/flows/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-48.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-50.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/per-user-headers/flows/{id}.

## PUT /api/mcp/per-user-headers/flows/{id}

Submit per-user-headers values

Consumes a pending submission flow row: verifies the caller's values
against the upstream MCP server, upserts the credential keyed by the flow
row's (mode, identity), then deletes the flow row and the bound temp
token. Mirrors the OAuth callback's "complete the flow" semantics.

Values for any key not in the live per_user_header_keys schema are
dropped server-side so a stale UI can't persist deprecated keys.

Operation ID: submitPerUserHeadersFlow. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/mcp/per-user-headers/flows/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Flow row ID |

### PUT /api/mcp/per-user-headers/flows/{id}: request body

Required: yes.

Content type: application/json. Schema: MCPHeadersSubmitRequest
Request body for PUT /api/mcp/per-user-headers/flows/{id}. The flow row identifies the (mode, identity, mcp_client) triple, so the caller carries only the values. Extra keys not in the live per_user_header_keys schema are dropped server-side.

- headers: object, map of string to string, required

### PUT /api/mcp/per-user-headers/flows/{id}: responses

Response 200: Credential persisted

Content type: application/json. Schema: MCPHeadersSubmitResponse

- status: string, required. One of: success
- credential_id: string, required
- updated_at: string (date-time), required
- discovery_error: string. Present when the credential was stored but the MCP client's tools could not be loaded with it. Connecting to the client again retries.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 410: Flow expired

Response 422: Upstream verification failed with the supplied values

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp/sessions

List MCP sessions

Returns every per-user MCP authentication artifact visible to the caller:
OAuth tokens, header credentials, and pending submission / consent flows.

Row visibility is scoped to the caller's identity (Virtual Key, signed-in
user, or asserted session ID). Server-level headers / oauth clients
are not surfaced here; their credentials live on the MCP client config.
Admin discovery credentials (the retained bootstrap credential Bifrost
uses for periodic tool-list refresh on per-user clients) never appear
here either; only user-, vk-, and session-keyed rows are listed.

When both a credential and a pending flow exist for the same
(identity, mcp_client) binding, the credential is returned and the
flow is suppressed to avoid duplicate entries.

Operation ID: listMcpSessions. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp/sessions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| q | query | no | string | Free-text search term. |
| identity | query | no | string | Exact-match identity key (bf_sub). Not trimmed. |
| status | query | no | string | Comma-separated statuses to include (active, orphaned, pending, needs_reauth, needs_update). |
| auth_mode | query | no | string | Comma-separated identity dimensions to include (user, vk, session). |
| mcp_client_id | query | no | string | Comma-separated MCP client IDs to include. |
| virtual_key_id | query | no | string | Comma-separated virtual key IDs to include. |
| user_id | query | no | string | Comma-separated user IDs to include. |
| kind | query | no | string | Comma-separated credential kinds to include: token (OAuth credentials and pending OAuth flows) and/or header (header credentials and pending header submission flows). Omit for both. |
| limit | query | no | integer | Maximum number of rows to return. Values above 500 are clamped to 500. Default: 50 |
| offset | query | no | integer | Number of rows to skip. Default: 0 |

## GET /api/mcp/sessions: responses

Response 200: Sessions visible to the caller

Content type: application/json. Schema: MCPSessionsListResponse
