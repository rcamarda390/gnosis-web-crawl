---
title: "Realtime: POST /v1/realtime/client_secrets"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#realtime
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Realtime: POST /v1/realtime/client_secrets."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-realtime.md
---

# Realtime

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#realtime · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Realtime: POST /v1/realtime/client_secrets.

## POST /v1/realtime/client_secrets

Mint a realtime ephemeral client secret

Calls the upstream realtime provider's client_secrets endpoint to mint a
short-lived ephemeral token (e.g. for browser-based WebRTC clients).
Bifrost selects a provider key, evaluates governance, and proxies the
response. The returned token is cached and mapped to the originating
virtual key for downstream attribution.

Request body must be JSON. session.model (or top-level model) must use
provider/model form.

Operation ID: createRealtimeClientSecret. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /v1/realtime/client_secrets: request body

Required: yes.

Content type: application/json. Schema: object
Provider-specific realtime client-secret payload (passthrough).

### POST /v1/realtime/client_secrets: responses

Response 200: Upstream client-secret response (provider passthrough)

Content type: application/json. Schema: object
Provider-specific response body

Response 400: Bad request. Schema: BifrostError

Response 401: Authentication failed

Response 500: Internal server error. Schema: BifrostError

## POST /v1/realtime/sessions

Mint a realtime session (legacy alias)

Legacy alias for the realtime client-secret minting endpoint. Behaves
identically to createRealtimeClientSecret but uses the sessions route
shape; provided for compatibility with older OpenAI Realtime client
libraries.

Operation ID: createRealtimeSession. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /v1/realtime/sessions: request body

Required: yes.

Content type: application/json. Schema: object
Provider-specific realtime session payload (passthrough).

### POST /v1/realtime/sessions: responses

Response 200: Upstream session response (provider passthrough)

Content type: application/json. Schema: object
Provider-specific response body

Response 400: Bad request. Schema: BifrostError

Response 401: Authentication failed

Response 500: Internal server error. Schema: BifrostError
