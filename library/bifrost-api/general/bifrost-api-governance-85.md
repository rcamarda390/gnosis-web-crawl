---
title: "Governance: POST /api/governance/virtual-keys/{vk_id}/rotate"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-84.md
  - by-subject/bifrost-api/general/bifrost-api-governance-86.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate.

## POST /api/governance/virtual-keys/{vk_id}/rotate

Rotate virtual key

Generates a new credential value for the virtual key while leaving its configuration,
assignments, budgets, and rate limits unchanged.

When the client vk_rotation_cooldown setting is non-zero, the previous value keeps
authenticating until previous_value_expires_at. Otherwise, on the node handling the
request, the previous value is invalidated before a successful response is returned.
If the cooldown setting cannot be read, rotation proceeds with a zero cooldown, so check
previous_value_expires_at in the response before relying on a grace period. Only the
most recently retired value is kept: rotating again during the cooldown replaces it, and
the older value stops authenticating immediately.

Rotation also revokes the key's MCP OAuth grants (pending authorization codes and active
refresh tokens) in the same transaction, regardless of the cooldown. MCP clients that
authorized with this virtual key must authorize again.

In a clustered deployment, peer invalidation is asynchronous. Until each peer processes the
cluster update and reloads the virtual key, that peer may continue to accept the previous
value. There is no fixed upper bound when a peer is unavailable, so wait for cluster
convergence before treating the previous credential as revoked cluster-wide.

The new credential is returned in virtual_key.value. Store it securely and update clients
that use the previous value.

Operation ID: rotateVirtualKey. Auth: ManagementBearerAuth.

## POST /api/governance/virtual-keys/{vk_id}/rotate: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| vk_id | path | yes | string | Virtual key ID |

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses

Response 200: Virtual key rotated successfully

Content type: application/json. Schema: VirtualKeyResponse
Virtual key operation response

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 1)

- message: string, required
- virtual_key: VirtualKey, required. Virtual key configuration
  - id: string, required
  - name: string, required
  - value: string, required
  - description: string
  - metadata: object, map of string to string. Custom key/value metadata attached to the key (for example cost_center, project, owner, environment). Omitted when the key has none.
  - is_active: boolean, required
  - expires_at: string or null (date-time). Expiry timestamp. Requests using this virtual key are rejected once it passes. Null or absent means the key never expires.
  - delete_after_expire: boolean or null. Per-key override for client.delete_expired_virtual_keys. Absent or null inherits the client setting; true or false decide for this key whether the daily cleanup job deletes it once expires_at has passed.
  - previous_value_expires_at: string or null (date-time). When set, the pre-rotation key value continues to authenticate until this timestamp (rotation grace period, configured via client vk_rotation_cooldown). Absent when no grace window is active.
  - rotated_at: string or null (date-time). Timestamp of the most recent value rotation. Absent if the key has never been rotated.
  - provider_configs: array of VirtualKeyProviderConfig, required
    - id: integer, required
    - virtual_key_id: string, required
    - provider: string, required
    - weight: number or null, required. Weight for provider load balancing. Null means excluded from weighted routing. A negative weight is rejected with 400; when every weight is 0, the first configured provider is picked.
    - allowed_models: array of string, required. Allowlist. ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
