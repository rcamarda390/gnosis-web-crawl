---
title: "Providers: GET /api/providers/{provider}/keys: responses (cont. 15)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: GET /api/providers/{provider}/keys: responses (cont. 15)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-36.md
  - by-subject/bifrost-api/general/bifrost-api-providers-38.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: GET /api/providers/{provider}/keys: responses (cont. 15).

## GET /api/providers/{provider}/keys: responses (cont. 15)

  - service_tier: string, nullable. Service tier sent on chat completions and responses requests served by this key, in place of any service_tier the request sets; the request's own tier applies only when neither the key nor the alias sets one. An alias's service_tier overrides the key's. Allowed values by provider: openai auto, default, flex, priority, fast, ultrafast; azure auto, default, flex, priority; anthropic auto, default; vertex and gemini default, flex, priority. Other providers reject it. A value the key's provider does not allow is rejected with 400. Send null on an update to clear it.. One of: auto, default, flex, priority, fast, ultrafast
  - config_hash: string. Hash of config.json version, used for change detection
  - status: string. Status of key (e.g., success, list_models_failed)
  - description: string. Error or status description for the key
- total: integer

Response 400: Bad request. Schema: BifrostError

Response 404: Provider not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/providers/{provider}/keys

Create a key for a provider

Creates a new API key for the specified provider. The key id is auto-generated
if omitted. enabled defaults to true if omitted. value is required and must
not be empty. Keys cannot be created on keyless providers.
Setting any field that chooses the host Bifrost sends this key's credentials to
requires a genuinely authenticated admin session - it is refused with 403 if dashboard
authentication is disabled or unconfigured, even though other management endpoints
remain reachable in that state. ollama_key_config.url, sgl_key_config.url and
vllm_key_config.url also follow the provider base_url destination rule: private and
loopback hosts are accepted, link-local and unspecified addresses are refused with 400.
Key-level and per-alias regions must be vendor region identifiers (lowercase letters,
digits and hyphens, e.g. us-east-1); any other value is refused with 400.
Guarded fields: ollama_key_config.url, sgl_key_config.url, vllm_key_config.url,
azure_key_config.endpoint, databricks_key_config.workspace_url,
bedrock_key_config.endpoints.*, bedrock_mantle_key_config.endpoints.*,
sagemaker_key_config.endpoints.runtime, and
aliases.<name>.endpoint.

Operation ID: createProviderKey. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/providers/{provider}/keys: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |

## POST /api/providers/{provider}/keys: request body

Required: yes.

Content type: application/json. Schema: Key
API key configuration
