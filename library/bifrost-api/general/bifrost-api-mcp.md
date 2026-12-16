---
title: "MCP"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp-2.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP.

Model Context Protocol endpoints

Operations: 35.

## POST /api/mcp/client

Add MCP client

Adds a new MCP client with the specified configuration.
Note: tool_pricing is not available when creating a new client; tool
pricing can only be set once the tool list is known. For shared-connection
clients tools are fetched after client creation; for per-user auth types
they are discovered during the create/verify flow itself.

Two cases require a genuinely authenticated admin session and are refused
with 403 when dashboard authentication is disabled or unconfigured, even
though other management endpoints stay reachable in that state:
connection_type "stdio" (which runs the supplied command as a gateway
subprocess), and connection_type "http"/"sse" whose connection_string
resolves to a loopback, private-network, link-local, or CGNAT address.
Public http/sse targets are unaffected. auth_type "aws_sigv4" is refused
the same way, since it signs requests with Bifrost's own AWS identity.

For auth_type "token_exchange", verification and tool discovery run
during the create as the signed-in admin: Bifrost exchanges the
identity-provider token on the request or, when it carries none, the
access token from the admin's own Bifrost sign-in. A request with
neither (for example one made with an API key) creates the client in
pending_verification; finish it with
POST /api/mcp/client/{id}/verify-exchange.

For auth_type "oauth" and "per_user_oauth", the name and endpoint slug
are checked before the OAuth flow starts, so a conflict returns 409 at
create rather than when the flow is completed, and endpoint_slug is kept
for the client the completion creates. OAuth discovery against a private
address that mcp_oauth_private_allowlist does not permit returns 400.

auth_type must be one of the MCPAuthType values; any other value returns
400. per_user_oauth and token_exchange need connection_type "http", and
per_user_headers needs "http" or "openapi": each call opens its own
connection, so all three return 400 on "sse" and "stdio". An omitted
auth_type is "headers".

## POST /api/mcp/client (cont. 1)

Operation ID: addMCPClient. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/client: request body

Required: yes.

Content type: application/json. Schema: one of: any and any and any and any and any and any and any and any and object, any and any and any and any and any and any and any and any and object, any and any and any and any and any and any and any and any and object, any and any and any and any and any and any and any and any and object
MCP client configuration for creating a new client (tool_pricing not available at creation). The schema varies based on connection_type: - HTTP/SSE: connection_string is required - STDIO: stdio_config is required - OpenAPI: openapi_config is required (spec or spec_url); connection_string must be omitted - InProcess: server instance must be provided programmatically (Go package only)
