---
title: "OAuth: GET /api/oauth/per-user/flows/{id}/start"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: GET /api/oauth/per-user/flows/{id}/start."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-7.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-9.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: GET /api/oauth/per-user/flows/{id}/start.

## GET /api/oauth/per-user/flows/{id}/start

Start the upstream OAuth authorization for a pending flow

Reconstructs the upstream provider's authorize URL for a pending OAuth
flow. The auth-landing page redirects the browser to that URL; the user
completes upstream auth; the upstream provider redirects back to
/api/oauth/callback, which exchanges the code for tokens server-side
and stores them against the flow's identity.

Returns 410 if the flow is no longer pending (expired / completed /
failed). The caller should restart the original action to get a fresh
flow.

Operation ID: startPerUserOauthFlow. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/oauth/per-user/flows/{id}/start: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Flow row ID |

### GET /api/oauth/per-user/flows/{id}/start: responses

Response 200: Authorize URL

Content type: application/json. Schema: object

- authorize_url: string, required. Where to send the browser to complete upstream OAuth

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 410: Flow is no longer pending; restart the original action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: OAuth provider not configured. Schema: BifrostError

## GET /api/oauth2/consent/flows/{id}

Get OAuth2 consent flow detail

Returns a pending OAuth2 authorization request for the consent page: the requesting
client, its redirect URI, the identity modes the caller may consent with, and the
signed-in user when a dashboard session is present. Returns 410 once the flow has
been completed or has expired.

Operation ID: getOAuth2ConsentFlow. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/oauth2/consent/flows/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Authorization flow ID |

### GET /api/oauth2/consent/flows/{id}: responses

Response 200: Flow detail

Content type: application/json. Schema: object

- redirect_uri: string
- client_name: string
- available_modes: array of string
- logged_in_user: object. Present when a valid dashboard session accompanies the request
  - id: string
  - name: string
- expires_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 410: The flow has already been completed or has expired. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
