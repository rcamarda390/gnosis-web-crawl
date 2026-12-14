---
title: "Routing Rules: Expression Examples"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Expression Examples."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-2.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-4.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Expression Examples.

## Expression Examples

#### Simple Conditions

```cel theme={null}
// Route based on header value
headers["x-tier"] == "premium"

// Route based on team
team_name == "research"

// Route based on model
model == "gpt-4o"

// Route based on request type
request_type == "embedding"

// Route to fallback when budget high
budget_used > 80
```

#### Complex Conditions (Multiple Criteria)

```cel theme={null}
// Premium tier research team
headers["x-tier"] == "premium" && team_name == "research"

// High capacity or premium
budget_used > 90 || headers["x-priority"] == "high"

// Specific team and model
team_name == "ml-ops" && model.startsWith("claude-")

// Region-based with capacity check
headers["x-region"] == "us-east" && tokens_used < 75

// Route embeddings to cheaper provider
request_type == "embedding" && budget_used > 50
```

#### Pattern Matching

```cel theme={null}
// Match models starting with prefix
model.startsWith("gpt-4")

// Match custom headers
headers["x-environment"] in ["staging", "testing"]

// Email domain matching
headers["x-user-email"].contains("@company.com")

// Regex patterns
headers["x-app-version"].matches("[0-9]+\\.[0-9]+\\.[0-9]+")
```

## Validation & Error Handling

* Invalid CEL syntax → Rule logs warning, skipped, evaluation continues
* Missing header/parameter → Expression returns false (graceful no-match)
* Type mismatches → Logged as warning, rule skipped
* Empty expression → Rule always matches (use true/false for explicit behavior)

## Configuration

> [tab] Web UI
>
> Access routing rules from the dashboard:
>
> Routing Rules Dashboard
>
> Routing Rules Dashboard
>
> Features:
>
> * List all rules with scope, priority, and enabled status
> * Filter by scope or scope\_id
> * Create/Edit/Delete rules
> * View rule expressions and targets
> * Enable/disable rules without deletion
> * Drag to reorder priority
>
> Create/Edit Rule Sheet
>
> Create Routing Rule Dialog
>
> Fields:
>
> * Name (required): Unique rule identifier
> * Description (optional): Internal notes
> * Enabled: Toggle rule on/off
> * Chain Rule: When enabled, the routing engine re-evaluates all rules after this one matches, using the resolved provider/model as the new context. See Rule Chaining.
> * CEL Expression: Visual or manual expression builder
> * Targets (required): One or more weighted routing targets - each has Provider (optional), Model (optional), API Key (optional, requires Provider to be set), and Weight (%). Weights must sum to 1. When multiple targets are defined, one is selected probabilistically at request time.
> * Fallbacks (optional): Array of fallback providers
> * Time to first token cutoff (ms) (optional): For streaming requests, cut off an attempt that has not produced its first token in time and move to the next fallback. See Time to First Token Cutoff.
> * Scope: Where rule applies (global, customer, team, virtual\_key)
> * Scope ID: Required if scope is not global
> * Priority: Lower = evaluated first (default: 0). Must be unique within the scope
>
> ### Visual CEL Builder
>
> The dashboard includes a visual query builder for CEL expressions:
>
> * Condition Builder: Select field, operator, value
> * Logical Operators: Combine conditions with AND/OR
> * Manual Mode: Switch to edit CEL directly
> * Validation: Real-time syntax validation
> * Conversion: Auto-converts visual rules to CEL
