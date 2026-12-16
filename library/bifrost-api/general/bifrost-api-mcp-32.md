---
title: "MCP: POST /api/mcp/client/{id}/refresh-tools: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client/{id}/refresh-tools: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-31.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-33.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client/{id}/refresh-tools: responses.

## POST /api/mcp/client/{id}/refresh-tools: responses

Response 200: MCP client tools refreshed successfully

Content type: application/json. Schema: object

- status: string
- message: string
- tool_count: integer. Number of tools the client is serving after the refresh

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/mcp/client/{id}/reregister

Reauthorize an MCP client against a newly registered OAuth client

Registers a replacement OAuth client (RFC 7591 Dynamic Client
Registration) at the config's registration_url, writes it over the
stored credentials, and then runs the same consent flow
POST /api/mcp/client/{id}/reauthorize runs, against the new client.

This exists for a provider that no longer recognises the client_id it
issued, which is common with Dynamic Client Registration because the
provider's client registry is often in memory and does not survive a
restart. Once that happens the stored client_id is rejected at the token
endpoint on every refresh and at the authorize endpoint on every
reauthorization, so plain reauthorize cannot recover the connection.

Replacing the client_id marks every credential stored under the OAuth
config needs_reauth and stops using it, since none of them can be
refreshed against a client the provider no longer associates them
with. It does not revoke access tokens the provider already issued
(Bifrost never calls the provider's revocation endpoint), so those can
stay valid at the provider until they expire. For auth_type
"per_user_oauth" that includes every end-user credential, not just the
retained admin one, and each user must authenticate again. Plain
reauthorize leaves end-user credentials untouched; this endpoint does
not.

A per_user_oauth client back in pending_verification because
per_user_discovery was turned off can be reregistered too, for when its
provider no longer recognises the client it kept: completing the flow
verifies it. A client still in its first sign-in (declared in
config.json and not yet verified) gets 400: use initiate-verification
instead.

Complete the returned flow exactly like reauthorize's: open
authorize_url in a browser, poll status_url until "authorized", then
POST complete_url.

Operation ID: reregisterMCPClient. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/client/{id}/reregister: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

## POST /api/mcp/client/{id}/reregister: responses

Response 200: Reauthorization flow initiated against the newly registered client. Carries the same fields as reauthorize, plus registered_client_id and previous_client_id so the caller can confirm which client the consent it is about to run belongs to.

Content type: application/json. Schema: OAuthFlowInitiation
Response when initiating an OAuth flow
