---
title: "Provider Routing: Allowed Models Behavior with Examples"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Allowed Models Behavior with Examples."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-3.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-5.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Allowed Models Behavior with Examples.

## Allowed Models Behavior with Examples

The allowed_models field in provider configs controls which models can be used with that provider. Understanding its behavior is crucial for governance routing.

> [tab] Wildcard allowed\_models (Use Catalog)
>
> Configuration:
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "openai",
>       "allowed_models": ["*"],
>       "key_ids": ["*"],
>       "weight": 1.0
>     }
>   ]
> }
> ```
>
> Behavior:
>
> * Bifrost calls GetModelsForProvider("openai")
> * Returns all models in modelPool["openai"]
> * Request validated against catalog
>
> Examples:
>
> ```bash theme={null}
> # ✅ Allowed (in catalog)
> curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'
>
> # ✅ Allowed (in catalog)
> curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-3.5-turbo"}'
>
> # ❌ Rejected (not in OpenAI catalog)
> curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet"}'
> ```
>
> Use Cases:
>
> * Default behavior for most deployments
>
> * Automatically stays up-to-date with provider's model offerings
>
> * No manual model list maintenance required
>
> > [!WARNING]
> >
> > Using "allowed_models": [] (empty array) means deny all models - no
> > requests will be served. Use ["*"] to allow all models via the catalog.

## Allowed Models Behavior with Examples (cont. 1)

> [tab] Explicit allowed\_models (Strict Control)
>
> Configuration:
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "openai",
>       "allowed_models": ["gpt-4o", "gpt-4o-mini"], // Only these two
>       "key_ids": ["*"],
>       "weight": 1.0
>     },
>     {
>       "provider": "anthropic",
>       "allowed_models": ["claude-3-5-sonnet-20241022"], // Specific version
>       "key_ids": ["*"],
>       "weight": 1.0
>     }
>   ]
> }
> ```
>
> Behavior:
>
> * Bifrost validates request model against explicit list
> * Catalog is ignored for this provider
> * Supports both direct matches and provider-prefixed entries
> * Case-sensitive matching
>
> Examples:
>
> ```bash theme={null}
> # ✅ Allowed (in explicit list)
> curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'
>
> # ❌ Rejected (not in explicit list)
> curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4-turbo"}'
> # Even though gpt-4-turbo is in the OpenAI catalog!
>
> # ✅ Allowed (exact match for Anthropic)
> curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet-20241022"}'
>
> # ❌ Rejected (version mismatch)
> curl -H "x-bf-vk: vk-123" -d '{"model": "claude-3-5-sonnet-20240620"}'
> ```
>
> Provider-Prefixed Entries:
>
> You can also use provider-prefixed model names in allowed_models. Bifrost will strip the prefix and match against the requested model:
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "openrouter",
>       "allowed_models": ["openai/gpt-4o", "anthropic/claude-3-5-sonnet"],
>       "key_ids": ["*"],
>       "weight": 1.0
>     }
>   ]
> }
> ```
>
> How it works:
>
> ```bash theme={null}
> # Request without prefix
> curl -H "x-bf-vk: vk-123" -d '{"model": "gpt-4o"}'
>
> # 1. Checks: "openai/gpt-4o" in allowed_models
> # 2. Strips prefix: "openai/gpt-4o" → "gpt-4o"
> # 3. Compares: "gpt-4o" == "gpt-4o" ✅
> # 4. Result: Allowed and routed to OpenRouter
> ```
>

## Allowed Models Behavior with Examples (cont. 2)

> This is particularly useful for proxy providers (OpenRouter, Vertex) where you want to explicitly control which upstream models are accessible.
>
> Use Cases:
>
> * Compliance requirements (only approved models)
> * Cost control (restrict to cheaper models)
> * Version pinning (prevent automatic updates)
> * Testing specific model versions
> * Explicit cross-provider routing (e.g., only allow OpenAI models via OpenRouter)
