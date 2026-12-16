---
title: "Governance: POST /api/governance/virtual-keys: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-55.md
  - by-subject/bifrost-api/general/bifrost-api-governance-57.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys: request body (cont. 3).

## POST /api/governance/virtual-keys: request body (cont. 3)

- disable_content_logging: boolean or null. The key's own content-logging decision. Omit or set null to inherit client.disable_content_logging. true keeps content out of the log store and out of OpenTelemetry export for this key's traffic (other observability connectors follow their own disable_content_logging until they adopt the trace mark); false forces content into the log store even when the client setting is true. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
- expires_at: string (date-time). Optional expiry timestamp. Must be in the future. Omit for a key that never expires.
- delete_after_expire: boolean. Override client.delete_expired_virtual_keys for this key. Omit to inherit the client setting. Rejected with 400 when expires_at is not set.

## POST /api/governance/virtual-keys: responses

Response 200: Virtual key created successfully

Content type: application/json. Schema: VirtualKeyResponse
Virtual key operation response

## POST /api/governance/virtual-keys: responses (cont. 1)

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
