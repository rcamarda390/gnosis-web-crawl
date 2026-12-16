---
title: "MCP: POST /api/mcp/client: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-19.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-21.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: responses (cont. 1).

## POST /api/mcp/client: responses (cont. 1)

- variant 1: SuccessResponse. Generic success response
  - status: string
  - message: string
- variant 2: OAuthFlowInitiation. Response when initiating an OAuth flow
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

## POST /api/mcp/client: responses (cont. 2)

  - previous_client_id: string. The OAuth client_id that registered_client_id replaced. Returned only by POST /api/mcp/client/{id}/reregister. Equal to registered_client_id when the provider answered the registration with the client it already held, in which case nothing was replaced and no token was invalidated.

Response 400: Bad request. Schema: BifrostError

Response 403: The request was not genuinely authenticated (dashboard authentication is disabled or unconfigured) and connection_type is "stdio", or is "http"/"sse" with a connection_string resolving to a loopback, private-network, link-local, or CGNAT address, or auth_type is "aws_sigv4".

Response 409: Another MCP client already has the name, or an MCP client or Virtual MCP already serves the endpoint slug.. Schema: BifrostError

Response 422: A per-user client failed verification during create, and was not created: per_user_headers sample values were rejected upstream, or for token_exchange the admin credential exchange failed, the admin's Bifrost sign-in has expired (sign in to Bifrost again and retry), or the upstream verification connection failed.. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/mcp/client/{id}

Edit MCP client

Updates an existing MCP client's configuration. All fields are optional
(PATCH semantics); connection_type, auth_type, connection_string,
stdio_config, and oauth_config_id are immutable after creation.
Unlike client creation, tool_pricing can be included to set per-tool execution costs since tools are already fetched.
For OAuth-based clients, providing oauth_config rotates the stored OAuth
configuration in place and flips every bound token to needs_reauth when
a field actually changes (see MCPClientUpdateRequest.oauth_config).
Optionally provide vk_configs to manage which virtual keys have access to this MCP server and with which tools. When provided, this fully replaces all existing VK assignments in a single atomic transaction.
Set disabled: true to shut down the client's connection and workers without removing it. Set disabled: false to reconnect a previously disabled client.

Operation ID: editMCPClient. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/mcp/client/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |
