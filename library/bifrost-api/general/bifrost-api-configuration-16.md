---
title: "Configuration: PUT /api/config: request body (cont. 14)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 14)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-15.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-17.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 14).

## PUT /api/config: request body (cont. 14)

  - openapi_url: string. OpenAPI spec /v1/mcp builds its tools from: an http(s) URL, or a path relative to the app directory (for air-gapped installs). Empty reads the default spec, https://getbifrost.ai/openapi-oss.json. Saving a new value rebuilds /v1/mcp from it. If the new spec cannot be loaded, the previous tools stay in service and the new spec is tried again on a later settings save or on restart. A save that also turns off client_config.bifrost_mcp_allow_writes or clears client_config.bifrost_url never leaves the previous, broader tools in service: /v1/mcp either serves within the new settings or answers 503 and retries in the background. Omit the field to keep the stored value.
- auth_config: object and object
  - admin_username: string
  - admin_password: string. Password (redacted as <redacted> in responses)
  - is_enabled: boolean
  - disable_auth_on_inference: boolean. Deprecated and ignored. Use client_config.enforce_auth_on_inference instead.. Deprecated
  - setup_token: string. Available starting in Bifrost 2.0.0-prerelease3. Bootstrap token, required only when this request creates the very first admin account (i.e. no admin account exists yet). Must match the setup token configured by the operator via setup_token in config.json (or the BIFROST_SETUP_TOKEN environment variable); never persisted or returned by GET /api/config. If the operator hasn't configured a setup token, requests that would create the first admin account are rejected until they do. Once an admin account exists it is also accepted, as an alternative to current_password, when auth_config is changed while dashboard authentication is disabled (see current_password).

## PUT /api/config: request body (cont. 15)

  - current_password: string. The currently stored admin password. Required (unless a valid setup_token is supplied) when an admin account exists, dashboard authentication is disabled, and this request re-enables it or changes admin_username / admin_password. Such requests reach the API without any credential check, so one of the two proofs must be presented or the request is refused with 403. Ignored when the request is genuinely authenticated or when no admin account exists yet. Never persisted or returned by GET /api/config.

## PUT /api/config: responses

Response 200: Configuration updated successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: Bad request. Schema: BifrostError

Response 403: auth_config was changed without the required proof: the first admin account needs a valid setup_token, and re-enabling authentication or changing the admin credentials while dashboard authentication is disabled needs current_password or a valid setup_token; or client_config.mcp_oauth_private_allowlist was changed without an authenticated admin session

Response 500: Internal server error. Schema: BifrostError

## POST /api/config/metadata

Update configuration metadata

Merges a JSON object of key/value pairs into the client configuration's metadata
blob. Keys with a null value are removed. Intended for UI and admin preferences
such as onboarding state and dismissed tooltips.

Operation ID: updateConfigMetadata. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/config/metadata: request body

Required: yes.

Content type: application/json. Schema: object
Keys to set; a null value removes the key.

### POST /api/config/metadata: responses

Response 200: Metadata updated successfully

Content type: application/json. Schema: object

- success: boolean

Response 400: Bad request. Schema: BifrostError

Response 409: No client configuration exists yet to attach metadata to. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
