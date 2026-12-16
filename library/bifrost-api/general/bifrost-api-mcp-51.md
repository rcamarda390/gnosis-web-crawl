---
title: "MCP: POST /api/mcp/sessions/connect"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/sessions/connect."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-50.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-52.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/sessions/connect.

## POST /api/mcp/sessions/connect

Connect your own credential to an MCP server

Starts the signed-in user's own sign-in to an MCP server they can reach:
the first one, or a fresh one in place of a pending, expired or rejected
credential. The credential is keyed to the user, so it serves their calls
through their own keys and sign-in.

- per_user_oauth: starts the user's OAuth flow for the server, or
  reuses their pending one, and returns the provider's authorize URL for
  the browser to open directly. With origin, the OAuth callback returns
  the browser to that page, adding
  sign_in=connected|failed, mcp_client_id and, on failure, error.
- per_user_headers: starts a submission flow and returns its ID with
  the header names to send to
  PUT /api/mcp/per-user-headers/flows/{id}.

Needs a signed-in user (403 otherwise). A server the user cannot reach
answers 404, as if it did not exist. Only an enabled server that is not
awaiting admin verification and takes a caller's own credential
(per_user_oauth or per_user_headers) can be connected (409 otherwise).

Operation ID: connectMcpSession. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/sessions/connect: request body

Required: yes.

Content type: application/json. Schema: object
Body of POST /api/mcp/sessions/connect.

- mcp_client_id: string, required. The MCP server to connect to
- origin: string. The dashboard page the sign-in starts from. The OAuth callback returns the browser to that page. Omit it to return to the default page.. One of: home

## POST /api/mcp/sessions/connect: responses

Response 200: Sign-in started

Content type: application/json. Schema: object
Response for POST /api/mcp/sessions/connect.

- kind: string, required. Which sign-in was started. One of: oauth, headers
- flow_id: string, required. ID of the pending flow row
- authorize_url: string. oauth only: the provider's authorize URL for the browser to open
- required_header_keys: array of string. headers only: the header names to submit
- missing_header_keys: array of string. headers only: the required header names the user's stored credential does not hold, for example ones an admin added since they last submitted. Empty when they have no stored credential.

Response 400: Missing mcp_client_id, malformed body, or an unknown origin. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: No signed-in user. Schema: BifrostError

Response 404: The server does not exist or the user cannot reach it. Schema: BifrostError

Response 409: The server is disabled, awaits admin verification, or does not take a caller's own credential; or, for OAuth, another sign-in replaced this one while it was starting (try again). Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: The OAuth or per-user headers provider is not configured. Schema: BifrostError
