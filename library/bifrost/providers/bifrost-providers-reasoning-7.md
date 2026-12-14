---
title: "Reasoning: Gemini (cont. 4)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Gemini (cont. 4)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-6.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-8.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Gemini (cont. 4).

## Gemini (cont. 4)

| Input | Gemini 2.5 | Gemini 3.0+ | Note |
| - | - | - | - |
| max_tokens: 4096 | thinking_budget: 4096 | thinking_budget: 4096 | Direct pass-through |
| max_tokens: -1 | thinking_budget: -1 | thinking_budget: -1 | Dynamic budget |
| max_tokens: 0 | thinking_budget: 0 | thinking_budget: 0 | Disabled |
| effort: "high" only | thinking_budget: 3482\* | thinking_level: "high" | Estimated or native |
| effort: "medium" only | thinking_budget: 2330\* | thinking_level: "medium" or "high"\*\* | Estimated or native |
| Both effort + max_tokens | Uses max_tokens | Uses max_tokens | Priority rule |

\* Assumes max_completion_tokens: 8192 (default), uses estimation formula\
\*\* Pro models convert "medium" to "high"

Gemini → Bifrost (Response):

| Gemini Field | Bifrost Field | Conversion |
| - | - | - |
| thinking_budget | reasoning.max_tokens | Direct mapping |
| thinking_level | reasoning.effort | Level → effort mapping |
| thought: true parts | reasoning_details[] | Array of reasoning blocks |

Code References:

* core/providers/gemini/utils.go (Chat Completions)
* core/providers/gemini/responses.go (Responses API)
* core/providers/gemini/types.go (Constants)

## Two Reasoning Methods: Effort vs. Max Tokens

Bifrost supports two distinct reasoning models across different providers:

### Reasoning Model Types

| Model | Providers | Request Field | Native Format |
| - | - | - | - |
| Effort-Based | OpenAI, AWS Bedrock Nova | reasoning.effort | reasoning_effort (Chat) / effort (Responses) |
| Max-Tokens-Based | Anthropic, Cohere, Gemini | reasoning.max_tokens | thinking.budget_tokens |

Important: Both effort and max\_tokens can be specified in a single request. Bifrost uses a priority hierarchy to determine which field is used.

### Priority Logic: Native vs. Estimated

When both effort and max_tokens are present in a request, Bifrost prioritizes the native compatible field for the target provider:

#### For Max-Tokens-Based Providers (Anthropic, Cohere, Gemini)

```
1. If reasoning.max_tokens is provided → USE IT (native field)
2. Else if reasoning.effort is provided → ESTIMATE max_tokens from effort
3. Else → disable reasoning
```

Example (Cohere):

```json theme={null}
// Request with both fields
{
  "reasoning": {
    "effort": "high",
    "max_tokens": 2000
  }
}
```

Result: Uses max_tokens: 2000 directly, ignores effort

#### For Effort-Based Providers (OpenAI, AWS Bedrock Nova)

```
1. If reasoning.effort is provided → USE IT (native field)
2. Else if reasoning.max_tokens is provided → ESTIMATE effort from max_tokens
3. Else → disable reasoning
```

Example (OpenAI Chat Completions):

```json theme={null}
// Request with both fields
{
  "reasoning": {
    "effort": "high",
    "max_tokens": 2000
  }
}
```

Result: Uses effort: "high" directly, strips max_tokens from JSON

> [accordion] Why Priority Matters
>
> Reason 1: Accuracy - Native fields provide direct control without estimation loss
>
> Reason 2: Consistency - Using native fields ensures the exact user intent is preserved
>
> Reason 3: Performance - Avoids unnecessary conversions when native field is already provided

## Estimator Functions

Bifrost provides two estimator functions to convert between reasoning methods. These are used when the native field is not available.
