---
title: "MCP: POST /api/mcp/client/{id}/initiate-verification: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client/{id}/initiate-verification: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-28.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-30.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client/{id}/initiate-verification: responses.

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

## GET /api/mcp/client/{id}/openapi-spec

Get the stored OpenAPI spec of an MCP client

Returns the OpenAPI document an openapi connection-type client was
created from, as JSON or YAML text. GET /api/mcp/clients leaves the
document out of openapi_config because it can be large; this endpoint
serves it on demand (the UI's "Replace spec" flow seeds its editor from
it). 404 for clients of other connection types and for openapi clients
configured with a spec_url only, whose document is fetched at connect
time rather than stored.

Operation ID: getMCPClientOpenAPISpec. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/mcp/client/{id}/openapi-spec: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

### GET /api/mcp/client/{id}/openapi-spec: responses

Response 200: The stored document.

Content type: application/json. Schema: string
The OpenAPI document as it was stored (JSON text).
Content type: application/yaml. Schema: string
The OpenAPI document as it was stored (YAML text).

Response 404: No openapi client with this ID, or the client stores no document.

Response 500: Internal server error. Schema: BifrostError
