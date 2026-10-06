---
title: "Routing Rules: Available Variables (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Available Variables (cont. 2)."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-2", "bifrost-providers-routing-rules-4"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Available Variables (cont. 2).

## Available Variables (cont. 2)

When multiple levels are configured for the same request, **the highest percentage across all matched levels is used**. For example, if the model-only budget is 95% consumed and the global provider budget is 60% consumed, `budget_used` will be `95`.

**If no limit is configured** for the current provider/model, the variable is `0.0` - a rule like `budget_used > 80` will never match.

In [chained rules](#rule-chaining), capacity values are **re-read at every chain step** against the resolved provider/model, so downstream rules always see fresh data.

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

* **Invalid CEL syntax** → Rule logs warning, skipped, evaluation continues
* **Missing header/parameter** → Expression returns false (graceful no-match)
* **Type mismatches** → Logged as warning, rule skipped
* **Empty expression** → Rule always matches (use `true`/`false` for explicit behavior)

***
