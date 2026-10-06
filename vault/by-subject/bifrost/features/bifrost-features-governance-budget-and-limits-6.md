---
title: "Budget and Limits: Configuration Guide"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Budget and Limits: Configuration Guide."
relates_to: ["bifrost-features-governance-budget-and-limits", "bifrost-features-governance-budget-and-limits-5", "bifrost-features-governance-budget-and-limits-7"]
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Budget and Limits: Configuration Guide.

## Configuration Guide

Configure provider-level budgets and rate limits using any of these methods:

<Tabs>
  <Tab title="Web UI">
    The Bifrost Web UI provides an intuitive interface for configuring provider-level governance through the Virtual Keys management page.

    ### Creating Virtual Keys with Provider Configs

    1. **Navigate to Virtual Keys**: Go to **Virtual Keys** page in the Bifrost dashboard
    2. **Create New Virtual Key**: Click "Create Virtual Key" button
    3. **Configure Providers**: In the "Provider Configurations" section:
       * Add multiple providers with individual weights
       * Set provider-specific budgets and rate limits
       * Configure allowed models per provider

    ### Provider Configuration Interface

    <img src="https://mintcdn.com/bifrost/9GZ8430d0epbuZAi/media/ui-virtual-key-provider-config.png?fit=max&auto=format&n=9GZ8430d0epbuZAi&q=85&s=88fe98a283ffe4851305e3f0217a2104" alt="Virtual Key Provider Configuration Interface" width="3492" height="2358" data-path="media/ui-virtual-key-provider-config.png" />

    **Key Features:**

    * **Visual Provider Cards**: Each provider displays as an expandable card
    * **Budget Controls**: Set spending limits with reset periods per provider
    * **Rate Limit Controls**: Configure token and request limits independently
    * **Model Filtering**: Specify allowed models for each provider
    * **Weight Distribution**: Visual indicators for load balancing weights
    * **Real-time Validation**: Immediate feedback on configuration errors

    ### Monitoring Provider Usage

    <img src="https://mintcdn.com/bifrost/9GZ8430d0epbuZAi/media/ui-virtual-key-provider-usage-sheet.png?fit=max&auto=format&n=9GZ8430d0epbuZAi&q=85&s=b2dae526ea7371000b67a6a4ee2b9cc3" alt="Provider Usage Sheet" width="3492" height="2358" data-path="media/ui-virtual-key-provider-usage-sheet.png" />

    The info sheet for the virtual key provides real-time monitoring of:

## Configuration Guide (cont. 1)

    * Budget consumption per provider
    * Rate limit utilization (tokens and requests)
    * Provider availability status
    * Usage trends and forecasting
  </Tab>

  <Tab title="API">
    Use the Bifrost HTTP API to programmatically manage provider-level governance configurations.

    ### Create Virtual Key with Provider Configs

    ```bash theme={null}
    curl -X POST "https://your-bifrost-instance.com/api/governance/virtual-keys" \
      -H "Content-Type: application/json" \
      -d '{
        "name": "marketing-team-vk",
        "description": "Marketing team virtual key with provider-specific limits",
        "calendar_aligned": true,
        "provider_configs": [
          {
            "provider": "openai",
            "weight": 0.7,
            "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
            "key_ids": ["*"],
            "budgets": [
              {
                "max_limit": 500.00,
                "reset_duration": "1M"
              }
            ],
            "rate_limit": {
              "token_max_limit": 1000000,
              "token_reset_duration": "1h",
              "request_max_limit": 1000,
              "request_reset_duration": "1h"
            }
          },
          {
            "provider": "anthropic",
            "weight": 0.3,
            "allowed_models": ["claude-3-opus", "claude-3-sonnet"],
            "key_ids": ["*"],
            "budgets": [
              {
                "max_limit": 200.00,
                "reset_duration": "1M"
              }
            ],
            "rate_limit": {
              "token_max_limit": 500000,
              "token_reset_duration": "1h",
              "request_max_limit": 500,
              "request_reset_duration": "1h"
            }
          }
        ],
        "budgets": [
          {
            "max_limit": 1000.00,
            "reset_duration": "1M"
          }
        ],
        "is_active": true
      }'
    ```
