---
title: "Configuration: PUT /api/proxy-config"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/proxy-config."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-17.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/proxy-config.

## PUT /api/proxy-config

Update proxy configuration

Updates the global proxy configuration.
Setting a new proxy url or turning on skip_tls_verify requires a genuinely
authenticated admin session - it is refused with 403 if dashboard authentication is
disabled or unconfigured, even though other management endpoints remain reachable in
that state. Saving other fields with the stored url, disabling the proxy, or turning
skip_tls_verify off is allowed.
The url follows the same destination rule as a provider base_url: it must be an http
or https URL whose host resolves to a routable address. Private and loopback hosts are
accepted (a self-hosted egress proxy is the normal setup); link-local (for example the
cloud metadata endpoint) and unspecified addresses are refused with 400.

Operation ID: updateProxyConfig. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/proxy-config: request body

Required: yes.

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

### PUT /api/proxy-config: responses

Response 200: Proxy configuration updated successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: Bad request. Schema: BifrostError

Response 403: A new proxy url was supplied or skip_tls_verify was turned on, and dashboard authentication is disabled or unconfigured (the request was not genuinely authenticated)

Response 500: Internal server error. Schema: BifrostError

## GET /api/version

Get version

Returns the current Bifrost version information.
Unauthenticated by design - /api/version is in the auth middleware's system whitelist.

Operation ID: getVersion. Auth: none.

### GET /api/version: responses

Response 200: Successful response

Content type: application/json. Schema: Version
Version information
