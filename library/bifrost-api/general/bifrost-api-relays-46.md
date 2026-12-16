---
title: "Relays: HEAD /relay/{endpoint}/{path}: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: HEAD /relay/{endpoint}/{path}: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-45.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: HEAD /relay/{endpoint}/{path}: parameters.

## HEAD /relay/{endpoint}/{path}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| endpoint | path | yes | string | Name of a configured relay (^[A-Za-z0-9._-]{1,64}$). |
| path | path | yes | string | Path below the relay's base_url, without the leading / (the route supplies it), matched against the relay's routes[]. It may span several /-separated segments. The query string is forwarded as sent. Must not contain //, backslashes or .. segments. |

## HEAD /relay/{endpoint}/{path}: responses

Response 200: The upstream response headers, forwarded with the upstream's status (any 2xx the upstream returns is passed through)

Response 400: Malformed path (not rooted, //, backslashes or ..), a request header sent under two spellings, or a request body the usage mapping cannot measure. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: The virtual key has no grant for this relay, or a budget or rate limit refused the call. Schema: BifrostError

Response 404: No relay has this name, no route matches the method and path, or the matching route is disabled. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 502: The upstream reply could not be relayed (for example a buffered response that exceeds the size limit). Schema: BifrostError
