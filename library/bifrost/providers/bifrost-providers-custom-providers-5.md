---
title: "Custom Providers: Authentication (OAuth-minted keys) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Providers: Authentication (OAuth-minted keys) (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-providers.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-4.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-6.md
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Providers: Authentication (OAuth-minted keys) (cont. 2).

## Authentication (OAuth-minted keys) (cont. 2)

| Field | Required | Description |
| - | - | - |
| grant_type | ✅ | client_credentials or jwt_bearer. |
| token_url | ✅ | The token endpoint. Must be https (plain http is accepted for loopback hosts only) and must not carry userinfo, a query or a fragment, since the URL is shown in plain text when the key is read back. Supports env. references. |
| client_id | client credentials | Client ID. |
| client_secret | client credentials | Client secret. |
| auth_style | | header (HTTP Basic, default) or body (form fields) for the client credentials. |
| private_key | JWT bearer | RSA or EC private key in PEM form. PKCS#1, SEC 1 and PKCS#8 all work; a PEM pasted with literal \n is repaired. |
| issuer | JWT bearer | The iss claim, usually the client or service account ID. |
| subject | | The sub claim. Defaults to issuer. |
| audience | JWT bearer | The aud claim, usually the token endpoint. For client credentials it is sent as the optional audience form parameter. |
| key_id | | The kid header, when the identity provider selects keys by ID. |
| signing_algorithm | | RS256 (default), RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512. Symmetric algorithms are refused. |
| assertion_lifetime_seconds | | Seconds from issue until the assertion expires (exp = now + value). Default 300, maximum 3600. Bifrost backdates iat and nbf by 30 seconds for clock skew, so the assertion's exp - iat span is this value plus 30; pick a value 30 seconds under any span limit your identity provider enforces. |
| scopes | | Scopes requested, sent space-joined. |
| extra_params | | Extra form parameters sent on every token request. Values are masked when the key is read back, and the column is encrypted at rest only when encryption is enabled (encryption_key or BIFROST_ENCRYPTION_KEY, see [config.json](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json.md)), like every other credential column. This map is not the place for a credential: use client_secret or private_key. |

## Authentication (OAuth-minted keys) (cont. 3)

Token lifetime. Bifrost normally refreshes a token one minute before the expiry the endpoint reported. If the token already has one minute or less left when it is minted, Bifrost refreshes it halfway through its remaining lifetime (a 30-second token is re-minted after about 15 seconds). A token endpoint that returns no expires_in is assumed to live five minutes, so such a token is re-minted roughly every four minutes.

Failures. A rejected mint is cached and retried with a backoff: 2 s doubling to 60 s for a credential or configuration fault (any 4xx other than 429), 0.5 s doubling to 10 s for a rate limit, a 5xx or an unreachable endpoint; a Retry-After from the endpoint extends the window. Separately from the backoff, fallbacks are gated by the kind of failure: a 4xx other than 429 blocks them, since another provider cannot repair a bad credential, while a 429, a 5xx or an unreachable endpoint leaves the configured fallbacks available.
