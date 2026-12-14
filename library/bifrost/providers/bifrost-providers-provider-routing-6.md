---
title: "Provider Routing: Allowed Models Behavior with Examples (cont. 5)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Allowed Models Behavior with Examples (cont. 5)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-5.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-7.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Allowed Models Behavior with Examples (cont. 5).

## Allowed Models Behavior with Examples (cont. 5)

> API Call: Uses "my-prod-gpt4o-deployment" as deployment ID
>               ↓
> Pricing: Falls back to "gpt-4o" if resolved ID not in pricing data
> ```
>
> This allows user-friendly model names in requests while supporting provider-specific identifier patterns at the key level.

## Allowed Models Behavior with Examples (cont. 6)

> [tab] Cross-Provider Model Routing
>
> Configuration:
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "openai",
>       "allowed_models": ["gpt-4o"],
>       "key_ids": ["*"],
>       "weight": 0.5
>     },
>     {
>       "provider": "azure",
>       "allowed_models": ["gpt-4o"],
>       "key_ids": ["*"],
>       "weight": 0.5
>     }
>   ]
> }
> ```
>
> Request:
>
> ```bash theme={null}
> curl -H "x-bf-vk: vk-123" \
>      -d '{"model": "gpt-4o"}'
> ```
>
> Routing Behavior:
>
> 1. Model validation: Both providers have gpt-4o in allowed\_models ✅
> 2. Weighted selection: 50% chance each
> 3. Provider selected: Let's say Azure
> 4. Model transformation: gpt-4o → azure/gpt-4o
> 5. Fallbacks: ["openai/gpt-4o"] (remaining providers)
>
> Special Cross-Provider Scenarios:
>
> 1. OpenRouter as Universal Proxy
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "openrouter",
>       "allowed_models": ["*"],
>       "key_ids": ["*"]
>     }
>   ]
> }
> ```
>
> Request claude-3-5-sonnet:
>
> * Bifrost checks: GetModelsForProvider("openrouter")
> * Finds: anthropic/claude-3-5-sonnet in OpenRouter catalog
> * ✅ Allowed, routes to OpenRouter
>
> 2. Weighted Routing via Proxy Provider
>
> Use Case: Route 99% of OpenAI traffic through OpenRouter for cost savings, keep 1% direct for fallback
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "openai",
>       "allowed_models": ["gpt-4o"],
>       "key_ids": ["*"],
>       "weight": 0.01  // 1% direct to OpenAI
>     },
>     {
>       "provider": "openrouter",
>       "allowed_models": ["openai/gpt-4o"],  // Provider-prefixed
>       "key_ids": ["*"],
>       "weight": 0.99  // 99% via OpenRouter
>     }
>   ]
> }
> ```
>
> Request gpt-4o:
>
> * OpenAI check: "gpt-4o" in ["gpt-4o"] → ✅ Allowed
> * OpenRouter check: Strips prefix from "openai/gpt-4o" → matches "gpt-4o" → ✅ Allowed

## Allowed Models Behavior with Examples (cont. 7)

> * Weighted selection: 99% chance → OpenRouter selected
> * Final model: openrouter/gpt-4o
> * Fallbacks: ["openai/gpt-4o"] (1% provider as fallback)
>
> Why this works: Bifrost now supports provider-prefixed entries in allowed_models, so "openai/gpt-4o" matches requests for "gpt-4o".
>
> 3. Vertex as Multi-Provider Gateway
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "vertex",
>       "allowed_models": ["claude-3-5-sonnet", "gemini-1.5-pro"],
>       "key_ids": ["*"]
>     }
>   ]
> }
> ```
>
> Request claude-3-5-sonnet:
>
> * Model catalog lookup: GetProvidersForModel("claude-3-5-sonnet")
> * Finds: ["anthropic", "vertex", "bedrock"]
> * Validation: claude-3-5-sonnet in allowed\_models ✅
> * Sends to Vertex as: anthropic/claude-3-5-sonnet
>
> 4. Groq OpenAI Compatibility
>
> ```json theme={null}
> {
>   "provider_configs": [
>     {
>       "provider": "groq",
>       "allowed_models": ["gpt-3.5-turbo"],
>       "key_ids": ["*"]
>     }
>   ]
> }
> ```
>
> Request gpt-3.5-turbo:
>
> * Special handling: Checks Groq catalog for openai/gpt-3.5-turbo
> * ✅ Found, validation passes
> * Sends to Groq as: openai/gpt-3.5-turbo
