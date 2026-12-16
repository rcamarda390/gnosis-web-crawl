---
title: "Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 21)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 21)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-93.md
  - by-subject/bifrost-api/general/bifrost-api-providers-95.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 21).

## POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 21)

      - type: string. Source type of the value. One of: plain_text, env, vault
  - client_id: one of: string, object. client_credentials client ID (redacted in responses)
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - client_secret: one of: string, object. client_credentials client secret (redacted in responses)
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - private_key: one of: string, object. jwt_bearer RSA or EC private key, PEM (redacted in responses)
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - scopes: array of string. Scopes requested, sent space-joined
  - audience: string. jwt_bearer aud claim (required for that grant); client_credentials optional audience form parameter
  - issuer: string. jwt_bearer iss claim (required for that grant)
  - subject: string. jwt_bearer sub claim (defaults to issuer)
  - key_id: string. jwt_bearer kid header

## POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 22)

  - signing_algorithm: string. jwt_bearer assertion signing algorithm. One of: RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512. Default: "RS256"
  - auth_style: string. client_credentials credential placement (HTTP Basic header or form body). One of: header, body. Default: "header"
  - extra_params: object, map of string to string. Extra form parameters sent on the token request
  - assertion_lifetime_seconds: integer. jwt_bearer: seconds from issue until the assertion expires (exp = now + value); 0 or omitted uses the default of 300. iat is backdated by 30 seconds for clock skew, so the assertion's exp - iat span is this value plus 30.. Default: 300
- enabled: boolean. Whether the key is active (defaults to true)
- use_for_batch_api: boolean. Whether this key can be used for batch API operations
- use_anthropic_endpoints: boolean. Whether to use Anthropic endpoints for this key
- use_openai_endpoints: boolean. Whether to use OpenAI-compatible endpoints for this key
- service_tier: string, nullable. Service tier sent on chat completions and responses requests served by this key, in place of any service_tier the request sets; the request's own tier applies only when neither the key nor the alias sets one. An alias's service_tier overrides the key's. Allowed values by provider: openai auto, default, flex, priority, fast, ultrafast; azure auto, default, flex, priority; anthropic auto, default; vertex and gemini default, flex, priority. Other providers reject it. A value the key's provider does not allow is rejected with 400. Send null on an update to clear it.. One of: auto, default, flex, priority, fast, ultrafast
- config_hash: string. Hash of config.json version, used for change detection
- status: string. Status of key (e.g., success, list_models_failed)
- description: string. Error or status description for the key

Response 400: Bad request. Schema: BifrostError

Response 404: Provider or key not found. Schema: BifrostError
