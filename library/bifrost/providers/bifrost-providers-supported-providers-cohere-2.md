---
title: "Cohere: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cohere.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cohere: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere-3.md
---

# Cohere

> Source: https://docs.getbifrost.ai/providers/supported-providers/cohere.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cohere: Request Parameters.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_completion_tokens | Renamed to max_tokens |
| temperature, top_p → p | Direct pass-through for temperature; top_p renamed to p |
| stop | Renamed to stop_sequences |
| frequency_penalty, presence_penalty | Direct pass-through |
| response_format | Converted to structured format (see Response Format) |
| tools | Schema structure adapted (see Tool Conversion) |
| tool_choice | Type mapped (see Tool Conversion) |
| reasoning | Mapped to thinking (see Reasoning / Thinking) |
| user | Via extra_params (not directly supported in Cohere v2 API) |
| top_k | Via extra_params (Cohere-specific) |

### Dropped Parameters

The following parameters are silently ignored: logit_bias, logprobs, top_logprobs, seed, parallel_tool_calls, service_tier

### Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway) for Cohere-specific fields:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "cohere/command-r-plus",
>     "messages": [{"role": "user", "content": "Hello"}],
>     "top_k": 40,
>     "safety_mode": "STRICT",
>     "log_probs": true,
>     "strict_tool_choice": false
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Cohere,
>     Model:    "cohere/command-r-plus",
>     Input:    messages,
>     Params: &schemas.ChatParameters{
>         ExtraParams: map[string]interface{}{
>             "top_k": 40,
>             "safety_mode": "STRICT",
>             "log_probs": true,
>             "strict_tool_choice": false,
>         },
>     },
> })
> ```

## Reasoning / Thinking

Documentation: See [Bifrost Reasoning Reference](by-subject/bifrost/providers/bifrost-providers-reasoning.md)

### Parameter Mapping

* reasoning.effort → thinking.type (mapped to "enabled" or "disabled")
* reasoning.max_tokens → thinking.token_budget (token budget for thinking)

### Critical Constraints

* Minimum budget: 1 token required; requests with 0 tokens will be converted to disabled
* Dynamic budget: -1 is converted to 1 automatically

### Example

```json theme={null}
// Request
{"reasoning": {"effort": "high", "max_tokens": 2048}}

// Cohere conversion
{"thinking": {"type": "enabled", "token_budget": 2048}}
```

## Message Conversion

### Content Handling

* String content: Messages can have simple string content
* Content blocks: Messages can have arrays of content blocks (text, images, thinking)
* Image conversion: image_url blocks with URL are supported
* Tool calls: Converted from message assistant tool calls to Cohere format
* Tool messages: Tool call results are passed with tool_call_id

## Tool Conversion

Tool definitions are adapted to Cohere format with the following mappings:

* Function name → name (unchanged)
* Function parameters → parameters (flexible JSON format)
* Strict mode (strict: true) is silently dropped (not supported)

Tool choice mapping:

* "none" → "NONE"
* "auto" or "required" → "REQUIRED" or "AUTO"
* Specific tool selection → "REQUIRED" (Cohere uses function-level selection)

## Response Format

Supported formats:

* text - Plain text response
* json_object - Structured JSON response
* json_schema - JSON with schema validation (converted to json_object)

Schema is passed through response_format.json_schema field.

## Response Conversion

### Field Mapping

* finish_reason: COMPLETE / STOP_SEQUENCE → stop, MAX_TOKENS → length, TOOL_CALL → tool_calls
* input_tokens → prompt_tokens | output_tokens → completion_tokens
* cached_tokens → prompt_tokens_details.cached_tokens (if present)
* Tool call arguments converted from string → string (no conversion needed, Cohere uses string format)
