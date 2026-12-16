---
title: "Configuration: GET /api/feature-flags"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: GET /api/feature-flags."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-16.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-18.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: GET /api/feature-flags.

## GET /api/feature-flags

List feature flags

Returns every feature flag with its effective value and where that value comes
from. Flags are declared in code; a stored override for a flag this build no
longer declares is listed with registered: false and cannot be toggled.

Operation ID: listFeatureFlags. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/feature-flags: responses

Response 200: Successful response

Content type: application/json. Schema: object

- flags: array of object
  - id: string
  - display_name: string
  - description: string
  - default: boolean. The value declared in code
  - enabled: boolean. The effective value
  - source: string. Where the effective value comes from. One of: default, db, remote, file
  - locked: boolean. Pinned by config.json or Helm; cannot be changed through the API
  - registered: boolean. False for a stored override of a flag this build no longer declares
  - enterprise_only: boolean
  - updated_at: integer (int64). When the override was last changed, in Unix nanoseconds

Response 500: Internal server error. Schema: BifrostError

## PUT /api/feature-flags/{id}

Update a feature flag

Turns a feature flag on or off and persists the override so it survives restarts.
A flag pinned by config.json or Helm is locked and refused with 409.

Operation ID: updateFeatureFlag. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/feature-flags/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Feature flag ID |

### PUT /api/feature-flags/{id}: request body

Required: yes.

Content type: application/json. Schema: object

- enabled: boolean, required

### PUT /api/feature-flags/{id}: responses

Response 200: The flag's new status

Content type: application/json. Schema: object
A feature flag and its effective value

- id: string
- display_name: string
- description: string
- default: boolean. The value declared in code
- enabled: boolean. The effective value
- source: string. Where the effective value comes from. One of: default, db, remote, file
- locked: boolean. Pinned by config.json or Helm; cannot be changed through the API
- registered: boolean. False for a stored override of a flag this build no longer declares
- enterprise_only: boolean
- updated_at: integer (int64). When the override was last changed, in Unix nanoseconds

Response 400: Bad request. Schema: BifrostError

Response 403: The flag is enterprise-only. Schema: BifrostError

Response 404: The flag is not registered in this build. Schema: BifrostError

Response 409: The flag is locked by config.json or Helm. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/pricing/force-sync

Force pricing sync

Triggers an immediate pricing sync and resets the pricing sync timer.

Operation ID: forceSyncPricing. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/pricing/force-sync: responses

Response 200: Pricing sync triggered successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/proxy-config

Get proxy configuration

Retrieves the current global proxy configuration.

Operation ID: getProxyConfig. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/proxy-config: responses

Response 200: Successful response

Content type: application/json. Schema: object
Global proxy configuration

- enabled: boolean
- type: string. One of: http, socks5, tcp
- url: string. Proxy URL (http or https). Private and loopback hosts are accepted; link-local and unspecified addresses are rejected.
- username: string
- password: string. Password (redacted as <redacted> in responses)
- no_proxy: string
- timeout: integer
- skip_tls_verify: boolean
- enable_for_scim: boolean
- enable_for_inference: boolean
- enable_for_api: boolean

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
