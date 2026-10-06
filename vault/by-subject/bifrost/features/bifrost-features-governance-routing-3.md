---
title: "Routing: Setting Provider/Model Routing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing: Setting Provider/Model Routing."
relates_to: ["bifrost-features-governance-routing", "bifrost-features-governance-routing-2", "bifrost-features-governance-routing-4"]
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing: Setting Provider/Model Routing.

## Setting Provider/Model Routing

<Tabs group="provider-model-restrictions">
  <Tab title="Web UI">
    1. Go to **Virtual Keys**

    2. Create/Edit virtual key

           <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-virtual-key-routing.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=d4dbf445a4e3261ac26a021e9bd3271c" alt="Virtual Key Provider/Model Restrictions" width="3492" height="2358" data-path="media/ui-virtual-key-routing.png" />

    3. In **Provider Configurations** section, add the provider you want to restrict the VK to

    4. **Allowed Models**:
       * **Specify models**: Enter specific models (e.g., `["gpt-4o", "gpt-4o-mini"]`) to explicitly whitelist only those models
       * **`["*"]`**: Allow all models (uses the Model Catalog for validation).
       * **Leave blank**: Deny all models (deny-by-default).

    5. Optionally add a weight for this provider (numeric value for weighted load balancing, or leave blank to exclude from weighted routing while keeping the provider available for direct requests and fallbacks)

    6. Click on the **Save** button
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
      -H "Content-Type: application/json" \
      -d '{
        "provider_configs": [
          {
            "provider": "openai",
            "allowed_models": ["gpt-4o", "gpt-4o-mini"],
            "key_ids": ["*"],
            "weight": 0.2
          },
          {
            "provider": "azure",
            "allowed_models": ["gpt-4o"],
            "key_ids": ["*"],
            "weight": 0.8
          }
        ]
      }'
    ```
  </Tab>

## Setting Provider/Model Routing (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-prod-main",
            "provider_configs": [
              {
                "provider": "openai",
                "allowed_models": ["gpt-4o", "gpt-4o-mini"],
                "key_ids": ["*"],
                "weight": 0.2
              },
              {
                "provider": "azure",
                "allowed_models": ["gpt-4o"],
                "key_ids": ["*"],
                "weight": 0.8
              }
            ]
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>
