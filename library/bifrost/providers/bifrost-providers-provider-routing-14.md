---
title: "Provider Routing: Execution Order (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Execution Order (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-13.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-15.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Execution Order (cont. 1).

## Execution Order (cont. 1)

5. model-catalog-resolver (PreRequestHook, post_builtin, last)
   * Runs last
   * If req.Provider is still empty: looks up the model in the catalog and picks a provider (preferring the integration's canonical provider when the request came in via an integration route)
   * Emits a model-catalog routing-engine log entry
   * Result: Always leaves req.Provider populated when the catalog knows about the model

6. Empty-provider validation (core, after PreRequestHook)
   * If req.Provider is still empty: returns 400 to the caller with a clear error

7. Load Balancer Level 2 (Key Selector, in core, per provider attempt)
   * Always runs during request execution
   * Gets all keys for the selected provider, filters by model restrictions
   * Scores each key by performance metrics
   * Selects best key using weighted random + exploration
   * Result: Optimal key selected within the provider

> [!NOTE]
>
> Important: Even when governance specifies azure/gpt-4o in PreRequestHook,
> load balancing Level 2 still optimizes which Azure key to use based on
> performance metrics. The two-level architecture is preserved — only the
> *layer* where Level 1 runs has moved from a middleware to PreRequestHook.

> [!NOTE]
>
> Session affinity sits on top of this order. After PreRequestHook it moves the
> provider that last served the session to the front of the fallback chain. A request
> that names its provider (openai/gpt-4o) is never reordered. Inside Level 2 it reuses
> the key that last served the session while that key stays in the pool, including for a
> request that named its provider. Routing decides which providers and keys are offered;
> the session only decides their order. See [Session Affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md).

## Example Scenarios

> [tab] Governance Only
>
> Setup:
>
> * Virtual Key has provider_configs defined
> * No adaptive load balancing enabled
>
> Request:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "x-bf-vk: vk-prod-main" \
>   -d '{"model": "gpt-4o", "messages": [...]}'
> ```
>
> Behavior:
>
> 1. Governance applies weighted provider routing → selects Azure (70% weight)
> 2. Model becomes azure/gpt-4o
> 3. Standard key selection (non-adaptive) chooses an Azure key based on static weights
> 4. Request forwarded to Azure with selected key

> [tab] Load Balancing Only
>
> Setup:
>
> * No Virtual Key (do not send x-bf-vk) → this is the Load Balancing–only setup
> * Virtual Key with empty / missing provider_configs → blocks all providers (deny-by-default) and therefore is NOT an LB-only setup
> * Adaptive load balancing enabled
>
> Request:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -d '{"model": "gpt-4o", "messages": [...]}'
> ```
>
> Behavior:
>
> 1. Load Balancing Level 1 applies performance-based provider routing → selects OpenAI (best performing)
> 2. Model becomes openai/gpt-4o
> 3. Load Balancing Level 2 selects best OpenAI key based on performance metrics (error rate, latency, TPM status)
> 4. Request forwarded to OpenAI with optimal key
