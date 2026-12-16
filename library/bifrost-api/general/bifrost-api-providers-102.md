---
title: "Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 13)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 13)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-101.md
  - by-subject/bifrost-api/general/bifrost-api-providers-103.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 13).

## POST /api/providers/{provider}/refresh-models: responses (cont. 13)

      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
  - replicate_key_config: object. Replicate-specific key configuration
    - use_deployments_endpoint: boolean. Whether to use the deployments endpoint instead of the models endpoint
  - oauth_key_config: any and any. OAuth-minted bearer for OpenAI-compatible providers (including custom providers on the openai base). Set this and leave value empty; Bifrost mints, caches and refreshes the access token. A non-empty value always wins. Secrets are redacted in responses.
    - grant_type: string, required. client_credentials (RFC 6749 §4.4) or jwt_bearer (RFC 7523, Bifrost signs an assertion with private_key). One of: client_credentials, jwt_bearer
    - token_url: one of: string, object, required. Token endpoint, absolute https URL (plain http is accepted for loopback hosts only). Must not carry userinfo, a query or a fragment; send extra parameters through extra_params
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - client_id: one of: string, object. client_credentials client ID (redacted in responses)
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - client_secret: one of: string, object. client_credentials client secret (redacted in responses)
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - private_key: one of: string, object. jwt_bearer RSA or EC private key, PEM (redacted in responses)
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret

## POST /api/providers/{provider}/refresh-models: responses (cont. 14)

      - variant 2: object. Resolved form, as returned by GET responses
    - scopes: array of string. Scopes requested, sent space-joined
    - audience: string. jwt_bearer aud claim (required for that grant); client_credentials optional audience form parameter
    - issuer: string. jwt_bearer iss claim (required for that grant)
    - subject: string. jwt_bearer sub claim (defaults to issuer)
    - key_id: string. jwt_bearer kid header
    - signing_algorithm: string. jwt_bearer assertion signing algorithm. One of: RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512. Default: "RS256"
    - auth_style: string. client_credentials credential placement (HTTP Basic header or form body). One of: header, body. Default: "header"
    - extra_params: object, map of string to string. Extra form parameters sent on the token request
    - assertion_lifetime_seconds: integer. jwt_bearer: seconds from issue until the assertion expires (exp = now + value); 0 or omitted uses the default of 300. iat is backdated by 30 seconds for clock skew, so the assertion's exp - iat span is this value plus 30.. Default: 300
  - enabled: boolean. Whether the key is active (defaults to true)
  - use_for_batch_api: boolean. Whether this key can be used for batch API operations
  - use_anthropic_endpoints: boolean. Whether to use Anthropic endpoints for this key
  - use_openai_endpoints: boolean. Whether to use OpenAI-compatible endpoints for this key
