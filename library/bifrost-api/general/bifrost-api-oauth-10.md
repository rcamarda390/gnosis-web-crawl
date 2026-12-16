---
title: "OAuth: DELETE /api/oauth2/sessions/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: DELETE /api/oauth2/sessions/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-9.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: DELETE /api/oauth2/sessions/{id}.

## DELETE /api/oauth2/sessions/{id}

Revoke an OAuth2 grant

Revokes a downstream OAuth2 grant the caller can see. Revocation is local: the
grant's tokens stop working on the next request or refresh.

Operation ID: revokeOAuth2Session. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/oauth2/sessions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Grant ID |

### DELETE /api/oauth2/sessions/{id}: responses

Response 204: Grant revoked

Response 400: Bad request. Schema: BifrostError

Response 404: Grant not found, not visible to the caller, or already revoked. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
