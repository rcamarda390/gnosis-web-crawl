---
title: "OAuth: POST /api/mcp/client/{id}/reregister: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OAuth: POST /api/mcp/client/{id}/reregister: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-oauth.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-4.md
  - by-subject/bifrost-api/general/bifrost-api-oauth-6.md
---

# OAuth

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#oauth · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OAuth: POST /api/mcp/client/{id}/reregister: responses (cont. 1).

## POST /api/mcp/client/{id}/reregister: responses (cont. 1)

- status: string. One of: pending_oauth
- message: string
- oauth_config_id: string. ID of the OAuth config created for this flow
- flow_id: string. ID of the flow row driving this consent. Returned by POST /api/mcp/client/{id}/reauthorize, whose OAuth config has been "authorized" since the client was first verified; pass it as the flow_id query parameter on status polls so they report this flow's own state rather than that stale bootstrap status. Create-time flows do not need it (their config starts "pending").
- authorize_url: string. URL to redirect the user to for authorization
- expires_at: string (date-time). When the OAuth authorization request expires
- mcp_client_id: string. The MCP client ID that initiated this OAuth flow
- complete_url: string. Relative URL to POST once the flow is authorized (/api/mcp/client/{oauth_config_id}/complete-oauth). Note the path parameter is the oauth_config_id, not the MCP client ID.
- status_url: string. Relative URL to poll for the flow status (/api/oauth/config/{oauth_config_id}/status, with ?flow_id= appended for reauthorize flows). Wait for status "authorized" before calling complete_url.
- next_steps: array of string. Human-readable steps to complete the flow (authorize, poll, complete)
- registered_client_id: string. The OAuth client_id the provider issued for the replacement client, which is the one authorize_url runs consent against. Returned only by POST /api/mcp/client/{id}/reregister. This is the provider's OAuth client_id, not the MCP client ID in mcp_client_id.
- previous_client_id: string. The OAuth client_id that registered_client_id replaced. Returned only by POST /api/mcp/client/{id}/reregister. Equal to registered_client_id when the provider answered the registration with the client it already held, in which case nothing was replaced and no token was invalidated.

## POST /api/mcp/client/{id}/reregister: responses (cont. 2)

Response 400: Client is not an OAuth-based auth type (oauth, per_user_oauth), has never completed initial OAuth authorization (use initiate-verification instead), the OAuth config has no registration_url, or the provider refused the registration request (answered it with a 4xx). Nothing is changed in any of these cases. A provider that could not be reached, or that answered with a 5xx, is a 500 instead. Schema: BifrostError

Response 404: MCP client not found. Schema: BifrostError

Response 500: Internal failure. The message tells two cases apart, and they call for opposite responses. Nothing was changed in Bifrost: the stored client_id is what it was and no token was invalidated, whether the OAuth config could not be loaded, the provider's registration endpoint could not be reached or answered with a 5xx, or the replacement client could not be stored. Safe to retry. One of these leaves something behind at the provider: a message starting "failed to persist the newly registered oauth client" means the provider did register a replacement and only storing it locally failed, so the provider now holds a registration Bifrost will never use, and each retry adds one more. Bifrost cannot delete those (it implements no RFC 7592 client management); remove them at the provider if it lists registered clients. Every other message here means nothing was registered anywhere. The replacement was installed, but consent could not be started: registration and rotation are committed before the consent flow is opened, and the registration made at the provider cannot be undone. The new client_id is stored and every token bound to the config is already needs_reauth. The message says so and names both client_ids. Do NOT retry this endpoint, which would register yet another client: call POST /api/mcp/client/{id}/reauthorize, which runs consent against whatever client is stored, now the replacement.. Schema: BifrostError

Response 503: OAuth provider not configured. Schema: BifrostError
