---
title: "Governance: GET /api/governance/virtual-keys/quota: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/virtual-keys/quota: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-64.md
  - by-subject/bifrost-api/general/bifrost-api-governance-66.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/virtual-keys/quota: responses (cont. 8).

## GET /api/governance/virtual-keys/quota: responses (cont. 8)

      - variant 1: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - bedrock_secret_key: one of: one of: string, object, null
      - variant 1: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - bedrock_session_token: one of: one of: string, object, null
      - variant 1: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - bedrock_region: one of: one of: string, object, null
      - variant 1: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - bedrock_arn: one of: one of: string, object, null
      - variant 1: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).

## GET /api/governance/virtual-keys/quota: responses (cont. 9)

- model_configs: array of object, required. Per-model budget quotas and rate limits configured for this virtual key (model-level limits). Always an array — the endpoint fails closed (500) rather than returning null when the model-config lookup errors.
  - model_name: string, required. The model this usage applies to
  - provider: string. Provider this model config is scoped to; omitted when it applies to all providers
  - budgets: array of Budget or null. Budget quotas for this model
    - (fields of Budget listed above)
  - rate_limit: one of: RateLimit, null
    - variant 1: RateLimit. Rate limit configuration
      - (fields of RateLimit listed above)

Response 401: Missing or invalid virtual key

Content type: application/json. Schema: object

- error: string

Response 403: Virtual key has expired

Content type: application/json. Schema: object

- error: string

Response 500: Internal server error. Schema: BifrostError

## POST /api/governance/virtual-keys/rotate

Rotate multiple virtual keys

Generates a new value for each listed virtual key. When the client vk_rotation_cooldown setting is non-zero, each retired value keeps authenticating until previous_value_expires_at; otherwise it stops working immediately. If the cooldown setting cannot be read, the keys rotate with a zero cooldown, so check each key's previous_value_expires_at. Only the most recently retired value of a key is kept; rotating it again during the cooldown replaces that value. Each rotation also revokes the key's MCP OAuth grants (pending authorization codes and active refresh tokens), so MCP clients that authorized with it must authorize again. In a clustered deployment, peer invalidation is asynchronous: until each peer processes the cluster update and reloads the key, it may still accept the retired value, with no fixed upper bound while a peer is unavailable, so wait for cluster convergence before treating a previous credential as revoked cluster-wide.

Operation ID: bulkRotateVirtualKeys. Auth: ManagementBearerAuth.

## POST /api/governance/virtual-keys/rotate: request body

Required: yes.

Content type: application/json. Schema: object

- ids: array of string, required. IDs of the virtual keys to rotate (duplicates are ignored)
