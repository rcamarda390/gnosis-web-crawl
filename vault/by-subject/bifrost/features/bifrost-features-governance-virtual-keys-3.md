---
title: "Virtual Keys: Configuration (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Configuration (cont. 3)."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-2", "bifrost-features-governance-virtual-keys-4"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Configuration (cont. 3).

## Configuration (cont. 3)

  <Tab title="config.json">
    ```json theme={null}
    {
      "client": {
        "enforce_auth_on_inference": true
      },
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-001",
            "name": "Engineering Team API",
            "value": "sk-bf-*",
            "description": "Main API key for engineering team",
            "is_active": true,
            "provider_configs": [
              {
                "provider": "openai",
                "weight": 0.5,
                "allowed_models": ["gpt-4o-mini"],
                "key_ids": ["openai-primary"]
              },
              {
                "provider": "anthropic",
                "weight": 0.5,
                "allowed_models": ["claude-3-sonnet-20240229"],
                "key_ids": ["*"]
              }
            ],
            "team_id": "team-eng-001",
            "rate_limit_id": "rate-limit-eng-vk"
          },
          {
            "id": "vk-002",
            "name": "Executive API Key",
            "value": "vk-executive-direct",
            "description": "Direct customer-level API access",
            "is_active": true,
            "provider_configs": [
              {
                "provider": "openai",
                "weight": 0.5,
                "allowed_models": ["gpt-4o"],
                "key_ids": ["*"]
              },
              {
                "provider": "anthropic",
                "weight": 0.5,
                "allowed_models": ["claude-3-opus-20240229"],
                "key_ids": ["*"]
              }
            ],
            "customer_id": "customer-acme-corp"
          }
        ],
        "budgets": [
          {
            "id": "budget-eng-vk",
            "virtual_key_id": "vk-001",
            "max_limit": 100.00,
            "reset_duration": "1M",
            "current_usage": 0.0,
            "last_reset": "2025-01-01T00:00:00Z"
          },
          {
            "id": "budget-exec-vk",
            "virtual_key_id": "vk-002",
            "max_limit": 500.00,
            "reset_duration": "1M",
            "current_usage": 0.0,
            "last_reset": "2025-01-01T00:00:00Z"
          }
        ],
        "rate_limits": [
          {
            "id": "rate-limit-eng-vk",
            "token_max_limit": 10000,
            "token_reset_duration": "1h",
            "token_current_usage": 0,
            "token_last_reset": "2025-01-01T00:00:00Z",
            "request_max_limit": 100,
            "request_reset_duration": "1m",
            "request_current_usage": 0,
            "request_last_reset": "2025-01-01T00:00:00Z"
          }
        ]
      }
    }
    ```

## Configuration (cont. 4)

  </Tab>
</Tabs>
