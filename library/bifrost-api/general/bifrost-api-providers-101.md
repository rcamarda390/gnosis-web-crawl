---
title: "Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 11)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 11)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-100.md
  - by-subject/bifrost-api/general/bifrost-api-providers-102.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 11).

## POST /api/providers/{provider}/refresh-models: responses (cont. 11)

    - url: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
  - sgl_key_config: object. SGLang-specific key configuration
    - url: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
  - databricks_key_config: object. Databricks-specific key configuration
    - workspace_url: one of: string, object, required. Databricks workspace URL; a scheme and trailing path are tolerated
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - api_format: string. Which Databricks inference surface to target. One of: auto, model_serving, ai_gateway. Default: "auto"
    - client_id: one of: string, object. OAuth M2M service principal client ID
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - client_secret: one of: string, object. OAuth M2M service principal client secret
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses

## POST /api/providers/{provider}/refresh-models: responses (cont. 12)

    - forward_gateway_tags: boolean. Forward Bifrost governance labels as Databricks-Ai-Gateway-Request-Tags
  - github_copilot_key_config: object. GitHub Copilot-specific key configuration (GitHub App installation credentials)
    - app_id: one of: string, object, required. GitHub App ID or Client ID, used as the App JWT issuer
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - installation_id: one of: string, object, required. Installation to mint tokens for; digits only
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - repository_id: one of: string, object, required. Repository the installation token is scoped to; digits only
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - private_key: one of: string, object, required. GitHub App private key, PKCS#1 or PKCS#8 PEM
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - github_domain: one of: string, object. GitHub Enterprise domain such as acme.ghe.com; empty means github.com
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
  - cloudflare_key_config: object. Cloudflare Workers AI-specific key configuration
    - account_id: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
