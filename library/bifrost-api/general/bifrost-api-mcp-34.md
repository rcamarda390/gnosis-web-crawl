---
title: "MCP: POST /api/mcp/client/{id}/verify-exchange"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client/{id}/verify-exchange."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-33.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-35.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client/{id}/verify-exchange.

## POST /api/mcp/client/{id}/verify-exchange

Verify a pending or repair a needs_reauth token_exchange MCP client

Completes admin verification for an MCP client with auth_type
"token_exchange". No request body: the subject of the exchange is
always the signed-in admin's own identity-provider token, either the
one an identity-authenticated bearer request carries or, when the
request carries none, the access token from the admin's own Bifrost
sign-in (an SSO dashboard session), refreshed first when it has
expired or is about to. There is no manual token input. Bifrost
exchanges it exactly like a real caller's
token would be exchanged, opens an upstream connection with the result,
discovers the tool list, persists it, and transitions the client to
connected. The exchanged token (and any refresh token the identity
provider issued alongside it) is retained as the admin discovery
credential the periodic tool syncer uses to refresh the tool list;
end-user tool calls always exchange the caller's own token or Bifrost
sign-in instead.
Synchronous; no browser flow.

Serves two situations: the one-time bootstrap verification for a client
sitting in pending_verification, and a voluntary refresh of an
already-verified client's retained admin discovery credential —
resubmitting always re-runs verification and retains a fresh
credential, whether or not it currently needs repair (mirrors POST
/reauthorize for OAuth-based clients).

A client with per_user_discovery on is verified the same way, but
keeps neither the exchanged token nor the tools it discovers: each
caller's tools are discovered with their own exchanged token. Once it
is verified it has no admin credential to refresh, and a repeat call
gets 400.

Operation ID: verifyMCPClientExchange. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/client/{id}/verify-exchange: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

## POST /api/mcp/client/{id}/verify-exchange: responses

Response 200: Client verified; tools discovered and client connected

Content type: application/json. Schema: object

- status: string. One of: success
- message: string
- tools_count: integer. Number of tools discovered during verification. A client with per_user_discovery on does not keep them.

Response 400: Client is not auth_type "token_exchange", token exchange is unavailable (no identity-provider integration configured), the request has nothing to exchange (no identity-provider token and no sign-in of the admin's own, as with an API key: sign in with your identity provider and retry), the admin's Bifrost sign-in has expired (sign in to Bifrost again and retry), or the client has per_user_discovery on and is already verified. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 422: The identity provider rejected or failed the exchange, or the upstream verification connection failed. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
