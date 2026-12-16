---
title: "Session"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#session
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Session."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-session-2.md
---

# Session

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#session · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Session.

Session and authentication endpoints

Operations: 6.

## GET /api/session/is-auth-enabled

Check if authentication is enabled

Returns whether authentication is enabled and if the current token is valid.

Operation ID: isAuthEnabled. Auth: none.

### GET /api/session/is-auth-enabled: responses

Response 200: Successful response

Content type: application/json. Schema: IsAuthEnabledResponse
Auth enabled status response

- is_auth_enabled: boolean. Whether dashboard/admin session authentication is enabled.
- has_valid_token: boolean
- auth_type: string. Dashboard session auth mode.. One of: none, password
- inference_auth_enforced: boolean. Whether enforce_auth_on_inference is on. This is a separate control from is_auth_enabled. It requires a valid inference credential (virtual key, API key, or user token) on every inference route, including the /v1/* routes and the provider SDK integration routes. A locked dashboard (is_auth_enabled: true) does not by itself protect inference. Check this field too.
- setup_required: boolean. OSS only. True while dashboard auth is not active (no admin account, or auth disabled). In that state every non-public /api call needs the operator's setup token in the X-Bifrost-Setup-Token header. Always false on Bifrost Enterprise.
- setup_token_configured: boolean. OSS only. Whether the operator configured a setup token (setup_token in config.json or the BIFROST_SETUP_TOKEN environment variable). When setup_required is true and this is false, every /api call is rejected until a token is configured and Bifrost is restarted.

Response 500: Internal server error. Schema: BifrostError

## POST /api/session/login

Login

Authenticates a user and returns a session token.
Sets a cookie with the session token for subsequent requests.

Operation ID: login. Auth: none.

### POST /api/session/login: request body

Required: yes.

Content type: application/json. Schema: LoginRequest
Login request

- username: string, required
- password: string, required

### POST /api/session/login: responses

Response 200: Login successful

Content type: application/json. Schema: LoginResponse
Login response

- message: string
- token: string. Session token

Response 400: Bad request. Schema: BifrostError

Response 401: Invalid credentials. Schema: BifrostError

Response 403: Authentication is not enabled. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/session/logout

Logout

Logs out the current user and invalidates the session token.

Operation ID: logout. Auth: ManagementBearerAuth or BasicAuth or SessionCookieAuth.

### POST /api/session/logout: responses

Response 200: Logout successful

Content type: application/json. Schema: object
Logout response

- message: string

Response 403: Authentication is not enabled. Schema: BifrostError
