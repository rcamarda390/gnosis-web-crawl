---
title: "Provider Routing: Allowed Models Behavior with Examples (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: Allowed Models Behavior with Examples (cont. 1)."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-4", "bifrost-providers-provider-routing-6"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: Allowed Models Behavior with Examples (cont. 1).

## Allowed Models Behavior with Examples (cont. 1)

    * Bifrost validates request model against explicit list
    * Catalog is **ignored** for this provider
    * Supports both direct matches and provider-prefixed entries
    * Case-sensitive matching

    **Examples**:

    ```bash theme={null}
    # ✅ Allowed (in explicit list)
    curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'

    # ❌ Rejected (not in explicit list)
    curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4-turbo"}'
    # Even though gpt-4-turbo is in the OpenAI catalog!

    # ✅ Allowed (exact match for Anthropic)
    curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet-20241022"}'

    # ❌ Rejected (version mismatch)
    curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet-20240620"}'
    ```

    **Provider-Prefixed Entries**:

    You can also use provider-prefixed model names in `allowed_models`. Bifrost will strip the prefix and match against the requested model:

    ```json theme={null}
    {
      "provider_configs": [
        {
          "provider": "openrouter",
          "allowed_models": ["openai/gpt-4o", "anthropic/claude-3-5-sonnet"],
          "key_ids": ["*"],
          "weight": 1.0
        }
      ]
    }
    ```

    **How it works**:

    ```bash theme={null}
    # Request without prefix
    curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'

    # 1. Checks: "openai/gpt-4o" in allowed_models
    # 2. Strips prefix: "openai/gpt-4o" → "gpt-4o"
    # 3. Compares: "gpt-4o" == "gpt-4o" ✅
    # 4. Result: Allowed and routed to OpenRouter
    ```

    This is particularly useful for proxy providers (OpenRouter, Vertex) where you want to explicitly control which upstream models are accessible.

    **Use Cases**:

    * Compliance requirements (only approved models)
    * Cost control (restrict to cheaper models)
    * Version pinning (prevent automatic updates)
    * Testing specific model versions
    * **Explicit cross-provider routing** (e.g., only allow OpenAI models via OpenRouter)
  </Tab>

## Allowed Models Behavior with Examples (cont. 2)

  <Tab title="Aliases (Key-Level)">
    **Key Concept**: Aliases are **key-level** mappings that allow user-friendly model names to map to provider-specific identifiers.

    **How Aliases Work**:

    * Defined at the **Key level**, not Virtual Key level
    * Structure: `aliases: {"user-facing-name": "provider-specific-id"}`
    * **Alias key** (left side): User-facing model name used in requests
    * **Provider ID** (right side): Provider-specific identifier sent to the API

    **Azure OpenAI Example**:

    Provider configuration with alias mapping:

    ```json theme={null}
    {
      "providers": {
        "azure": {
          "keys": [
            {
              "name": "azure-prod-key",
              "value": "your-api-key",
              "aliases": {
                "gpt-4o": "my-prod-gpt4o-deployment",
                "gpt-4o-mini": "my-mini-deployment"
              },
              "azure_key_config": {
                "endpoint": "https://your-resource.openai.azure.com"
              }
            }
          ]
        }
      }
    }
    ```

    **What Happens**:

    1. **Allowed models derived from aliases**: `["gpt-4o", "gpt-4o-mini"]`
    2. **User requests with alias**: `{"model": "gpt-4o"}`
    3. **Bifrost validates**: `gpt-4o` is in derived allowed models ✅
    4. **Bifrost resolves alias**: `gpt-4o` → `my-prod-gpt4o-deployment`
    5. **Sent to Azure**: Uses `my-prod-gpt4o-deployment` as the deployment name
    6. **Pricing lookup**: If pricing for resolved ID not found, falls back to alias `gpt-4o`

    **Bedrock Example with Inference Profiles**:
