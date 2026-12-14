---
title: "Routing: Weighted Load Balancing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing: Weighted Load Balancing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-routing.md
  - by-subject/bifrost/features/bifrost-features-governance-routing-3.md
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing: Weighted Load Balancing.

## Weighted Load Balancing

When you configure multiple providers on a Virtual Key, Bifrost automatically implements weighted load balancing. Each provider can be assigned a weight, and requests are distributed proportionally. The weight field is optional - omitting it (or setting it to null) excludes the provider from weighted selection while still allowing it to be used for direct provider/model requests or as a fallback the request names explicitly. It is not added to the automatic fallback chain.

Example Configuration:

```
Virtual Key: vk-prod-main
├── OpenAI
│   ├── Allowed Models: [gpt-4o, gpt-4o-mini]  ← Explicit whitelist
│   └── Weight: 0.2 (20% of traffic)
└── Azure
    ├── Allowed Models: [gpt-4o]  ← Explicit whitelist
    └── Weight: 0.8 (80% of traffic)
```

Load Balancing Behavior:

* For gpt-4o: 80% Azure, 20% OpenAI (both providers have it in allowed\_models)
* For gpt-4o-mini: 100% OpenAI (only OpenAI has it in allowed\_models)
* For claude-3-sonnet: ❌ Rejected (neither provider has it in allowed\_models)

Usage:
To trigger weighted load balancing, send requests with just the model name:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-prod-main" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello!"}]}'
```

To bypass load balancing and target a specific provider:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-prod-main" \
  -d '{"model": "openai/gpt-4o", "messages": [{"role": "user", "content": "Hello!"}]}'
```

> [!NOTE]
>
> Weights are automatically normalized to a sum 1.0 based on the weights of all providers available on the VK for the given model. A weight must be a finite number of 0 or more; the API rejects anything else with 400. A provider with weight 0 is not picked while another has a positive weight, and when every eligible weight is 0 the first configured provider is picked.

## Weighted Load Balancing (cont. 1)

Example with Wildcard allowed_models (allow all via Model Catalog):

```json theme={null}
{
  "provider_configs": [
    {
      "provider": "openai",
      "allowed_models": ["*"],  // Allow all - uses Model Catalog for validation
      "key_ids": ["*"],
      "weight": 0.5
    },
    {
      "provider": "anthropic",
      "allowed_models": ["*"],  // Allow all - uses Model Catalog for validation
      "key_ids": ["*"],
      "weight": 0.5
    }
  ]
}
```

With this configuration:

* Request for gpt-4o → Routed to OpenAI (Model Catalog shows OpenAI supports this)
* Request for claude-3-sonnet → Routed to Anthropic (Model Catalog shows Anthropic supports this)
* Request for gpt-4o will NOT route to Anthropic (Model Catalog shows Anthropic doesn't support OpenAI models)

## Automatic Fallbacks

When multiple providers are configured on a Virtual Key, Bifrost automatically creates fallback chains for resilience. This feature provides automatic failover without manual intervention.

How It Works:

* Only activated when: Your request has no existing fallbacks array in the request body
* Fallback creation: Providers with a weight are sorted by weight (highest first) and added as fallbacks; providers with equal weights come in no fixed order
* Respects existing fallbacks: If you manually specify fallbacks, they are preserved

Example Request Flow:

1. Primary request goes to weighted-selected provider (e.g., Azure with 80% weight)
2. If Azure fails, automatically retry with OpenAI
3. Continue until success or all providers exhausted

Request with automatic fallbacks:

```bash theme={null}
# This request will get automatic fallbacks
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-prod-main" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello!"}]}'
```

Request with manual fallbacks (no automatic fallbacks added):

```bash theme={null}
# This request keeps your specified fallbacks
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-prod-main" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}],
    "fallbacks": ["anthropic/claude-3-sonnet-20240229"]
  }'
```
