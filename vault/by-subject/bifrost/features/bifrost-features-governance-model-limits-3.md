---
title: "Model Limits: Configuration (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/model-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Limits: Configuration (cont. 3)."
relates_to: ["bifrost-features-governance-model-limits", "bifrost-features-governance-model-limits-2", "bifrost-features-governance-model-limits-4"]
---

# Model Limits

> Source: https://docs.getbifrost.ai/features/governance/model-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Limits: Configuration (cont. 3).

## Configuration (cont. 3)

    ```bash theme={null}
    curl -X PUT "http://localhost:8080/api/governance/model-configs/{mc_id}" \
      -H "Content-Type: application/json" \
      -d '{
        "budgets": [
          { "max_limit": 300.00, "reset_duration": "1d" },
          { "max_limit": 3000.00, "reset_duration": "1M" }
        ]
      }'
    ```

    ### Delete a model limit

    ```bash theme={null}
    curl -X DELETE "http://localhost:8080/api/governance/model-configs/{mc_id}"
    ```
  </Tab>

  <Tab title="config.json">
    Model limits are declared under `governance.model_configs`. Each entry references budgets and rate limits by ID from the sibling `governance.budgets` and `governance.rate_limits` arrays.

    ```json theme={null}
    {
      "governance": {
        "model_configs": [
          {
            "id": "mc-openai-global",
            "model_name": "*",
            "provider": "openai",
            "scope": "global",
            "budget_ids": ["b-openai-daily", "b-openai-monthly"]
          },
          {
            "id": "mc-gpt4o-vk",
            "model_name": "gpt-4o",
            "provider": "openai",
            "scope": "virtual_key",
            "scope_id": "vk-production",
            "budget_ids": ["b-gpt4o-daily"],
            "rate_limit_id": "rl-gpt4o"
          }
        ],
        "budgets": [
          {
            "id": "b-openai-daily",
            "max_limit": 50.00,
            "reset_duration": "1d"
          },
          {
            "id": "b-openai-monthly",
            "max_limit": 1000.00,
            "reset_duration": "1M"
          },
          {
            "id": "b-gpt4o-daily",
            "max_limit": 50.00,
            "reset_duration": "1d"
          }
        ],
        "rate_limits": [
          {
            "id": "rl-gpt4o",
            "request_max_limit": 500,
            "request_reset_duration": "1h",
            "token_max_limit": 500000,
            "token_reset_duration": "1h"
          }
        ]
      }
    }
    ```

## Configuration (cont. 4)

    **`model_configs` fields:**

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `id` | string | Yes | Unique identifier |
    | `model_name` | string | Yes | Model name, or `*` for all models |
    | `provider` | string | No | Provider name; omit to apply to all providers |
    | `scope` | string | No | `global` (default) or `virtual_key`. Declaring `user` or `access_profile` here is not supported — per-user model limits come from an access profile. |
    | `scope_id` | string | Conditional | Required when `scope` is not `global` |
    | `budget_ids` | string\[] | No | List of `governance.budgets` IDs to attach. Supports multiple budgets (e.g. daily + monthly). Replaces `budget_id`. |
    | `budget_id` | string | No | Deprecated — single budget reference. Use `budget_ids` instead. |
    | `rate_limit_id` | string | No | References a `governance.rate_limits` entry |
  </Tab>
</Tabs>

***

## Global provider cap

Prevent OpenAI from exceeding \$1,000/month regardless of which virtual key triggered the request:

```bash theme={null}
curl -X POST "http://localhost:8080/api/governance/model-configs" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "*",
    "provider": "openai",
    "scope": "global",
    "budgets": [
      { "max_limit": 1000.00, "reset_duration": "1M" }
    ]
  }'
```

This is also manageable from the **Providers** page → **Governance** tab per provider, which writes to the same underlying entry.

***

## Virtual key top-level budget

Cap the total spend for a virtual key across all its providers:

```bash theme={null}
curl -X POST "http://localhost:8080/api/governance/model-configs" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "*",
    "scope": "virtual_key",
    "scope_id": "vk-staging-team",
    "budgets": [
      { "max_limit": 200.00, "reset_duration": "1M" }
    ]
  }'
```

***
