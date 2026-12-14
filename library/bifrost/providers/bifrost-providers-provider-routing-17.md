---
title: "Provider Routing: Key Features"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Key Features."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-16.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-18.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Key Features.

## Key Features

| Feature | Description |
| - | - |
| CEL Expressions | Powerful, composable condition language with multiple operators |
| Scope Hierarchy | Rules at VirtualKey/Team/Customer/Global levels with proper precedence |
| Dynamic Override | Override provider and/or model based on runtime conditions |
| Fallback Chains | Define multiple fallback providers for automatic failover |
| Priority Ordering | Lower priority evaluated first within same scope |
| Capacity Awareness | Access real-time budget and rate limit usage percentages |

> [!NOTE]
>
> For complexity-based routing driven by request content, see [Routers](by-subject/bifrost/features/bifrost-features-routers.md). A router runs after the routing rules, classifies each request it takes as SIMPLE, MEDIUM, or COMPLEX, and sends each tier to its own model. The older [Complexity Router](by-subject/bifrost/features/bifrost-features-complexity-router.md) and its complexity_tier variable are deprecated and will be replaced by Routers in v3.0.0.

## Integration with Governance

Routing Rules execute before governance provider selection and can override it:

If a routing rule matches:

```
Routing Rules evaluate
                    ↓
Rule matches: budget_used > 85
                    ↓
Override: groq/llama-2 (cheaper provider)
                    ↓
Governance provider_configs SKIPPED
                    ↓
Load Balancing selects best key
```

If no routing rule matches:

```
Routing Rules evaluate
                    ↓
No matching rule
                    ↓
Governance decides: azure/gpt-4o (70% weight)
                    ↓
Load Balancing selects best key
```

Key Insight: Routing rules have higher precedence than governance provider\_configs. If a routing rule matches, governance provider\_configs are bypassed entirely.

## Integration with Load Balancing

Routing Rules work before load balancing:

```
Routing Rules decide: openai/gpt-4o
                    ↓
Load Balancing Level 1: Honors the routing-rule provider (appends healthy fallbacks when the append-fallbacks-to-pinned switch is on)
                    ↓
Load Balancing Level 2: Selects best OpenAI key based on performance
```

Even when routing rules determine the provider, load balancing Level 2 still optimizes which API key to use within that provider.

## Use Cases

* Tier-based routing: Premium users → fast providers
* Capacity failover: High budget usage → cheaper providers
* Team preferences: Different teams → different providers
* A/B testing: Route subset of traffic to test models
* Regional routing: EU users → EU providers (data residency)
* Complex logic: Combine multiple conditions for sophisticated routing

## Dashboard & API

Routing rules can be configured through:

* Dashboard: Visual rule builder with CEL expression editor
* API: POST /api/routing/rules and related endpoints (the /api/routing/* namespace is available in Bifrost v2.0.0 and above; earlier versions use /api/governance/routing-rules)
* Scope: Create rules at global, customer, team, or virtual key levels
* Priority: Order rules within scope with numeric priority

For complete documentation, see [Routing Rules Documentation](by-subject/bifrost/providers/bifrost-providers-routing-rules.md).
