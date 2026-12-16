---
title: "OAuth: POST /api/mcp/client/{id}/initiate-verification"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: POST /api/mcp/client/{id}/initiate-verification."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-3.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: POST /api/mcp/client/{id}/initiate-verification.

## POST /api/mcp/client/{id}/initiate-verification

Initiate verification for a pending MCP client

Starts the one-time admin OAuth authorization for an MCP client sitting
in pending_verification state (declared via config.json with auth_type
"oauth" or "per_user_oauth"). Runs OAuth metadata discovery (RFC 8414)
and dynamic client registration (RFC 7591) against the client's
connection_string when the declared oauth_config omits those fields,
creates a fresh OAuth flow, and returns the authorization URL.

A per_user_oauth client back in pending_verification because
per_user_discovery was turned off keeps its OAuth registration: the call
opens an admin sign-in on that registration instead, so callers keep
their sign-ins, and the response carries a flow_id that status_url
already includes. POST /api/mcp/client/{id}/reauthorize does the same
for such a client. If its provider no longer recognises that
registration, POST /api/mcp/client/{id}/reregister registers a new
client first; every caller then signs in again.

Complete the flow like a create-time OAuth flow: open authorize_url in a
browser, poll status_url until "authorized", then POST complete_url.
Safe to call again if a previous attempt expired or was abandoned — each
call starts a fresh flow.

Operation ID: initiateMCPClientVerification. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/client/{id}/initiate-verification: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

## POST /api/mcp/client/{id}/initiate-verification: responses

Response 200: OAuth flow initiated

Content type: application/json. Schema: OAuthFlowInitiation
Response when initiating an OAuth flow

- status: string. One of: pending_oauth
- message: string
- oauth_config_id: string. ID of the OAuth config created for this flow
- flow_id: string. ID of the flow row driving this consent. Returned by POST /api/mcp/client/{id}/reauthorize, whose OAuth config has been "authorized" since the client was first verified; pass it as the flow_id query parameter on status polls so they report this flow's own state rather than that stale bootstrap status. Create-time flows do not need it (their config starts "pending").
- authorize_url: string. URL to redirect the user to for authorization
- expires_at: string (date-time). When the OAuth authorization request expires
- mcp_client_id: string. The MCP client ID that initiated this OAuth flow
- complete_url: string. Relative URL to POST once the flow is authorized (/api/mcp/client/{oauth_config_id}/complete-oauth). Note the path parameter is the oauth_config_id, not the MCP client ID.
- status_url: string. Relative URL to poll for the flow status (/api/oauth/config/{oauth_config_id}/status, with ?flow_id= appended for reauthorize flows). Wait for status "authorized" before calling complete_url.
- next_steps: array of string. Human-readable steps to complete the flow (authorize, poll, complete)
- registered_client_id: string. The OAuth client_id the provider issued for the replacement client, which is the one authorize_url runs consent against. Returned only by POST /api/mcp/client/{id}/reregister. This is the provider's OAuth client_id, not the MCP client ID in mcp_client_id.
- previous_client_id: string. The OAuth client_id that registered_client_id replaced. Returned only by POST /api/mcp/client/{id}/reregister. Equal to registered_client_id when the provider answered the registration with the client it already held, in which case nothing was replaced and no token was invalidated.

## POST /api/mcp/client/{id}/initiate-verification: responses (cont. 1)

Response 400: Client is not in pending_verification state, is not an OAuth-based auth type, has no pending bootstrap configuration, or has no connection_string. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
