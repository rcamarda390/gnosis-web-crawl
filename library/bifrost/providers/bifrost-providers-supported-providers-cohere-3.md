---
title: "Cohere: Streaming"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cohere.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cohere: Streaming."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere-4.md
---

# Cohere

> Source: https://docs.getbifrost.ai/providers/supported-providers/cohere.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cohere: Streaming.

## Streaming

Event sequence: message-start → content-start → content-delta → content-end → message-end

Delta types:

* content-delta with text → message content
* content-delta with thinking → reasoning text
* tool-call-start/delta/end → tool call events
* tool-plan-delta → tool planning output

## Caveats

> [accordion] Minimum Thinking Budget
>
> Severity: Low
> Behavior: reasoning.max_tokens must be >= 1
> Impact: Very low impact, conversion happens automatically
> Code: chat.go:104-130

> [accordion] Top P Renamed
>
> Severity: Low
> Behavior: top_p parameter renamed to p
> Impact: Parameter name changes internally
> Code: chat.go:99

> [accordion] Strict Tool Mode Dropped
>
> Severity: Low
> Behavior: strict: true in tool definitions silently dropped
> Impact: No schema validation enforcement
> Code: chat.go:168-185

> [accordion] Tool Arguments Format
>
> Severity: Low
> Behavior: Tool arguments are already strings, no JSON serialization needed
> Impact: Minimal - Cohere v2 API expects string format
> Code: chat.go:70-78

## 2. Responses API

The Responses API uses the same underlying /v2/chat endpoint but converts between OpenAI's Responses format and Cohere's format.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_output_tokens | Renamed to max_tokens |
| temperature, top_p → p | Direct pass-through for temperature; top_p renamed to p |
| instructions | Becomes system message |
| text.format | Converted to response_format |
| tools | Schema restructured (see Chat Completions) |
| tool_choice | Type mapped (see Chat Completions) |
| reasoning | Mapped to thinking (see Reasoning / Thinking) |
| stop | Via extra_params, renamed to stop_sequences |
| top_k | Via extra_params (Cohere-specific) |
| frequency_penalty, presence_penalty | Via extra_params |

### Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway):

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "cohere/command-r-plus",
>     "input": "Hello, how are you?",
>     "top_k": 40,
>     "stop": [".", "!"]
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Cohere,
>     Model:    "cohere/command-r-plus",
>     Input:    messages,
>     Params: &schemas.ResponsesParameters{
>         ExtraParams: map[string]interface{}{
>             "top_k": 40,
>             "stop": []string{".", "!"},
>         },
>     },
> })
> ```

## Input & Instructions

* Input: String converted to user message or array converted to messages
* Instructions: Becomes system message (prepended to messages)

## Tool Support

Supported types: function

Tool conversions same as Chat Completions.

## Response Conversion

* text → message | tool_use → function_call
* input_tokens / output_tokens preserved
* Token details with cached tokens support

## Streaming

Event sequence: message-start → content-start → content-delta → content-end → message-end

Special handling:

* Tool call arguments accumulated across chunks
* Synthetic output_item.added events emitted for text/reasoning
* Stable item IDs generated as msg_{messageID}_item_{outputIndex}

## 3. Embeddings
