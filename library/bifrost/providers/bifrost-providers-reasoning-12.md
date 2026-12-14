---
title: "Reasoning: Caveats Summary"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Caveats Summary."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-11.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Caveats Summary.

## Caveats Summary

> [accordion] Minimum Budget (Anthropic/Bedrock)
>
> Severity: High
> Behavior: reasoning.max_tokens must be >= 1024
> Impact: Requests with lower values fail with error
> Workaround: Always set max\_tokens >= 1024 for Anthropic/Bedrock

> [accordion] Dynamic Budget Not Supported
>
> Severity: Medium
> Behavior: reasoning.max_tokens = -1 converted to 1024
> Impact: Dynamic budgeting not available on Anthropic/Bedrock
> Workaround: Set explicit token budget

> [accordion] Effort Level Normalization
>
> Severity: Low
> Behavior: OpenAI's minimal converted to low when routing to other providers
> Impact: Slightly different reasoning behavior

> [accordion] Signature Field Provider-Specific
>
> Severity: Low
> Behavior: signature field only present in Anthropic/Bedrock responses
> Impact: Signature-based verification only available for these providers

> [accordion] Thinking Type Always Enabled
>
> Severity: Low
> Behavior: Anthropic's thinking.type always set to "enabled" regardless of effort
> Impact: Cannot disable thinking once reasoning param is present

> [accordion] Gemini: Only One Parameter Sent
>
> Severity: Medium
> Behavior: When both effort and max_tokens are provided, only thinkingBudget is sent to Gemini (effort is dropped)
> Impact: Effort value is completely ignored when max\_tokens is present
> Workaround: Provide only the parameter you want to use

> [accordion] Gemini: Model Version Differences
>
> Severity: Medium
> Behavior: Gemini 2.5 only supports thinkingBudget, while 3.0+ supports both thinkingBudget and thinkingLevel
> Impact: Effort-only requests on 2.5 are converted to budget; on 3.0+ they use native levels
> Note: Bifrost automatically detects version and uses appropriate conversion

## Caveats Summary (cont. 1)

> [accordion] Gemini Pro: Limited Level Support
>
> Severity: Low
> Behavior: Pro models only support "low" and "high" thinking levels
> Impact: "minimal" → "low", "medium" → "high" for Pro models
> Note: Non-Pro models support all four levels: minimal, low, medium, high

## Complete Provider Comparison

### Reasoning Model

| Provider | Model Type | Budget Type | Min Budget | Signature Support |
| - | - | - | - | - |
| OpenAI | Effort-based | Effort-based | None | ❌ |
| Anthropic | Thinking blocks | Token budget | 1024 | ✅ |
| Bedrock (Anthropic) | Reasoning config | Token budget | 1024 | ✅ |
| Bedrock (Nova) | Reasoning config | Effort-based | None | ❌ |
| Gemini 2.5+ | Thinking config | Token budget | 1024 | ✅ |
| Gemini 3.0+ | Thinking config | Dual (budget + level) | 1024 | ✅ |

### Parameter Support

| Provider | effort | max_tokens | summary | Streaming |
| - | - | - | - | - |
| OpenAI | ✅ (4 levels) | ✅ | ❌ | ✅ |
| Anthropic | ❌ (binary) | ✅ | ✅ | ✅ |
| Bedrock (Anthropic) | ❌ (binary) | ✅ | ✅ | ✅ |
| Bedrock (Nova) | ✅ (3 levels) | ⚠️ (ignored) | ❌ | ✅ |
| Gemini 2.5+ | ⚠️ (converts to budget) | ✅ | ❌ | ✅ |
| Gemini 3.0+ | ✅ (4 levels) | ✅ | ❌ | ✅ |

## Troubleshooting

### Anthropic: "reasoning.max\_tokens must be >= 1024"

Cause: Attempting to use reasoning with max_tokens < 1024

Solution: Ensure reasoning.max_tokens >= 1024 for Anthropic/Bedrock Anthropic models

```json theme={null}
// ❌ Invalid
{"reasoning": {"effort": "high", "max_tokens": 500}}

// ✅ Valid
{"reasoning": {"effort": "high", "max_tokens": 1024}}
```

### OpenAI: Model doesn't support reasoning

Cause: Using an older model that doesn't support reasoning (e.g., gpt-4-turbo)

Solution: Use models with reasoning support: gpt-4o, gpt-4o-mini (o1 series with native reasoning)

### Bedrock Nova: max_tokens parameter being ignored

Expected Behavior: Bedrock Nova uses effort-based reasoning only

Solution: Provide effort parameter instead of max_tokens for Nova models

```json theme={null}
// ✅ Correct for Nova
{"reasoning": {"effort": "high"}}
```
