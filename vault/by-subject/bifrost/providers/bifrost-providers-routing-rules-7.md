---
title: "Routing Rules: Use Case 1: Tier-Based Routing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Use Case 1: Tier-Based Routing."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-6", "bifrost-providers-routing-rules-8"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Use Case 1: Tier-Based Routing.

## Use Case 1: Tier-Based Routing

Route requests based on customer tier using headers:

```json theme={null}
{
  "name": "Premium Tier Fast Track",
  "cel_expression": "headers[\"x-tier\"] == \"premium\"",
  "targets": [
    { "provider": "openai", "model": "gpt-4o", "weight": 1 }
  ],
  "fallbacks": ["azure/gpt-4o"],
  "scope": "global",
  "priority": 10
}
```

## Use Case 2: Capacity-Based Failover

Route to cheaper provider when budget is exhausted:

```json theme={null}
{
  "name": "Budget Exhaustion Fallback",
  "cel_expression": "budget_used > 90",
  "targets": [
    { "provider": "groq", "model": "llama-2-70b", "weight": 1 }
  ],
  "fallbacks": [],
  "scope": "global",
  "priority": 5
}
```

## Use Case 3: Team-Specific Routing

Route team-specific requests to their preferred provider:

```json theme={null}
{
  "name": "ML Team Anthropic Preference",
  "cel_expression": "team_name == \"ml-research\"",
  "targets": [
    { "provider": "anthropic", "model": "claude-3-opus-20240229", "weight": 1 }
  ],
  "fallbacks": ["bedrock/claude-3-opus"],
  "scope": "team",
  "scope_id": "team-ml-research-uuid",
  "priority": 0
}
```

## Use Case 4: Complex Multi-Condition Routing

Combine multiple criteria for sophisticated routing:

```json theme={null}
{
  "name": "Production Premium Route",
  "cel_expression": "headers[\"x-environment\"] == \"production\" && headers[\"x-priority\"] == \"high\" && tokens_used < 75",
  "targets": [
    { "provider": "openai", "model": "gpt-4o", "weight": 1 }
  ],
  "fallbacks": ["azure/gpt-4o"],
  "scope": "global",
  "priority": 5
}
```

## Use Case 5: Probabilistic A/B Testing

Split traffic across providers or models by weight for canary deployments or cost optimization:

```json theme={null}
{
  "name": "Split Traffic OpenAI vs Groq",
  "cel_expression": "true",
  "targets": [
    { "provider": "openai", "model": "gpt-4o",        "weight": 0.7 },
    { "provider": "groq",   "model": "llama-3.1-70b", "weight": 0.3 }
  ],
  "scope": "global",
  "priority": 15
}
```

Each request matching this rule has a 70% chance of going to OpenAI and a 30% chance of going to Groq. Weights must always sum to 1.

## Use Case 6: Regional Routing

Route based on region headers:

```json theme={null}
{
  "name": "EU Data Residency",
  "cel_expression": "headers[\"x-region\"] == \"eu\"",
  "targets": [
    { "provider": "azure", "model": "gpt-4o", "weight": 1 }
  ],
  "fallbacks": [],
  "scope": "global",
  "priority": 0
}
```

***

## Rule Chaining

<Info>Rule chaining is available in **Bifrost v1.5.0-prerelease2 and above**.</Info>

Rule chaining allows routing rules to be composed together. When a rule has `chain_rule: true`, the routing engine does not stop after it matches - instead, it updates the request context with the resolved provider/model and re-evaluates the full rule set from the top.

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
| **No match** | Current iteration finds no matching rule |
| **Terminal rule** | Matched rule has `chain_rule: false` (the default) |
| **Convergence** | Provider and model are unchanged after a chain step - continuing would loop forever |

## Decision Accumulation

Each chain step overwrites the previous decision - the last matched rule wins for all fields:

| Field | Strategy |
| - | - |
| Provider | Last matched rule's target |
| Model | Last matched rule's target |
| API Key | Last matched rule's target (empty = use pool) |
| Fallbacks | Last matched rule's fallbacks |

Every chain step is logged in the routing engine audit trail for full observability.
