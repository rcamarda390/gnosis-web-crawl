---
title: "OAuth: PUT /api/oauth2/consent/flows/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: PUT /api/oauth2/consent/flows/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-8.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-10.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: PUT /api/oauth2/consent/flows/{id}.

## PUT /api/oauth2/consent/flows/{id}

Submit OAuth2 consent

Consents to a pending OAuth2 authorization request under the chosen identity and
mints the authorization code. Returns the URL to send the browser to, which carries
the code back to the client's redirect URI.

Operation ID: submitOAuth2ConsentFlow. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/oauth2/consent/flows/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Authorization flow ID |

### PUT /api/oauth2/consent/flows/{id}: request body

Required: yes.

Content type: application/json. Schema: object

- mode: string, required. Identity to bind the grant to. Must be one of the flow's available_modes.. One of: vk, session, user
- value: string. The virtual key value for mode vk; empty for session and user.

### PUT /api/oauth2/consent/flows/{id}: responses

Response 200: Consent recorded

Content type: application/json. Schema: object

- redirect_url: string. Where to send the browser to complete the authorization

Response 400: Bad request. Schema: BifrostError

Response 401: Session mode was chosen without an authenticated consenting user. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 409: The flow has already been completed. Schema: BifrostError

Response 410: The flow has already been completed or has expired. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/oauth2/sessions

List OAuth2 grants

Lists the active OAuth2 grants Bifrost has issued to downstream /mcp clients and
that are visible to the caller, filtered and paginated.

Operation ID: listOAuth2Sessions. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/oauth2/sessions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| q | query | no | string | Case-insensitive substring matched against the client name or ID and the bound identity. |
| bf_mode | query | no | string | Comma-separated identity dimensions to include (user, vk, session). Any other value is rejected with 400. |
| virtual_key_id | query | no | string | Comma-separated virtual key IDs to include. |
| user_id | query | no | string | Comma-separated user IDs to include. |
| limit | query | no | integer | Maximum number of grants to return. Values above 500 are clamped to 500. Default: 50 |
| offset | query | no | integer | Number of grants to skip. Default: 0 |

### GET /api/oauth2/sessions: responses

Response 200: Grants visible to the caller

Content type: application/json. Schema: object

- sessions: array of object
  - id: string
  - client_id: string
  - client_name: string
  - bf_mode: string. Identity dimension the grant is bound to. One of: user, vk, session
  - bf_sub: string. Bound identity
  - bf_sub_display: string. Human-readable identity (the virtual key name for vk mode)
  - scope: string
  - created_at: string (date-time)
  - last_used_at: string (date-time)
- count: integer
- total_count: integer
- limit: integer
- offset: integer
- access_token_ttl: integer. Configured access token lifetime in seconds, for estimating when a grant's current access token expires.

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
