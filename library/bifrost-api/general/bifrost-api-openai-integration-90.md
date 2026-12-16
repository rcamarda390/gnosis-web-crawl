---
title: "OpenAI Integration: GET /openai/v1/realtime"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/realtime."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-89.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-91.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/realtime.

## GET /openai/v1/realtime

WebSocket Realtime (OpenAI alias)

OpenAI-prefixed alias of GET /v1/realtime. WebSocket upgrade endpoint
for OpenAI Realtime; selects the model via the model query parameter
(Azure GA) or deployment (preview).

Operation ID: openaiRealtimeWebSocket. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/realtime: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | query | no | string |  |
| deployment | query | no | string |  |
| Upgrade | header | yes | string | One of: websocket |
| Sec-WebSocket-Protocol | header | no | string |  |

### GET /openai/v1/realtime: responses

Response 101: WebSocket connection established.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized.

## POST /openai/v1/realtime/calls

WebRTC Realtime SDP exchange (OpenAI alias)

OpenAI-prefixed alias of POST /v1/realtime/calls. Performs the WebRTC
SDP exchange for OpenAI Realtime calls. Accepts either multipart form
data with sdp + session parts (GA) or a raw SDP body (legacy).

Operation ID: openaiRealtimeCall. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /openai/v1/realtime/calls: request body

Required: yes.

Content type: multipart/form-data. Schema: object

- sdp: string. WebRTC offer SDP.
- session: string. JSON-encoded session configuration.
Content type: application/sdp. Schema: string
Raw WebRTC offer SDP (legacy form).

### POST /openai/v1/realtime/calls: responses

Response 200: WebRTC answer SDP.

Content type: application/sdp. Schema: string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/realtime/client_secrets

Create realtime client secret (OpenAI alias)

OpenAI-prefixed alias of POST /v1/realtime/client_secrets. Mints an
ephemeral client secret used to authorize a downstream Realtime client.

Operation ID: openaiRealtimeClientSecret. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /openai/v1/realtime/client_secrets: request body

Required: yes.

Content type: application/json. Schema: object
OpenAI client-secret request payload.

### POST /openai/v1/realtime/client_secrets: responses

Response 200: Ephemeral client secret payload.

Content type: application/json. Schema: object

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/realtime/sessions

Create realtime session (OpenAI alias)

OpenAI-prefixed alias of POST /v1/realtime/sessions. Creates a
pre-configured realtime session that can be joined by clients.

Operation ID: openaiRealtimeSession. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /openai/v1/realtime/sessions: request body

Required: yes.

Content type: application/json. Schema: object
OpenAI realtime session configuration.

### POST /openai/v1/realtime/sessions: responses

Response 200: Realtime session payload.

Content type: application/json. Schema: object

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/responses

WebSocket Responses (OpenAI alias)

WebSocket upgrade endpoint for the Responses API. Mirrors the canonical
GET /v1/responses WS endpoint; the OpenAI-prefixed path is selected
when the request includes an Upgrade: websocket header.
Authentication accepts the same headers as the inference HTTP surface
plus the openai-insecure-api-key.<key> subprotocol fallback.

Operation ID: openaiResponsesWebSocket. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/responses: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| Upgrade | header | yes | string | One of: websocket |
| Sec-WebSocket-Protocol | header | no | string | Optional subprotocol; supports openai-insecure-api-key.<key> for SDK-style auth. |

### GET /openai/v1/responses: responses

Response 101: WebSocket connection established.

Response 401: Unauthorized.

Response 429: Maximum concurrent WebSocket connections reached.
