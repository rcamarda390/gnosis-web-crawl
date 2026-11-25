---
title: "Provider Setup: OAuth-minted keys (oauth_key_config)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-3.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config).

## OAuth-minted keys (oauth_key_config)

Leave value empty and set oauth_key_config to have Bifrost request the access token itself, cache it per credential and refresh it before expiry. A non-empty value always wins.

| Field | Type | Description |
| - | - | - |
| grant_type | string | client_credentials or jwt_bearer (required) |
| token_url | string | Token endpoint, https (required; env. reference allowed). Plain http only for loopback hosts; no userinfo, query or fragment |
| client_id, client_secret | string | Client credentials for client_credentials |
| auth_style | string | header (HTTP Basic, default) or body |
| private_key | string | RSA or EC PEM for jwt_bearer |
| issuer, subject, audience, key_id | string | Assertion claims and kid for jwt_bearer; audience is an optional form parameter for client_credentials |
| signing_algorithm | string | RS256 (default), RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512 |
| assertion_lifetime_seconds | integer | Seconds from issue until the assertion expires, default 300, maximum 3600; iat is backdated 30 seconds, so exp - iat is this value plus 30 |
| scopes | array | Scopes requested |
| extra_params | object | Extra form parameters on the token request. Masked on read; encrypted at rest only when encryption_key / BIFROST_ENCRYPTION_KEY is set. Not for credentials |

```json theme={null}
{
  "providers": {
    "acme-llm": {
      "custom_provider_config": { "base_provider_type": "openai" },
      "network_config": { "base_url": "https://llm.acme.example/v1" },
      "keys": [
        {
          "name": "acme-oauth",
          "models": ["*"],
          "weight": 1.0,
          "oauth_key_config": {
            "grant_type": "client_credentials",
            "token_url": "https://idp.acme.example/oauth2/token",
            "client_id": "env.ACME_CLIENT_ID",
            "client_secret": "env.ACME_CLIENT_SECRET",
            "scopes": ["inference"]
          }
        }
      ]
    }
  }
}
```

## OAuth-minted keys (oauth_key_config) (cont. 1)

The full field reference with the JWT bearer example is in [Custom Providers → Authentication](https://docs.getbifrost.ai/providers/custom-providers.md#authentication-oauth-minted-keys).

Per-provider network_config options (applies to all standard providers):

| Field | Type | Description |
| - | - | - |
| default_request_timeout_in_seconds | integer | Per-request timeout. For streaming requests it bounds the connection, request write and wait for response headers; the body is governed by stream_idle_timeout_in_seconds |
| max_retries | integer | Retry attempts on transient errors |
| retry_backoff_initial | integer | Initial backoff in milliseconds |
| retry_backoff_max | integer | Maximum backoff in milliseconds |
| max_conns_per_host | integer | Max TCP connections to the provider endpoint (default: 5000) |
| extra_headers | object | Static headers added to every provider request. Values may be literals or env.VAR_NAME / vault.path references; only the reference is stored. Literal values are masked in API responses and the UI once saved, while references stay visible; on update, a masked value sent back under the same header name keeps the stored value, while a masked value under a new or renamed header, or on provider create, is rejected with 400 |
| stream_idle_timeout_in_seconds | integer | Idle timeout per stream chunk (default: 120) |
| insecure_skip_verify | boolean | Disable TLS verification (last resort only) |
| ca_cert_pem | string | PEM-encoded CA for self-signed or private CA endpoints |

Concurrency and buffering per provider:

| Field | Type | Description |
| - | - | - |
| concurrency_and_buffer_size.concurrency | integer | Max concurrent requests to this provider |
| concurrency_and_buffer_size.buffer_size | integer | Request queue depth |

Prompt-cache breakpoint injection per provider (see [Auto Prompt Caching](https://docs.getbifrost.ai/features/prompt-caching.md)):
