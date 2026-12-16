---
title: "Realtime"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#realtime
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Realtime."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-realtime-2.md
---

# Realtime

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#realtime · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Realtime.

Realtime WebSocket and WebRTC endpoints

Operations: 4.

## GET /v1/realtime

Realtime API WebSocket

Opens a bidirectional WebSocket session to a realtime-capable provider
(e.g. OpenAI Realtime, Azure Realtime preview, Bedrock Nova Sonic). Bifrost proxies
the upstream session and applies governance, observability, and key selection on connect.

The target model is provided via the model query parameter (or deployment
for Azure-style routes). The OpenAI SDK sends the API key over the
openai-insecure-api-key.<key> WebSocket subprotocol; Bifrost extracts it and
treats it the same as a Bearer header.

Inference auth applies — Bearer/Basic/Virtual Key/API Key headers are all
accepted, plus the subprotocol form above.

Operation ID: connectRealtime. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /v1/realtime: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | query | no | string | Provider model identifier in provider/model form (e.g. openai/gpt-4o-realtime-preview). Either model or deployment must be supplied; requests with neither (or both) are rejected with HTTP 400 before the WebSocket upgrade completes. |
| deployment | query | no | string | Azure deployment name (for Azure-style routes). |
| Upgrade | header | yes | string | Must be websocket One of: websocket |
| Sec-WebSocket-Protocol | header | no | string | Optional WebSocket subprotocol. Use openai-insecure-api-key.<key> to authenticate when headers cannot be supplied by the client. |

### GET /v1/realtime: responses

Response 101: Switching Protocols — WebSocket upgrade succeeded

Response 400: Invalid model/provider or unsupported realtime configuration

Response 401: Authentication failed

## POST /v1/realtime/calls

Realtime WebRTC SDP exchange

Negotiates a WebRTC peer connection with the realtime provider on behalf of
the client. Implements the OpenAI GA /realtime/calls contract: the request
body is multipart/form-data with sdp (client SDP offer) and session
(JSON session description containing model).

Bifrost forwards the offer to the upstream provider, returns the upstream
SDP answer to the client, and pipes RTP media between the two peers for the
lifetime of the session.

Inference auth applies (Bearer/Basic/Virtual Key/API Key).

Operation ID: createRealtimeCall. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /v1/realtime/calls: request body

Required: yes.

Content type: multipart/form-data. Schema: object

- sdp: string, required. Client-generated SDP offer
- session: string, required. JSON-encoded session descriptor. session.model is required and must be in provider/model form.
Content type: application/sdp. Schema: string
Legacy raw-SDP format (beta). When using this content type, supply the model via the ?model= query parameter instead of the session JSON. Used by older OpenAI SDKs.

### POST /v1/realtime/calls: responses

Response 200: SDP answer from the upstream realtime provider

Content type: application/sdp. Schema: string

Response 400: Bad request. Schema: BifrostError

Response 401: Authentication failed

Response 502: Upstream provider rejected the SDP exchange
