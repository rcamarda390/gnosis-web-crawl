---
title: "Provider Routing: Execution Flow"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: Execution Flow."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-13", "bifrost-providers-provider-routing-15"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: Execution Flow.

## Execution Flow

```mermaid theme={null}
flowchart TD
    Start["Request: gpt-4o"]

    subgraph PreReq["PreRequestHook Phase (once per request, registration order)"]
        HasVK{"Has VK with<br/>provider_configs?"}
        GovRoute["Governance:<br/>Routing rules + VK weighted random"]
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

All three routing layers (governance, enterprise LB Level 1, model-catalog-resolver) now run inside a single **PreRequestHook** phase that fires **once per top-level request**, before any provider call and before per-attempt hooks. Within that phase, plugins execute in placement + order:

1. **Governance Plugin** (PreRequestHook, builtin order 4)
   * Evaluates routing rules (CEL expressions, scope hierarchy)
   * If Virtual Key has `provider_configs`: performs weighted random provider selection
   * **Result**: `req.Provider`/`req.Model` set; `req.Fallbacks` populated

2. **Enterprise Load Balancer Level 1** (PreRequestHook, builtin)
   * Runs after governance and always evaluates the eligible provider set for the model
   * If `req.Provider` is already set (by governance or by an explicit `provider/model` prefix from the user): keeps it as the primary; with the append-fallbacks-to-pinned toggle on, appends its healthy providers as fallbacks behind any configured ones, and with the re-route toggle on, a circuit-broken pinned provider is moved to a healthy one (kept when nothing healthier exists). With both toggles off (their defaults), the pinned request passes through untouched
   * If not: performs performance-based provider selection across catalog providers
   * **Result**: `req.Provider`/`req.Model` set; `req.Fallbacks` extended with the sorted healthy fallback chain

3. **model-catalog-resolver** (PreRequestHook, builtin order 9 — final fallback)
   * Runs last
   * If `req.Provider` is still empty: looks up the model in the catalog and picks a provider (preferring the integration's canonical provider when the request came in via an integration route)
   * Emits a `model-catalog` routing-engine log entry
   * **Result**: Always leaves `req.Provider` populated when the catalog knows about the model

4. **Empty-provider validation** (core, after PreRequestHook)
   * If `req.Provider` is still empty: returns 400 to the caller with a clear error
