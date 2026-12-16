---
title: "OAuth"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth-2.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth.

Operations: 13.

## POST /api/mcp/client/{id}/complete-oauth

Complete MCP client OAuth flow

Completes an OAuth flow for an MCP client after the admin has authorized
the request upstream. Call it once the flow's status_url reports
"authorized". It serves every admin-side OAuth completion with one
endpoint:

- Create-time and config.json-bootstrap flows: retrieves the pending MCP
  client configuration and establishes the connection with the
  OAuth-provided credentials (per_user_oauth clients instead verify with
  the admin token, discover tools, and retain the token as the admin
  discovery credential).
- Reauthorize flows (started via POST /api/mcp/client/{id}/reauthorize):
  for shared "oauth" clients, reconnects the client with the fresh
  credential; for per_user_oauth clients, verifies the fresh admin token
  upstream, re-discovers tools, and promotes it to the retained admin
  discovery credential.

Replays are rejected with 409: hitting the endpoint again after the flow
already completed (no pending configuration and no freshly-written
token) returns "OAuth flow has already been completed". A shared
"oauth" reauthorize is also rejected with 409 if its flow never
actually resolved via a real callback — e.g. the upstream authorization
server rejected the request outright before ever redirecting back —
returning "Authorization has not completed yet". This is detected via
the flow's own row rather than the client's overall OAuth status,
which never regresses once a client has been authorized once and so
can't distinguish a stale prior authorization from a fresh one.

Operation ID: completeMCPClientOAuth. Auth: ManagementBearerAuth or BasicAuth.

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
