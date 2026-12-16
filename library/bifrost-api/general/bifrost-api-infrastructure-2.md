---
title: "Infrastructure: POST /v1/mcp: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#infrastructure
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Infrastructure: POST /v1/mcp: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-infrastructure.md
---

# Infrastructure

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#infrastructure · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Infrastructure: POST /v1/mcp: responses.

## POST /v1/mcp: responses

Response 200: JSON-RPC 2.0 response

Content type: application/json. Schema: object

- jsonrpc: string. One of: 2.0
- result: object
- error: object
  - code: integer
  - message: string
- id: one of: string, integer, null. The request's id; null on a parse error, when the id could not be read

Response 202: Notification accepted; no response body

Response 401: No management credential, or only a virtual key. A virtual-key-only request is answered with a message saying to send a management credential alongside it. While the OSS setup lock is on, a request without the X-Bifrost-Setup-Token header is answered with a message asking for it.. Schema: BifrostError

Response 503: The Bifrost MCP is not loaded: client.bifrost_url is unset ("the Bifrost MCP needs bifrost_url set"), or the spec named by framework.pricing.openapi_url could not be loaded yet ("the Bifrost MCP spec is unavailable"; retried in the background).. Schema: BifrostError

## GET /ws

WebSocket connection

Upgrades to a WebSocket connection for real-time updates.
Server pushes log events, MCP log events, and store update notifications.
Heartbeat pings are sent every 30 seconds.

Every message is an envelope with a type discriminator. Two carry
governance-project state:

- store_update names the resources that changed, so a client holding a
  cached list can refetch it. A project create, edit, delete or member
  change sends {"type": "store_update", "tags": ["Projects"]}.
- redivision_progress reports an equal-split project recalculating
  every member's share of every cap. Its operation_id matches the
  redivision_job_id returned by the project and member routes, and by
  a user deletion, so a client can follow the job it started.

The message shapes are documented as StoreUpdateMessage and
RedivisionProgressMessage; they arrive over the socket rather than as
an HTTP response body.

Operation ID: websocketConnect. Auth: ManagementBearerAuth or BasicAuth or SessionCookieAuth.

## GET /ws: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| ticket | query | no | string | Single-use WebSocket ticket from POST /api/session/ws-ticket. Use this when an Authorization header cannot be set (browser WebSocket clients). |

## GET /ws: responses

Response 101: WebSocket upgrade successful

Content type: application/json. Schema: one of: object, object
One of the server-pushed message envelopes. Listed here because the spec has nowhere else to describe a socket payload.

- variant 1: object. Names the resources that changed, so a client holding a cached list knows to refetch it. Project creates, edits, deletes and member changes all send tags: ["Projects"].
  - type: string. Value: "store_update"
  - tags: array of string. Resource names, matching the dashboard's cache tags, for example Projects, VirtualKeys, Providers, MCPClients.
- variant 2: object. Envelope carrying a redivision progress update.
  - type: string. Value: "redivision_progress"
  - data: object. Progress of one equal-split project recalculating every member's share of every cap it holds.
    - operation_id: string. The job this reports on, matching the redivision_job_id returned by the project and member routes, or one of the redivision_job_ids returned by a user deletion.
    - project_id: string
    - phase: string. One of: redividing, completed, error
    - total: integer. Members in the roster when the job started.
    - processed: integer
    - succeeded: integer
    - failed: integer
    - message: string. A closing summary on completed, or the failure text on error. A project deleted between queueing and running completes without work.
