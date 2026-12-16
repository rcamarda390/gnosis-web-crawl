---
title: "Logging: GET /api/logs/filterdata: responses (cont. 15)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/filterdata: responses (cont. 15)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-20.md
  - by-subject/bifrost-api/general/bifrost-api-logging-22.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/filterdata: responses (cont. 15).

## GET /api/logs/filterdata: responses (cont. 15)

  - service_tier: string, nullable. Service tier sent on chat completions and responses requests served by this key, in place of any service_tier the request sets; the request's own tier applies only when neither the key nor the alias sets one. An alias's service_tier overrides the key's. Allowed values by provider: openai auto, default, flex, priority, fast, ultrafast; azure auto, default, flex, priority; anthropic auto, default; vertex and gemini default, flex, priority. Other providers reject it. A value the key's provider does not allow is rejected with 400. Send null on an update to clear it.. One of: auto, default, flex, priority, fast, ultrafast
  - config_hash: string. Hash of config.json version, used for change detection
  - status: string. Status of key (e.g., success, list_models_failed)
  - description: string. Error or status description for the key
- virtual_keys: array of VirtualKey
  - id: string, required
  - name: string, required
  - value: string, required
  - description: string
  - metadata: object, map of string to string. Custom key/value metadata attached to the key (for example cost_center, project, owner, environment). Omitted when the key has none.
  - is_active: boolean, required
  - expires_at: string or null (date-time). Expiry timestamp. Requests using this virtual key are rejected once it passes. Null or absent means the key never expires.
  - delete_after_expire: boolean or null. Per-key override for client.delete_expired_virtual_keys. Absent or null inherits the client setting; true or false decide for this key whether the daily cleanup job deletes it once expires_at has passed.
  - previous_value_expires_at: string or null (date-time). When set, the pre-rotation key value continues to authenticate until this timestamp (rotation grace period, configured via client vk_rotation_cooldown). Absent when no grace window is active.

## GET /api/logs/filterdata: responses (cont. 16)

  - rotated_at: string or null (date-time). Timestamp of the most recent value rotation. Absent if the key has never been rotated.
  - provider_configs: array of VirtualKeyProviderConfig, required
    - id: integer, required
    - virtual_key_id: string, required
    - provider: string, required
    - weight: number or null, required. Weight for provider load balancing. Null means excluded from weighted routing. A negative weight is rejected with 400; when every weight is 0, the first configured provider is picked.
    - allowed_models: array of string, required. Allowlist. ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
    - blacklisted_models: array of string, required. Denylist, which wins over the allowlist. ["*"] blocks every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
    - allow_all_keys: boolean, required
    - rate_limit_id: string
    - budgets: array of Budget. Budget quotas assigned to this provider config
      - id: string, required
      - max_limit: number, required. Maximum budget in dollars
      - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
      - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
      - last_reset: string (date-time), required
      - current_usage: number, required
      - override_amount: number. Additional spend added on top of max_limit while the override is active. Omitted when no override is set.
