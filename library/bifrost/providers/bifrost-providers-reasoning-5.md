---
title: "Reasoning: Gemini"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Gemini."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-4.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-6.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Gemini.

## Gemini

Gemini uses thinking_config with dual support for both token budgets and effort levels, depending on the model version.

#### Model Version Support

| Gemini Version | thinkingBudget | thinkingLevel | Notes |
| - | - | - | - |
| 2.5+ | ✅ | ❌ | Budget-only models |
| 3.0+ | ✅ | ✅ | Support both budget and level |

> [!WARNING]
>
> Important: Only ONE parameter (thinkingBudget or thinkingLevel) should be sent to Gemini at a time. When both reasoning.max_tokens and reasoning.effort are provided in a Bifrost request, max_tokens takes priority and is converted to thinkingBudget.

#### Priority Rules

When both reasoning.max_tokens and reasoning.effort are present:

```
1. If max_tokens is provided → USE thinkingBudget (ignores effort)
2. Else if effort is provided:
   - Gemini 3.0+ → USE thinkingLevel (more native)
   - Gemini 2.5 → CONVERT effort to thinkingBudget
3. Else → disable reasoning
```

> [tab] Budget Priority (JSON)
>
> ```json theme={null}
> // Bifrost Request - Both fields provided
> {
>   "model": "gemini-3.0-flash",
>   "reasoning": {
>     "effort": "high",        // Ignored
>     "max_tokens": 4096      // Takes priority
>   }
> }
>
> // Gemini 3.0+ Request - Only budget sent
> {
>   "generation_config": {
>     "thinking_config": {
>       "include_thoughts": true,
>       "thinking_budget": 4096
>     }
>   }
> }
> ```

> [tab] Effort to Level (Gemini 3.0+)
>
> ```json theme={null}
> // Bifrost Request - Effort only
> {
>   "model": "gemini-3.0-flash",
>   "reasoning": {
>     "effort": "high"
>   }
> }
>
> // Gemini 3.0+ Request - Converted to level
> {
>   "generation_config": {
>     "thinking_config": {
>       "include_thoughts": true,
>       "thinking_level": "high"
>     }
>   }
> }
> ```

## Gemini (cont. 1)

> [tab] Effort to Budget (Gemini 2.5)
>
> ```json theme={null}
> // Bifrost Request - Effort only
> {
>   "model": "gemini-2.5-flash",
>   "max_completion_tokens": 4096,
>   "reasoning": {
>     "effort": "high"
>   }
> }
>
> // Gemini 2.5 Request - Converted to budget
> // Calculation: 1024 + (0.80 × (4096 - 1024)) = 3482
> {
>   "generation_config": {
>     "thinking_config": {
>       "include_thoughts": true,
>       "thinking_budget": 3482
>     }
>   }
> }
> ```

#### Model-Specific Level Conversions

Gemini Pro models have stricter constraints on thinking levels:

| Bifrost Effort | Non-Pro Models | Pro Models | Notes |
| - | - | - | - |
| "none" | Empty string | Empty string | Disables thinking |
| "minimal" | "minimal" | "low" | Pro doesn't support minimal |
| "low" | "low" | "low" | Supported on all |
| "medium" | "medium" | "high" | Pro doesn't support medium |
| "high" | "high" | "high" | Supported on all |

Example:

```go theme={null}
// For "gemini-3.0-flash-thinking-exp" (non-Pro)
effort: "medium" → thinkingLevel: "medium"

// For "gemini-3.0-pro" (Pro model)
effort: "medium" → thinkingLevel: "high"  // Converted up
```

#### Special Values

| Value | Field | Behavior | Use Case |
| - | - | - | - |
| 0 | max_tokens | thinking_budget: 0, include_thoughts: false | Explicitly disable reasoning |
| -1 | max_tokens | thinking_budget: -1 | Dynamic budget (Gemini decides) |
| "none" | effort | thinking_budget: 0, include_thoughts: false | Disable reasoning |

> [tab] Dynamic Budget (JSON)
>
> ```json theme={null}
> // Bifrost Request - Dynamic budget
> {
>   "reasoning": {
>     "max_tokens": -1
>   }
> }
>
> // Gemini Request - Sent as-is
> {
>   "generation_config": {
>     "thinking_config": {
>       "include_thoughts": true,
>       "thinking_budget": -1
>     }
>   }
> }
> ```
