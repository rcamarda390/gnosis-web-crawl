---
title: "Reasoning: Function 1: Effort → Max Tokens"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Function 1: Effort → Max Tokens."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-7.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-9.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Function 1: Effort → Max Tokens.

## Function 1: Effort → Max Tokens

Function: GetBudgetTokensFromReasoningEffort()

File: core/providers/utils/utils.go:1350-1387

Signature:

```go theme={null}
func GetBudgetTokensFromReasoningEffort(
    effort string,           // "minimal", "low", "medium", "high"
    minBudgetTokens int,     // Provider-specific minimum (e.g., 1024 for Anthropic)
    maxTokens int,           // Total completion tokens available
) (int, error)
```

Algorithm:

```
1. Define ratio for effort level:
   - "minimal"  → 2.5%  (0.025)
   - "low"      → 15%   (0.15)
   - "medium"   → 42.5% (0.425)
   - "high"     → 80%   (0.80)

2. Calculate budget:
   budget = minBudgetTokens + (ratio × (maxTokens - minBudgetTokens))

3. Clamp to valid range:
   if budget < minBudgetTokens → budget = minBudgetTokens
   if budget > maxTokens → budget = maxTokens
```

Conversion Examples (with minBudgetTokens=1024, maxTokens=4096):

| Effort | Ratio | Calculation | Result |
| - | - | - | - |
| minimal | 2.5% | 1024 + 0.025 × 3072 | 1101 → 1024\* |
| low | 15% | 1024 + 0.15 × 3072 | 1485 |
| medium | 42.5% | 1024 + 0.425 × 3072 | 2330 |
| high | 80% | 1024 + 0.80 × 3072 | 3482 |

> [!NOTE]
>
> \*When result is below minimum, clamped to minBudgetTokens (for Anthropic minimum of 1024)

Error Handling:

```go theme={null}
if minBudgetTokens > maxTokens {
    return 0, fmt.Errorf("max_tokens must be > minBudgetTokens")
}
```

Code Example:

```go theme={null}
// Cohere: Convert effort to token budget
budgetTokens, err := providerUtils.GetBudgetTokensFromReasoningEffort(
    "high",                    // effort
    1,                         // Cohere min
    4096,                      // max completion tokens
)
// Returns: 3277 tokens
```

## Function 2: Max Tokens → Effort

Function: GetReasoningEffortFromBudgetTokens()

File: core/providers/utils/utils.go:1308-1345

Signature:

```go theme={null}
func GetReasoningEffortFromBudgetTokens(
    budgetTokens int,        // Reasoning token budget
    minBudgetTokens int,     // Provider-specific minimum
    maxTokens int,           // Total completion tokens available
) string                     // Returns: "low", "medium", "high"
```

Algorithm:

```
1. Normalize budget to valid range:
   if budget < min → budget = min
   if budget > max → budget = max

2. Calculate ratio:
   ratio = (budgetTokens - minBudgetTokens) / (maxTokens - minBudgetTokens)

3. Map ratio to effort level:
   if ratio ≤ 0.25  → "low"
   if ratio ≤ 0.60  → "medium"
   if ratio > 0.60  → "high"
```

Conversion Examples (with minBudgetTokens=1024, maxTokens=4096):

| Budget Tokens | Ratio | Effort |
| - | - | - |
| 1024 | 0% | low |
| 1101 | 2.5% | low |
| 1500 | 15.6% | low |
| 1900 | 28.6% | medium |
| 2500 | 48.1% | medium |
| 3000 | 64.5% | high |
| 3400 | 77.6% | high |

Defensive Defaults:

```go theme={null}
if budgetTokens <= 0 {
    return "none"
}
if maxTokens <= 0 {
    return "medium"  // Safe default
}
if maxTokens <= minBudgetTokens {
    return "high"    // Can't calculate ratio
}
```

Code Example:

```go theme={null}
// Convert Anthropic budget back to effort for display
effort := providerUtils.GetReasoningEffortFromBudgetTokens(
    3000,   // budget tokens from Anthropic response
    1024,   // Anthropic minimum
    4096,   // max tokens
)
// Returns: "high"
```
