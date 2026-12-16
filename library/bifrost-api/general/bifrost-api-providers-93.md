---
title: "Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 19)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 19)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-92.md
  - by-subject/bifrost-api/general/bifrost-api-providers-94.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 19).

## POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 19)

      - type: string. Source type of the value. One of: plain_text, env, vault
  - repository_id: one of: string, object, required. Repository the installation token is scoped to; digits only
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - private_key: one of: string, object, required. GitHub App private key, PKCS#1 or PKCS#8 PEM
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - github_domain: one of: string, object. GitHub Enterprise domain such as acme.ghe.com; empty means github.com
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
- cloudflare_key_config: object. Cloudflare Workers AI-specific key configuration

## POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 20)

  - account_id: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
- replicate_key_config: object. Replicate-specific key configuration
  - use_deployments_endpoint: boolean. Whether to use the deployments endpoint instead of the models endpoint
- oauth_key_config: any and any. OAuth-minted bearer for OpenAI-compatible providers (including custom providers on the openai base). Set this and leave value empty; Bifrost mints, caches and refreshes the access token. A non-empty value always wins. Secrets are redacted in responses.
  - grant_type: string, required. client_credentials (RFC 6749 §4.4) or jwt_bearer (RFC 7523, Bifrost signs an assertion with private_key). One of: client_credentials, jwt_bearer
  - token_url: one of: string, object, required. Token endpoint, absolute https URL (plain http is accepted for loopback hosts only). Must not carry userinfo, a query or a fragment; send extra parameters through extra_params
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
