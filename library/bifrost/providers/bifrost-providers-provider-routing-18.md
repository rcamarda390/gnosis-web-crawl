---
title: "Provider Routing: Choosing the Right Approach"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Choosing the Right Approach."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-17.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Choosing the Right Approach.

## Choosing the Right Approach

1. Use Governance When:

   ✅ Compliance requirements: Need to ensure data stays in specific regions or providers
   ✅ Cost optimization: Want explicit control over traffic distribution to cheaper providers
   ✅ Budget enforcement: Need hard limits on spending per provider
   ✅ Environment separation: Different teams/apps need different provider access
   ✅ Rate limit management: Need to respect provider-specific rate limits

2. Use Routing Rules When:

   ✅ Dynamic routing: Route based on runtime request context (headers, parameters)
   ✅ Capacity-aware routing: Switch to fallback when budget/rate limits high
   ✅ Organization-based routing: Different rules for teams/customers
   ✅ A/B testing: Route subset of traffic to test new models
   ✅ Complex conditions: Multiple criteria (e.g., tier + capacity + team)

3. Use Load Balancing When:

   ✅ Performance optimization: Want automatic routing to best-performing providers
   ✅ Minimal configuration: Prefer hands-off operation with intelligent defaults
   ✅ Dynamic workloads: Traffic patterns change frequently
   ✅ Automatic failover: Need instant adaptation to provider issues
   ✅ Multi-provider redundancy: Want seamless provider switching based on availability

4. Use All Three Together:

   ✅ Complete solution: Governance provides base routing, routing rules add dynamic override, load balancing optimizes keys
   ✅ Maximum flexibility: Different Virtual Keys use different strategies (governance vs routing rules vs load balancing)
   ✅ Enterprise deployments: Complex organizations with multiple requirements per layer

## Additional Resources

> [card] [Governance Routing](by-subject/bifrost/features/bifrost-features-governance-routing.md)
>
> Configuration instructions for setting up governance routing via Virtual
> Keys (Web UI, API, config.json)

> [card] [Routing Rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md)
>
> Dynamic, expression-based routing using CEL expressions for runtime
> conditions

> [card] [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md)
>
> How provider and key health drive routing, held keys, and the dashboard
> and incidents

> [card] [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
>
> Learn how to create and configure Virtual Keys

> [card] [Fallbacks](by-subject/bifrost/features/bifrost-features-fallbacks.md)
>
> Understand how automatic fallbacks work across providers
