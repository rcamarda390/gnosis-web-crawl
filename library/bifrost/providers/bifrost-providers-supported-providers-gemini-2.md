---
title: "Google Gemini: 1. Chat Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Google Gemini: 1. Chat Completions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-3.md
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Google Gemini: 1. Chat Completions.

## 1. Chat Completions

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_completion_tokens | Renamed to maxOutputTokens |
| temperature, top_p | Direct pass-through |
| stop | Renamed to stopSequences |
| response_format | Converted to responseMimeType and responseJsonSchema |
| tools | Schema restructured (see Tool Conversion) |
| tool_choice | Mapped to functionCallingConfig (see Tool Conversion) |
| reasoning | Mapped to thinkingConfig (see Reasoning / Thinking) |
| top_k | Via extra_params (Gemini-specific) |
| presence_penalty, frequency_penalty | Via extra_params |
| seed | Via extra_params |

### Dropped Parameters

The following parameters are silently ignored: logit_bias, logprobs, top_logprobs, parallel_tool_calls, service_tier

### Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway) for Gemini-specific fields:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "gemini/gemini-2.0-flash",
>     "messages": [{"role": "user", "content": "Hello"}],
>     "top_k": 40,
>     "stop_sequences": ["###"]
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Gemini,
>     Model:    "gemini-2.0-flash",
>     Input:    messages,
>     Params: &schemas.ChatParameters{
>         ExtraParams: map[string]interface{}{
>             "top_k": 40,
>             "stop_sequences": []string{"###"},
>         },
>     },
> })
> ```

## Reasoning / Thinking

Documentation: See [Bifrost Reasoning Reference](by-subject/bifrost/providers/bifrost-providers-reasoning.md)

### Parameter Mapping

* reasoning.effort → thinkingConfig.thinkingLevel ("low" → LOW, "high" → HIGH)
* reasoning.max_tokens → thinkingConfig.thinkingBudget (token budget for thinking)
* reasoning parameter triggers thinkingConfig.includeThoughts = true

### Supported Thinking Levels

* "low" / "minimal" → LOW
* "medium" / "high" → HIGH
* null or unspecified → Based on max_tokens: -1 (dynamic), 0 (disabled), or specific budget

### Example

```json theme={null}
// Request
{"reasoning": {"effort": "high", "max_tokens": 10000}}

// Gemini conversion
{"thinkingConfig": {"includeThoughts": true, "thinkingLevel": "HIGH", "thinkingBudget": 10000}}
```

## Message Conversion

### Critical Caveats

* Role remapping: "assistant" → "model", "system" → part of user/model content flow
* Consecutive tool responses: Tool response messages merged into single user message with function response parts
* Content flattening: Multi-part content in single message preserved as parts array

### Image Conversion

* URL images: {type: "image_url", image_url: {url: "..."}} → {type: "image", source: {type: "url", url: "..."}}
* Base64 images: Data URL → {type: "image", source: {type: "base64", media_type: "image/png", ...}}
* Video content: Preserved with metadata (fps, start/end offset)

## Tool Conversion

Tool definitions are restructured with these mappings:

* function.name → functionDeclarations.name (preserved)
* function.parameters → functionDeclarations.parameters (Schema format)
* function.description → functionDeclarations.description
* function.strict → Dropped (not supported by Gemini)

### Tool Choice Mapping

| OpenAI | Gemini |
| - | - |
| "auto" | AUTO (default) |
| "none" | NONE |
| "required" | ANY |
| Specific tool | ANY with allowedFunctionNames |
