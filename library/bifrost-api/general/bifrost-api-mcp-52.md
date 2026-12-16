---
title: "MCP: DELETE /api/mcp/sessions/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: DELETE /api/mcp/sessions/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-51.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-53.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: DELETE /api/mcp/sessions/{id}.

## DELETE /api/mcp/sessions/{id}

Revoke an MCP session

Revokes a session by primary key. Accepts these row kinds:
- OAuth token rows → hard-deletes the token plus any pending OAuth flow
  for the same binding, so a callback that has not yet claimed that flow
  cannot undo the revoke
- Header credential rows → hard-deletes the credential plus any pending
  header submission flow for the same binding
- Pending per-user-headers flow rows → hard-deletes just the flow
- Pending per-user OAuth flow rows → hard-deletes just the flow, so a
  callback that has not yet claimed it can no longer mint a token. A
  callback already completing at that moment can still save its token,
  which then appears as a session that can be revoked

Revoking a user or virtual-key credential on an MCP client with
per_user_discovery on also deletes the caller's discovery made with
it, so their next request offers the client's <name>-connect tool.

Bifrost does not call the upstream provider's revoke endpoint —
revocation is local. Per-user-headers credentials never call upstream.

Operation ID: revokeMcpSession. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/mcp/sessions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Session / credential / flow row ID |

### DELETE /api/mcp/sessions/{id}: responses

Response 204: Revoked

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: The row is someone else's and the caller may not revoke others' sessions

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/mcp/sessions/{id}/reauth

Re-authenticate or edit an MCP session

Mints a fresh authentication flow against the same MCP client and identity
as the existing row. Two branches based on row type:

- OAuth token (any non-orphaned row, typically needs_reauth —
  but active is also accepted) — opens a fresh upstream OAuth consent
  flow. Caller is expected to follow authorize_url to the provider;
  on callback the credential is replaced in place.
- Header credential (active or needs_update) — opens a fresh
  per-user-headers submission flow. Caller follows the same URL field
  to the Bifrost submission form; on submit the credential is replaced
  in place. kind: "headers" is set on the response.

Refused with 403 if the row is orphaned — a fresh credential wouldn't
help; the issue is the identity has lost access to the MCP, which the
admin must fix.

Operation ID: reauthMcpSession. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/sessions/{id}/reauth: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Session row ID (OAuth token or header credential) |

## POST /api/mcp/sessions/{id}/reauth: responses

Response 200: Fresh flow opened

Content type: application/json. Schema: MCPSessionReauthResponse
Response for POST /api/mcp/sessions/{id}/reauth. Returns the URL the caller must visit to complete the fresh authentication / resubmission.

- authorize_url: string, required. Where the caller must go. For OAuth rows this is the upstream provider's authorize page (via a Bifrost intermediate). For header credential rows it's the Bifrost submission form for the new flow.
- submit_url: string. Set only on header re-auth and identical to authorize_url. Kept for callers that want to be explicit about the underlying surface.
- session_id: string, required. ID of the freshly-minted flow row
- kind: string. Set only on header re-auth. One of: oauth, headers

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Row is orphaned — re-auth would not restore access

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
