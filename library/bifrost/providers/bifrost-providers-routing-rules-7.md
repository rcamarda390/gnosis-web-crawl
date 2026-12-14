---
title: "Routing Rules: How Chaining Works"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: How Chaining Works."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-6.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-8.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: How Chaining Works.

## How Chaining Works

```
Request arrives (provider=openai, model=gpt-4)
    ↓
Rule 1 matches (chain_rule=true) → resolves model to gpt-4-turbo
    ↓
Re-evaluate all rules with (provider=openai, model=gpt-4-turbo)
    ↓
Rule 2 matches (chain_rule=false) → resolves provider to azure
    ↓
Final decision: azure / gpt-4-turbo
```

## Termination Conditions

The chain stops when any of the following occurs:

| Condition | Description |
| - | - |
| No match | Current iteration finds no matching rule |
| Terminal rule | Matched rule has chain_rule: false (the default) |
| Convergence | Provider and model are unchanged after a chain step - continuing would loop forever |

## Decision Accumulation

Each chain step overwrites the previous decision - the last matched rule wins for all fields:

| Field | Strategy |
| - | - |
| Provider | Last matched rule's target |
| Model | Last matched rule's target |
| API Key | Last matched rule's target (empty = use pool) |
| Fallbacks | Last matched rule's fallbacks |

Every chain step is logged in the routing engine audit trail for full observability.

## Configuration Example

```json theme={null}
{
  "governance": {
    "routing_rules": [
      {
        "id": "normalize-alias",
        "name": "Normalize gpt-4 Alias",
        "enabled": true,
        "chain_rule": true,
        "cel_expression": "model == \"gpt-4\"",
        "targets": [{ "model": "gpt-4-turbo", "weight": 1 }],
        "scope": "global",
        "priority": 0
      },
      {
        "id": "route-gpt4-turbo",
        "name": "Route gpt-4-turbo to Azure",
        "enabled": true,
        "chain_rule": false,
        "cel_expression": "model == \"gpt-4-turbo\"",
        "targets": [{ "provider": "azure", "model": "gpt-4-turbo", "weight": 1 }],
        "scope": "global",
        "priority": 1
      }
    ]
  }
}
```

Result: A request with model=gpt-4 is normalized to gpt-4-turbo by Rule 1 (chain continues), then routed to Azure by Rule 2 (chain stops).

## Use Cases

* Model alias normalization: Rewrite short aliases to canonical model names before routing
* Tiered policy application: Apply a team-level override first, then a global key-pinning rule
* Feature flag injection: A chain rule sets the target to an experimental model; a downstream rule routes that model to the right provider
* Budget-aware escalation: A chain rule downgrades the model when budget is high; the next rule routes the downgraded model appropriately

## Best Practices

* Keep chains short (2–3 steps) - long chains are harder to reason about
* Ensure the last rule in every intended chain path is terminal (chain_rule: false) to prevent unintended continuation
* Use convergence detection as a safety net, not a primary termination strategy - if you rely on it, your rules likely have a logic gap
* Name chain rules clearly to reflect their role: "Normalize X", "Enrich context", etc.

## Interaction with Governance Routing

Routing Rules run BEFORE the virtual key's weighted provider selection and can override it:

If a routing rule matches:

```
1. Routing Rules → CEL expression evaluation (first-match-wins)
2. Rule matches → target selected probabilistically from targets array
3. provider/model/key_id/fallbacks overridden from selected target
4. Virtual key provider_configs weighted selection → skipped when the target sets a provider
5. Load Balancing → selects best key (unless key_id was pinned)
```

If no routing rule matches:

```
1. Routing Rules → CEL expression evaluation
2. No match → continue
3. Governance routing → provider/model selection (weighted random)
4. Load Balancing → selects best key
```

Example:

* Governance configures: 70% Azure, 30% OpenAI
* Routing rule exists: budget_used > 85 → groq
* Request arrives with budget\_used = 90%
* Result: Groq selected by routing rule, the virtual key's weights are not used. Groq must still be allowed by the virtual key: governance checks every attempt and refuses a provider the virtual key does not allow with 403
