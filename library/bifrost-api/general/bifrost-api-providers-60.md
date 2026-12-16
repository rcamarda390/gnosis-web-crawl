---
title: "Providers: GET /api/providers/{provider}/keys/{key_id}: responses (cont. 22)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: GET /api/providers/{provider}/keys/{key_id}: responses (cont. 22)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-59.md
  - by-subject/bifrost-api/general/bifrost-api-providers-61.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: GET /api/providers/{provider}/keys/{key_id}: responses (cont. 22).

## GET /api/providers/{provider}/keys/{key_id}: responses (cont. 22)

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

## GET /api/providers/{provider}/keys/{key_id}: responses (cont. 23)

Response 500: Internal server error. Schema: BifrostError

## PUT /api/providers/{provider}/keys/{key_id}

Update a key for a provider

Updates an existing key. Send the full key object. Redacted values sent back
unchanged are automatically preserved (the server merges them with the stored
raw values).
Setting, changing, or removing any field that chooses the host Bifrost sends this
key's credentials to requires a genuinely authenticated admin session - it is refused
with 403 if dashboard authentication is disabled or unconfigured, even though other
management endpoints remain reachable in that state. Sending the stored values back
unchanged is allowed. ollama_key_config.url, sgl_key_config.url and
vllm_key_config.url also follow the provider base_url destination rule: private and
loopback hosts are accepted, link-local and unspecified addresses are refused with 400.
Key-level and per-alias regions must be vendor region identifiers (lowercase letters,
digits and hyphens, e.g. us-east-1); any other value is refused with 400.
Guarded fields: ollama_key_config.url, sgl_key_config.url, vllm_key_config.url,
azure_key_config.endpoint, databricks_key_config.workspace_url,
bedrock_key_config.endpoints.*, bedrock_mantle_key_config.endpoints.*,
sagemaker_key_config.endpoints.runtime, and
aliases.<name>.endpoint.

Operation ID: updateProviderKey. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/providers/{provider}/keys/{key_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |
| key_id | path | yes | string | Key ID |

## PUT /api/providers/{provider}/keys/{key_id}: request body

Required: yes.

Content type: application/json. Schema: Key
API key configuration
