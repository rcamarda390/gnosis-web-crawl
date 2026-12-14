---
title: "Provider Routing: Best Practices (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Best Practices (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-9.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-11.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Best Practices (cont. 1).

## Best Practices (cont. 1)

> [!NOTE]
>
> allowed_models: ["*"]: Allows all models supported by the provider, validated via the Model Catalog (populated from pricing data and the provider's list models API). See the Model Catalog section above for how syncing works. For configuration instructions, see [Governance Routing](by-subject/bifrost/features/bifrost-features-governance-routing.md).
>
> allowed_models: [] (empty array): Denies all models - no requests will be served for this provider config. This is deny-by-default behavior introduced in v1.5.0.
>
> Empty provider_configs: When provider_configs is empty (no providers configured), all providers are blocked (deny-by-default). You must explicitly add provider configurations to allow traffic through a Virtual Key.
>
> key_ids: ["*"]: Allows every configured API key for that provider. An empty or omitted key_ids blocks all provider keys, so every runnable provider-config example above opts in explicitly.

## Adaptive Load Balancing

> [!NOTE]
>
> Enterprise Feature: Adaptive Load Balancing is available in Bifrost
> Enterprise. [Contact us](https://www.getmaxim.ai/bifrost/enterprise) to enable
> it.

Adaptive Load Balancing automatically optimizes routing based on real-time performance metrics. It operates at two levels to provide both macro-level provider selection and micro-level key optimization.

## Two-Level Architecture

> [card] Why Two Levels?
>
> Separating provider selection (direction) from key selection (route) enables:
>
> * Provider-level optimization: Choose the best provider for a model based on aggregate performance
> * Key-level optimization: Within that provider, choose the best API key based on individual key performance
> * Resilience: Even when provider is specified (by governance or user), key-level load balancing still optimizes which API key to use

```mermaid theme={null}
flowchart TB
    Request["Request: gpt-4o"]

    subgraph Level1["Level 1: Direction (Provider Selection)"]
        Cat["Model Catalog Lookup"]
        Providers["Candidate Providers:<br/>openai, azure, groq"]
        Filter["Filter by allowed_models<br/>and key availability"]
        Score["Score by performance:<br/>error rate, latency"]
        Select["Select: openai"]
    end

    subgraph Level2["Level 2: Route (Key Selection)"]
        Keys["Available OpenAI Keys:<br/>key-1, key-2, key-3"]
        KeyScore["Score each key:<br/>error rate, latency, TPM hits"]
        KeySelect["Select: key-2<br/>(best performing)"]
    end

    Request --> Cat --> Providers --> Filter --> Score --> Select
    Select --> Keys --> KeyScore --> KeySelect --> Response["Execute with<br/>openai/gpt-4o + key-2"]
```

## Level 1: Direction (Provider Selection)

When it runs: Always (while the provider-selection switch is on). When no provider has been selected yet, it picks one. When an earlier layer (governance, routing rules, or an explicit provider/ prefix) already pinned one, that provider keeps the primary slot, and with the append-fallbacks-to-pinned switch on, Level 1 still appends its sorted healthy providers as fallbacks behind any the request configured. When the re-route toggle is on, a pinned provider that is failing for the model is moved to a healthy one. With both of those switches off (their defaults), a pinned request passes through untouched

How it works:
