---
title: "Google Gemini: Tool Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Gemini: Tool Conversion."
relates_to: ["bifrost-providers-supported-providers-gemini", "bifrost-providers-supported-providers-gemini-2", "bifrost-providers-supported-providers-gemini-4"]
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Gemini: Tool Conversion.

## Tool Conversion

Tool definitions are restructured with these mappings:

* `function.name` → `functionDeclarations.name` (preserved)
* `function.parameters` → `functionDeclarations.parameters` (Schema format)
* `function.description` → `functionDeclarations.description`
* `function.strict` → Dropped (not supported by Gemini)

### Tool Choice Mapping

| OpenAI | Gemini |
| - | - |
| `"auto"` | `AUTO` (default) |
| `"none"` | `NONE` |
| `"required"` | `ANY` |
| Specific tool | `ANY` with `allowedFunctionNames` |

## Response Conversion

### Field Mapping

* `finishReason` → `finish_reason`:
  * `STOP` → `stop`
  * `MAX_TOKENS` → `length`
  * `SAFETY`, `RECITATION`, `LANGUAGE`, `BLOCKLIST`, `PROHIBITED_CONTENT`, `SPII`, `IMAGE_SAFETY` → `content_filter`
  * `MALFORMED_FUNCTION_CALL`, `UNEXPECTED_TOOL_CALL` → `tool_calls`

* `candidates[0].content.parts[0].text` → `choices[0].message.content` (if single text block)

* `candidates[0].content.parts[].functionCall` → `choices[0].message.tool_calls`

* `promptTokenCount` → `usage.prompt_tokens`

* `candidatesTokenCount` → `usage.completion_tokens`

* `totalTokenCount` → `usage.total_tokens`

* `cachedContentTokenCount` → `usage.prompt_tokens_details.cached_tokens`

* `thoughtsTokenCount` → `usage.completion_tokens_details.reasoning_tokens`

* Thought content (from `text` parts with `thought: true`) → `reasoning` field in stream deltas

* Function call `args` (map) → JSON string `arguments`

## Streaming

Event structure:

* Streaming responses contain deltas in `delta.content` (text), `delta.reasoning` (thoughts), `delta.toolCalls` (function calls)
* Function responses appear as text content in the delta
* `finish_reason` only set on final chunk
* Usage metadata only included in final chunk

***

## 2. Responses API

The Responses API uses the same underlying `/generateContent` endpoint but converts between OpenAI's Responses format and Gemini's Messages format.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| `max_output_tokens` | Renamed to `maxOutputTokens` |
| `temperature`, `top_p` | Direct pass-through |
| `instructions` | Converted to system instruction text |
| `input` (string or array) | Converted to messages |
| `tools` | Schema restructured (see [Chat Completions](#1-chat-completions)) |
| `tool_choice` | Type mapped (see [Chat Completions](#1-chat-completions)) |
| `reasoning` | Mapped to `thinkingConfig` (see [Reasoning / Thinking](#reasoning--thinking)) |
| `text` | Maps to `responseMimeType` and `responseJsonSchema` |
| `stop` | Via `extra_params`, renamed to `stopSequences` |
| `top_k` | Via `extra_params` |

### Extra Parameters

Use `extra_params` (SDK) or pass directly in request body (Gateway):

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/responses \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gemini/gemini-2.0-flash",
        "input": "Hello, how are you?",
        "instructions": "You are a helpful assistant.",
        "top_k": 40
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
        Provider: schemas.Gemini,
        Model:    "gemini-2.0-flash",
        Input:    messages,
        Params: &schemas.ResponsesParameters{
            Instructions: schemas.Ptr("You are a helpful assistant."),
            ExtraParams: map[string]interface{}{
                "top_k": 40,
            },
        },
    })
    ```
  </Tab>
</Tabs>

## Input & Instructions

* **Input**: String wrapped as user message or array converted to messages
* **Instructions**: Becomes system instruction (single text block)

## Tool Support

Supported types: `function`, `computer_use_preview`, `web_search`, `mcp`

Tool conversions same as [Chat Completions](#1-chat-completions) with:

* Computer tools auto-configured (if specified in Bifrost request)
* Function-based tools always enabled
