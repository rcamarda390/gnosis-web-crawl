---
title: "Provider Routing: Two-Level Architecture"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: Two-Level Architecture."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-11", "bifrost-providers-provider-routing-13"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: Two-Level Architecture.

## Two-Level Architecture

<Card title="Why Two Levels?" icon="layer-group">
  Separating provider selection (direction) from key selection (route) enables:

  * **Provider-level optimization**: Choose the best provider for a model based on aggregate performance
  * **Key-level optimization**: Within that provider, choose the best API key based on individual key performance
  * **Resilience**: Even when provider is specified (by governance or user), key-level load balancing still optimizes which API key to use
</Card>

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

**When it runs**: **Always** (while the provider-selection switch is on). When no provider has been selected yet, it picks one. When an earlier layer (governance, routing rules, or an explicit `provider/` prefix) already pinned one, that provider keeps the primary slot — and with the append-fallbacks-to-pinned switch on, Level 1 still appends its sorted healthy providers as fallbacks behind any the request configured. When the re-route toggle is on, a circuit-broken pinned provider is moved to a healthy one. With both of those switches off (their defaults), a pinned request passes through untouched

**How it works**:

1. **Model catalog lookup**: Find all configured providers that support the requested model
2. **Provider filtering**: Filter based on:
   * Allowed models from keys configuration
   * Keys availability for the provider
3. **Performance scoring**: Score each provider on its recent, realized performance for the model:
   * **Error rate** — the primary, time-decayed signal
   * **Token-aware latency** — secondary, comparing the provider both to its peers for the model and to its own recent baseline
4. **Smooth selection**: Concentrate traffic on the best-scoring providers while keeping a small exploration share for the rest, so a recovered provider keeps getting re-probed
5. **Fallbacks created**: Remaining healthy providers sorted by performance score (descending) are appended as fallbacks after any the request already carries, deduplicated. With the prune toggle on, circuit-broken configured fallbacks are removed first and never re-added

## Level 2: Route (Key Selection)

**When it runs**: **Always**, even when provider is already specified (by governance, user, or Level 1)

**How it works**:

1. **Get available keys**: Fetch all keys for the selected provider
2. **Filter by configuration**: Apply model restrictions from key configuration
3. **Performance scoring**: Calculate score for each key based on:
   * Error rates (recent failures)
   * Latency (response time)
   * TPM hits (rate limit violations)
   * Current state (Healthy, Degraded, Failed, Recovering)
4. **Smooth weighted selection**: Concentrate traffic on higher-weight keys, with a small dedicated probe budget reserved for recovering keys so they can prove recovery
5. **Circuit breaker**: Skip keys with zero weight (TPM hits, repeated failures)
