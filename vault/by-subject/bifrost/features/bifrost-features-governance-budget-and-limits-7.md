---
title: "Budget and Limits: Configuration Guide (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Budget and Limits: Configuration Guide (cont. 2)."
relates_to: ["bifrost-features-governance-budget-and-limits", "bifrost-features-governance-budget-and-limits-6", "bifrost-features-governance-budget-and-limits-8"]
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Budget and Limits: Configuration Guide (cont. 2).

## Configuration Guide (cont. 2)

    Calendar alignment affects only `d` / `w` / `M` / `Q` / `Y` reset durations (see [Calendar-aligned budgets](#calendar-aligned-budgets)); sub-day windows remain rolling. The virtual-key-level setting applies to its direct budgets, provider-config budgets, and rate limits.

    ### Update Provider Configuration

    ```bash theme={null}
    curl -X PUT "https://your-bifrost-instance.com/api/governance/virtual-keys/{vk_id}" \
      -H "Content-Type: application/json" \
      -d '{
        "provider_configs": [
          {
            "id": 1,
            "provider": "openai",
            "weight": 0.8,
            "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
            "key_ids": ["*"],
            "budgets": [
              {
                "max_limit": 600.00,
                "reset_duration": "1M"
              }
            ],
            "rate_limit": {
              "token_max_limit": 1200000,
              "token_reset_duration": "1h"
            }
          }
        ]
      }'
    ```

    ### API Response Structure

## Configuration Guide (cont. 3)

    ```json theme={null}
    {
      "message": "Virtual key created successfully",
      "virtual_key": {
        "id": "vk_123",
        "name": "marketing-team-vk",
        "value": "vk_abc123def456",
        "calendar_aligned": true,
        "provider_configs": [
          {
            "id": 1,
            "provider": "openai",
            "weight": 0.7,
            "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
            "allow_all_keys": true,
            "budgets": [
              {
                "id": "budget_789",
                "max_limit": 500.00,
                "current_usage": 0.00,
                "reset_duration": "1M",
                "last_reset": "2024-01-01T00:00:00Z"
              }
            ],
            "rate_limit": {
              "id": "rate_limit_456",
              "token_max_limit": 1000000,
              "token_current_usage": 0,
              "token_reset_duration": "1h",
              "token_last_reset": "2024-01-01T00:00:00Z",
              "request_max_limit": 1000,
              "request_current_usage": 0,
              "request_reset_duration": "1h",
              "request_last_reset": "2024-01-01T00:00:00Z"
            }
          }
        ],
        "budgets": [
          {
            "id": "budget_vk_123",
            "max_limit": 1000.00,
            "current_usage": 0.00,
            "reset_duration": "1M",
            "last_reset": "2024-01-01T00:00:00Z"
          }
        ]
      }
    }
    ```

    ### Field Descriptions

## Configuration Guide (cont. 4)

    | Field | Type | Description |
    | - | - | - |
    | `provider` | string | AI provider name (e.g., "openai", "anthropic") |
    | `weight` | float | Load balancing weight (0.0-1.0) |
    | `allowed_models` | array | Specific models allowed for this provider |
    | `key_ids` | array | Provider API key IDs allowed for this config. `["*"]` allows all; empty or omitted denies all |
    | `calendar_aligned` | boolean | Virtual-key-level setting. When true, all supported budget and rate-limit windows owned by the virtual key reset at calendar boundaries in UTC |
    | `budgets[].max_limit` | float | Maximum spend in USD |
    | `budgets[].reset_duration` | string | Reset period (e.g., "1h", "1d", "1M") |
    | `rate_limit.token_max_limit` | integer | Maximum tokens per period |
    | `rate_limit.request_max_limit` | integer | Maximum requests per period |

    Virtual Key and provider-config budgets use the `budgets` array in both requests and responses. The pre-v1.5.0 singular `budget` and `budget_id` fields are not part of these request schemas. See [Create virtual key](/api-reference/governance/create-virtual-key) and [Update virtual key](/api-reference/governance/update-virtual-key) for the complete schema.
  </Tab>

  <Tab title="config.json">
    Configure provider-level governance through Bifrost's configuration file for declarative management.

    ### Basic Configuration Structure
