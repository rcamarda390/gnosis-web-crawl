---
title: "Client Configuration: Example"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration: Example."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-4.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration: Example.

## Example

```json theme={null}
{
  "client": {
    "mcp_external_client_url": "env.BIFROST_EXTERNAL_URL"
  }
}
```

Or as a plain URL:

```json theme={null}
{
  "client": {
    "mcp_external_client_url": "https://oauth.yourcompany.com"
  }
}
```

When left empty, the redirect_uri falls back to the request's Host header - correct for development or when no reverse proxy fronts Bifrost.

This setting is also configurable via the UI (MCP Gateway → MCP Settings) and the management API, with no restart required.

## Security & CORS

| Field | Type | Default | Description |
| - | - | - | - |
| allowed_origins | array | ["*"] | CORS allowed origins: exact URIs, wildcard-host patterns such as https://*.example.com, or "*". While dashboard auth is disabled, browser requests to the management API are accepted only from localhost origins, the gateway's own origin, and origins listed here explicitly; while enforce_auth_on_inference is off, the same holds for the MCP gateway, except that its own origin is not exempt. See the note below |
| enforce_auth_on_inference | boolean | false | Require auth (virtual key, API key, or user token) on /v1/* inference routes. Realtime connections (/v1/realtime, /v1/realtime/calls) are refused with 401 at connect time unless they present one of those, or an ephemeral client secret from POST /v1/realtime/client_secrets |
| max_request_body_size_mb | integer | 100 | Maximum allowed request body size in MB. It also caps what a compressed request body (Content-Encoding: gzip, deflate, br or zstd) may decompress to. Within that cap a body may expand to at most 100 times its compressed size, with a 1 MiB floor, and the gateway keeps at most four times this cap of decompressed request bytes in flight at once; a body past the ratio is refused with 413, and a request whose decompressed bytes would push the in-flight total past that budget with 503. Each body counts what it actually inflates to, so concurrent multi-MB gzipped requests are not refused for the cap they could have reached |
| dual_credential_conflict_behavior | string | prefer_idp | Enterprise. What to do when an inference request carries both an IdP token (Authorization: Bearer <jwt>) and a virtual key. prefer_idp uses the IdP token's user and drops the virtual key once the token validates, prefer_vk ignores the IdP token and uses the virtual key, error rejects the request with 400 |

## Security & CORS (cont. 1)

| Field | Type | Default | Description |
| - | - | - | - |
| whitelisted_routes | array of strings | [] | Routes that bypass auth middleware. Matched after any server.base_path prefix is stripped, so list them without the prefix. |
| allowed_headers | array of strings | [] | Additional headers permitted for CORS and WebSocket |
| allow_direct_keys | boolean | false | Allow callers to bypass the registered key pool by sending x-bf-direct-key: true and a raw provider key in Authorization / x-api-key / x-goog-api-key. See [Direct API Key](by-subject/bifrost/providers/bifrost-providers-request-options.md) |
| delete_expired_virtual_keys | boolean | false | Delete expired virtual keys with a daily cleanup job. A key can override this with its own delete_after_expire. See [Virtual key expiry](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) |

```json theme={null}
{
  "client": {
    "allowed_origins": [
      "https://app.yourcompany.com",
      "https://admin.yourcompany.com"
    ],
    "enforce_auth_on_inference": true,
    "max_request_body_size_mb": 50,
    "whitelisted_routes": ["/health", "/metrics"]
  }
}
```
