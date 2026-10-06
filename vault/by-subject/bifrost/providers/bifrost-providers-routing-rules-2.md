---
title: "Routing Rules: Available Variables"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Available Variables."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-3"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Available Variables.

## Available Variables

Routing rules evaluate CEL expressions with these available variables:

#### Request Context

```cel theme={null}
model          // Requested model (string)
provider       // Current provider (string)
request_type   // Request type (chat_completion, embedding, batch, image_generation, moderation, transcription, translation)
```

#### Headers & Parameters

```cel theme={null}
headers["header-name"]     // Request header (case-insensitive key lookup)
params["param-name"]        // Query parameter
```

**Header Examples:**

```cel theme={null}
headers["x-tier"] == "premium"
headers["x-api-version"] == "v2"
headers["user-agent"].contains("mobile")
```

#### Organization Context

```cel theme={null}
virtual_key_id             // VK ID (string, empty if no VK)
virtual_key_name           // VK name (string)
team_id                    // Team ID (string, empty if not in team)
team_name                  // Team name (string)
customer_id                // Customer ID (string)
customer_name              // Customer name (string)
```

**Organization Examples:**

```cel theme={null}
team_name == "ml-research"
customer_id == "acme-corp"
virtual_key_name.startsWith("prod-")
```

#### Capacity Metrics (as percentages: 0-100)

```cel theme={null}
budget_used      // Budget usage percentage for provider/model (0.0 to 100.0)
tokens_used      // Token rate limit usage percentage (0.0 to 100.0)
request          // Request rate limit usage percentage (0.0 to 100.0)
```

**Capacity Examples:**

```cel theme={null}
budget_used > 80           // Route to fallback when 80%+ of budget used
tokens_used < 50           // Route to fast provider when below 50% token limit
request > 90               // Switch providers when request limit near max
```

#### Complexity Routing

```cel theme={null}
complexity_tier   // Automatically-classified request tier: "SIMPLE", "MEDIUM", or "COMPLEX"
```

## Available Variables (cont. 1)

Bifrost embeds each request and assigns it the tier of its nearest reference phrase before routing rules are evaluated. This lets you route cheap/fast requests to small models and deep reasoning tasks to frontier models with no application-side changes.

<Note>
  If complexity classification is unavailable for a request (classifier not configured or not ready, unsupported input, or a match below the similarity floor), `complexity_tier` is treated as **unknown** by the evaluator — the rule does not match and evaluation falls through. Rules using other variables are unaffected.
</Note>

**Examples:**

```cel theme={null}
complexity_tier == "COMPLEX"                                // Only frontier-worthy tasks
complexity_tier in ["MEDIUM", "COMPLEX"]                    // Medium and above
!(complexity_tier in ["SIMPLE", "MEDIUM"])                  // Complex only, negated form
complexity_tier == "COMPLEX" && team_name == "research"     // Scoped to a team
```

See [Complexity Router](/features/governance/complexity-router) for how tiers are computed and how to tune the reference phrases and embedding configuration.

#### How Capacity Metrics Are Resolved

Each variable reflects **current usage as a percentage of the configured limit** for the request's provider and model combination. Values above 100 mean the limit is exhausted.

Bifrost resolves which limits to read in this order (most specific first):

1. **Model + provider config** - a budget or rate limit set on a specific `provider/model` pair (e.g., `openai/gpt-4o`)
2. **Model-only config** - a budget or rate limit set on a model name without a provider (matched across all providers)
3. **Global provider config** - a budget or rate limit attached to the provider itself (e.g., all `openai` traffic)
4. **Virtual Key provider config** - a rate limit or budget attached to a provider entry inside the Virtual Key's provider configs
