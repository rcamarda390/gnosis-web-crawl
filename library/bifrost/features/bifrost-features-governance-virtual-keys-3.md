---
title: "Virtual Keys: Configuration (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Configuration (cont. 3)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-2.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-4.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Configuration (cont. 3).

## Configuration (cont. 3)

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "enforce_auth_on_inference": true
>   },
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-001",
>         "name": "Engineering Team API",
>         "value": "sk-bf-*",
>         "description": "Main API key for engineering team",
>         "is_active": true,
>         "provider_configs": [
>           {
>             "provider": "openai",
>             "weight": 0.5,
>             "allowed_models": ["gpt-4o-mini"],
>             "key_ids": ["openai-primary"]
>           },
>           {
>             "provider": "anthropic",
>             "weight": 0.5,
>             "allowed_models": ["claude-3-sonnet-20240229"],
>             "key_ids": ["*"]
>           }
>         ],
>         "team_id": "team-eng-001",
>         "rate_limit_id": "rate-limit-eng-vk"
>       },
>       {
>         "id": "vk-002",
>         "name": "Executive API Key",
>         "value": "vk-executive-direct",
>         "description": "Direct customer-level API access",
>         "is_active": true,
>         "provider_configs": [
>           {
>             "provider": "openai",
>             "weight": 0.5,
>             "allowed_models": ["gpt-4o"],
>             "key_ids": ["*"]
>           },
>           {
>             "provider": "anthropic",
>             "weight": 0.5,
>             "allowed_models": ["claude-3-opus-20240229"],
>             "key_ids": ["*"]
>           }
>         ],
>         "customer_id": "customer-acme-corp"
>       }
>     ],
>     "budgets": [
>       {
>         "id": "budget-eng-vk",
>         "virtual_key_id": "vk-001",
>         "max_limit": 100.00,
>         "reset_duration": "1M",
>         "current_usage": 0.0,
>         "last_reset": "2025-01-01T00:00:00Z"
>       },
>       {
>         "id": "budget-exec-vk",
>         "virtual_key_id": "vk-002",
>         "max_limit": 500.00,
>         "reset_duration": "1M",
>         "current_usage": 0.0,

## Configuration (cont. 4)

>         "last_reset": "2025-01-01T00:00:00Z"
>       }
>     ],
>     "rate_limits": [
>       {
>         "id": "rate-limit-eng-vk",
>         "token_max_limit": 10000,
>         "token_reset_duration": "1h",
>         "token_current_usage": 0,
>         "token_last_reset": "2025-01-01T00:00:00Z",
>         "request_max_limit": 100,
>         "request_reset_duration": "1m",
>         "request_current_usage": 0,
>         "request_last_reset": "2025-01-01T00:00:00Z"
>       }
>     ]
>   }
> }
> ```

## Content logging per key

Each virtual key can decide whether the content of its requests and responses is stored. The disable_content_logging field is tri-state:

* omitted or null: inherit client.disable_content_logging
* true: content is not stored in the log store for this key's traffic (an allowed x-bf-disable-content-logging: false header can still re-enable it for one request), and connectors strip it from their exports the way their own disable_content_logging would (Maxim applies it to Agent Gateway traces only; see [Content Logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md))
* false: content is stored for this key's traffic even when the client setting is true

```bash theme={null}
curl -X POST http://localhost:8080/api/governance/virtual-keys \
  -H "Content-Type: application/json" \
  -d '{
    "name": "support-bot",
    "disable_content_logging": true,
    "provider_configs": [{ "provider": "openai", "allowed_models": ["*"], "key_ids": ["*"] }]
  }'

# Clear the decision back to inherit
curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
  -H "Content-Type: application/json" \
  -d '{ "disable_content_logging": null }'
```

Precedence is client setting, then the key, then the request's [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) when it has its own setting (Enterprise), then the x-bf-disable-content-logging header when per-request overrides are allowed. See [Content Logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) for how each layer treats the log store and observability connectors.
