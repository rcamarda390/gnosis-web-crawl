---
title: "Provider Routing: Syncing Behavior (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: Syncing Behavior (cont. 2)."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-3", "bifrost-providers-provider-routing-5"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: Syncing Behavior (cont. 2).

## Syncing Behavior (cont. 2)

    ```
    Situation:
    - Pricing URL is down
    - OpenAI ListModels API is down
    - User requests gpt-4o on OpenAI

    Bifrost's Response:
    1. ✅ Pricing data available from database (last sync 12h ago)
    2. ✅ Model pool has gpt-4o from previous ListModels call
    3. ✅ Request proceeds normally
    4. 📊 Cost calculated from cached pricing data
    ```

    This design ensures **requests never fail due to sync issues** as long as one data source is available.
  </Accordion>
</AccordionGroup>

## Allowed Models Behavior with Examples

The `allowed_models` field in provider configs controls which models can be used with that provider. Understanding its behavior is crucial for governance routing.

<Tabs>
  <Tab title="Wildcard allowed_models (Use Catalog)">
    **Configuration**:

    ```json theme={null}
    {
      "provider_configs": [
        {
          "provider": "openai",
          "allowed_models": ["*"],
          "key_ids": ["*"],
          "weight": 1.0
        }
      ]
    }
    ```

    **Behavior**:

    * Bifrost calls `GetModelsForProvider("openai")`
    * Returns all models in `modelPool["openai"]`
    * Request validated against catalog

    **Examples**:

    ```bash theme={null}
    # ✅ Allowed (in catalog)
    curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'

    # ✅ Allowed (in catalog)
    curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-3.5-turbo"}'

    # ❌ Rejected (not in OpenAI catalog)
    curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet"}'
    ```

    **Use Cases**:

    * Default behavior for most deployments
    * Automatically stays up-to-date with provider's model offerings
    * No manual model list maintenance required

    <Warning>
      Using `"allowed_models": []` (empty array) means **deny all models** - no
      requests will be served. Use `["*"]` to allow all models via the catalog.
    </Warning>
  </Tab>

  <Tab title="Explicit allowed_models (Strict Control)">
    **Configuration**:

    ```json theme={null}
    {
      "provider_configs": [
        {
          "provider": "openai",
          "allowed_models": ["gpt-4o", "gpt-4o-mini"], // Only these two
          "key_ids": ["*"],
          "weight": 1.0
        },
        {
          "provider": "anthropic",
          "allowed_models": ["claude-3-5-sonnet-20241022"], // Specific version
          "key_ids": ["*"],
          "weight": 1.0
        }
      ]
    }
    ```

    **Behavior**:
