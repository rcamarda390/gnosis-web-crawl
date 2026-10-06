---
title: "Provider Routing: How It's Used in Routing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: How It's Used in Routing."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-7", "bifrost-providers-provider-routing-9"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: How It's Used in Routing.

## How It's Used in Routing

<Tabs>
  <Tab title="Governance Routing">
    When a Virtual Key has `provider_configs`, governance uses the model catalog for validation:

    **Wildcard allowed\_models Example**:

    ```json theme={null}
    {
      "provider_configs": [
        {
          "provider": "openai",
          "allowed_models": ["*"],
          "key_ids": ["*"],
          "weight": 0.5
        }
      ]
    }
    ```

    **Request Flow**:

    ```bash theme={null}
    curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'

    # 1. Governance checks: Is "gpt-4o" in GetModelsForProvider("openai")?
    # 2. Catalog lookup: modelPool["openai"] contains "gpt-4o" ✅
    # 3. Validation passes, provider selected
    # 4. Model becomes: "openai/gpt-4o"
    ```

    **Rejection Example**:

    ```bash theme={null}
    curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet"}'

    # 1. Governance checks: Is "claude-3-5-sonnet" in GetModelsForProvider("openai")?
    # 2. Catalog lookup: modelPool["openai"] does NOT contain "claude-3-5-sonnet" ❌
    # 3. Validation fails, request rejected
    # 4. Error: "model not allowed for any configured provider"
    ```
  </Tab>

  <Tab title="Load Balancing">
    When load balancing selects providers, it queries the catalog to find candidates:

    **Request Flow**:

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -d '{"model": "gpt-4o", "messages": [...]}'

    # 1. Load balancer: GetProvidersForModel("gpt-4o")
    # 2. Catalog returns: ["openai", "azure", "groq"]
    # 3. Filter by configured providers: ["openai", "azure"]  (groq not configured)
    # 4. Performance scoring: openai=0.95, azure=0.87
    # 5. Select: openai (highest score)
    # 6. Model becomes: "openai/gpt-4o"
    # 7. Fallbacks: ["azure/gpt-4o"]
    ```

    **Cross-Provider Discovery**:

## How It's Used in Routing (cont. 1)

    ```bash theme={null}
    curl -d '{"model": "claude-3-5-sonnet"}'

    # 1. Load balancer: GetProvidersForModel("claude-3-5-sonnet")
    # 2. Catalog checks:
    #    - Direct: ["anthropic"] ✅
    #    - OpenRouter: Has "anthropic/claude-3-5-sonnet" ✅
    #    - Vertex: Has "anthropic/claude-3-5-sonnet" ✅
    #    - Bedrock: Has "anthropic.claude-3-5-sonnet-..." ✅
    # 3. Catalog returns: ["anthropic", "openrouter", "vertex", "bedrock"]
    # 4. Performance scoring across all four
    # 5. Best performer selected
    ```

    This is how Bifrost achieves **intelligent cross-provider routing** without manual configuration.
  </Tab>
</Tabs>

<Note>
  **Model Catalog is essential for cross-provider routing**. Without it, Bifrost
  wouldn't know that `gpt-4o` is available from OpenAI, Azure, and Groq, or that
  `claude-3-5-sonnet` can be routed through Anthropic, Vertex, Bedrock, and
  OpenRouter. This knowledge powers both governance validation and load
  balancing provider discovery.
</Note>

***

## Default Provider Resolution

<Info>
  Default provider resolution via model catalog is available in **Bifrost
  v1.5.0-prerelease7 and above**.
</Info>

When a request includes a bare model name without a `provider/` prefix (e.g., `"model": "gpt-4o"` instead of `"model": "openai/gpt-4o"`), Bifrost automatically resolves the provider using the Model Catalog. This default behavior is applied **after all other routing engines** have run — the built-in `model-catalog-resolver` PreRequestHook plugin is registered as the last routing layer (order 9 within `builtin`), so governance routing rules, VK load balancing, and enterprise LB all get first crack.
