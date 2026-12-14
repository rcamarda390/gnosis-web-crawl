---
title: "Routing Rules: Available Variables (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Available Variables (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-3.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Available Variables (cont. 1).

## Available Variables (cont. 1)

> [!WARNING]
>
> Deprecated. complexity_tier comes from the deprecated [Complexity Router](by-subject/bifrost/features/bifrost-features-complexity-router.md), which [Routers](by-subject/bifrost/features/bifrost-features-routers.md) replace in Bifrost v3.0.0. Existing rules keep working until then, and v3.0.0 will migrate them. We recommend Routers for both existing and new setups: they classify requests and send each tier to its own model without routing rules. Routers run after the routing rules and do not set complexity_tier. To move, see [Moving from the Complexity Router](by-subject/bifrost/features/bifrost-features-routers.md).

```cel theme={null}
complexity_tier   // Automatically-classified request tier: "SIMPLE", "MEDIUM", or "COMPLEX"
```

Bifrost classifies a request with a decision model (Typesafe Jev by default) or by embedding it and matching the nearest semantic reference phrase before a complexity rule is evaluated. This lets you route simple requests to smaller models and demanding tasks to more capable models with no application-side changes.

> [!NOTE]
>
> If complexity classification is unavailable for a request (classifier not configured or not ready, unsupported input, timeout, or a semantic match below the similarity floor), complexity_tier is treated as unknown when session state has no tier to supply. The rule does not match and evaluation falls through. Rules using other variables are unaffected.

Examples:

```cel theme={null}
complexity_tier == "COMPLEX"                                // Only frontier-worthy tasks
complexity_tier in ["MEDIUM", "COMPLEX"]                    // Medium and above
!(complexity_tier in ["SIMPLE", "MEDIUM"])                  // Complex only, negated form
complexity_tier == "COMPLEX" && team_name == "research"     // Scoped to a team
```

## Available Variables (cont. 2)

See [Complexity Router](by-subject/bifrost/features/bifrost-features-complexity-router.md) for how tiers are computed, including decision-model classification and semantic reference phrases.

#### How Capacity Metrics Are Resolved

Each variable reflects current usage as a percentage of the configured limit for the request's provider and model combination. Values above 100 mean the limit is exhausted.

Bifrost resolves which limits to read in this order (most specific first):

1. Model + provider config - a budget or rate limit set on a specific provider/model pair (e.g., openai/gpt-4o)
2. Model-only config - a budget or rate limit set on a model name without a provider (matched across all providers)
3. Global provider config - a budget or rate limit attached to the provider itself (e.g., all openai traffic)
4. Virtual Key provider config - a rate limit or budget attached to a provider entry inside the Virtual Key's provider configs

When multiple levels are configured for the same request, the highest percentage across all matched levels is used. For example, if the model-only budget is 95% consumed and the global provider budget is 60% consumed, budget_used will be 95.

If no limit is configured for the current provider/model, the variable is 0.0 - a rule like budget_used > 80 will never match.

In chained rules, capacity values are re-read at every chain step against the resolved provider/model, so downstream rules always see fresh data.

## CEL Operators & Functions

#### Comparison Operators

```cel theme={null}
==    // Equal
!=    // Not equal
>     // Greater than
<     // Less than
>=    // Greater or equal
<=    // Less or equal
```

#### Logical Operators

```cel theme={null}
&&    // AND
||    // OR
!     // NOT
```

#### String Functions

```cel theme={null}
.startsWith("prefix")      // Check string prefix
.endsWith("suffix")        // Check string suffix
.contains("substring")     // Check substring
.matches("regex")          // Regex match
```

#### Collections

```cel theme={null}
"value" in ["item1", "item2", "item3"]    // Check membership
```
