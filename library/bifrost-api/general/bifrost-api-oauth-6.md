---
title: "OAuth: GET /api/oauth/callback"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: GET /api/oauth/callback."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-5.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-7.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: GET /api/oauth/callback.

## GET /api/oauth/callback

OAuth callback endpoint

Handles the OAuth provider callback after user authorization.
This endpoint processes the authorization code and exchanges it for an access token.
On success, displays an HTML page that closes the authorization window.

Operation ID: handleOAuthCallback. Auth: none.

### GET /api/oauth/callback: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| state | query | yes | string | State parameter for OAuth security (CSRF protection) |
| code | query | no | string | Authorization code from the OAuth provider. Present on success only; code and error are mutually exclusive — one of them is always set. |
| error | query | no | string | Error code if authorization failed. Mutually exclusive with code. |
| error_description | query | no | string | Error description if authorization failed |

### GET /api/oauth/callback: responses

Response 200: OAuth authorization successful. Returns HTML page that closes the authorization window.

Content type: text/html. Schema: string

Response 400: OAuth authorization failed or missing required parameters

Content type: text/html. Schema: string

## DELETE /api/oauth/config/{id}

Revoke OAuth config

Revokes a server-level OAuth configuration and its associated access token.
After revocation, the MCP client will no longer be able to use this OAuth token.
Revocation is not terminal for the client: an admin can restore access by
redoing consent via POST /api/mcp/client/{id}/reauthorize, which runs
against the credentials currently stored on the client's OAuth config.

Operation ID: revokeOAuthConfig. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/oauth/config/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | OAuth config ID |

### DELETE /api/oauth/config/{id}: responses

Response 200: OAuth token revoked successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/oauth/config/{id}/status

Get OAuth config status

Retrieves the current status of an OAuth configuration.
Shows whether the OAuth flow is pending, authorized, or failed,
and includes token expiration and scopes if authorized.

For a reauthorize flow (POST /api/mcp/client/{id}/reauthorize) pass the
returned flow_id: the config's own status has been "authorized" since the
client was first verified and never regresses, so only the flow row can
say whether this particular consent has completed. With flow_id the
status is pending until the provider redirects back, then authorized,
failed, or expired.

Operation ID: getOAuthConfigStatus. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/oauth/config/{id}/status: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | OAuth config ID |
| flow_id | query | no | string | Flow ID from the reauthorize response; resolves the status from that flow row |
