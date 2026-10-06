---
title: "Reasoning: Streaming"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Streaming."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-10", "bifrost-providers-reasoning-12"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Streaming.

## Streaming

### Stream Event Types

| Provider | Reasoning Event | Signature Event |
| - | - | - |
| OpenAI | `reasoning` (top-level) | N/A |
| Anthropic | `thinking_delta` | `signature_delta` |
| Bedrock | `thinking_delta` | `signature_delta` |
| Gemini | `thought` (in content) | `thought_signature` |

### Anthropic Streaming Example

```
// Stream events
event: content_block_start
data: {"type": "content_block_start", "content_block": {"type": "thinking"}}

event: content_block_delta
data: {"type": "content_block_delta", "delta": {"type": "thinking_delta", "thinking": "Let me"}}

event: content_block_delta
data: {"type": "content_block_delta", "delta": {"type": "thinking_delta", "thinking": " analyze..."}}

event: content_block_delta
data: {"type": "content_block_delta", "delta": {"type": "signature_delta", "signature": "EqoB..."}}

event: content_block_stop
data: {"type": "content_block_stop"}
```

### Bifrost Stream Response

```json theme={null}
// Thinking delta
{
  "choices": [{
    "delta": {
      "reasoning_details": [{
        "index": 0,
        "type": "text",
        "text": "Let me analyze..."
      }]
    }
  }]
}

// Signature delta
{
  "choices": [{
    "delta": {
      "reasoning_details": [{
        "index": 0,
        "signature": "EqoB..."
      }]
    }
  }]
}
```

***

## Caveats Summary

<Accordion title="Minimum Budget (Anthropic/Bedrock)">
  **Severity**: High
  **Behavior**: `reasoning.max_tokens` must be >= 1024
  **Impact**: Requests with lower values fail with error
  **Workaround**: Always set max\_tokens >= 1024 for Anthropic/Bedrock
</Accordion>

<Accordion title="Dynamic Budget Not Supported">
  **Severity**: Medium
  **Behavior**: `reasoning.max_tokens = -1` converted to `1024`
  **Impact**: Dynamic budgeting not available on Anthropic/Bedrock
  **Workaround**: Set explicit token budget
</Accordion>

<Accordion title="Effort Level Normalization">
  **Severity**: Low
  **Behavior**: OpenAI's `minimal` converted to `low` when routing to other providers
  **Impact**: Slightly different reasoning behavior
</Accordion>

<Accordion title="Signature Field Provider-Specific">
  **Severity**: Low
  **Behavior**: `signature` field only present in Anthropic/Bedrock responses
  **Impact**: Signature-based verification only available for these providers
</Accordion>

<Accordion title="Thinking Type Always Enabled">
  **Severity**: Low
  **Behavior**: Anthropic's `thinking.type` always set to `"enabled"` regardless of effort
  **Impact**: Cannot disable thinking once reasoning param is present
</Accordion>

<Accordion title="Gemini: Only One Parameter Sent">
  **Severity**: Medium
  **Behavior**: When both `effort` and `max_tokens` are provided, only `thinkingBudget` is sent to Gemini (effort is dropped)
  **Impact**: Effort value is completely ignored when max\_tokens is present
  **Workaround**: Provide only the parameter you want to use
</Accordion>

<Accordion title="Gemini: Model Version Differences">
  **Severity**: Medium
  **Behavior**: Gemini 2.5 only supports `thinkingBudget`, while 3.0+ supports both `thinkingBudget` and `thinkingLevel`
  **Impact**: Effort-only requests on 2.5 are converted to budget; on 3.0+ they use native levels
  **Note**: Bifrost automatically detects version and uses appropriate conversion
</Accordion>

## Caveats Summary (cont. 1)

<Accordion title="Gemini Pro: Limited Level Support">
  **Severity**: Low
  **Behavior**: Pro models only support "low" and "high" thinking levels
  **Impact**: `"minimal"` → `"low"`, `"medium"` → `"high"` for Pro models
  **Note**: Non-Pro models support all four levels: minimal, low, medium, high
</Accordion>

***
