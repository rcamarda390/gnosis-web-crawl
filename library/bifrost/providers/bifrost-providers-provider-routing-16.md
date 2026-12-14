---
title: "Provider Routing: When Routing Rules Execute"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: When Routing Rules Execute."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-15.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-17.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: When Routing Rules Execute.

## When Routing Rules Execute

```mermaid theme={null}
flowchart TD
    Start["Request: model + provider"]

    subgraph PreReq["PreRequestHook Phase (once per request)"]
        direction TB
        subgraph Gov["Routing Plugin"]
            RuleMatch{"CEL Routing Rule<br/>Matches?"}
            RuleDecision["Override:<br/>provider/model/fallbacks"]
            GovRouting["VK Provider Selection<br/>(weighted random)"]
        end
        LB1["Enterprise LB Level 1:<br/>Provider Selection<br/>(pinned provider kept;<br/>fallbacks appended when<br/>toggle on)"]
        Resolver["model-catalog-resolver:<br/>Fill provider from catalog<br/>(final fallback)"]
    end

    LB2["LB Level 2: Key Selection<br/>(core, per attempt)"]

    Start --> RuleMatch
    RuleMatch -->|Yes| RuleDecision --> LB1
    RuleMatch -->|No| GovRouting --> LB1
    LB1 --> Resolver --> LB2 --> Execute["Execute with<br/>selected provider + key"]
```

## How It Works

All routing layers below execute inside the PreRequestHook phase in placement and order. Routing rules run in the routing plugin (builtin order 5), which then runs the virtual key's load balancing. Governance checks each attempt against the virtual key later, per attempt:

1. Routing rules evaluate first in scope precedence order (VirtualKey → Team → Customer → Global)
2. If a routing rule matches: provider/model/fallbacks are overridden; when the rule's target sets a provider, the VK provider_configs weighted selection is skipped
3. If no routing rule matches: VK provider selection runs (weighted random)
4. Enterprise LB Level 1: keeps a pre-set req.Provider as the primary, appending healthy fallbacks when the append-fallbacks-to-pinned toggle is on (and re-routing it only when it is failing for the model and the re-route toggle is on); otherwise performs performance-based selection
5. model-catalog-resolver: last fallback — fills req.Provider from the catalog if no earlier plugin set it
6. Empty-provider validation (core): returns 400 if req.Provider is still empty after the phase
7. Load balancing Level 2 (key selection, core, per attempt): always runs to select the best key within the determined provider

## Available CEL Variables

Routing rules access request context through CEL variables:

```cel theme={null}
// Request context
model                      // Requested model
provider                   // Current provider

// Headers and parameters (case-insensitive)
headers["x-tier"]          // Request header
params["region"]           // Query parameter

// Organization context
virtual_key_id             // VirtualKey ID
team_name                  // Team name
customer_id                // Customer ID

// Capacity metrics (0-100 percentage)
budget_used                // Budget usage %
tokens_used                // Token rate limit usage %
request                    // Request rate limit usage %

// Request complexity (available only when classification succeeds; deprecated, replaced by Routers in v3.0.0)
complexity_tier            // SIMPLE, MEDIUM, or COMPLEX; otherwise unavailable and complexity-dependent rules fall through
```

## Examples

#### Route based on user tier

```cel theme={null}
headers["x-tier"] == "premium"   // → openai/gpt-4o
```

#### Route to fallback when budget high

```cel theme={null}
budget_used > 85                 // → groq/llama-2 (cheaper)
```

#### Route by team

```cel theme={null}
team_name == "ml-research"       // → anthropic/claude-3-opus
```

#### Complex multi-condition routing

```cel theme={null}
headers["x-environment"] == "production" &&
tokens_used < 75 &&
team_name == "ai-platform"       // → openai/gpt-4o
```

## Scope Hierarchy

Rules are evaluated in organizational precedence order (first-match-wins):

```
1. VirtualKey scope (highest priority)
2. Team scope
3. Customer scope
4. Global scope (lowest priority)
```

Within each scope, rules are sorted by priority (ascending: 0 before 10).
