---
title: "Governance: Provider Config Fields"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Governance: Provider Config Fields."
relates_to: ["bifrost-deployment-guides-config-json-governance", "bifrost-deployment-guides-config-json-governance-3"]
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Governance: Provider Config Fields.

## Provider Config Fields

| Field | Required | Description |
| - | - | - |
| `provider` | Yes | Provider name (e.g. `"openai"`) |
| `allowed_models` | No | Model allow-list. `["*"]` = all models; `[]` = deny all; `"regex:<pattern>"` entries are RE2 patterns matched case-insensitively against the whole model name |
| `blacklisted_models` | No | Model deny-list, which wins over `allowed_models`. `["*"]` = block all; `[]` or omission = block none; `"regex:<pattern>"` entries are RE2 patterns matched case-insensitively against the whole model name |
| `key_ids` | No | Provider key IDs allowed for this VK. `["*"]` = all keys; `[]` or omission = deny all. Use each provider key's `id` value |
| `weight` | No | Load-balancing weight when multiple provider configs are present |
| `rate_limit_id` | No | Attach a per-provider-config rate limit |

***

## Budgets

Budgets cap cumulative spend (in USD) for an owning governance entity over a rolling window. The owner is declared on the budget:

```json theme={null}
{
  "governance": {
    "budgets": [
      {
        "id": "budget-team-ml-monthly",
        "max_limit": 500.00,
        "reset_duration": "1M",
        "team_id": "team-ml"
      }
    ]
  }
}
```

| Field | Required | Description |
| - | - | - |
| `id` | Yes | Unique budget ID |
| `max_limit` | Yes | Maximum spend in USD |
| `reset_duration` | Yes | Window length: `"30s"`, `"5m"`, `"1h"`, `"1d"`, `"1w"`, `"1M"`, `"1Q"`, `"1Y"` |
| `reset_config` | No | Quarterly windows only. `{ "quarter_start_month": 4 }` sets the first month of Q1. Values are integers from 1 through 12; omit the field for January. See [Quarterly budgets](/features/governance/budget-and-limits#quarterly-budgets-and-fiscal-quarters) |
| `team_id` | No | Attach to a team. Set this on the budget; teams do not have `budget_id` |
| `virtual_key_id` | No | Attach to a virtual key |
| `provider_config_id` | No | Attach to a provider config ID |
| `model_config_id` | No | Attach to a model config ID |
| `customer_id` | No | Attach to a customer |

Set at most one owner field on a budget. A team can own multiple budgets with different reset durations.

***

## Rate Limits

Rate limits cap requests or tokens over a rolling window:

```json theme={null}
{
  "governance": {
    "rate_limits": [
      {
        "id": "rl-platform-hourly",
        "request_max_limit": 1000,
        "request_reset_duration": "1h",
        "token_max_limit": 1000000,
        "token_reset_duration": "1h"
      }
    ]
  }
}
```

| Field | Required | Description |
| - | - | - |
| `id` | Yes | Unique rate limit ID |
| `request_max_limit` | No | Maximum requests in window |
| `request_reset_duration` | No | Window for request counter |
| `token_max_limit` | No | Maximum tokens (input + output) in window |
| `token_reset_duration` | No | Window for token counter |

Attach a rate limit to a virtual key via `virtual_keys[].rate_limit_id`, or to a provider config via `virtual_keys[].provider_configs[].rate_limit_id`.

***
