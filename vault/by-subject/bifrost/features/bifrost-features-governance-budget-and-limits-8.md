---
title: "Budget and Limits: Configuration Guide (cont. 5)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Budget and Limits: Configuration Guide (cont. 5)."
relates_to: ["bifrost-features-governance-budget-and-limits", "bifrost-features-governance-budget-and-limits-7", "bifrost-features-governance-budget-and-limits-9"]
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Budget and Limits: Configuration Guide (cont. 5).

## Configuration Guide (cont. 5)

    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-dev-001",
            "name": "development-team-vk",
            "description": "Development team with multi-provider setup",
            "is_active": true,
            "calendar_aligned": true,
            "rate_limit_id": "rl-vk-dev",
            "provider_configs": [
              {
                "id": 1,
                "provider": "openai",
                "weight": 0.6,
                "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
                "key_ids": ["*"],
                "rate_limit_id": "rl-pc-openai"
              },
              {
                "id": 2,
                "provider": "anthropic",
                "weight": 0.4,
                "allowed_models": ["claude-3-opus", "claude-3-sonnet"],
                "key_ids": ["*"],
                "rate_limit_id": "rl-pc-anthropic"
              }
            ]
          }
        ],
        "budgets": [
          {
            "id": "budget-vk-dev",
            "virtual_key_id": "vk-dev-001",
            "max_limit": 2000.00,
            "reset_duration": "1M"
          },
          {
            "id": "budget-pc-openai",
            "provider_config_id": 1,
            "max_limit": 1000.00,
            "reset_duration": "1M"
          },
          {
            "id": "budget-pc-anthropic",
            "provider_config_id": 2,
            "max_limit": 500.00,
            "reset_duration": "1M"
          }
        ],
        "rate_limits": [
          {
            "id": "rl-vk-dev",
            "token_max_limit": 5000000,
            "token_reset_duration": "1h",
            "request_max_limit": 3000,
            "request_reset_duration": "1h"
          },
          {
            "id": "rl-pc-openai",
            "token_max_limit": 2000000,
            "token_reset_duration": "1h",
            "request_max_limit": 2000,
            "request_reset_duration": "1h"
          },
          {
            "id": "rl-pc-anthropic",
            "token_max_limit": 1000000,
            "token_reset_duration": "1h",
            "request_max_limit": 1000,
            "request_reset_duration": "1h"
          }
        ]
      }
    }
    ```

## Configuration Guide (cont. 6)

    Budgets and rate limits live as **separate top-level arrays** inside `governance`. Virtual keys and provider configs reference them by id (`rate_limit_id`) or are referenced back (`virtual_key_id` / `provider_config_id` on each `budgets[]` entry). Set optional `calendar_aligned` on the owning virtual key—not on individual budget or rate-limit entries—to enable [calendar-aligned behavior](#calendar-aligned-budgets) for all of its supported reset windows.

    ### Advanced Configuration Examples

    #### Cost-Optimized Setup

    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-cost-opt",
            "name": "cost-optimized-vk",
            "provider_configs": [
              {"id": 10, "provider": "openai-gpt-3.5", "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.8, "rate_limit_id": "rl-cheap"},
              {"id": 11, "provider": "openai-gpt-4",   "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.2, "rate_limit_id": "rl-premium"}
            ]
          }
        ],
        "budgets": [
          {"id": "b-cheap",   "provider_config_id": 10, "max_limit": 50.00,  "reset_duration": "1d"},
          {"id": "b-premium", "provider_config_id": 11, "max_limit": 200.00, "reset_duration": "1d"}
        ],
        "rate_limits": [
          {"id": "rl-cheap",   "request_max_limit": 1000, "request_reset_duration": "1h"},
          {"id": "rl-premium", "request_max_limit": 100,  "request_reset_duration": "1h"}
        ]
      }
    }
    ```

    #### High-Volume Production Setup
