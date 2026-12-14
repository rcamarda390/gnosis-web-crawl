---
title: "Provider Routing: How It Works"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: How It Works."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-7.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-9.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: How It Works.

## How It Works

1. Request arrives without a provider prefix (e.g., "model": "gpt-4o")
2. Routing rules, VK load balancing, and in Enterprise the adaptive load balancer and circuit breaker all run first; if any of them sets req.Provider, the resolver no-ops
3. Catalog lookup (if req.Provider is still empty): Bifrost calls GetProvidersForModel("gpt-4o") to find all providers that support the model
4. Provider selected: If the request came in via an integration route (OpenAI / Anthropic / GenAI / Bedrock / Cohere) and the catalog includes that integration's canonical provider in the candidate list, it is preferred. Otherwise the first candidate is selected.
5. Request continues: The resolved provider/model is used for the provider call, fallback handling, and Level 2 key selection.

This is logged as the model-catalog routing engine in telemetry and routing logs, with a message like:

```
No provider specified for model gpt-4o, found 3 options in model catalog:
[openai, azure, groq], selected: openai
```

## Example

```bash theme={null}
# These two requests are equivalent when the model catalog
# maps gpt-4o → openai as the first provider:
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello!"}]}'

curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-4o", "messages": [{"role": "user", "content": "Hello!"}]}'
```

> [!NOTE]
>
> If the model catalog is not available or the model is not found in any
> provider, the request returns an error asking for the provider/model format.
> For deterministic provider selection, always use the explicit provider/model
> prefix.

## Routing allowlist enforcement

When a Virtual Key has provider_configs, the routing plugin publishes the VK's allowed-provider set to the request context (BifrostContextKeyRoutingAllowedProviders) after routing rules run. Two things act on it:

1. Picking a provider: Enterprise Adaptive Routing and the model-catalog-resolver intersect their catalog candidates with the allowlist before picking a provider, and their routing-engine logs say which candidates were excluded and why. Core itself never reads the allowlist.

2. Refusing an attempt: governance checks every attempt, the primary and each fallback, against the virtual key. An attempt on a provider the VK does not allow fails with 403 (provider_blocked, Provider '<provider>' is not allowed for virtual key '<name>'), and a model it does not allow with 403 (model_blocked). Disallowed fallbacks are not filtered out of the chain: each one is tried and refused in turn, and when every attempt fails the primary's error is returned.

A user request for model: "anthropic/claude-3" against a VK that allows only [openai, azure] is therefore refused with 403 even though the user provided an explicit prefix. A bare model that no allowed provider serves leaves the provider unset, and core answers 400 ("could not auto resolve a provider for the request, please specify a provider explicitly").

Custom routing plugins can set the same context key to constrain downstream routing for any reason, such as geo restrictions, A/B test cohorts or tier-based gating. It narrows which providers the routing layers after it may pick; setting it to an empty slice means they pick none. It does not refuse a provider already set on the request, so a plugin that must block a provider has to refuse the request itself.

## Governance-based Routing

Governance-based routing allows you to explicitly define which providers and models should handle requests for a specific Virtual Key. This method provides precise control over routing decisions.
