---
title: "Session: GET /api/session/me"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#session
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Session: GET /api/session/me."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-session.md
---

# Session

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#session · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Session: GET /api/session/me.

## GET /api/session/me

Describe the caller

Returns who this request acts for and what it may read: whether a known
user is identified, their user ID, whether anything narrows what the
caller may read, and for a restricted caller which slice of the
deployment they may see.

Call it before answering "my" or "our" questions about traffic. For the
caller's own traffic, pass user_id in the user_ids filter of the log
endpoints. An unrestricted caller reads the whole deployment, so a total
with no filter is everyone's. A restricted caller's reads are narrowed by
the server whatever filters are passed.

An admin login, the setup token, or a deployment without dashboard
authentication is unrestricted and identifies no user.

Operation ID: getCaller. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/session/me: responses

Response 200: Successful response

Content type: application/json. Schema: object
Who a request acts for and what it may read

- identified: boolean, required. Whether the request acts for a known user
- user_id: string. The user the request acts for, when identified
- unrestricted: boolean, required. Whether no row-level scope narrows which traffic (logs and usage) the caller reads, so their totals cover the whole deployment. It is not a permission grant: what the caller may access is still decided per route by their role or API key scopes.
- visibility: string. For a restricted caller, which slice of the deployment they may read, when the deployment can say

Response 401: No valid credential. Schema: BifrostError

Response 403: Wrong setup token in X-Bifrost-Setup-Token (OSS, while dashboard auth is not active). Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/session/setup

Start a setup session

OSS only. While dashboard auth is not active (no admin account, or auth disabled),
trades the operator's setup token, sent in the X-Bifrost-Setup-Token header, for an
HttpOnly, SameSite=Strict cookie named bifrost_setup_session. The cookie carries no
part of the token. It authenticates management API calls in place of the header for
12 hours, until dashboard auth is enabled, or until POST /api/session/logout clears it.
Changing the setup token invalidates every issued cookie.

Operation ID: startSetupSession. Auth: none.

### POST /api/session/setup: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| X-Bifrost-Setup-Token | header | yes | string | The setup token configured via setup_token in config.json or BIFROST_SETUP_TOKEN. |

### POST /api/session/setup: responses

Response 200: Setup session started; the cookie is set with Set-Cookie.. Headers: Set-Cookie

Content type: application/json. Schema: object

- expires_at: string (date-time). When the setup session cookie expires.

Response 401: The setup token header is missing.. Schema: BifrostError

Response 403: The setup token is wrong, or no setup token is configured on the server.. Schema: BifrostError

Response 409: The setup lock is not active (dashboard auth is enabled, or this is Bifrost Enterprise).. Schema: BifrostError

## POST /api/session/ws-ticket

Issue WebSocket ticket

Issues a short-lived ticket for authenticating WebSocket connections.
The ticket can be used as a query parameter when upgrading to WebSocket.

Operation ID: issueWSTicket. Auth: ManagementBearerAuth or BasicAuth or SessionCookieAuth.

### POST /api/session/ws-ticket: responses

Response 200: Ticket issued successfully

Content type: application/json. Schema: object

- ticket: string. Short-lived WebSocket authentication ticket

Response 403: Authentication is not enabled. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
