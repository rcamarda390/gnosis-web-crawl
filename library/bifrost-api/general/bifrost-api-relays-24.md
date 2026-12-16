---
title: "Relays: POST /api/relays: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: POST /api/relays: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-23.md
  - by-subject/bifrost-api/general/bifrost-api-relays-25.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: POST /api/relays: responses (cont. 4).

## POST /api/relays: responses (cont. 4)

- body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.
- url: string, required. The path callers send requests to, /relay/{name}.
- match_order: array of integer. Indices into routes in the order the gateway tries them, most specific first. Read-only; the stored order only breaks ties.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 409: A relay with this name already exists. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/relays/openapi-spec

Fetch an OpenAPI document for route import

Fetches an OpenAPI or Swagger document (JSON or YAML) from spec_url and returns its text unparsed, with the URL it was
read from after redirects, so the route import can read a document the browser cannot fetch itself. The fetch uses the
same timeout, size cap and private-network guard as the MCP OpenAPI preview: an unauthenticated caller may not reach
loopback or private addresses. Nothing is stored.

Operation ID: fetchRelayOpenAPISpec. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/relays/openapi-spec: request body

Required: yes.

Content type: application/json. Schema: object

- spec_url: string, required. Absolute http(s) URL of the document.

Example:

```json
{
  "spec_url": "https://exa.ai/docs/exa-spec.json"
}
```

### POST /api/relays/openapi-spec: responses

Response 200: The fetched document

Content type: application/json. Schema: object

- spec: string. The document text as served.
- spec_url: string. The URL the document was read from, after redirects.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Not permitted, or spec_url points at a private address for an unauthenticated caller. Schema: BifrostError

Response 413: The document is larger than the size cap. Schema: BifrostError

## POST /api/relays/usage-preview

Preview relay usage

Runs one hypothetical call through the same route matching and usage mapping the relay applies, so a
mapping can be checked against a sample before it is saved. Nothing is sent to the upstream. Pass
config to preview an unsaved relay, or name to preview a saved one (the config store must be
enabled for name). The configuration is validated first; a validation failure is reported as 400.

Operation ID: previewRelayUsage. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/relays/usage-preview: request body

Required: yes.

Content type: application/json. Schema: RelayUsagePreviewRequest
Exactly one of config (an unsaved relay) or name (a saved one) selects the configuration to preview.
