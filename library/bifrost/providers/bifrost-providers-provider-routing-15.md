---
title: "Provider Routing: Example Scenarios (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Example Scenarios (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-14.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-16.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Example Scenarios (cont. 1).

## Example Scenarios (cont. 1)

> [tab] Both Available (Governance + Load Balancing)
>
> Setup:
>
> * Virtual Key has provider_configs defined
> * Adaptive load balancing enabled
> * Azure has 3 keys: azure-key-1, azure-key-2, azure-key-3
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
> 1. Governance applies first (respects explicit user config) → selects Azure provider
> 2. Model becomes azure/gpt-4o
> 3. Load Balancing Level 1 finds the provider already set (Azure, from governance) and keeps it as the primary — appending the healthy providers eligible for the model as fallbacks behind any governance-configured ones when the append-fallbacks-to-pinned switch is on
> 4. Load Balancing Level 2 still runs! Selects best Azure key based on performance:
>    * azure-key-1: 99% success rate, 150ms avg latency → score 0.95
>    * azure-key-2: 85% success rate, 200ms avg latency → score 0.60 (degraded)
>    * azure-key-3: Hit TPM limit → score 0.0 (circuit broken)
>    * Selects azure-key-1 (highest score)
> 5. Request forwarded to Azure with azure-key-1
>
> Why? Governance controls provider selection (explicit user intent), but load balancing still optimizes key selection (automatic performance optimization).

## Example Scenarios (cont. 2)

> [tab] Manual Provider Selection
>
> Setup:
>
> * Both governance and load balancing enabled
> * OpenAI has 2 keys available
>
> Request:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -d '{"model": "openai/gpt-4o", "messages": [...]}'
> ```
>
> Behavior:
>
> 1. Governance skips — no Virtual Key is attached, and the explicit openai/ prefix already pinned the provider
> 2. Load Balancing Level 1 finds the provider already set (OpenAI, from the model prefix) and keeps it as the primary — appending the healthy providers eligible for the model as fallbacks behind it when the append-fallbacks-to-pinned switch is on
> 3. Load Balancing Level 2 still runs! Selects best OpenAI key based on current metrics
> 4. Request forwarded to OpenAI with optimal key
>
> Why? User explicitly specified the provider, but key-level optimization still provides value by selecting the best-performing OpenAI key.

## Provider vs Key Selection Rules

| Scenario | Provider Selection | Key Selection |
| - | - | - |
| VK with provider\_configs | Governance (weighted random) | Standard or Adaptive (if enabled) |
| VK without provider\_configs + LB | Blocked (empty = no providers allowed) | N/A |
| No VK + LB | Load Balancing Level 1 (performance) | Load Balancing Level 2 (performance) |
| Model with provider prefix + LB | Honored (kept as primary; healthy fallbacks appended when the append-fallbacks-to-pinned switch is on) | Load Balancing Level 2 (performance) ✅ |
| No Load Balancing enabled | Governance or User or Model Catalog | Standard (static weights) |

> [!NOTE]
>
> Critical Insight:
>
> * Provider selection respects the hierarchy: Governance → Load Balancing Level 1 → User specification
> * Key selection runs independently and benefits from load balancing even when provider is predetermined
>
> This separation is what makes the two-level architecture so powerful!

## Routing Rules (Dynamic Expression-Based Routing)

> [!NOTE]
>
> Position in routing pipeline: Routing Rules execute before the virtual
> key's weighted provider selection and can override it. They are evaluated before adaptive
> load balancing, enabling dynamic provider/model overrides based on runtime
> conditions like headers, parameters, capacity metrics, and organizational
> hierarchy.

## Overview

Routing Rules provide sophisticated, expression-based control over request routing using CEL expressions. Unlike governance routing (static weights), routing rules evaluate conditions dynamically at request time.
