---
title: "Provider Routing: Execution Flow"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Execution Flow."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-12.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-14.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Execution Flow.

## Execution Flow

```mermaid theme={null}
flowchart TD
    Start["Request: gpt-4o"]

    subgraph PreReq["PreRequestHook Phase (once per request, in placement and order)"]
        HasVK{"Has VK with<br/>provider_configs?"}
        GovRoute["Routing plugin:<br/>Routing rules + VK weighted random"]
        AddPrefix["Set req.Provider/Model:<br/>azure/gpt-4o"]
        PrefixCheck{"req.Provider<br/>already set?"}
        LBProvider["Enterprise LB:<br/>Performance-based selection"]
        LBPinned["Enterprise LB:<br/>Keep pinned provider<br/>(+ healthy fallbacks<br/>when toggle on)"]
        AddLBPrefix["Set req.Provider/Model:<br/>openai/gpt-4o"]
        Resolver["model-catalog-resolver:<br/>Fill from catalog (last fallback)"]
    end

    subgraph LB2["Load Balancer Level 2 (Key Selector, in core)"]
        GetKeys["Get available keys<br/>for selected provider"]
        ScoreKeys["Score keys by<br/>performance metrics"]
        SelectKey["Select best key"]
    end

    Start --> HasVK
    HasVK -->|Yes| GovRoute --> AddPrefix --> PrefixCheck
    HasVK -->|No| PrefixCheck
    PrefixCheck -->|Yes| LBPinned --> Resolver
    PrefixCheck -->|No| LBProvider --> AddLBPrefix --> Resolver
    Resolver --> GetKeys
    GetKeys --> ScoreKeys --> SelectKey --> Execute["Execute request<br/>with selected provider + key"]
```

## Execution Order

Every routing layer runs inside a single PreRequestHook phase that fires once per top-level request, before any provider call and before per-attempt hooks. Within that phase, plugins run by placement (builtin, then post_builtin) and then by order:

1. Governance Plugin (PreRequestHook, builtin order 4)
   * Resolves the virtual key and the access it grants, and stamps the request's identity
   * It does not pick a provider here. Disallowed providers and models are refused per attempt, in its PreLLMHook (see Routing allowlist enforcement)

2. Routing Plugin (PreRequestHook, builtin order 5)
   * Evaluates routing rules (CEL expressions, scope hierarchy)
   * Publishes the virtual key's allowed providers for the layers after it
   * If Virtual Key has provider_configs and no rule set a provider: performs weighted random provider selection
   * Result: req.Provider/req.Model set; req.Fallbacks populated

3. Adaptive Routing, Level 1 (Enterprise)
   * Runs after the routing plugin and always evaluates the eligible provider set for the model
   * If req.Provider is already set (by a routing rule, the virtual key, or an explicit provider/model prefix from the user): keeps it as the primary; with the append-fallbacks-to-pinned toggle on, appends its healthy providers as fallbacks behind any configured ones, and with the re-route toggle on, a pinned provider that is failing for the model is moved to a healthy one (kept when nothing healthier exists). With both toggles off (their defaults), the pinned request passes through untouched
   * If not: performs performance-based provider selection across catalog providers
   * Result: req.Provider/req.Model set; req.Fallbacks extended with the sorted healthy fallback chain

4. Circuit Breaker (Enterprise)
   * Redirects a primary or fallback whose circuit is open to the fallback its policy configures
