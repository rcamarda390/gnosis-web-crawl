---
title: "MCP: PUT /api/mcp/client/{id}: request body (cont. 13)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body (cont. 13)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-26.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-28.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body (cont. 13).

## PUT /api/mcp/client/{id}: request body (cont. 13)

  - ca_cert_pem: string. PEM-encoded CA certificate to trust for MCP server connections. Use when the MCP server uses a self-signed or private CA certificate. Supports env.VAR_NAME syntax to read the certificate from an environment variable. A value that does not parse as a PEM certificate is refused when the client is created or edited, unless insecure_skip_verify is set.
- vk_configs: array of object. When provided, replaces all virtual key assignments for this MCP client. Each entry specifies a virtual key and the tools it is allowed to call. To remove all VK access, provide an empty array []. Omit this field to leave existing VK assignments unchanged.
  - virtual_key_id: string, required. ID of the virtual key
  - tools_to_execute: array of string, required. Tools this virtual key is allowed to call on this MCP server. ["*"] => all tools allowed ["tool1", "tool2"] => only the specified tools

## PUT /api/mcp/client/{id}: responses

Response 200: MCP client updated successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: Bad request. Schema: BifrostError

Response 403: The request was not genuinely authenticated (dashboard authentication is disabled or unconfigured) and changes how an aws_sigv4 client signs with Bifrost's own AWS identity: it carries aws_sigv4, or, for an existing aws_sigv4 client, changes the TLS settings or the spec, spec_url or base_url of an OpenAPI client, whether or not aws_sigv4 is sent. That needs an admin session.

Response 409: Nothing is applied. Either another MCP client already has the requested name, or the request changes oauth_config on a client whose OAuth verification has not completed.. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/mcp/client/{id}

Remove MCP client

Removes an MCP client from the configuration.

Operation ID: removeMCPClient. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/mcp/client/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

### DELETE /api/mcp/client/{id}: responses

Response 200: MCP client removed successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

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
