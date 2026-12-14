---
title: "Provider Routing: How Model Availability is Determined (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: How Model Availability is Determined (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-3.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: How Model Availability is Determined (cont. 1).

## How Model Availability is Determined (cont. 1)

> [accordion] GetProvidersForModel(model)
>
> Purpose: Find all providers that support a specific model
>
> Lookup Process:
>
> 1. Direct lookup: Check each provider's model list in modelPool
> 2. Cross-provider resolution: Apply special handling for proxy providers
>
> Special Cross-Provider Rules:
>
> 1. OpenRouter Format
>
> If model is not found directly, check if provider/model exists in OpenRouter
>
> ```go theme={null}
> // Request: claude-3-5-sonnet
> // Checks: openrouter models for "anthropic/claude-3-5-sonnet"
> // Result: Adds "openrouter" to providers list
> ```
>
> 2. Vertex Format
>
> If model is not found directly, check if provider/model exists in Vertex
>
> ```go theme={null}
> // Request: claude-3-5-sonnet
> // Checks: vertex models for "anthropic/claude-3-5-sonnet"
> // Result: Adds "vertex" to providers list
> ```
>
> 3. Groq OpenAI Compatibility
>
> For GPT models, check if openai/model exists in Groq
>
> ```go theme={null}
> // Request: gpt-3.5-turbo
> // Checks: groq models for "openai/gpt-3.5-turbo"
> // Result: Adds "groq" to providers list
> ```
>
> 4. Bedrock Claude Models
>
> For Claude models, check Bedrock with flexible matching
>
> ```go theme={null}
> // Request: claude-3-5-sonnet
> // Checks: bedrock models containing "claude-3-5-sonnet"
> // Matches: "anthropic.claude-3-5-sonnet-20240620-v1:0"
> // Result: Adds "bedrock" to providers list
> ```
>
> Example:
>
> ```go theme={null}
> providers := GetProvidersForModel("claude-3-5-sonnet")
> // Returns: ["anthropic", "vertex", "bedrock", "openrouter"]
> // Even though the request was just "claude-3-5-sonnet"!
> ```
>
> Used by:
>
> * Load balancing to find candidate providers
> * Fallback generation
> * Model validation in requests

## How Model Availability is Determined (cont. 2)

> [accordion] Pricing Lookup with Fallbacks
>
> Purpose: Get pricing data for cost calculation and model validation
>
> Lookup Key: model|provider|mode (e.g., gpt-4o|openai|chat)
>
> Fallback Chain:
>
> 1. Primary lookup: model|provider|requestType
> 2. Gemini → Vertex: If Gemini not found, try Vertex with same model
> 3. Vertex format stripping: For provider/model, strip prefix and retry
> 4. Bedrock prefix handling: For Claude models, try with anthropic. prefix
> 5. Responses → Chat: If Responses mode not found, try Chat mode
>
> Example Flow:
>
> ```go theme={null}
> // Request: claude-3-5-sonnet on Gemini (Responses API)
>
> // 1. Try: claude-3-5-sonnet|gemini|responses → Not found
> // 2. Try: claude-3-5-sonnet|vertex|responses → Not found
> // 3. Try: claude-3-5-sonnet|vertex|chat → ✅ Found!
>
> // Pricing returned from vertex/chat mode
> ```
>
> Used by:
>
> * Cost calculation for billing
> * Model validation during routing
> * Budget enforcement
