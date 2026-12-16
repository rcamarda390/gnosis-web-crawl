---
title: "Infrastructure"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#infrastructure
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Infrastructure."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-infrastructure-2.md
---

# Infrastructure

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#infrastructure · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Infrastructure.

Operations: 6.

## GET /mcp

MCP protocol SSE stream

Opens a Server-Sent Events stream for the MCP protocol server.
Returns Content-Type: text/event-stream.

Operation ID: mcpServerSSE. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /mcp: responses

Response 200: SSE stream opened

Content type: text/event-stream. Schema: string

## POST /mcp

MCP protocol message

Receives a JSON-RPC 2.0 message for the MCP protocol server.
Returns a JSON-RPC 2.0 response, or null for notifications.

Operation ID: mcpServerMessage. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /mcp: request body

Required: yes.

Content type: application/json. Schema: object
JSON-RPC 2.0 request

- jsonrpc: string. One of: 2.0
- method: string
- params: object
- id: one of: string, integer

### POST /mcp: responses

Response 200: JSON-RPC 2.0 response

Content type: application/json. Schema: object

- jsonrpc: string. One of: 2.0
- result: object
- error: object
  - code: integer
  - message: string
- id: one of: string, integer

## GET /metrics

Prometheus metrics

Returns Prometheus-formatted metrics for monitoring.
Registered behind the management auth middleware chain, so a scraper must present
management credentials (or the route must be added to client_config.whitelisted_routes).

Operation ID: getMetrics. Auth: ManagementBearerAuth or BasicAuth.

### GET /metrics: responses

Response 200: Prometheus metrics

Content type: text/plain. Schema: string

## GET /v1/mcp

Bifrost MCP SSE stream (not offered)

The Bifrost MCP has no server-to-client SSE stream, which Streamable HTTP lets a server
decline. A GET runs the same authentication as POST first: a management credential, or
the setup token in X-Bifrost-Setup-Token while the OSS setup lock is on. Once it is
admitted, it is answered 405 with Allow: POST.

Operation ID: bifrostMCPStream. Auth: ManagementBearerAuth or BasicAuth.

### GET /v1/mcp: responses

Response 401: No management credential, or only a virtual key, refused before the 405. A virtual-key-only request is answered with a message saying to send a management credential alongside it. While the OSS setup lock is on, a request without the X-Bifrost-Setup-Token header is answered with a message asking for it.. Schema: BifrostError

Response 405: The Bifrost MCP serves JSON-RPC over POST only. Headers: Allow. Schema: BifrostError

## POST /v1/mcp

Bifrost MCP message

Receives a JSON-RPC 2.0 message for the Bifrost MCP, which serves this gateway's own
HTTP API as MCP tools: every operation in this spec except the deprecated ones, the
routes that cannot be a request/response tool (session and credential endpoints,
browser OAuth steps, streams and WebSocket upgrades, binary downloads, and the two MCP
servers themselves) and any route this gateway does not serve. Tools are named after
their operationId. With client.bifrost_mcp_allow_writes off, non-GET /api
operations are left out; inference, batch and file routes are served either way.

The server is stateless Streamable HTTP: every message is a POST, there is no session,
and notifications/cancelled is accepted and ignored. A tool call never streams: the
stream argument is dropped, so the route answers once.

It takes the same credentials as the management API: the admin login, or a management
API key. On OSS, while dashboard auth is not active (no admin account, or auth disabled),
it takes the setup token instead, in the X-Bifrost-Setup-Token header only: sent as
Authorization: Bearer it is refused with 401, and once dashboard auth is enabled the
setup token is no longer accepted. A virtual key alone is refused with 401; to use one
with inference tools, send it in x-bf-vk alongside a management credential. Each tool
call is authorized again by the route it reaches, with the caller's credential.

Operation ID: bifrostMCPMessage. Auth: ManagementBearerAuth or BasicAuth.

## POST /v1/mcp: request body

Required: yes.

Content type: application/json. Schema: object
JSON-RPC 2.0 request or notification

- jsonrpc: string. One of: 2.0
- method: string. MCP method, such as initialize, tools/list or tools/call
- params: object
- id: one of: string, integer
