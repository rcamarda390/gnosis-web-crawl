---
title: "MCP: POST /api/mcp/client/{id}/complete-oauth: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client/{id}/complete-oauth: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-27.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-29.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client/{id}/complete-oauth: parameters.

## POST /api/mcp/client/{id}/complete-oauth: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The oauth_config_id of the flow being completed (as returned in the initiation response's oauth_config_id / complete_url), not the MCP client ID. |

## POST /api/mcp/client/{id}/complete-oauth: responses

Response 200: MCP client connected (or re-authorized) successfully with OAuth

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: OAuth flow not authorized yet, or the OAuth config does not belong to an OAuth-based MCP client. Schema: BifrostError

Response 404: OAuth config not found, or no MCP client is linked to this OAuth flow. Schema: BifrostError

Response 409: Either "OAuth flow has already been completed for this MCP client" (replay), or "Authorization has not completed yet: the browser flow may still be open, or the upstream provider rejected it before redirecting back" (a shared "oauth" reauthorize whose flow never actually resolved via a callback).. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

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
